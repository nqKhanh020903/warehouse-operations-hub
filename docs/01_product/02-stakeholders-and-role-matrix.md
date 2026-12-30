# Stakeholders and Role Matrix

**Status:** Baseline 1.0  
**Scope assumption:** one company, multiple warehouses.

## 1. Stakeholders
| Stakeholder | Primary concern | WOH involvement |
|---|---|---|
| Product Owner / Business Owner | Policy, priorities, acceptance | Confirms open business decisions |
| Warehouse Manager | Throughput, assignment, exceptions, stock control | Main operational supervisor |
| Warehouse Operator | Clear assigned work and safe execution | Executes assigned work |
| Inventory Controller | Inventory accuracy and discrepancy investigation | Counts, investigates, proposes adjustment |
| Purchase Officer | Supplier order and outstanding quantity | Owns PO follow-up |
| Sales Officer | Customer order and delivery progress | Owns SO follow-up |
| System Administrator | Configuration, users, technical health | Maintains system and security setup |

## 2. Role capability matrix
Legend: **Own** = primary responsibility; **Do** = may perform; **View** = read-only when within scope; **Approve** = explicit approval action.

| Capability | Manager | Operator | Inventory Controller | Purchase Officer | Sales Officer | Admin |
|---|---:|---:|---:|---:|---:|---:|
| View warehouse dashboard | Own | scoped | scoped | limited | limited | technical |
| Assign/reassign work | Do | — | — | — | — | support |
| Execute assigned stock operation | oversight | Do | per Odoo rights | — | — | support |
| Report Exception | Do | Do | Do | relevant | relevant | support |
| Investigate Exception | Do | scoped | Do | relevant | relevant | support |
| Create adjustment proposal | optional | — | Do | — | — | — |
| Approve adjustment proposal | Approve | — | — | — | — | not by default |
| Configure warehouse/users | — | — | — | — | — | Own |
| Create/confirm PO or SO | — | — | — | Own | Own | per Odoo rights |

This is a business-level matrix. Exact Odoo groups, ACLs and record rules must be designed and tested; this table does not assert the names or behavior of standard Odoo security groups.

## 3. Role definitions
### Warehouse Manager
- Accesses only assigned warehouse scope.
- Reviews inbound, outbound and transfer queues.
- Assigns a primary Operator to eligible work.
- Reviews Exceptions and coordinates resolution.
- Approves eligible inventory adjustment proposals.
- Cannot bypass Odoo stock validation.

### Warehouse Operator
- Sees assigned or otherwise explicitly permitted work.
- Records actual operational quantities and notes using the supported Odoo flow.
- Reports shortage, damage and other Exceptions.
- Cannot approve inventory adjustment proposals.
- Cannot access other warehouses without explicit scope.

### Inventory Controller
- Reviews count variances and stock discrepancies.
- Creates adjustment proposals with reason and evidence.
- Does not self-approve if the proposed segregation rule is accepted.
- Executes or triggers the standard Odoo adjustment only after approval and within granted Odoo rights.

### Purchase / Sales Officer
- Owns the commercial source documents in Odoo Purchase/Sales.
- Can view related operational progress where needed.
- Does not assign warehouse work or approve stock adjustments by default.

### System Administrator
- Maintains users, groups, warehouses, locations and technical configuration.
- Administrative access is not a substitute for business approval.
- Avoid routine stock execution under an administrator account.

## 4. Access-scope decisions
- **PROPOSED:** a Manager may oversee more than one warehouse when explicitly granted scope.
- **PROPOSED:** each picking has one primary responsible Operator at a time.
- **PROPOSED:** assignment/reassignment history is retained.
- **OPEN:** whether reassignment is allowed after work has started.
- **OPEN:** whether a Manager may approve a proposal they created; recommended default is no.

## 5. Security acceptance
- Users cannot retrieve unauthorized warehouse records through direct URLs, RPC or crafted requests.
- UI visibility and server-side access checks agree.
- Cross-warehouse tests include list, form, search, relational fields and action methods.
