# Security and Access Control

**Status:** Security design baseline 1.0

## 1. Principles
- Default deny for custom operational data.
- Enforce warehouse scope on the server.
- UI filtering is convenience, not security.
- Reuse standard Odoo security where appropriate; do not assume standard groups alone satisfy WOH requirements.
- Minimize elevated privileges and avoid broad `sudo()`.

## 2. Security layers
1. Model access rights: which roles can read/create/write/delete each custom model.
2. Record rules: which records are visible within authorized warehouse scope.
3. Method-level checks: validate action-specific permissions and state transitions.
4. UI controls: show only relevant actions, but never rely on UI alone.
5. Audit trail: record actor/time for assignment, approval, rejection and closure.

## 3. Proposed access matrix
| Model / action | Manager | Operator | Inventory Controller | Purchase/Sales | Admin |
|---|---|---|---|---|---|
| Work queue | scoped read | assigned/scoped read | scoped read | relevant read | technical |
| Assignment | scoped create/write | read own | read | no | support |
| Exception | scoped read/write/assign/close | create/read scoped | investigate scoped | relevant read/create | support |
| Adjustment proposal | read/approve scoped | no | create/read own scoped | no | technical |
| Configuration | no | no | no | no | yes |

Final ACL groups and record-rule domains are implementation decisions after model design.

## 4. Warehouse scope
A user may have one or more authorized warehouses. Scope must be checked through the operation's warehouse/location context and linked source records. Be careful with records whose warehouse is inferred through picking type, source/destination location or related documents.

## 5. Segregation of duties
**PROPOSED:** the creator of an adjustment proposal cannot approve that same proposal. Product Owner confirmation required.
System Administrator is not automatically the business approver.

## 6. Sensitive operations
- Assignment/reassignment: Manager or explicitly authorized delegate.
- Exception closure: Manager or designated Controller (proposed).
- Adjustment approval: Manager in scope.
- Actual inventory adjustment: authorized Odoo stock role after approval.
- Configuration: System Administrator.

## 7. Required tests
- Cross-warehouse list and direct record access.
- Relational field leakage.
- Search/read_group/export access.
- RPC and button method invocation.
- Attachment access.
- Manager multi-warehouse scope.
- User removed from warehouse scope after assignment.
- Access to linked standard picking and related records.
