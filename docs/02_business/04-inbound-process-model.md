# 04 — Inbound Process Model

**Status:** Baseline 0.1 — process proposal  
**Last updated:** 2026-11-20  
**Policy baseline:** partial receipt allowed; damaged goods separated; two-step inbound Input → Stock.

## 1. Purpose

Describe how purchased goods move from a supplier into the warehouse while distinguishing:

- quantity ordered,
- quantity physically received,
- acceptable quantity,
- damaged quantity,
- quantity still outstanding,
- quantity placed into usable Stock.

The Hub coordinates and monitors the work. Odoo Purchase and Inventory remain the source of truth for purchase and stock transactions.

## 2. Actors

| Actor | Responsibility in this process |
|---|---|
| Purchase Officer | Creates/confirms PO and follows supplier delivery |
| Warehouse Manager | Monitors inbound queue and assigns Operator |
| Warehouse Operator | Receives, counts, identifies damage, records actual quantities |
| Inventory Controller | Reviews discrepancies or stock questions when required |
| System Administrator | Maintains warehouse/location and access configuration |

## 3. Key terms

- **PO ordered quantity:** quantity requested from the supplier.
- **Received quantity:** quantity physically delivered and accepted into the receiving process.
- **Damaged quantity:** quantity physically received but identified as damaged.
- **Acceptable quantity:** quantity received and suitable to proceed through normal putaway.
- **Outstanding quantity:** quantity not yet received against the PO/receipt demand.
- **Input Location:** temporary receiving area used by the two-step inbound route.
- **Stock Location:** normal storage area.
- **Damaged Location:** dedicated internal location for goods not available for normal fulfillment.
- **Exception:** Hub record that documents and coordinates investigation of a discrepancy. It does not itself change stock.

## 4. Proposed end-to-end process

### Stage 1 — Purchase order confirmed

1. Purchase Officer confirms a Purchase Order in Odoo Purchase.
2. Odoo generates the inbound receipt operation associated with the PO.
3. The Hub displays the receipt in the inbound work queue.
4. Warehouse Manager reviews the warehouse, expected products, quantities, and due date.
5. Manager manually assigns a Warehouse Operator.

**Control points**
- Receipt must retain its link to the PO.
- Assignment is operational metadata; it must not create a duplicate stock receipt.
- User must have access to the receipt's warehouse.

### Stage 2 — Physical receiving and counting

1. Operator opens the assigned receipt.
2. Operator checks delivered goods against the receipt lines.
3. Operator records actual quantities.
4. Operator identifies damaged goods and records their quantities.
5. Operator records a shortage when delivered quantity is lower than expected.
6. Operator submits/validates the receipt using the supported Odoo workflow.

**Example**

PO demand: 100 units  
Physically delivered: 90 units  
Damaged among delivered: 5 units  
Acceptable: 85 units  
Outstanding/not delivered: 10 units

The numbers must reconcile:

`Physically delivered = Acceptable + Damaged`

`PO demand = Physically delivered + Outstanding`

For this example:

- 90 = 85 + 5
- 100 = 90 + 10

Do not confuse damaged units with outstanding units. Damaged units were physically delivered; outstanding units were not delivered.

### Stage 3 — Route goods to their appropriate locations

**PROPOSED operational routing:**

- Acceptable goods: Input → Stock.
- Damaged goods: Input → Damaged.

The business has confirmed that damaged goods must be separated. The exact technical method for routing the split quantities must be verified in Odoo 18 Community before implementation.

Possible design approaches to evaluate:
1. Use the two-step receipt and split the subsequent internal movement so acceptable quantity goes to Stock and damaged quantity goes to Damaged.
2. Use Odoo Quality features/quality locations if they are available and appropriate in the target Community installation.
3. Use a separate internal transfer for damaged quantity, with a controlled process and clear traceability.

Do not assume a third-party or Enterprise-only feature is available. Verify the exact installed edition and modules.

### Stage 4 — Outstanding quantity and backorder follow-up

1. The received portion is recorded.
2. The remaining quantity is kept visible against the PO/receipt.
3. If Odoo creates a backorder for the remaining quantity, the follow-up receipt must remain linked to the original business demand.
4. Purchase Officer and Manager can identify what is still expected.
5. When the supplier delivers the remaining quantity, it is processed as a subsequent receipt.

**ODOO-VERIFY:** Confirm the exact Odoo 18 behavior and user choices for backorders when validating a partially processed receipt. The Hub must consume the resulting standard Odoo documents rather than invent a parallel quantity ledger.

### Stage 5 — Exception follow-up

Create or update Exceptions for:
- supplier shortage,
- damaged goods,
- wrong product,
- quantity discrepancy.

Each Exception should capture at least:
- originating receipt,
- PO reference where available,
- warehouse,
- product,
- expected quantity,
- actual quantity,
- discrepancy quantity,
- reporter,
- reported time,
- description/reason,
- responsible investigator,
- status,
- resolution note.

An Exception can remain open after the acceptable part of the receipt has completed. Closing it must not silently move, scrap, return, or release stock.

## 5. Process flow (logical)

```mermaid
flowchart TD
    A[Purchase Order confirmed] --> B[Odoo creates receipt]
    B --> C[Hub inbound queue]
    C --> D[Manager assigns Operator]
    D --> E[Operator physically receives and counts]
    E --> F{Any discrepancy or damage?}
    F -->|No| G[Record actual received quantity]
    F -->|Yes| H[Record shortage and/or damaged quantity]
    H --> I[Create or update Exception]
    I --> G
    G --> J[Validate receipt in Odoo]
    J --> K[Acceptable goods: Input to Stock]
    J --> L[Damaged goods: Input to Damaged]
    K --> M[Update inbound operational status]
    L --> M
    M --> N{Outstanding quantity?}
    N -->|Yes| O[Track backorder / remaining supplier quantity]
    N -->|No| P[Receiving quantity complete]
    O --> Q[Follow-up receipt when supplier delivers]
    Q --> E
```

This is a logical business flow, not a claim that Odoo automatically creates every branch exactly as drawn.

## 6. Business rules applied

| Rule | Application |
|---|---|
| BR-011 | Operator records actual quantity |
| BR-012 | Partial receipt is permitted |
| BR-013 | Outstanding quantity remains visible |
| BR-014 | Shortage is recorded as discrepancy |
| BR-015 | Partial receipt is not shown as full receipt |
| BR-016 | Damage is identified during receiving |
| BR-017 | Damaged goods go to separate location |
| BR-018 | Damaged stock is excluded from normal availability |
| BR-019 | Damage details are traceable |
| BR-020 | Exception closure does not itself move stock |
| BR-021 | Normal acceptable goods follow Input → Stock |

## 7. Acceptance criteria

### AC-IN-001 — Full receipt, no damage

Given a PO for 100 units, when 100 acceptable units are received:
- actual received quantity is 100;
- no shortage Exception is required;
- goods proceed through Input → Stock;
- the receipt remains linked to the PO.

### AC-IN-002 — Partial receipt

Given a PO for 100 units, when only 90 units arrive:
- the Operator records 90 as physically received;
- 10 remain outstanding;
- the receipt is not represented as 100 physically received;
- Odoo's standard remaining-quantity/backorder behavior is used and verified;
- the shortage is traceable.

### AC-IN-003 — Damaged quantity

Given 100 units physically arrive and 5 are damaged:
- physically received = 100;
- acceptable = 95;
- damaged = 5;
- acceptable goods proceed to Stock;
- damaged goods are routed to Damaged;
- damaged units are not available for normal fulfillment;
- damage details link to the receipt.

### AC-IN-004 — Partial receipt with damage

Given a PO for 100 units, 90 physically arrive and 5 of those are damaged:
- physically received = 90;
- acceptable = 85;
- damaged = 5;
- outstanding = 10;
- the four quantities are not conflated;
- stock locations and Exceptions reflect the correct quantities.

### AC-IN-005 — Exception closure

Given a damaged-goods Exception, when an authorized user closes the Exception:
- the Exception status changes and resolution is recorded;
- stock does not change merely because the Exception was closed;
- any return, scrap, or release requires a separate authorized stock transaction.

## 8. UI/UX requirements for inbound

### Manager view — inbound queue

Display:
- receipt reference and PO reference;
- supplier;
- warehouse;
- scheduled date / age;
- expected quantity and received quantity;
- shortage/damage indicator;
- assigned Operator;
- stock transaction state;
- Exception indicator.

Primary actions:
- assign/reassign Operator;
- open receipt;
- view Exceptions;
- filter by warehouse, date, assignment, and status.

### Operator view — receiving work

Display:
- receipt and supplier;
- product lines and expected quantities;
- fields for actual quantity and damaged quantity;
- unit of measure;
- notes/reason for discrepancy;
- clear distinction between acceptable, damaged, and outstanding quantities.

Guardrails:
- prevent negative quantities;
- prevent damaged quantity exceeding physically received quantity;
- show calculated acceptable quantity;
- do not allow the Hub to mark the stock transaction Done without the Odoo transaction succeeding.

### Exception view

Display:
- exception category;
- receipt/PO reference;
- product and discrepancy quantities;
- reporter and assigned investigator;
- status, priority, notes, resolution history.

## 9. Open decisions

| ID | Question | Current status |
|---|---|---|
| OPEN-IN-001 | Who decides whether damaged goods are returned to supplier, scrapped, repaired, or released back to usable stock? | OPEN |
| OPEN-IN-002 | Can Operator record damage directly during receiving, or must Manager/Controller verify it first? | OPEN |
| OPEN-IN-003 | Is photographic evidence mandatory for damaged goods? | OPEN |
| OPEN-IN-004 | Is shortage Exception automatically created, or does Operator explicitly report it? | OPEN |
| OPEN-IN-005 | Can acceptable goods be put away to Stock while damaged-goods handling remains unresolved? | PROPOSED: yes, if stock quantities are correctly separated and traceable |
| OPEN-IN-006 | What is the policy for over-delivery (supplier delivers more than PO quantity)? | OPEN |
| OPEN-IN-007 | What is the policy for wrong product delivered? | OPEN |
| OPEN-IN-008 | What is the exact backorder choice/behavior in Odoo 18 Community for partial receipt? | ODOO-VERIFY |

## 10. Odoo 18 validation checklist

Before implementation, verify in a clean Odoo 18 Community database:

- [ ] Inventory and Purchase apps are installed.
- [ ] Multi-Step Routes and Storage Locations can be enabled.
- [ ] Warehouse can be configured for two-step receipts.
- [ ] Standard receipt moves Vendor → WH/Input.
- [ ] Validation creates the expected Input → Stock internal operation.
- [ ] Partial receipt behavior and backorder wizard are understood.
- [ ] A receipt quantity can be split so acceptable goods and damaged goods end in different internal locations.
- [ ] Damaged location is excluded from normal stock availability/reservation as intended.
- [ ] Standard stock history provides traceability for each movement.
- [ ] The same behavior is possible in Community edition without relying on Enterprise-only functionality.

## 11. Odoo documentation references

- [Odoo 18 — Two-step receipt and delivery](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations/receipts_delivery_two_steps.html)
- [Odoo 18 — Three-step receipt](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations/receipts_three_steps.html)
- [Odoo 18 — Inventory management and location types](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/warehouses_storage/inventory_management.html)
- [Odoo 18 — Inventory adjustments](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/management/inventory_adjustments.html)
