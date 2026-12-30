# Warehouse Operations Hub (WOH)

Local portfolio project on Odoo Community 18. Fictional data only, one company, multiple warehouses.
WOH coordinates work (assignment, visibility, Exceptions, adjustment approval) on top of standard Purchase, Sales and Inventory.

## Runtime (the repository is authoritative)
- Compose: `docker-compose.yml`, image `odoo:18.0`, PostgreSQL 16, http://localhost:8070
- Addons: `./addons` -> `/mnt/extra-addons`
- Scratch database for verification and tests: `woh_verify`

## Hard rules
- Odoo stock documents are the only source of truth. No parallel stock ledger, no direct quantity writes.
- Exceptions and approvals never move stock by themselves.
- Community only. Enforce access on the server. No broad `sudo()`.
- Never open, print or commit `.env`.
- Ask before: `down -v`, removing volumes, dropping/resetting any database, changing image versions, broadening access.
- Never invent business policy. PROPOSED / OPEN / ODOO-VERIFY stay unresolved until the owner decides or a test proves it.

## Local development threat model
This is a single-user local machine with fake data. Use the standard Docker and Odoo commands.
Do not build custom launchers or security harnesses, and do not audit process memory or `/proc`.
Credentials appearing in process arguments inside the local containers is acceptable.

## How to work
- Read only the docs relevant to the task (map: `docs/README.md`; ignore `docs/_source_baseline_v0.2/`).
- Small task: just do it. New feature: a plan of at most 15 lines, wait for approval, then run to completion.
- Inside an approved task, you may edit files, run tests, install/upgrade modules on `woh_verify` and fix your own errors without asking again.
- If the same problem fails 3 times, stop and report.
- Done means tests ran and passed. Report in Vietnamese: what changed, test results, what is unverified (max 15 lines).
