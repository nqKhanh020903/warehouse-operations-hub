# 02 — Business Rules Catalogue

**Status:** Baseline 0.1  
**Last updated:** 2026-11-20

Rules are classified as CONFIRMED when the policy was explicitly accepted. Rules that translate a policy into a detailed system behavior are marked PROPOSED until reviewed.

## A. General warehouse and access rules

| ID | Rule | Status |
|---|---|---|
| BR-001 | A warehouse operation must be associated with a valid warehouse/location context. | PROPOSED |
| BR-002 | Users may access only warehouses within their authorized scope. | PROPOSED |
| BR-003 | Warehouse work requiring an Operator must have an assigned responsible Operator before execution, except explicitly permitted emergency/admin cases. | PROPOSED |
| BR-004 | Each picking has one primary responsible Operator at a time. | PROPOSED |
| BR-005 | Assignment and reassignment history must be retained. | PROPOSED |
| BR-006 | Stock operations must follow valid Odoo transaction states and transitions. | PROPOSED |
| BR-007 | Completed stock transactions must not be silently rewritten; corrections require traceable follow-up transactions. | PROPOSED |
| BR-008 | Operational records must link to the originating Odoo stock document where applicable. | PROPOSED |

## B. Inbound rules

| ID | Rule | Status |
|---|---|---|
| BR-009 | An inbound operation must be traceable to its source document when it originates from a Purchase Order. | PROPOSED |
| BR-010 | Received products must match valid product lines on the source receipt. | PROPOSED |
| BR-011 | The Operator records actual received quantities, not merely ordered quantities. | PROPOSED |
| BR-012 | Partial receipt is allowed. | CONFIRMED |
| BR-013 | Remaining quantity must remain visible/followable after a partial receipt. | CONFIRMED |
| BR-014 | A shortage must be recorded as a discrepancy linked to the receipt and product line. | PROPOSED |
| BR-015 | A partial receipt must not be represented as full physical receipt of the ordered quantity. | CONFIRMED |
| BR-016 | Damaged goods must be identified during receiving/inspection when observable. | PROPOSED |
| BR-017 | Damaged goods must be placed in a dedicated Damaged location, separate from normal usable stock. | CONFIRMED |
| BR-018 | Stock in the Damaged location must not be treated as normally available for sale/fulfillment. | PROPOSED |
| BR-019 | Damage records must capture source receipt, product, quantity, reporter, time, and reason/description. | PROPOSED |
| BR-020 | Exception closure does not itself return, scrap, release, or otherwise move damaged stock. A separate authorized stock transaction is required. | PROPOSED |
| BR-021 | The normal two-step inbound path is Vendor → Input → Stock; damaged quantity is diverted to Damaged rather than mixed into usable Stock. | CONFIRMED policy + PROPOSED detailed routing |

## C. Outbound rules

| ID | Rule | Status |
|---|---|---|
| BR-022 | Outbound work should be traceable to the originating Sales Order/delivery. | PROPOSED |
| BR-023 | Operators record actual picked quantities. | PROPOSED |
| BR-024 | Partial delivery is handled through supported Odoo stock workflows. | PROPOSED |
| BR-025 | Outbound flow follows Stock → Output → Customer. | CONFIRMED |
| BR-026 | Wrong-product or short-picking discrepancies must be reportable. | PROPOSED |
| BR-027 | A delivery cannot be marked operationally complete while its required stock transaction remains incomplete. | PROPOSED |

## D. Inter-warehouse transfer rules

| ID | Rule | Status |
|---|---|---|
| BR-028 | Inter-warehouse transfers must pass through Transit. | CONFIRMED |
| BR-029 | Dispatch from source and receipt at destination must be distinguishable. | PROPOSED |
| BR-030 | Quantity dispatched, quantity in transit, and quantity received must be traceable. | PROPOSED |
| BR-031 | Destination warehouse records actual received quantity. | PROPOSED |
| BR-032 | A difference between dispatched and received quantity must create or support an Exception. | PROPOSED |
| BR-033 | Transit stock must not be treated as available stock at either source or destination warehouse. | PROPOSED |
| BR-034 | Transfer completion must reflect destination receipt, not only source dispatch. | PROPOSED |

## E. Inventory count and adjustment rules

| ID | Rule | Status |
|---|---|---|
| BR-035 | Inventory count results must identify product and location. | PROPOSED |
| BR-036 | System must calculate/identify variance between counted and recorded quantity. | PROPOSED |
| BR-037 | Adjustment proposals require a reason. | PROPOSED |
| BR-038 | Inventory adjustment requires Warehouse Manager approval before it takes effect. | CONFIRMED |
| BR-039 | The proposer must not approve their own adjustment proposal. | PROPOSED |
| BR-040 | A rejected or pending proposal must not change on-hand stock. | PROPOSED |
| BR-041 | Approval and execution history must be traceable. | PROPOSED |

## F. Assignment and exception rules

| ID | Rule | Status |
|---|---|---|
| BR-042 | Warehouse Manager manually assigns work. | CONFIRMED |
| BR-043 | Reassignment must preserve previous assignment history. | PROPOSED |
| BR-044 | Exception records reference the original stock operation and do not replace it. | PROPOSED |
| BR-045 | Exception status and stock picking status are separate concepts. | PROPOSED |
| BR-046 | Exception resolution must record outcome and responsible person. | PROPOSED |
| BR-047 | An Exception can remain open even when part of the stock operation has completed. | PROPOSED |

## Important distinction

Three independent state concepts must not be collapsed into one:

1. **Stock transaction state** — the Odoo receipt, delivery, or internal transfer state.
2. **Assignment state** — whether the work is unassigned, assigned, or reassigned/in progress.
3. **Exception state** — whether a discrepancy is reported, under investigation, resolved, or rejected.

For example, a receipt may be completed for 90 units, while 10 units remain outstanding and a shortage Exception is still under investigation.
