from odoo import Command
from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestStandardInbound(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.company = cls.env.company
        cls.warehouse = cls.env["stock.warehouse"].search(
            [("company_id", "=", cls.company.id)], limit=1
        )
        cls.warehouse.write({"reception_steps": "two_steps"})
        cls.input_location = cls.warehouse.wh_input_stock_loc_id
        cls.stock_location = cls.warehouse.lot_stock_id
        cls.damaged_location = cls.env["stock.location"].create(
            {
                "name": "Damaged",
                "location_id": cls.warehouse.view_location_id.id,
                "usage": "internal",
                "company_id": cls.company.id,
            }
        )
        cls.vendor = cls.env["res.partner"].create(
            {"name": "Inbound Test Vendor", "supplier_rank": 1}
        )

    def _new_product(self):
        return self.env["product.product"].create(
            {
                "name": "Inbound Verification Product",
                "type": "consu",
                "is_storable": True,
                "purchase_ok": True,
            }
        )

    def _new_purchase(self, quantity):
        product = self._new_product()
        purchase = self.env["purchase.order"].create(
            {
                "partner_id": self.vendor.id,
                "company_id": self.company.id,
                "picking_type_id": self.warehouse.in_type_id.id,
                "order_line": [
                    Command.create(
                        {
                            "name": product.display_name,
                            "product_id": product.id,
                            "product_qty": quantity,
                            "product_uom": product.uom_po_id.id,
                            "price_unit": 1.0,
                        }
                    )
                ],
            }
        )
        purchase.button_confirm()
        receipt = purchase.picking_ids.filtered(
            lambda picking: picking.picking_type_id == self.warehouse.in_type_id
        )
        self.assertEqual(len(receipt), 1)
        return product, purchase, receipt

    def _set_received_quantity(self, picking, quantity):
        self.assertEqual(len(picking.move_ids), 1)
        picking.move_ids.quantity = quantity

    def _validate_backorder(self, picking):
        action = picking.button_validate()
        self.assertIsInstance(action, dict)
        self.assertEqual(action.get("res_model"), "stock.backorder.confirmation")
        wizard = self.env[action["res_model"]].with_context(
            action.get("context", {})
        ).create(
            {
                "pick_ids": [Command.set(picking.ids)],
                "backorder_confirmation_line_ids": [
                    Command.create(
                        {"to_backorder": True, "picking_id": picking.id}
                    )
                ],
            }
        )
        wizard.process()

    def _receive_into_input(self, picking, quantity):
        self._set_received_quantity(picking, quantity)
        self.assertTrue(picking.button_validate())
        internal = picking.move_ids.move_dest_ids.picking_id
        self.assertEqual(len(internal), 1)
        return internal

    def test_receipt_is_vendor_to_input_then_input_to_stock(self):
        product, _purchase, receipt = self._new_purchase(100)

        self.assertEqual(receipt.location_id.usage, "supplier")
        self.assertEqual(receipt.location_dest_id, self.input_location)

        internal = self._receive_into_input(receipt, 100)
        self.assertEqual(internal.picking_type_id.code, "internal")
        self.assertEqual(internal.location_id, self.input_location)
        self.assertEqual(internal.location_dest_id, self.stock_location)

        internal.button_validate()
        self.assertEqual(internal.state, "done")
        self.assertEqual(internal.move_ids.product_id, product)

    def test_partial_receipt_creates_ten_unit_backorder(self):
        _product, _purchase, receipt = self._new_purchase(100)

        self.assertEqual(receipt.location_dest_id, self.input_location)
        self._set_received_quantity(receipt, 90)
        self._validate_backorder(receipt)

        self.assertEqual(receipt.state, "done")
        self.assertEqual(receipt.move_ids.quantity, 90)
        backorder = receipt.backorder_ids
        self.assertEqual(len(backorder), 1)
        self.assertEqual(backorder.move_ids.product_uom_qty, 10)
        self.assertEqual(backorder.location_dest_id, self.input_location)

    def test_internal_transfer_splits_85_stock_and_5_damaged(self):
        _product, _purchase, receipt = self._new_purchase(90)
        internal = self._receive_into_input(receipt, 90)
        internal.move_ids._do_unreserve()

        original_move = internal.move_ids
        split_values = original_move._split(5)
        self.assertEqual(len(split_values), 1)
        self.assertEqual(original_move.product_uom_qty, 85)

        damaged_move_values = split_values[0]
        damaged_move_values.update(
            {
                "location_dest_id": self.damaged_location.id,
                "picking_id": internal.id,
            }
        )
        damaged_move = self.env["stock.move"].create(damaged_move_values)
        damaged_move._action_confirm()
        internal.action_assign()
        internal.button_validate()

        self.assertEqual(internal.state, "done")
        self.assertEqual(original_move.location_id, self.input_location)
        self.assertEqual(original_move.location_dest_id, self.stock_location)
        self.assertEqual(original_move.quantity, 85)
        self.assertEqual(damaged_move.location_id, self.input_location)
        self.assertEqual(damaged_move.location_dest_id, self.damaged_location)
        self.assertEqual(damaged_move.quantity, 5)

    def test_damaged_location_stock_is_not_reserved_by_standard_delivery(self):
        product, _purchase, receipt = self._new_purchase(5)
        internal = self._receive_into_input(receipt, 5)
        internal.move_ids._do_unreserve()
        internal.move_ids.location_dest_id = self.damaged_location
        internal.action_assign()
        internal.button_validate()

        customer_location = self.env.ref("stock.stock_location_customers")
        delivery = self.env["stock.picking"].create(
            {
                "picking_type_id": self.warehouse.out_type_id.id,
                "location_id": self.stock_location.id,
                "location_dest_id": customer_location.id,
                "company_id": self.company.id,
                "move_ids": [
                    Command.create(
                        {
                            "name": product.display_name,
                            "product_id": product.id,
                            "product_uom_qty": 5,
                            "product_uom": product.uom_id.id,
                            "location_id": self.stock_location.id,
                            "location_dest_id": customer_location.id,
                        }
                    )
                ],
            }
        )
        delivery.action_confirm()
        delivery.action_assign()

        self.assertEqual(delivery.move_ids.quantity, 0)
        self.assertNotEqual(delivery.move_ids.state, "assigned")
