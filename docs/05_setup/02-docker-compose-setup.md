# Docker Compose Setup

**Status:** Draft configuration guide — validate locally before use.

## 1. Intended services
- `web`: Odoo Community 18.
- `db`: PostgreSQL 15.
- Named volumes for database data and Odoo filestore.
- Bind mount for `custom_addons` into `/mnt/extra-addons`.

## 2. Configuration requirements
- Odoo connects to PostgreSQL using the Compose service name, not `localhost`.
- PostgreSQL is not published to the host by default.
- Odoo web port 8069 is published to localhost.
- Persist `/var/lib/postgresql/data` and `/var/lib/odoo`.
- Mount custom addons readably at `/mnt/extra-addons`.
- Use a local `.env` for credentials and master password.
- Configure Odoo's database manager master password through the supported Odoo startup option/configuration. Verify the exact entrypoint/argument behavior of the selected official image.

## 3. Draft Compose shape
The following is a structural reference, not a guaranteed drop-in file. Confirm the official `odoo:18.0` image entrypoint, environment variable names, command-line options and addon path against the actual image before finalizing.

```yaml
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: postgres
      POSTGRES_USER: odoo
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - odoo-db-data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U odoo -d postgres"]
      interval: 10s
      timeout: 5s
      retries: 5

  web:
    image: odoo:18.0
    depends_on:
      db:
        condition: service_healthy
    ports:
      - "127.0.0.1:8069:8069"
    environment:
      HOST: db
      USER: odoo
      PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - odoo-web-data:/var/lib/odoo
      - ../custom_addons:/mnt/extra-addons
    # Add the verified master-password option/configuration here.

volumes:
  odoo-db-data:
  odoo-web-data:
```

## 4. Environment file
Create `.env` locally with strong values for `POSTGRES_PASSWORD` and `ODOO_MASTER_PASSWORD`. Do not commit it. The Compose draft above intentionally does not hardcode secrets.

## 5. First startup
1. Start Docker Desktop.
2. Run Compose from the directory containing the Compose file.
3. Wait for database health and Odoo startup.
4. Open `http://localhost:8069`.
5. Create a new database using the local master password.
6. Install only the Community apps needed for the scenario.
7. Verify custom addons are detected.

## 6. Validation
- Confirm Odoo can connect to PostgreSQL.
- Confirm database and filestore persist after restart.
- Confirm `/mnt/extra-addons` is in the addons path.
- Confirm Odoo master password is required for database management actions.
- Confirm only Odoo is reachable from the host by default.
- Confirm no secrets appear in logs or Git.
