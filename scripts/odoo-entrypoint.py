#!/usr/bin/env python3
"""Add secret settings to a temporary Odoo config, then run the official entrypoint."""

import os
import pathlib
import subprocess


source = pathlib.Path("/etc/odoo/odoo.conf").read_text(encoding="utf-8")
required = ("ODOO_MASTER_PASSWORD", "USER", "PASSWORD")
missing = [name for name in required if not os.environ.get(name)]
if missing:
    raise SystemExit("Missing required environment variables: " + ", ".join(missing))

generated = pathlib.Path("/tmp/odoo-runtime.conf")
generated.write_text(
    source.rstrip()
    + "\nadmin_passwd = "
    + os.environ["ODOO_MASTER_PASSWORD"]
    + "\ndb_user = "
    + os.environ["USER"]
    + "\ndb_password = "
    + os.environ["PASSWORD"]
    + "\n",
    encoding="utf-8",
)
generated.chmod(0o600)

os.execv("/entrypoint.sh", ["/entrypoint.sh", "odoo", "--config=/tmp/odoo-runtime.conf"])
