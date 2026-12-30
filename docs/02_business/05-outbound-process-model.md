# Outbound Process Model

**Status:** Process proposal based on confirmed two-step outbound policy  
**Confirmed route:** Stock → Output → Customer

## 1. Purpose
Describe operational coordination for fulfilling customer orders. Odoo Sales and Inventory remain authoritative for sales orders, delivery documents, reservations and stock movements.

## 2. Actors
- Sales Officer: creates/confirms SO and follows customer commitments.
- Warehouse Manager: reviews delivery queue and assigns Operator.
- Warehouse Operator: picks/stages/dispatches goods using Odoo operations.
- Inventory Controller: supports stock availability discrepancies.
- System Administrator: maintains configuration and access.

## 3. End-to-end flow
1. Sales Officer confirms Sales Order in Odoo.
2. Odoo generates the delivery operation(s) according to warehouse configuration.
3. WOH displays eligible outbound work with SO/customer, warehouse, scheduled date, status and assignment.
4. Manager manually assigns an Operator.
5. Operator reviews the assigned operation and executes the standard Odoo picking/reservation workflow.
6. Goods move from Stock to Output according to the two-step route.
7. Operator completes the dispatch/delivery step from Output to Customer.
8. WOH reflects the actual Odoo transaction state; it must not mark work complete before Odoo confirms completion.

## 4. Operational status model
The Hub may present a simplified status derived from linked Odoo documents:
- Waiting for assignment
- Assigned
- In progress
- Waiting at Output / staged
- Done
- Blocked / Exception

These are proposed presentation states. Mapping from Odoo picking states and multi-step chains must be validated. A chain containing multiple pickings must not be counted as multiple customer deliveries in dashboard totals.

## 5. Shortage / unavailability
If required quantity cannot be picked:
- Operator records the actual operational issue and reports an Exception where appropriate.
- The underlying Odoo operation remains the source of truth for reserved, done and remaining quantities.
- Backorder/remaining delivery behavior follows standard Odoo behavior after verification.
- Do not mark unavailable quantity as delivered.
- Sales Officer follows the customer commitment through the SO.

**OPEN:** exact policy for partial customer delivery, customer communication and cancellation of remaining quantity.

## 6. Wrong/damaged goods found during picking
- Stop and record the discrepancy.
- Do not silently substitute a different product.
- Link the Exception to the delivery/picking and product.
- Any stock correction or movement must be a separate authorized Odoo transaction.

## 7. UI requirements
Manager queue: delivery reference, SO/customer, warehouse, scheduled date, priority/age, assignment, source operation state, exception indicator.
Operator work view: product, demand, reserved quantity where available, done quantity, source/destination locations, notes and clear action to open the Odoo operation.
Sales view: SO reference and summarized delivery progress, limited to authorized records.

## 8. Acceptance criteria
- Confirmed SO produces visible linked outbound work.
- Manager can assign an Operator within warehouse scope.
- Operator can execute only permitted Odoo operations.
- Stock → Output → Customer sequence is traceable.
- Hub completion mirrors successful Odoo completion, not a local status toggle.
- Partial delivery/remaining quantities are represented without inflating delivered quantity.
- Exceptions are linked to source operation and do not themselves mutate stock.

## 9. Odoo verification checklist
- [ ] Configure a warehouse with two-step delivery in clean Odoo 18 Community.
- [ ] Confirm generated picking chain and source/destination locations.
- [ ] Verify reservation behavior and availability.
- [ ] Verify partial processing and backorder choices.
- [ ] Verify how the Hub identifies the final customer delivery vs intermediate picking.
- [ ] Confirm the selected status mapping does not double-count the chain.
