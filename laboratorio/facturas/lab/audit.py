"""Independent mock-portal observations; never record credentials or cookies."""
import sqlite3
import time
import uuid
from pathlib import Path


def valid_run(value):
    try:
        return str(uuid.UUID(value)) == value
    except (ValueError, TypeError, AttributeError):
        return False


class Audit:
    def __init__(self, root: Path):
        root.mkdir(parents=True, exist_ok=True, mode=0o700)
        self.path = root / "portal-audit.sqlite"
        with sqlite3.connect(self.path, timeout=15) as c:
            c.execute("CREATE TABLE IF NOT EXISTS requests (run_id TEXT, at REAL, method TEXT, path TEXT, status INTEGER)")
            c.execute("BEGIN IMMEDIATE")
            if "observation" not in {r[1] for r in c.execute("PRAGMA table_info(requests)")}:
                c.execute("ALTER TABLE requests ADD COLUMN observation TEXT")

    def record(self, run_id, method, path, status, observation=None):
        if not valid_run(run_id):
            return
        with sqlite3.connect(self.path, timeout=15) as c:
            c.execute("INSERT INTO requests (run_id,at,method,path,status,observation) VALUES (?,?,?,?,?,?)",
                      (run_id, time.time(), method, path, status, observation))

    def summary(self, run_id, case):
        with sqlite3.connect(self.path, timeout=15) as c:
            rows = c.execute("SELECT method,path,status,observation FROM requests WHERE run_id=?", (run_id,)).fetchall()
        return {
            "requests": len(rows),
            "case_seen": any(p == f"/cases/{case}" for _, p, _, _ in rows),
            "login_posts": sum(m == "POST" and p == "/login" for m, p, _, _ in rows),
            "invoice_downloads": sum(m == "GET" and p == "/documents/invoice.pdf" and s == 200 for m, p, s, _ in rows),
            "receipt_downloads": sum(m == "GET" and p == "/documents/receipt.pdf" and s == 200 for m, p, s, _ in rows),
            "observations": sorted({o for _, _, _, o in rows if o}),
        }
