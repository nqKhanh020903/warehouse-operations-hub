# 06 — Inbound Policy Decisions & Recommendations

**Status:** Proposal for Product Owner review  
**Version:** 0.2  
**Date:** 2026-11-20

This document proposes default policies for inbound edge cases that were left open in the initial process model. These are recommendations, not confirmed business policies, until accepted by the Product Owner.

## 1. Decision summary

| ID | Topic | Recommended policy | Status |
|---|---|---|---|
| IN-DEC-001 | Damaged-goods disposition | Warehouse Manager decides the operational disposition; relevant stock movement must be executed through Odoo. | PROPOSED |
| IN-DEC-002 | Damage verification | Operator may record damage at receiving; Manager/Controller may review it. Do not block all receiving pending second-person approval. | PROPOSED |
| IN-DEC-003 | Evidence | Photo is optional in MVP; encourage it for damage and material discrepancies. | PROPOSED |
| IN-DEC-004 | Shortage Exception | Automatically create a shortage Exception when a validated receipt is short, with ability to add notes. | PROPOSED |
| IN-DEC-005 | Partial putaway | Acceptable goods may proceed to Stock while damaged goods remain in Damaged, provided quantities and moves are traceable. | PROPOSED |
| IN-DEC-006 | Over-delivery | Do not silently accept excess into usable Stock. Require Purchase Officer/Manager resolution before excess is treated as accepted stock. | PROPOSED |
| IN-DEC-007 | Wrong product | Do not treat it as a normal receipt line. Isolate it pending Purchase Officer/Manager decision; do not classify it as damaged unless physically damaged. | PROPOSED |

## 2. Detailed recommendations and rationale

### IN-DEC-001 — Who decides the disposition of damaged goods?

**Recommendation:** Warehouse Manager decides the operational next step after reviewing the report. The Purchase Officer coordinates supplier-related resolution where applicable. Inventory Controller may advise on inventory treatment.

Possible outcomes:
- Return to supplier.
- Scrap/dispose.
- Keep in Damaged pending supplier response.
- Release back to usable stock only after an authorized inspection/reclassification.

The Hub should record the decision and link to the corresponding Odoo stock transaction. The Hub must not move stock merely by changing an Exception status.

**Why:** One accountable operational decision-maker avoids uncertainty, while the Purchase Officer remains responsible for supplier communication. The inventory movement remains traceable in Odoo.

**Not decided:** Whether every disposition requires an additional approval or whether Manager authority is sufficient. The initial scope only explicitly requires Manager approval for inventory adjustments.

### IN-DEC-002 — Who can record/verify damage?

**Recommendation:** Operator can record observed damage during receiving. Manager or Inventory Controller can review/verify when necessary.

Do not require a second person to approve every damaged unit before the rest of a receipt can proceed. That would create avoidable receiving delays.

The system should retain:
- who recorded the damage;
- when it was recorded;
- product and quantity;
- description;
- optional reviewer and review note.

### IN-DEC-003 — Is photographic evidence mandatory?

**Recommendation:** Optional in MVP.

Photos are useful evidence, but requiring them for every discrepancy may slow down operations and complicate the demo workflow. The form should support attachments. A future policy may require photos for high-value goods or specified exception categories.

### IN-DEC-004 — How are shortage Exceptions created?

**Recommendation:** Automatically create a shortage Exception when a receipt is validated with received quantity below the expected quantity, while allowing the Operator to add context.

**Why:** Shortages are objectively detectable from expected versus actual quantities. Relying only on a user remembering to create an Exception risks missing cases.

Guardrails:
- Avoid creating duplicate Exceptions when the same receipt is reopened/reprocessed.
- Link the Exception to the exact receipt and product line.
- If a later backorder receipt arrives, update or cross-reference the existing shortage case rather than erasing history.
- Do not assume every partial receipt is a supplier dispute; the Exception records the discrepancy, not a conclusion about fault.

**ODOO-VERIFY:** Determine the correct event/state at which the shortage is final enough to create the Exception. Do not trigger from an unsaved draft quantity.

### IN-DEC-005 — Can acceptable goods be put away while damaged goods remain unresolved?

**Recommendation:** Yes.

Example: 100 units physically received, 95 acceptable and 5 damaged. The 95 acceptable units should not be blocked from normal putaway merely because the supplier has not yet agreed how to resolve the 5 damaged units.

Conditions:
- acceptable and damaged quantities must be separated;
- the damaged quantity remains in Damaged;
- the damaged stock must not be reserved for normal fulfillment;
- the Exception remains open until its business resolution is recorded.

### IN-DEC-006 — What if the supplier delivers more than ordered?

**Recommendation:** Do not silently accept excess quantity into usable Stock.

Proposed handling:
1. Operator records the physically delivered excess.
2. System flags an over-delivery discrepancy.
3. Excess quantity remains in a controlled receiving/holding area and is not treated as normal available stock.
4. Purchase Officer contacts supplier and obtains a decision.
5. Excess is either rejected/returned or accepted after the purchase document/process is appropriately authorized and updated.

**Why:** Accepting excess without purchasing authorization can create invoice, cost, and supplier reconciliation problems.

**ODOO-VERIFY:** Confirm how the target Odoo 18 workflow handles quantities above the PO demand and what configuration or custom control is required.

### IN-DEC-007 — What if the supplier delivers the wrong product?

**Recommendation:** Do not receive the wrong product as if it were the ordered product.

If the wrong goods are still at the receiving dock, the preferred outcome is rejection to the supplier. If they have physically been unloaded and must remain on site temporarily:
- record a wrong-product Exception;
- isolate them in a controlled location;
- do not put them into normal Stock;
- wait for Purchase Officer/Manager disposition.

**Important distinction:** Wrong product is not necessarily damaged product. Do not use the Damaged location as a generic quarantine location unless the business explicitly defines it that way. A separate Quarantine/Unidentified location may be needed if this scenario is in scope.

## 3. Quantity reconciliation model

For a normal receipt line:

`Physically received = Acceptable + Damaged + Other isolated quantity`

`Expected quantity = Physically received + Outstanding quantity`

For the current basic scenario, `Other isolated quantity` is zero. It may become relevant for wrong-product or over-delivery handling.

Example:
- PO expected: 100
- Physically received: 90
- Acceptable: 85
- Damaged: 5
- Outstanding: 10

Reconciliation:
- 90 = 85 + 5
- 100 = 90 + 10

The system must not count the 5 damaged units as outstanding: they were physically delivered.

## 4. Impact on requirements

| Requirement candidate | Description | Status |
|---|---|---|
| BRQ-IN-049 | Allow Operator to record damage during receiving. | PROPOSED |
| BRQ-IN-050 | Allow Manager/Controller to review damage reports. | PROPOSED |
| BRQ-IN-051 | Support optional photo/file evidence on Exceptions. | PROPOSED |
| BRQ-IN-052 | Automatically create shortage Exception after successful receipt validation when a shortage exists. | PROPOSED |
| BRQ-IN-053 | Allow acceptable quantity to proceed to Stock while damaged quantity remains separate. | PROPOSED |
| BRQ-IN-054 | Detect over-delivery and prevent silent acceptance into usable Stock. | PROPOSED |
| BRQ-IN-055 | Detect wrong-product delivery and isolate it from normal usable Stock. | PROPOSED |

## 5. UI/UX implications

### Operator receiving screen

The quantity section should make the reconciliation visible:

- Expected quantity
- Physically received quantity
- Acceptable quantity
- Damaged quantity
- Outstanding quantity (calculated from expected vs physically received)
- Other isolated quantity, only if wrong-product/over-delivery handling is included

Validation:
- all quantities must be non-negative;
- damaged quantity cannot exceed physically received quantity;
- acceptable + damaged + other isolated must reconcile with physically received;
- outstanding cannot be negative without an authorized over-delivery path.

### Manager review

Show:
- receipt and supplier;
- discrepancy category;
- expected vs actual;
- damaged/isolated quantities;
- evidence attachments if supplied;
- suggested next actions;
- decision and notes.

## 6. Questions for Product Owner confirmation

Please confirm or amend these proposed defaults:

1. Damaged-goods disposition: Manager decides; Purchase Officer coordinates supplier contact.
2. Damage recording: Operator can record immediately; Manager/Controller can review later.
3. Evidence: photo optional in MVP.
4. Shortage: auto-create Exception after successful receipt validation.
5. Partial putaway: acceptable goods can move to Stock while damaged goods remain in Damaged.
6. Over-delivery: hold excess from usable Stock until purchasing authorization/resolution.
7. Wrong product: isolate and report; do not classify as damaged automatically.

## 7. Technical validation boundary

The following must be verified in Odoo 18 Community before final technical design:
- partial receipt and backorder behavior;
- receipt quantity greater than demand;
- splitting received quantities across Input, Stock, and Damaged locations;
- location configuration that excludes damaged stock from normal reservation;
- whether a dedicated Quarantine location is required;
- how stock moves and picking links preserve end-to-end traceability.
