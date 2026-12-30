# Internal Transfer Process Model

**Status:** Process proposal based on confirmed Transit policy  
**Confirmed policy:** inter-warehouse transfers pass through Transit

## 1. Purpose
Coordinate stock movement between warehouses while preserving traceability and preventing the Hub from becoming a second stock ledger.

## 2. Actors
- Requesting Warehouse Manager / authorized requester
- Source Warehouse Operator
- Destination Warehouse Operator
- Inventory Controller (discrepancy support)
- System Administrator

## 3. Logical flow
1. Authorized user requests an inter-warehouse transfer in Odoo or through the approved entry point.
2. The source and destination warehouses, products and quantities are identified.
3. WOH exposes the transfer work and relevant warehouse ownership.
4. Manager assigns source-side work.
5. Source Operator validates picked quantities through Odoo; goods move from source Stock to Transit.
6. The transfer remains visible as in-transit.
7. Destination Manager assigns receiving work.
8. Destination Operator receives/counts goods and validates the receiving movement from Transit to destination Stock.
9. WOH closes the operational task only when the linked Odoo movement chain is complete or reaches the defined final state.

This is a logical business sequence. The exact picking types, routes, chained operations and inter-warehouse configuration must be verified in Odoo 18 Community.

## 4. Transit semantics
Transit is an intermediate location representing stock between warehouse sites. It must not be treated as usable stock at either warehouse for ordinary fulfillment unless the Odoo configuration explicitly permits it and the business policy is revised.

## 5. Quantity discrepancy at destination
If destination quantity differs from shipped quantity:
- record actual received quantity;
- report an Exception linked to the transfer and product;
- distinguish shortage in transit from damaged-on-arrival where evidence allows;
- do not edit completed source movements to force equality;
- investigate and resolve using traceable Odoo transactions.

**OPEN:** ownership of transfer loss investigation and evidence requirements.

## 6. UI requirements
- Transfer reference and originating request.
- Source and destination warehouse.
- Product/quantity summary.
- Source dispatch status and destination receipt status.
- Quantity sent, received and outstanding where reliable from Odoo documents.
- Time in Transit / aging indicator.
- Assigned source and destination Operators.
- Exception indicator and drill-down to underlying stock documents.

## 7. Acceptance criteria
- Inter-warehouse transfer cannot be represented as a direct Stock-to-Stock movement if confirmed policy requires Transit.
- Source and destination stages are separately traceable.
- In-transit stock is not displayed as available destination stock prematurely.
- Destination discrepancy creates a traceable Exception.
- Dashboard counts one logical transfer, not every picking in its chain.
- Hub does not create duplicate stock movements.

## 8. Odoo verification checklist
- [ ] Configure two warehouses in one company.
- [ ] Configure/verify inter-warehouse route through Transit.
- [ ] Inspect actual picking chain, locations and operation types.
- [ ] Verify reservation and availability while stock is in Transit.
- [ ] Verify partial dispatch and partial receipt behavior.
- [ ] Verify how completed and pending chained pickings are linked.
- [ ] Confirm access rules for source and destination warehouse users.
