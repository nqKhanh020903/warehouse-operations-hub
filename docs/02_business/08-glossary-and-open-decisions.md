# 05 — Glossary & Open Decisions

**Status:** Baseline 0.1  
**Last updated:** 2026-11-20

## 1. Glossary

| Term | Meaning in this project |
|---|---|
| Warehouse | A physical warehouse site configured in Odoo |
| Location | A logical/physical subdivision used to track where stock is |
| Input | Receiving area used before goods are put away into Stock |
| Stock | Normal storage location for usable goods |
| Output | Staging area before goods are shipped to customers |
| Damaged | Dedicated location for damaged goods not available for normal fulfillment |
| Transit | Location representing goods moving between warehouses |
| PO | Purchase Order |
| SO | Sales Order |
| Receipt | Odoo stock operation for receiving supplier goods |
| Internal Transfer | Odoo stock operation moving goods between internal locations |
| Backorder | Follow-up operation for quantities not processed in the current operation |
| Picking | Odoo stock operation/document grouping stock moves |
| Stock Move | Planned movement of a product between locations |
| Stock Move Line | Detailed execution line for a stock movement |
| Quant | Odoo's representation of product quantity by location and relevant dimensions |
| Exception | Hub record for reporting and coordinating an operational discrepancy |
| Inventory Adjustment | Odoo process to reconcile recorded stock with counted stock |
| Putaway | Moving received goods from Input to their storage location |
| Available stock | Stock eligible for normal reservation/fulfillment under Odoo rules; not necessarily equal to physical on-hand quantity |

## 2. Open decisions — current register

| ID | Topic | Question | Owner / next action |
|---|---|---|---|
| OPEN-001 | Damaged disposition | Who decides return, scrap, repair, or release? | Product Owner decision |
| OPEN-002 | Damage verification | Can Operator classify damage directly, or is second-person verification required? | Product Owner decision |
| OPEN-003 | Evidence | Is a photo mandatory for damage/shortage? | Product Owner decision |
| OPEN-004 | Shortage reporting | Auto-create Exception or require Operator confirmation? | Product Owner decision |
| OPEN-005 | Partial putaway | Can good units be put away while damaged units remain unresolved? | Product Owner decision |
| OPEN-006 | Over-delivery | What happens if supplier delivers more than ordered? | Product Owner decision |
| OPEN-007 | Wrong product | Reject immediately, receive to a quarantine/damaged location, or handle case-by-case? | Product Owner decision |
| OPEN-008 | Backorder | Confirm Odoo 18 Community partial receipt behavior. | Technical validation |
| OPEN-009 | Transfer routing | Confirm exact inter-warehouse Transit route/picking chain in Odoo 18. | Technical validation |
| OPEN-010 | Assignment entity | Assignment fields on stock picking or separate operational task model? | Solution design |
| OPEN-011 | Reassignment | Can Manager reassign after Operator starts work? | Product Owner decision |
| OPEN-012 | Approval segregation | Can Manager approve a proposal created by themselves? | Proposed: no; confirm |
| OPEN-013 | Manager scope | Can one Manager oversee more than one warehouse? | Proposed: yes, by explicit scope |
| OPEN-014 | Damaged availability | Confirm location configuration prevents normal reservation/fulfillment. | Technical validation |

## 3. Decision log

| Date | Decision | Status |
|---|---|---|
| 2026-11-20 | Partial receipt is allowed. | CONFIRMED |
| 2026-11-20 | Damaged goods must be separated. | CONFIRMED |
| 2026-11-20 | Inter-warehouse transfer must pass through Transit. | CONFIRMED |
| 2026-11-20 | Inventory adjustment requires Manager approval. | CONFIRMED |
| 2026-11-20 | Inbound uses two-step Input → Stock. | CONFIRMED |
| 2026-11-20 | Outbound uses two-step Stock → Output → Customer. | CONFIRMED |
| 2026-11-20 | Warehouse Manager manually assigns tasks. | CONFIRMED |
