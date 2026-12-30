# IDE AI Implementation Guide

This document is the implementation contract for the coding assistant. Follow the docs as the source of requirements; do not invent business policy or silently resolve open decisions.

## 1. Required reading order
1. README
2. Product vision and stakeholder/role matrix
3. Business context, rules, requirements
4. Inbound, outbound, transfer and Exception processes
5. Glossary/open decisions and inbound policy recommendations
6. Functional specification and acceptance criteria
7. UI, architecture and security documents
8. Setup and demo documents

## 2. Working rules
- Do not change confirmed business policy without explicit user approval.
- Keep `PROPOSED`, `OPEN` and `ODOO-VERIFY` visibly unresolved.
- Before implementing a technical integration, inspect the actual Odoo 18 Community code and installed modules.
- Do not assume Enterprise features.
- Do not create a parallel stock ledger.
- Do not create duplicate stock pickings or stock moves.
- Use standard Odoo business methods for stock operations.
- Enforce access on the server.
- Avoid broad `sudo()`.
- Do not mark Hub work complete before the linked Odoo operation succeeds.
- Keep the UI concise, responsive and operationally useful.

## 3. First technical discovery tasks
Before coding:
1. Inspect current repository and any existing Compose file.
2. Identify actual Odoo image tag, startup command, addons paths and database configuration.
3. Start a clean Odoo Community 18 database.
4. Configure two warehouses and inspect two-step inbound/outbound.
5. Verify partial receipt/backorder behavior.
6. Verify damaged quantity split and availability.
7. Verify inter-warehouse Transit chain.
8. Inspect inventory adjustment lifecycle.
9. Record findings and update ODOO-VERIFY items.

## 4. Recommended implementation sequence
1. Addon skeleton and security groups.
2. Warehouse scope and navigation.
3. Assignment metadata/history.
4. Dashboard and inbound/outbound/transfer queues.
5. Exception lifecycle.
6. Adjustment proposal/approval workflow.
7. OWL operational dashboard and task screens.
8. Tests, demo data, documentation and polish.

This order may change if technical discovery reveals a dependency, but document the reason.

## 5. Required deliverables from the coding agent
For each vertical slice:
- files changed and purpose;
- data model and dependencies;
- security/record-rule behavior;
- tests executed and results;
- manual setup steps;
- unresolved assumptions;
- screenshots or short demo evidence where useful.

## 6. Stop conditions
Stop and ask the user before:
- choosing between materially different business policies;
- implementing an Enterprise-only dependency;
- changing stock quantities outside standard Odoo workflows;
- broadening user access across warehouses;
- selecting assignment schema if multi-stage operation implications are unresolved;
- deciding over-delivery, wrong-product, damaged-goods disposition or self-approval policy.

## 7. Quality gate
A feature is not done because the screen renders. It is done only when its business acceptance criteria, server-side security, Odoo transaction behavior and failure cases have been tested.
