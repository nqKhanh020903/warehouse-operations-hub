# Product Vision and Scope

**Status:** Baseline 1.0  
**Product:** Warehouse Operations Hub (WOH)

## 1. Vision
Give warehouse managers and operators one operational workspace to see, assign and follow warehouse work across multiple warehouses, while keeping Odoo's standard stock documents as the authoritative transaction records.

## 2. Problem statement
In a multi-warehouse distributor, operational work can be difficult to coordinate when managers must switch between stock documents, messages and informal trackers. The project addresses:
- limited at-a-glance visibility of work queues and assignment;
- unclear ownership of inbound/outbound tasks;
- discrepancies (shortage, damage, wrong item) that need traceable follow-up;
- inter-warehouse movements that need visibility across Transit;
- inventory count variances that require controlled review before adjustment.

These are scenario problems for a fictional portfolio case, not claims about a real client.

## 3. Product goals
- Provide warehouse-scoped operational dashboards and queues.
- Allow Managers to manually assign warehouse work to Operators.
- Make inbound, outbound and transfer progress easy to understand.
- Record Exceptions linked to the originating Odoo stock document.
- Provide a controlled proposal/approval trail for inventory adjustments.
- Demonstrate thoughtful Odoo Community 18 integration and a custom operational UI.

## 4. Non-goals
- Replacing Odoo Purchase, Sales or Inventory.
- Reimplementing stock reservation, valuation, costing or accounting.
- Transport/fleet routing, GPS, carrier booking or shipment tracking.
- Supplier/customer portals.
- Automated labor scheduling.
- Advanced barcode hardware integration.
- Manufacturing execution or MRP.
- Multi-company operations in MVP.
- Guaranteed production readiness or enterprise-scale performance certification.

## 5. Users and value
- Warehouse Manager: sees workload, assigns people, monitors exceptions and approves eligible adjustment proposals.
- Warehouse Operator: sees assigned work, records operational progress and reports discrepancies.
- Inventory Controller: investigates stock discrepancies and prepares adjustment proposals.
- Purchase/Sales Officers: retain responsibility for their source documents and can follow related operational status where permitted.
- System Administrator: configures Odoo and access.

## 6. MVP boundary
MUST:
- multiple warehouses in one company;
- warehouse-scoped access;
- inbound/outbound operational queues;
- manual assignment;
- Exception tracking;
- transfer visibility through Transit;
- adjustment proposal and Manager approval trail;
- dashboards and basic operational reporting.

SHOULD:
- assignment/reassignment history;
- useful filters, saved views and activity timestamps;
- audit trail for material status changes.

COULD:
- optional photo attachments;
- richer analytics;
- configurable priorities and aging indicators.

## 7. Success criteria
- A demo user can trace an operation from its Odoo source document through assignment and operational status.
- A Manager can identify unassigned/late/exception work within their authorized warehouse scope.
- An Operator can work only on permitted records and cannot approve their own adjustment proposal unless a later policy explicitly permits it.
- Partial receipts, damaged quantities and outstanding quantities are represented distinctly.
- No Hub action creates a duplicate stock transaction or changes stock without an authorized Odoo transaction.

## 8. Product principles
1. Odoo remains the transaction system of record.
2. Operational metadata must be traceable to Odoo records.
3. Warehouse scope is enforced server-side, not only hidden in the UI.
4. Business decisions and technical verification are visibly separated.
5. Prefer standard Odoo behavior over custom reinvention.
