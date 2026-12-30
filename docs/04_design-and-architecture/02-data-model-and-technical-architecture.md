# Data Model and Technical Architecture

**Status:** Architecture proposal; implementation choices require technical validation  
**Target:** Odoo Community 18

## 1. Architectural boundary
Odoo standard models own commercial and stock facts. WOH custom models own only operational coordination metadata.

### Standard records to reference
- Purchase Order and related receipt/picking.
- Sales Order and related delivery/picking.
- Stock Picking, Stock Move and Stock Move Line.
- Stock Location / Warehouse.
- Inventory adjustment/counting records available in the installed Odoo 18 version.

Exact model fields and relationships must be inspected in the target codebase; this document intentionally avoids asserting unverified field names.

## 2. Candidate custom concepts
| Concept | Purpose | Key relationships |
|---|---|---|
| Work Assignment | Responsible Operator and assignment history | Linked to eligible stock operation |
| Exception | Discrepancy investigation | Linked to source operation, warehouse, product |
| Adjustment Proposal | Approval workflow before Odoo adjustment | Product/location/count proposal; later link to Odoo adjustment |
| Audit Event (if not adequately covered by chatter/logging) | Trace important Hub transitions | Linked to Hub record |

These are conceptual entities, not a final ORM schema. Decide whether assignment belongs directly on a stock picking or in a separate assignment entity after examining multi-step picking chains and history needs.

## 3. Data ownership rules
- Never store a second authoritative on-hand quantity.
- Quantities shown in Hub must be read from linked Odoo documents or clearly labelled proposal/snapshot values.
- Do not calculate available stock with a simplistic sum that ignores reservations, locations, packages, owners or product tracking.
- A proposal's counted quantity is not stock until an authorized Odoo adjustment is executed.
- Keep references to source records stable and handle deleted/inaccessible records.

## 4. Integration pattern
- Extend standard models only for small, tightly coupled metadata.
- Use separate models for workflows with their own lifecycle/history.
- Call standard Odoo business methods for stock operations; do not write stock internals directly.
- Use transactions and server-side validation.
- Make retry behavior idempotent where actions may be repeated.
- Do not use broad `sudo()` to work around access errors.

## 5. Multi-step operation representation
A single business process may generate multiple pickings. The architecture must distinguish:
- logical business operation (receipt/delivery/transfer);
- individual stock picking stages;
- individual stock moves/lines.

Dashboard KPIs should count the logical operation once. A transfer should not appear as two independent transfers merely because it has dispatch and receipt pickings.

## 6. Assignment design decision
**OPEN:** assignment fields on stock picking vs separate operational task model.
Evaluate:
- one logical transfer with multiple picking stages;
- separate source/destination operators;
- reassignment history;
- warehouse-specific access;
- assignment across backorders;
- assignment of follow-up pickings;
- upgrade compatibility.

Do not finalize the schema before documenting the selected behavior.

## 7. Adjustment approval integration
Proposed separation:
- Adjustment Proposal = Hub workflow record.
- Odoo Inventory Adjustment = authoritative stock reconciliation transaction.
- Approval state gates who may proceed, but approval itself does not alter quants.
Validate the standard Odoo 18 adjustment lifecycle before selecting integration points.

## 8. Technical verification gates
- Installed Community modules and dependencies.
- Exact Odoo 18 models/methods used.
- Multi-step route generation and chained picking relationships.
- Partial receipt/backorder behavior.
- Damaged-location availability/reservation behavior.
- Transit availability semantics.
- Inventory adjustment API/UI lifecycle.
- Security interactions with standard stock record rules.
