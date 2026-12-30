# Information Architecture and UI Specification

**Status:** Design baseline 1.0  
**UX direction:** operational control tower, not a clone of Odoo backend menus.

## 1. Navigation
- Overview
- Inbound
- Outbound
- Transfers
- Exceptions
- Inventory Control
  - Adjustment Proposals
- My Work
- Configuration (authorized roles only)

## 2. Main dashboard
### Manager dashboard
- KPI cards: inbound due, outbound due, in-transit transfers, unassigned work, open Exceptions, pending adjustment approvals.
- Work queue with tabs/filters.
- Aging and workload summaries.
- Warehouse selector limited to authorized scope.
### Operator dashboard
- Assigned to me.
- Due today / overdue.
- Blocked by Exception.
- Quick access to source Odoo document.
### Inventory Controller dashboard
- Open count investigations.
- Draft/submitted adjustment proposals.
- Rejected/approved proposals awaiting follow-up.

## 3. List view conventions
- Reference and source document reference.
- Warehouse.
- Partner (supplier/customer) when applicable.
- Scheduled/due date.
- Hub assignment/status.
- Odoo operation state.
- Exception indicator.
- Clear empty/loading/error states.
- Search and filters; pagination rather than loading unbounded records.

## 4. Record detail layout
1. Header: reference, operation type, warehouse, status.
2. Source document panel: Odoo document link and state.
3. Operational summary: products and quantities with UoM.
4. Assignment panel and history.
5. Exception panel.
6. Activity/audit timeline.
7. Actions visible only to authorized roles and valid states.

## 5. Visual hierarchy
- Use status text plus restrained color; never rely on color alone.
- Distinguish Hub operational status from Odoo stock state.
- Make quantities explicit: ordered, physically received, acceptable, damaged, outstanding.
- Display source/destination locations for stock movements.
- Show confirmation dialogs for consequential actions.
- Explain why an action is unavailable rather than silently hiding all context.

## 6. Responsive behavior
Desktop-first for manager control tower; usable tablet layout for warehouse operators. Avoid tiny click targets. Keep primary task actions accessible without horizontal scrolling.

## 7. OWL/custom UI guidance
Use OWL for custom operational screens where it provides meaningful workflow value. Prefer standard Odoo views for source stock documents and configuration unless there is a clear usability reason to replace them. Avoid duplicating standard form logic.

## 8. Accessibility and usability
- Keyboard navigable controls.
- Labels for all inputs.
- Visible validation errors near fields.
- Confirm destructive/irreversible actions.
- Consistent date, time and UoM display.
- Do not communicate authorization solely through disabled controls; enforce it server-side.
