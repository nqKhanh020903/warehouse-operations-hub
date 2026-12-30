# Development Workflow

## 1. Branching
Suggested branches:
- `main`: stable demo baseline.
- `develop`: integration branch.
- `feature/<short-name>`: focused implementation.
- `fix/<short-name>`: defect fixes.

Keep commits small and describe behavior, not just files changed.

## 2. Addon workflow
- Keep each custom addon focused on one coherent responsibility.
- Declare dependencies explicitly.
- Use Odoo standard models/views where possible.
- Keep business rules in server-side methods and constraints.
- Use OWL only for operational screens where a custom UI adds clear value.
- Do not write directly to stock internals or duplicate stock calculations.

## 3. Change cycle
1. Read relevant business and functional docs.
2. Identify all unresolved decisions/verification gates.
3. Implement one vertical slice.
4. Update module and upgrade in a disposable development database.
5. Run automated tests and manual acceptance cases.
6. Inspect logs and security behavior.
7. Update docs when behavior changes.
8. Commit with a focused message.

## 4. Database strategy
Use separate local databases for:
- clean configuration/technical verification;
- development;
- demo/UAT.

Do not experiment with risky stock routes in the only demo database.

## 5. Module upgrade
Use the Odoo-supported module update process for the chosen database and addon. Confirm exact command syntax against the container entrypoint and actual Compose service name. Do not assume a command copied from another deployment is correct.

## 6. Testing
- Unit tests for calculations and state transitions.
- Model/security tests for access and record rules.
- Integration tests for linked stock operations.
- Manual end-to-end demo scenarios.
- Regression tests after changing routes, picking chains or access rules.

## 7. Definition of done
- Requirement and acceptance criteria mapped.
- Server-side authorization tested.
- No duplicate stock transaction.
- Odoo failure cannot leave Hub in false success state.
- Logs contain no secrets.
- Documentation and demo scenario updated.
