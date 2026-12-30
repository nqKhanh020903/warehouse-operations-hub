# Backup, Restore and Troubleshooting

## 1. What must be backed up
A usable Odoo backup requires both:
- PostgreSQL database dump;
- Odoo filestore for the same database.

Back up both at a consistent point in time. A database dump without its filestore may lose attachments; a filestore without the database is not a complete backup.

## 2. Backup procedure
1. Stop or quiesce writes for a consistent backup.
2. Create a PostgreSQL custom-format dump from the database container.
3. Copy the dump file from the container to the host using `docker compose cp`.
4. Archive the matching filestore directory from the Odoo data volume.
5. Store both in a dated local backup folder outside Git.
6. Record database name, timestamp and image versions.

Avoid binary redirection from a Docker command directly into Windows PowerShell files unless using a verified binary-safe method. Copy a dump file from the container instead.

## 3. Restore procedure
1. Stop Odoo.
2. Restore the database into a clean PostgreSQL database using the matching PostgreSQL tools.
3. Restore the matching filestore under the correct Odoo data directory/database name.
4. Ensure ownership/permissions are correct for the container process.
5. Start Odoo and verify attachments, menus, custom modules and sample stock records.
6. Never restore a database and filestore from different backup timestamps.

Exact commands depend on Compose service names, database name and volume layout; verify before running destructive commands.

## 4. Troubleshooting checklist
### Odoo cannot connect to PostgreSQL
- Check database service health.
- Check `HOST`, `USER`, `PASSWORD`.
- Use Compose service name as host.
- Inspect container logs.

### Custom addon not visible
- Verify host bind mount.
- Verify container path `/mnt/extra-addons`.
- Verify addons path and manifest.
- Restart/upgrade only as needed.

### Port 8069 unavailable
- Check another process/container using the port.
- Change host-side port mapping if required.

### Database/filestore mismatch
- Restore matching backup pair.
- Check database name and filestore directory.
- Verify file permissions.

### Stock route differs from documentation
- Stop implementation based on assumptions.
- Inspect warehouse configuration, routes, picking types and generated documents in a clean database.
- Update `ODOO-VERIFY` notes with reproducible evidence.

## 5. Recovery rule
Before destructive operations (drop database, remove volume, reset demo), verify backup existence and exact target names. Never run `docker compose down -v` casually; it can delete persistent volumes.
