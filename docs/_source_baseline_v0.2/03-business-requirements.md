# 03 — Business Requirements

**Status:** Baseline 0.1  
**Last updated:** 2026-11-20

Priority meanings:
- **MUST** — required for the first useful release.
- **SHOULD** — valuable but may follow the core workflow.
- **COULD** — optional enhancement.

## 1. Warehouse and location management

| ID | Requirement | Priority |
|---|---|---|
| BRQ-001 | Support multiple warehouses within one company. | MUST |
| BRQ-002 | Restrict user operations and visibility by authorized warehouse scope. | MUST |
| BRQ-003 | Support Input, Stock, Output, Damaged, and Transit locations as required by the operating model. | MUST |
| BRQ-004 | Show stock/operation context by warehouse and location. | MUST |

## 2. Inbound operations

| ID | Requirement | Priority |
|---|---|---|
| BRQ-005 | Display inbound receipts originating from Purchase Orders. | MUST |
| BRQ-006 | Allow Warehouse Manager to assign an Operator to an inbound operation. | MUST |
| BRQ-007 | Allow Operator to record actual received quantities. | MUST |
| BRQ-008 | Support partial receipt and visibility of remaining quantity. | MUST |
| BRQ-009 | Record shortages as traceable discrepancies. | MUST |
| BRQ-010 | Identify damaged goods separately from acceptable goods. | MUST |
| BRQ-011 | Route damaged goods to a dedicated Damaged location. | MUST |
| BRQ-012 | Keep damaged stock out of normal fulfillment availability. | MUST |
| BRQ-013 | Support the Input → Stock putaway step for acceptable goods. | MUST |
| BRQ-014 | Show the status of receipt, putaway, and related exceptions separately. | MUST |

## 3. Outbound operations

| ID | Requirement | Priority |
|---|---|---|
| BRQ-015 | Display outbound operations originating from Sales Orders. | MUST |
| BRQ-016 | Allow Manager to assign an Operator to outbound work. | MUST |
| BRQ-017 | Show products, demand quantities, and relevant source locations. | MUST |
| BRQ-018 | Allow recording actual picked quantities. | MUST |
| BRQ-019 | Support the Stock → Output → Customer workflow. | MUST |
| BRQ-020 | Support partial fulfillment and discrepancy reporting through appropriate Odoo workflows. | MUST |

## 4. Inter-warehouse transfers

| ID | Requirement | Priority |
|---|---|---|
| BRQ-021 | Display inter-warehouse transfer operations. | MUST |
| BRQ-022 | Track dispatch from source warehouse to Transit. | MUST |
| BRQ-023 | Show quantities currently in Transit. | MUST |
| BRQ-024 | Allow destination warehouse to record actual received quantities. | MUST |
| BRQ-025 | Identify dispatch/receipt discrepancies and link them to the transfer. | MUST |
| BRQ-026 | Provide traceability from source dispatch through destination receipt. | MUST |

## 5. Exception management

| ID | Requirement | Priority |
|---|---|---|
| BRQ-027 | Create an Exception linked to its originating stock operation. | MUST |
| BRQ-028 | Support shortage, damaged goods, wrong product, quantity discrepancy, and lost goods categories. | MUST |
| BRQ-029 | Capture warehouse, product, quantity, reporter, time, description, and evidence/reference where applicable. | MUST |
| BRQ-030 | Assign an owner to investigate an Exception. | SHOULD |
| BRQ-031 | Track Exception lifecycle independently of stock transaction state. | MUST |
| BRQ-032 | Record resolution and ensure stock changes are made through appropriate stock transactions. | MUST |

## 6. Inventory count and adjustment approval

| ID | Requirement | Priority |
|---|---|---|
| BRQ-033 | Allow authorized Inventory Controllers to record count results. | MUST |
| BRQ-034 | Identify variance between counted and recorded quantity. | MUST |
| BRQ-035 | Allow submission of an adjustment proposal with a reason. | MUST |
| BRQ-036 | Route the proposal to Warehouse Manager for approval. | MUST |
| BRQ-037 | Prevent stock adjustment from taking effect while pending or rejected. | MUST |
| BRQ-038 | Record proposer, approver, decision, time, reason, and execution reference. | MUST |

## 7. Assignment and workload

| ID | Requirement | Priority |
|---|---|---|
| BRQ-039 | Provide Manager with a queue of operations requiring assignment. | MUST |
| BRQ-040 | Allow manual assignment of a primary Operator. | MUST |
| BRQ-041 | Preserve assignment/reassignment history. | MUST |
| BRQ-042 | Show work by warehouse, Operator, operation type, priority, and status. | SHOULD |
| BRQ-043 | Highlight unassigned and overdue operations. | SHOULD |

## 8. Dashboard and reporting

| ID | Requirement | Priority |
|---|---|---|
| BRQ-044 | Provide an overview by warehouse. | MUST |
| BRQ-045 | Show inbound, outbound, and transfer workload. | MUST |
| BRQ-046 | Show open Exceptions and pending adjustment approvals. | MUST |
| BRQ-047 | Show quantities in Transit and damaged locations. | MUST |
| BRQ-048 | Support filtering by warehouse and date range. | SHOULD |

## 9. Non-functional requirements

| ID | Requirement | Priority |
|---|---|---|
| NFR-001 | Enforce access rules on the server/backend, not only through UI visibility. | MUST |
| NFR-002 | Prevent users from accessing data outside authorized warehouse scope. | MUST |
| NFR-003 | Preserve traceability for important actions and decisions. | MUST |
| NFR-004 | Protect against duplicate processing of the same operation. | MUST |
| NFR-005 | Enforce approval permissions and valid state transitions server-side. | MUST |
| NFR-006 | Support desktop and tablet-oriented layouts. | SHOULD |
| NFR-007 | Provide search, filters, and pagination for operational lists. | MUST |
| NFR-008 | Be compatible with Odoo Community 18. | MUST |
| NFR-009 | Run in a local, zero-cost development/demo environment. | MUST |
| NFR-010 | Include setup, configuration, business, and user documentation. | MUST |
