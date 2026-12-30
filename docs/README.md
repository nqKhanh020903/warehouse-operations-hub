# Warehouse Operations Hub (WOH)

**Documentation baseline:** 1.0  
**Business source baseline:** `warehouse_operations_hub_business_docs_v0.2`  
**Target:** Odoo Community 18  
**Environment:** local development/demo; zero-cost tooling  
**Scenario:** fictional single-company distribution business with multiple warehouses

## Purpose
This repository describes a portfolio project that adds operational coordination to Odoo Inventory, Purchase and Sales. It is not a replacement for those standard applications. Odoo owns stock transactions and source documents; WOH adds assignment, operational visibility, exception coordination and a controlled inventory-adjustment approval process.

## Documentation map
- `01_product/`: product vision, stakeholders and role boundaries.
- `02_business/`: business context, rules, requirements and process models.
- `03_functional/`: functional scope, behaviors, acceptance criteria and tests.
- `04_design-and-architecture/`: navigation/UI, data boundaries and security.
- `05_setup/`: local Docker environment, development workflow and recovery.
- `06_demo/`: fictional data and demo scenarios.
- `07_implementation/`: instructions and guardrails for the IDE coding agent.
- `_source_baseline_v0.2/`: untouched copies of the uploaded business baseline for traceability.

## Confirmed business baseline
1. One company with multiple warehouses.
2. Inbound is two-step: Vendor → Input → Stock.
3. Outbound is two-step: Stock → Output → Customer.
4. Inter-warehouse transfer passes through Transit.
5. Warehouse Manager manually assigns work.
6. Partial receipt is allowed.
7. Damaged goods are separated into a dedicated location.
8. Inventory adjustment requires Warehouse Manager approval.

## Status vocabulary
- **CONFIRMED**: explicitly accepted business policy.
- **PROPOSED**: recommended behavior, not yet approved.
- **OPEN**: business decision still required.
- **ODOO-VERIFY**: validate behavior in the actual Odoo 18 Community database.
- **MVP**: first useful portfolio release; not a claim of production certification.

## Read this before implementation
1. Read product vision, business context, rules and requirements.
2. Read inbound, outbound, transfer and exception process models.
3. Read functional specification and acceptance criteria.
4. Read architecture and security constraints.
5. Complete the Odoo verification checklist before coding any behavior that depends on stock routes, backorders, reservation, or inventory adjustment internals.
6. Treat every `OPEN`, `PROPOSED` and `ODOO-VERIFY` item as unresolved. Do not silently convert it into a confirmed requirement.

## Core design constraints
- Do not create a parallel stock ledger.
- Do not duplicate receipts, deliveries or internal transfers.
- Do not mutate completed stock transactions to “fix” history; use traceable follow-up transactions.
- An Exception is a coordination record, not a stock move.
- An approval record is not itself an inventory adjustment.
- Never bypass access controls with broad `sudo()` calls.
- Keep the first release single-company unless scope is explicitly revised.

## Local development
The intended environment is Windows 10 Pro with Docker Desktop/WSL2, Odoo Community 18 and PostgreSQL 15. The project is local-only and uses free tooling. See `05_setup/`. Compose values and image behavior must be validated against the actual local Docker setup before use.

## Portfolio disclaimer
ABC Distribution / Northstar Distribution and all demo records are fictional. No client, employer, employee, supplier or customer data is included.
