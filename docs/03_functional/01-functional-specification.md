# Functional Specification

**Status:** Baseline 1.0 — derived from business baseline v0.2 plus explicitly labelled proposals  
**Product:** Warehouse Operations Hub

## 1. Functional modules
1. Operations Dashboard
2. Inbound Work
3. Outbound Work
4. Inter-Warehouse Transfers
5. Exceptions
6. Inventory Adjustment Approval
7. Configuration / My Work

## 2. Shared behavior
- Each operational record links to the authoritative Odoo document(s).
- Warehouse scope is derived from the linked operation and enforced server-side.
- Manager assignment is operational metadata, not a stock transaction.
- Displayed progress is derived from Odoo state plus Hub metadata.
- Hub must handle missing/deleted/inaccessible linked records safely.
- Use explicit audit history for assignment, approval and Exception state changes.

## 3. Dashboard
### Manager
Show counts and actionable lists for inbound, outbound, transfers, unassigned work, overdue work and open Exceptions, filtered to authorized warehouse scope.
### Operator
Show assigned work, due/aging indicators and work requiring attention.
### Inventory Controller
Show count/variance proposals and assigned investigation work.
### Guardrails
- Define whether KPI counts are logical operations or underlying pickings.
- Do not count each stage in a chained picking as a separate customer delivery/transfer.
- Avoid presenting quantities as available stock unless sourced from Odoo's availability semantics.

## 4. Assignment
- Manager selects a primary Operator for eligible work.
- Assignment is limited to users authorized for the relevant warehouse.
- Record who assigned, who was assigned, when, and prior assignment changes.
- **OPEN:** reassignment after work starts.
- Assignment must not alter Odoo stock state.

## 5. Inbound
- List receipts linked to Purchase Orders.
- Show supplier, warehouse, scheduled date, expected and processed quantities, assignment, Odoo state and Exceptions.
- Operator records actual and damaged quantities using a verified Odoo-compatible workflow.
- Partial receipt is allowed.
- Damaged quantity is separated into the Damaged location.
- Outstanding quantity follows standard Odoo backorder/remaining receipt behavior.
- Exact split movement and backorder behavior are `ODOO-VERIFY`.

## 6. Outbound
- List delivery work linked to Sales Orders.
- Show customer, warehouse, due date, assignment, operation-chain progress and Exceptions.
- Follow Stock → Output → Customer.
- Partial delivery and remaining quantity follow standard Odoo behavior after verification.
- Hub status must reflect the linked Odoo operation chain.

## 7. Internal transfers
- Show source/destination warehouse, transfer reference, products/quantities, dispatch and receipt stage.
- Transit is mandatory per confirmed policy.
- Show in-transit state and destination receipt discrepancy.
- Exact routes and picking chain are `ODOO-VERIFY`.

## 8. Exceptions
- Create, assign, investigate, resolve and close Exception.
- Link source Odoo document, warehouse, product and quantities.
- Maintain history and resolution note.
- Exception lifecycle does not execute stock transactions.

## 9. Inventory adjustment approval
Business policy: adjustment requires Warehouse Manager approval.
Proposed flow:
1. Inventory Controller creates an adjustment proposal with product, location, counted quantity, system quantity snapshot/reference, reason and evidence.
2. Manager reviews within authorized warehouse scope.
3. Manager approves or rejects with a note.
4. After approval, an authorized user performs the standard Odoo inventory adjustment.
5. Hub stores a link/reference to the resulting Odoo adjustment and records completion.

Critical distinction: approval is not the adjustment itself. Do not create a custom parallel quantity mutation. Exact integration with Odoo 18 inventory adjustment UX/model is `ODOO-VERIFY`.

**OPEN:** whether Manager can approve own proposal; recommended default is separation of duties (no).

## 10. Search, filters and reporting
Common filters: warehouse, date range, operation type, Odoo state, Hub status, assigned Operator, unassigned, Exception status.
Reports: workload by warehouse, assignment distribution, aging, Exception categories, transfer aging, adjustment proposal outcomes.
Reports must disclose definitions and avoid double-counting operation chains.

## 11. Non-functional requirements
- Security: server-side ACLs and record rules.
- Auditability: retain actor and timestamps for material Hub state changes.
- Reliability: do not mark Hub work complete when Odoo transaction fails.
- Usability: clear status labels, empty states, error messages and responsive layouts.
- Maintainability: modular addons, documented dependencies, automated tests for critical rules.
- Performance: use paginated/search-backed lists; avoid loading all stock records into browser memory.
- Compatibility: target Odoo Community 18; verify every dependency against installed edition.

## 12. Out of scope
No stock valuation/accounting replacement, fleet optimization, carrier integrations, external portals, production planning or multi-company MVP.
