# Odoo 18 Inbound Verification Results

**Database:** `woh_verify`  
**Edition:** Odoo Community, image `odoo:18.0`  
**Runtime version:** `18.0-20261203`  
**Verification date:** 2026-12-30  
**Test addon:** `addons/woh_verify` (tests only)  
**Result:** 4 inbound tests passed; 0 failed; 0 errors.

## Results

### 1. Two-step receipt: Vendor → Input → Stock — PASS

**Observed behavior:** Confirming a purchase order creates the receipt from a
supplier location to the warehouse Input location. Validating that receipt
creates a linked internal transfer from Input to Stock; validating the internal
transfer completes the second step.

**Models and methods:** `purchase.order.button_confirm`,
`stock.picking.button_validate`, `stock.move`, and the linked destination moves
created by standard stock completion (`stock.move._action_done`).

### 2. Partial receipt: 90 of 100 — PASS

**Observed behavior:** Setting the receipt quantity to 90 and validating presents
the standard `stock.backorder.confirmation` wizard. Confirming it completes the
90-unit receipt and creates a linked backorder for the remaining 10 units, still
destined for Input.

**Models and methods:** `stock.picking.button_validate`,
`stock.picking._pre_action_done_hook`, `stock.backorder.confirmation.process`,
and `stock.move._action_done` / `_create_backorder`.

### 3. Damaged split: Input → Stock (85) and Input → Damaged (5) — PASS

**Observed behavior:** After receiving 90 units into Input, the standard internal
transfer can contain an 85-unit move to Stock and a 5-unit move to Damaged. Both
moves complete from Input in the same internal picking. The test uses Odoo's
core `stock.move._split(5)` to split the move, changes the split move's
destination, then confirms, assigns, and validates the transfer.

**Models and methods:** `stock.move._do_unreserve`, `stock.move._split`,
`stock.move._action_confirm`, `stock.picking.action_assign`,
`stock.picking.button_validate`, and `stock.move`.

**Limit:** This proves the stock-document behavior through Odoo's core API; a
manual UI walk-through of the operator workflow was not performed.

### 4. Damaged stock reserved by a delivery — PASS (not reserved)

**Observed behavior:** With Damaged configured as an internal location under the
warehouse view location, beside (not beneath) `WH/Stock`, placing 5 units there
does not make them reservable by a standard outgoing picking sourced from
`WH/Stock`. After confirmation and assignment, the delivery has zero reserved
quantity and is not assigned.

**Models and methods:** `stock.location`, `stock.quant`,
`stock.picking.action_confirm`, `stock.picking.action_assign`, and
`stock.move._action_assign` / `_update_reserved_quantity`.

**Configuration qualification:** The result applies to this location hierarchy
and a normal delivery sourced from `WH/Stock`; it is not a universal result for
every possible Damaged-location hierarchy or picking source.

## Test execution

```text
docker compose exec -T odoo odoo --config=/tmp/odoo-runtime.conf --http-port=8071 --stop-after-init -d woh_verify --update=woh_verify --test-enable --test-tags /woh_verify --without-demo=all --log-level=test

4 post-tests in 1.60s
0 failed, 0 error(s)
```

Tests are in `addons/woh_verify/tests/test_inbound.py`. They use standard
Purchase and Inventory records and methods; the addon adds no WOH business
models or stock behavior.
