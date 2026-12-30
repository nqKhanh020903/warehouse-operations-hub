# 01 — Business Context & Scope

**Status:** Baseline 0.1  
**Last updated:** 2026-11-20

## 1. Business scenario

The project models a fictional mid-sized trading and distribution company, referred to as **ABC Distribution**.

The company purchases finished goods from suppliers, stores them in multiple warehouses, transfers stock between warehouses, and fulfills customer orders. Warehouse teams need to coordinate physical work and record discrepancies reliably.

The company details below are scenario assumptions for a portfolio case study, not facts about a real customer:

- One company with multiple warehouses.
- Warehouse Manager(s), Warehouse Operators, Inventory Controller(s), Purchase Officer(s), Sales Officer(s), and System Administrator.
- Two-step inbound: Vendor → Input → Stock.
- Two-step outbound: Stock → Output → Customer.
- Manual task assignment by Warehouse Manager.
- Inter-warehouse transfers pass through Transit.
- Damaged received goods are separated from usable stock.
- Inventory adjustments require Warehouse Manager approval.

## 2. Business problems

The Hub is intended to address these operational problems:

1. Managers cannot easily see which warehouse operations are unassigned, in progress, delayed, or blocked.
2. Operators need clear ownership of assigned work.
3. Actual received quantities may differ from purchase quantities.
4. Damaged goods must not be mixed with usable inventory.
5. Inter-warehouse goods in transit must be visible and traceable.
6. Stock discrepancies require investigation and controlled approval.
7. Operational exceptions need a consistent lifecycle and an audit trail.

## 3. Business objectives

- Improve visibility of inbound, outbound, and internal transfer work.
- Make task ownership explicit.
- Record actual quantities and discrepancies.
- Separate damaged stock from stock available for normal operations.
- Track goods moving between warehouses.
- Require approval before inventory adjustments take effect.
- Preserve traceability to standard Odoo documents and stock movements.

## 4. Stakeholders

| Stakeholder | Main responsibility | Hub interaction |
|---|---|---|
| Warehouse Manager | Coordinate warehouse work and approve inventory adjustments | Assign work, monitor operations, review exceptions, approve/reject adjustment proposals |
| Warehouse Operator | Physically receive, move, pick, and dispatch goods | Process assigned operations, record actual quantities, report discrepancies/damage |
| Inventory Controller | Monitor inventory accuracy and investigate variances | Perform/count stock, investigate discrepancies, submit adjustment proposals |
| Purchase Officer | Manage supplier purchasing | Create/confirm purchase documents and follow outstanding supplier quantities |
| Sales Officer | Manage customer orders | Create/confirm sales documents and follow delivery progress |
| System Administrator | Maintain system configuration and access | Configure users, groups, warehouses, locations, and technical settings |

## 5. Scope

### In scope

- Multiple warehouses within one company.
- Operational work visibility and manual assignment.
- Inbound receiving and discrepancy reporting.
- Damaged-goods separation.
- Outbound operational visibility and assignment.
- Inter-warehouse transfer monitoring through Transit.
- Exception management.
- Inventory count discrepancy and Manager approval workflow.
- Dashboard and operational reporting.
- Role-based access and warehouse data scope.

### Out of scope for the initial release

- Replacing Odoo Purchase, Sales, or Inventory.
- Rebuilding stock valuation or accounting.
- Transport/fleet route optimization.
- Carrier integration, GPS tracking, or shipment booking.
- Supplier/customer portals.
- Automated workforce scheduling.
- Advanced barcode hardware integration.
- Multi-company operations (unless later approved).
- Manufacturing execution and production planning.

## 6. Core design principle

**Odoo standard applications own the stock transaction. The Hub owns operational coordination and additional workflow metadata.**

Examples:

- The receipt/picking/internal transfer remains an Odoo stock document.
- The Hub may assign an Operator to that document.
- A shortage or damage Exception references the relevant stock document and product/quantity.
- Closing an Exception does not automatically adjust stock.
- Inventory adjustment execution must happen through an authorized Odoo inventory operation after approval.

## 7. Confirmed policies

| ID | Policy | Status |
|---|---|---|
| POL-001 | Partial receipt is allowed when supplier delivers less than ordered. | CONFIRMED |
| POL-002 | Damaged goods must be separated into a dedicated location. | CONFIRMED |
| POL-003 | Inter-warehouse transfers must pass through Transit. | CONFIRMED |
| POL-004 | Inventory adjustments require Warehouse Manager approval. | CONFIRMED |
| POL-005 | Inbound is two-step: Input then Stock. | CONFIRMED |
| POL-006 | Outbound is two-step: Stock then Output then Customer. | CONFIRMED |
| POL-007 | Manager manually assigns warehouse work. | CONFIRMED |
| POL-008 | The scenario supports multiple warehouses. | CONFIRMED |

## 8. Assumptions that must remain visible

- The scenario currently assumes one company with multiple warehouses.
- Damaged goods are physically and logically separated, but final disposition (return, scrap, repair, release) is not yet decided.
- The exact Odoo backorder behavior for partial receipts must be verified in the target Odoo 18 Community database.
- The exact route and picking chain for inter-warehouse transfers must be verified after warehouse configuration.
- The Hub's task assignment model (metadata on a stock picking vs a separate task entity) is not yet decided.
