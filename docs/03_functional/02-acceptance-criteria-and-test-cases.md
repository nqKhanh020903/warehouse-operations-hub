# Acceptance Criteria and Test Cases

**Status:** Baseline 1.0  
**Test environment:** clean Odoo Community 18 database with configured demo warehouses.

## 1. Test principles
- Use fictional data only.
- Test business behavior and Odoo stock outcome together.
- Validate both positive and negative access cases.
- Do not mark an ODOO-VERIFY item passed until reproduced in the target database.
- Record Odoo version, installed modules, configuration and test evidence.

## 2. Core scenarios
| ID | Scenario | Expected result |
|---|---|---|
| AC-001 | Manager opens dashboard | Only authorized warehouse scope is shown |
| AC-002 | Manager assigns inbound work | Assignment is saved with actor/time; stock state unchanged |
| AC-003 | Operator opens assigned work | Source Odoo document is accessible within scope |
| AC-004 | Unauthorized Operator opens another warehouse record | Access denied server-side |
| AC-005 | Full inbound receipt | Standard Odoo receipt completes; Hub reflects source state |
| AC-006 | Partial inbound receipt | Actual and outstanding quantities remain distinct; Odoo backorder behavior verified |
| AC-007 | Damaged inbound quantity | Damaged quantity is separated and excluded from normal fulfillment |
| AC-008 | Shortage Exception closed | Exception closes; no stock change is caused by closure |
| AC-009 | Outbound two-step | Stock → Output → Customer chain is traceable |
| AC-010 | Partial outbound | Delivered and remaining quantities are not conflated |
| AC-011 | Inter-warehouse transfer | Source → Transit → destination Stock path is traceable |
| AC-012 | Transfer discrepancy | Exception links to transfer; no silent mutation of completed moves |
| AC-013 | Adjustment proposal submitted | Proposal awaits Manager approval; stock unchanged |
| AC-014 | Adjustment rejected | Rejection reason retained; stock unchanged |
| AC-015 | Adjustment approved | Authorized Odoo adjustment can be performed separately and linked |
| AC-016 | Dashboard transfer KPI | One logical transfer is counted, not each chained picking |
| AC-017 | Reassignment | History retained; policy for in-progress work enforced |
| AC-018 | Direct RPC/action attempt outside scope | Server-side access denied |

## 3. Quantity reconciliation tests
### Inbound partial + damage
PO demand = 100; physically delivered = 90; damaged = 5.
Expected:
- acceptable = 85;
- damaged = 5;
- outstanding = 10;
- 90 = 85 + 5;
- 100 = 90 + 10.
No field or KPI should treat damaged units as undelivered units.

### Outbound partial
Demand = 12; physically delivered = 9.
Expected: delivered = 9; remaining = 3, subject to standard Odoo backorder/cancellation behavior. Do not assume the remaining quantity always becomes a backorder without validating user choices.

### Transfer discrepancy
Source dispatch = 50; destination receipt = 48.
Expected: difference = 2 is traceable as an Exception; source completed move is not rewritten to 48.

## 4. Security test matrix
Run each relevant model/view/action as:
- Manager for Warehouse A;
- Manager for Warehouse B;
- Operator for Warehouse A;
- Operator for Warehouse B;
- Inventory Controller with scoped access;
- Purchase Officer;
- Sales Officer;
- System Administrator.

Check list, search, form, relational dropdown, smart buttons, export if enabled, RPC and server actions.

## 5. Regression checklist
- Standard Odoo receipt, delivery and internal transfer still work.
- Hub installation does not alter standard stock valuation.
- Uninstall/upgrade does not orphan stock records.
- Access rules do not block legitimate standard Odoo flows.
- Failed Odoo validation does not leave Hub falsely marked Done.
- Duplicate operations are not created by repeated clicks/retries.
