import hashlib
import json
import sqlite3
import time
import uuid
from contextlib import contextmanager
from pathlib import Path

from lab.config import ACCOUNT, ORG


class Store:
    """Authoritative local effect ledger. LangGraph checkpoints are separate."""

    def __init__(self, root: Path):
        self.root = root
        root.mkdir(parents=True, exist_ok=True, mode=0o700)
        self.db = root / "ledger.sqlite"
        with self.connect() as c:
            c.executescript("""
            CREATE TABLE IF NOT EXISTS jobs (
              id TEXT PRIMARY KEY, request_key TEXT UNIQUE, request TEXT NOT NULL,
              status TEXT NOT NULL, created REAL, updated REAL, result TEXT, remote_id TEXT
            );
            CREATE TABLE IF NOT EXISTS documents (
              namespace TEXT, document_id TEXT, sha256 TEXT, path TEXT,
              PRIMARY KEY(namespace, document_id)
            );
            CREATE TABLE IF NOT EXISTS events (
              job_id TEXT, at REAL, node TEXT, detail TEXT
            );
            """)

    @contextmanager
    def connect(self):
        c = sqlite3.connect(self.db, timeout=15)
        c.row_factory = sqlite3.Row
        try:
            with c:
                yield c
        finally:
            c.close()

    def create(self, request: dict):
        key = f"{ORG}:{ACCOUNT}:{request['idempotency_key']}"
        with self.connect() as c:
            c.execute("BEGIN IMMEDIATE")
            old = c.execute("SELECT * FROM jobs WHERE request_key=?", (key,)).fetchone()
            if old:
                if json.loads(old["request"]) != request:
                    raise ValueError("La clave de idempotencia ya pertenece a otra solicitud")
                return self._job(old), False
            job_id = str(uuid.uuid4())
            now = time.time()
            c.execute("INSERT INTO jobs VALUES (?,?,?,?,?,?,?,?)",
                      (job_id, key, json.dumps(request), "queued", now, now, None, None))
        return self.get(job_id), True

    def get(self, job_id):
        with self.connect() as c:
            row = c.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone()
        return self._job(row) if row else None

    @staticmethod
    def _job(row):
        return {"run_id": row["id"], "request": json.loads(row["request"]), "status": row["status"],
                "created_at": row["created"], "updated_at": row["updated"],
                "result": json.loads(row["result"]) if row["result"] else None,
                "remote_id": row["remote_id"]}

    def recent(self):
        with self.connect() as c:
            return [self._job(r) for r in c.execute("SELECT * FROM jobs ORDER BY created DESC LIMIT 50")]

    def recover(self):
        # Single local worker only. Do not silently re-submit uncertain browser operations.
        with self.connect() as c:
            rows = c.execute("SELECT id FROM jobs WHERE status='running'").fetchall()
        for row in rows:
            self.finish(row["id"], {"status": "needs_review", "reason": "worker_interrupted",
                                   "message": "Ejecución interrumpida. Revisar efectos y remote_id antes de repetir."})

    def claim(self):
        with self.connect() as c:
            c.execute("BEGIN IMMEDIATE")
            row = c.execute("SELECT * FROM jobs WHERE status='queued' ORDER BY created LIMIT 1").fetchone()
            if not row:
                return None
            c.execute("UPDATE jobs SET status='running', updated=? WHERE id=?", (time.time(), row["id"]))
        return self.get(row["id"])

    def finish(self, job_id, result):
        with self.connect() as c:
            c.execute("UPDATE jobs SET status=?, updated=?, result=? WHERE id=?",
                      (result["status"], time.time(), json.dumps(result), job_id))

    def event(self, job_id, node, detail):
        with self.connect() as c:
            c.execute("INSERT INTO events VALUES (?,?,?,?)", (job_id, time.time(), node, detail))

    def events(self, job_id):
        with self.connect() as c:
            return [dict(r) for r in c.execute("SELECT at,node,detail FROM events WHERE job_id=? ORDER BY at", (job_id,))]

    def remote(self, job_id, remote_id):
        with self.connect() as c:
            c.execute("UPDATE jobs SET remote_id=?, updated=? WHERE id=?", (remote_id, time.time(), job_id))

    def existing(self, engine, document_id):
        with self.connect() as c:
            row = c.execute("SELECT * FROM documents WHERE namespace=? AND document_id=?",
                            (f"{ORG}:{ACCOUNT}:{engine}", document_id)).fetchone()
        return dict(row) if row else None

    def save_document(self, engine, document_id, content):
        namespace = f"{ORG}:{ACCOUNT}:{engine}"
        digest = hashlib.sha256(content).hexdigest()
        with self.connect() as c:
            c.execute("BEGIN IMMEDIATE")
            old = c.execute("SELECT * FROM documents WHERE namespace=? AND document_id=?", (namespace, document_id)).fetchone()
            if old:
                if old["sha256"] != digest:
                    raise ValueError("El documento ya existe con contenido diferente; requiere revisión")
                try:
                    saved_hash = hashlib.sha256(Path(old["path"]).read_bytes()).hexdigest()
                except OSError as error:
                    raise ValueError("El archivo registrado ya no está disponible") from error
                if saved_hash != old["sha256"]:
                    raise ValueError("El archivo registrado fue alterado; requiere revisión")
                return dict(old), True
            folder = self.root / "documents" / engine
            folder.mkdir(parents=True, exist_ok=True, mode=0o700)
            path = folder / f"{document_id}-{digest[:12]}.pdf"
            # Deterministic path reconciles a crash between filesystem and ledger commit.
            temporary = path.with_suffix(".tmp")
            temporary.write_bytes(content)
            temporary.replace(path)
            c.execute("INSERT INTO documents VALUES (?,?,?,?)", (namespace, document_id, digest, str(path)))
        return {"namespace": namespace, "document_id": document_id, "sha256": digest, "path": str(path)}, False

    def document_count(self, engine):
        with self.connect() as c:
            return c.execute("SELECT count(*) FROM documents WHERE namespace=?", (f"{ORG}:{ACCOUNT}:{engine}",)).fetchone()[0]
