from odoo.tests.common import TransactionCase


class WohCoreAddonTest(TransactionCase):
    ROLE_GROUPS = {
        "woh_core.group_woh_manager": "Manager",
        "woh_core.group_woh_operator": "Operator",
        "woh_core.group_woh_inventory_controller": "Inventory Controller",
        "woh_core.group_woh_purchase_sales_officer": "Purchase/Sales Officer",
        "woh_core.group_woh_system_administrator": "System Administrator",
    }

    def test_role_groups_exist_with_stable_metadata(self):
        for xmlid, expected_name in self.ROLE_GROUPS.items():
            group = self.env.ref(xmlid)
            self.assertTrue(group)
            self.assertEqual(group.name, expected_name)
            self.assertEqual(group.category_id.name, "Warehouse Operations Hub")

    def test_role_groups_grant_no_unintended_privileges(self):
        for xmlid in self.ROLE_GROUPS:
            group = self.env.ref(xmlid)
            self.assertFalse(group.implied_ids)
            self.assertFalse(
                self.env["res.users"].search([("groups_id", "in", group.ids)])
            )
            self.assertFalse(group.rule_groups)
            self.assertFalse(group.model_access)
            self.assertFalse(group.menu_access)
