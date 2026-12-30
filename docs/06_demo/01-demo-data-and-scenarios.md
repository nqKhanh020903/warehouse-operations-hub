# Demo Data and Scenarios

**Status:** Fictional portfolio dataset

## 1. Fictional company
Use **ABC Distribution** as the canonical company name. If the UI demo prefers a more branded name such as Northstar Distribution, choose one consistently before seeding data; do not mix both names in screenshots.

## 2. Warehouses
- `WH-HCM`: Ho Chi Minh City warehouse.
- `WH-DN`: Da Nang warehouse.
Both belong to one fictional company.

## 3. Suggested users
| User | Role | Scope |
|---|---|---|
| Manager HCM | Warehouse Manager | WH-HCM |
| Manager DN | Warehouse Manager | WH-DN |
| Operator HCM | Warehouse Operator | WH-HCM |
| Operator DN | Warehouse Operator | WH-DN |
| Inventory Controller | Inventory Controller | explicitly assigned scope |
| Purchase Officer | Purchase Officer | relevant purchase records |
| Sales Officer | Sales Officer | relevant sales records |
| Administrator | System Administrator | configuration |

## 4. Sample products
Use generic fictional stockable products, e.g. `ABC-001` through `ABC-010`, with clear units of measure. Avoid real brand/customer data. Product tracking (lot/serial) is not a baseline requirement unless added as a separately approved scenario.

## 5. Demo scenarios
### D1 — Full inbound
PO for 100 units; 100 acceptable received. Show Input → Stock and assignment lifecycle.

### D2 — Partial inbound with damage
PO for 100; 90 physically arrive; 5 damaged. Reconcile 85 acceptable, 5 damaged, 10 outstanding. Show Exception and follow-up receipt/backorder according to verified Odoo behavior.

### D3 — Outbound two-step
SO for sample products. Show Stock → Output → Customer and avoid counting intermediate pickings as separate deliveries.

### D4 — Inter-warehouse transfer
Transfer 50 units from WH-HCM to WH-DN through Transit. Show source dispatch, in-transit state and destination receipt.

### D5 — Transfer discrepancy
Source sends 50, destination receives 48. Create Exception for 2 units; do not rewrite completed source move.

### D6 — Inventory adjustment approval
Inventory Controller submits proposal with reason; Manager approves/rejects; only after approval does an authorized user execute the standard Odoo adjustment.

### D7 — Security boundary
Manager HCM and Operator HCM attempt to access WH-DN work and are denied unless explicitly granted cross-warehouse scope.

## 6. Demo hygiene
- All partners, products, quantities and users are fictional.
- Use a resettable demo database.
- Keep screenshots free of secrets and personal data.
- Clearly label simulated data.
