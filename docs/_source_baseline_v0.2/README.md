# Warehouse Operations Hub — Business Documentation

**Document pack:** Business Discovery & Process Design  
**Baseline version:** 0.2  
**Date:** 2026-11-20  
**Product:** Warehouse Operations Hub  
**Target platform:** Odoo Community 18  
**Deployment target:** Local development/demo; zero-cost tooling

## Purpose

This folder is the business source of truth for the Warehouse Operations Hub portfolio project. It describes the intended distribution-company operations, confirmed policies, proposed process design, requirements, and unresolved decisions.

The Hub is an operational coordination layer. It is **not** intended to replace Odoo Inventory, Purchase, or Sales. Odoo standard stock transactions remain responsible for inventory movements; the Hub adds assignment, operational visibility, exception handling, and controlled approvals.

## Document map

- `business/01-business-context-and-scope.md` — business scenario, goals, stakeholders, boundaries.
- `business/02-business-rules-catalogue.md` — confirmed and proposed rules.
- `business/03-business-requirements.md` — functional and non-functional requirements.
- `business/04-inbound-process-model.md` — detailed inbound process, decisions, scenarios, acceptance criteria.
- `business/05-glossary-and-open-decisions.md` — domain vocabulary and unresolved policy questions.
- `business/06-inbound-policy-decisions.md` — recommended policies for inbound edge cases, pending Product Owner confirmation.

## Status conventions

- **CONFIRMED** — explicitly confirmed by the product owner.
- **PROPOSED** — recommended design, not yet approved.
- **OPEN** — decision or validation still required.
- **ODOO-VERIFY** — must be checked against Odoo 18 Community behavior/source before implementation.

## Working agreement

1. Do not convert a PROPOSED or OPEN item into implementation behavior without review.
2. Prefer standard Odoo stock workflows when they satisfy the requirement.
3. Do not create a second inventory ledger in the Hub.
4. An Exception record documents and coordinates a discrepancy; it does not itself move stock.
5. Any stock change must be represented by an appropriate Odoo stock transaction.
6. When implementation differs from this design, record the reason and update the relevant document/version.
7. Use synthetic demo data only. Do not copy employer/customer data or proprietary code.

## Initial Odoo 18 references

- [Two-step receipt and delivery](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations/receipts_delivery_two_steps.html)
- [Three-step receipt](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations/receipts_three_steps.html)
- [Inventory adjustments](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/management/inventory_adjustments.html)
- [Inventory management: warehouses and locations](https://www.odoo.com/documentation/18.0/applications/inventory_and_mrp/inventory/warehouses_storage/inventory_management.html)

These references describe Odoo behavior at documentation level. They do not prove that every proposed Hub workflow is available out-of-the-box.
