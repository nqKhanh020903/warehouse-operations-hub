# Exception Management

**Status:** Functional process proposal  
**Principle:** Exception records coordinate investigation; they do not directly change stock.

## 1. Purpose
Provide a consistent, auditable way to report and resolve operational discrepancies linked to Odoo documents.

## 2. Exception categories
MVP categories:
- Supplier shortage
- Damaged goods
- Wrong product
- Quantity discrepancy
- Picking shortage / unavailable stock
- Transfer discrepancy
- Other operational issue

Categories may be refined after user testing. Do not introduce categories that imply a stock action is automatically performed.

## 3. Minimum record information
- Unique reference
- Category and short title
- Source document type and reference (receipt, delivery, internal transfer, inventory count, where applicable)
- Warehouse scope
- Product and unit of measure where relevant
- Expected, actual and discrepancy quantities where meaningful
- Reporter and reported timestamp
- Description/reason
- Assigned investigator
- Priority (if enabled)
- Status
- Resolution note and timestamps
- Attachments/evidence (optional until policy is decided)

## 4. Proposed lifecycle
New → Assigned → In Progress → Resolved → Closed

Alternative terminal status: Cancelled, restricted to authorized roles with a reason.

Status semantics:
- New: reported, not yet triaged.
- Assigned: an investigator is responsible.
- In Progress: investigation underway.
- Resolved: proposed resolution documented; operational follow-up may still be pending.
- Closed: authorized user confirms coordination work is complete.
- Cancelled: duplicate/invalid record, with reason.

**PROPOSED:** only Manager or designated Controller may close Exceptions. Final authority is an open business decision.

## 5. Resolution vs stock action
Examples:
- Damaged goods: decide return, scrap, repair or release; execute the selected movement through Odoo separately.
- Shortage: supplier follow-up or delivery backorder; do not increase stock.
- Transfer discrepancy: investigate source/destination evidence; any correction uses authorized Odoo stock transactions.
- Picking shortage: review availability/reservation; do not mark missing quantity as delivered.

Closing an Exception must never automatically validate a stock picking, scrap goods, return goods, adjust inventory or release damaged stock.

## 6. Duplicate handling
**PROPOSED:** allow linking multiple Exceptions to one source document when they represent distinct products or incidents; warn about likely duplicates using source document + product + category + open status. Do not automatically merge records.

## 7. Notifications and escalation
MVP: in-app indicators and queue filters. Email/activity automation is optional and must not block core workflows.
**OPEN:** SLA thresholds, escalation recipients and priority definitions.

## 8. Access
- Reporter can view records they are permitted to access by warehouse scope.
- Investigator can update assigned Exceptions within scope.
- Manager can review/assign/close within scope.
- Admin configures but is not the default business resolver.
- Enforce access on the server, including related source documents and attachments.

## 9. Acceptance criteria
- Exception always links to an originating document when one exists.
- Quantities and UoM are explicit and non-negative.
- Status changes retain user/time history.
- A closed Exception does not change stock.
- Unauthorized users cannot read or modify Exceptions from another warehouse.
- Resolution note is required before closing (proposed).
