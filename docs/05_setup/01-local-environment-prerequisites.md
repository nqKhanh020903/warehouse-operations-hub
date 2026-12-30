# Local Environment Prerequisites

**Status:** Setup guide baseline  
**Host profile:** Windows 10 Pro, Intel Core i7-10750H (6 cores / 12 logical processors), approximately 24 GB RAM.

## 1. Required tools
- Windows 10 Pro.
- Docker Desktop with WSL2 backend.
- Docker Compose plugin.
- Git.
- IDE of choice with an AI coding assistant.
- Browser.
- Odoo Community 18 image and PostgreSQL 15 image (pulled by Compose).

Use free tools and local development only. No paid hosting, managed database or external service is required for the MVP.

## 2. Resource guidance
The host has approximately 24 GB RAM, sufficient for a modest local Odoo + PostgreSQL development stack with an IDE, subject to other running applications. Start with conservative Docker resource allocation and adjust based on observed use. Keep several GB available to Windows.

Allow at least 15–20 GB free disk space for images, volumes, source code and database/filestore growth; more is preferable.

## 3. Suggested project layout
- `docker/` — Compose and environment template.
- `config/` — Odoo configuration if required.
- `custom_addons/` — custom modules mounted into Odoo.
- `docs/` — this documentation.
- `.env` — local secrets; never commit.
- `.env.example` — variable names and safe placeholders only.

## 4. Security hygiene
- Use a strong local master password.
- Keep `.env`, database dumps and filestore backups out of Git.
- Do not expose PostgreSQL to the host unless a specific development need exists.
- Do not use real employer/client data.
- Keep demo data fictional.

## 5. Preflight checks
- Docker Desktop starts and WSL2 integration is healthy.
- `docker compose version` works.
- Git is installed.
- Ports 8069 and the selected PostgreSQL host port (if any) are not occupied.
- Confirm image tags and architecture pull successfully.

## 6. Known local setup
The user has previously used Docker in another project. Reuse a known-working Compose pattern only after reviewing service names, volume names, environment variables and mounts; do not blindly copy project-specific secrets or paths.
