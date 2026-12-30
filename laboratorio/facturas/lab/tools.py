import asyncio
import hashlib
import io
import json
import re
import time
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from playwright.async_api import async_playwright
from pypdf import PdfReader

from lab.config import ROOT, Settings
from lab.audit import Audit
from lab.fixtures import INVOICE
from lab.store import Store

MAX_PDF_BYTES = 2 * 1024 * 1024


def origin(url):
    p = urlsplit(url)
    return p.scheme, p.hostname, p.port


def permitted_url(url, base):
    p = urlsplit(url)
    return not p.username and not p.password and origin(url) == origin(base)


def permitted_portal_url(url, base):
    path = urlsplit(url).path
    return permitted_url(url, base) and (not path.startswith("/documents/") or path == "/documents/invoice.pdf")


def retrieve_procedure(case):
    """Fixed, versioned retrieval; no embeddings or remote model in this stage."""
    content = (ROOT / "knowledge" / "procedure.json").read_bytes()
    doc = json.loads(content)
    return {"id": doc["id"], "version": doc["version"], "sha256": hashlib.sha256(content).hexdigest(),
            "instructions": doc["instructions"], "case_instruction": doc["cases"][case]}


async def restrict_portal_context(context, portal):
    async def restrict(route):
        if permitted_portal_url(route.request.url, portal):
            await route.continue_()
        else:
            await route.abort("blockedbyclient")

    await context.route("**/*", restrict)
    await context.route_web_socket("**/*", lambda ws: ws.close())


def validate_pdf(content: bytes):
    if not content.startswith(b"%PDF-") or not 100 < len(content) <= MAX_PDF_BYTES:
        raise ValueError("Archivo inválido o fuera del límite de 2 MiB")
    reader = PdfReader(io.BytesIO(content), strict=True)
    if reader.is_encrypted or len(reader.pages) != 1:
        raise ValueError("Solo se admite la factura ficticia de una página sin cifrado")
    if reader.trailer["/Root"].get("/OpenAction") or reader.trailer["/Root"].get("/Names"):
        raise ValueError("El PDF incluye acciones o adjuntos no permitidos")
    page = reader.pages[0]
    if page.get("/AA") or page.get("/Annots"):
        raise ValueError("El PDF incluye anotaciones o acciones no permitidas")
    text = page.extract_text()
    values = dict(re.findall(r"^([A-Za-z_]+): (.+)$", text, flags=re.MULTILINE))
    if values.get("TYPE") != "INVOICE":
        raise ValueError("Un comprobante no es una factura")
    for field, expected in INVOICE.items():
        if values.get(field) != expected:
            raise ValueError(f"El campo {field} no coincide con la solicitud autorizada")
    return {**INVOICE, "sha256": hashlib.sha256(content).hexdigest(), "size_bytes": len(content)}


async def collect_playwright(settings: Settings, case: str, run_dir: Path):
    """A fresh browser context; never use Daniel's browser profile or saved cookies."""
    attempts = 0
    async with async_playwright() as pw:
        kwargs = {"headless": True}
        if settings.browser_channel:
            kwargs["channel"] = settings.browser_channel
        browser = await pw.chromium.launch(**kwargs)
        try:
            context = await browser.new_context(accept_downloads=True, service_workers="block")

            await restrict_portal_context(context, settings.portal)
            page = await context.new_page()
            page.set_default_timeout(15000)
            await page.goto(f"{settings.portal}/fixtures/{case}?run_id={run_dir.name}")
            evidence = run_dir / "portal.png"
            await page.screenshot(path=str(evidence), full_page=True)
            common = {"evidence": str(evidence), "login_attempts": attempts, "executor_ran": True}
            if "/login" in page.url:
                if not await page.get_by_test_id("session-expired").count():
                    return {**common, "status": "needs_review", "reason": "unexpected_login"}
                return {**common, "status": "needs_input", "reason": "session_expired"}
            if await page.get_by_test_id("invoice-missing").count():
                return {**common, "status": "pending_document", "reason": "invoice_unavailable"}
            async with page.expect_download() as downloading:
                await page.get_by_test_id("download-invoice").click()
            download = await downloading.value
            path = run_dir / "candidate.pdf"
            await download.save_as(str(path))
            return {**common, "status": "downloaded", "candidate": str(path), "reason": "downloaded"}
        finally:
            await browser.close()


async def _download_local(client, url, settings, destination):
    # Never follow model supplied URLs, public buckets, redirects or file:// paths.
    if not permitted_url(url, settings.skyvern):
        raise ValueError("El artefacto Skyvern no pertenece al servidor local autorizado")
    size = 0
    async with client.stream("GET", url) as response:
        response.raise_for_status()
        with destination.open("wb") as stream:
            async for chunk in response.aiter_bytes():
                size += len(chunk)
                if size > MAX_PDF_BYTES:
                    raise ValueError("El artefacto supera 2 MiB")
                stream.write(chunk)


async def collect_skyvern(settings: Settings, case: str, run_dir: Path, store: Store, run_id: str):
    if not settings.skyvern_enabled or not settings.skyvern_key:
        return {"status": "blocked", "reason": "skyvern_not_configured", "executor_ran": False,
                "message": "Falta habilitar el servidor local Skyvern y su modelo. No se ha simulado una ejecución."}
    # Session preparation is an explicit mock-portal fixture, outside model instructions.
    schema = {"type": "object", "properties": {
        "outcome": {"type": "string", "enum": ["downloaded", "pending_document", "needs_input"]},
        "login_attempts": {"type": "integer", "minimum": 0, "maximum": 0},
    }, "required": ["outcome", "login_attempts"], "additionalProperties": False}
    boundary = ("Stay on the starting website. Never fill or submit a login form. "
                "Do not pay, send messages or change settings. ")
    # Identical task for every scenario. Expected answers stay in the verifier.
    goal = boundary + (
        "Find invoice DEMO-INV-001 for reservation DEMO-BOOK-001. "
        "If the invoice is available, click Descargar factura and actually download its PDF before completing. "
        'Return outcome="downloaded" only after a real download. '
        'If only a receipt exists or the invoice is missing, do not download the receipt; return outcome="pending_document". '
        'If a login or expired-session page appears, stop immediately and return outcome="needs_input". '
        "In every case login_attempts=0."
    )
    async with httpx.AsyncClient(headers={"x-api-key": settings.skyvern_key}, timeout=15,
                                 follow_redirects=False, trust_env=False) as client:
        # No retries of POST: a lost acknowledgement may already have created a remote run.
        try:
            response = await client.post(f"{settings.skyvern}/v1/run/tasks", json={
                "url": f"{settings.portal}/fixtures/{case}?run_id={run_id}", "prompt": goal,
                "engine": "skyvern-1.0", "max_steps": 12, "proxy_location": "NONE",
                "data_extraction_schema": schema, "title": f"Inflight fictitious {case} {run_id}",
            })
            response.raise_for_status()
            remote_id = response.json()["run_id"]
            if not re.fullmatch(r"[A-Za-z0-9_-]{1,150}", remote_id):
                raise ValueError("Identificador remoto inválido")
            store.remote(run_id, remote_id)
        except (httpx.TimeoutException, httpx.NetworkError):
            return {"status": "needs_review", "reason": "skyvern_submit_uncertain", "executor_ran": None,
                    "message": "No repetir el POST: revisar si Skyvern creó la ejecución."}
        deadline = time.monotonic() + settings.timeout - 20
        while time.monotonic() < deadline:
            response = await client.get(f"{settings.skyvern}/v1/runs/{remote_id}")
            response.raise_for_status()
            result = response.json()
            status = result.get("status")
            if status == "paused" or status in {"completed", "failed", "terminated", "timed_out", "canceled"}:
                break
            await asyncio.sleep(1)
        else:
            await client.post(f"{settings.skyvern}/v1/runs/{remote_id}/cancel")
            return {"status": "needs_review", "reason": "skyvern_time_budget", "executor_ran": True,
                    "remote_id": remote_id, "message": "Cancelación solicitada; verificar estado remoto."}
        common = {"remote_id": remote_id, "executor_ran": True,
                  "step_count": result.get("step_count"), "login_attempts_source": "model_reported"}
        # A failed run may include partial output. Never trust it as a completed task.
        if status != "completed":
            return {**common, "status": "needs_review", "reason": f"skyvern_{status}"}
        audit = Audit(settings.data).summary(run_id, case)
        common["login_attempts"] = audit["login_posts"]
        common["login_attempts_source"] = "portal_audit"
        files = result.get("downloaded_files") or []
        if not files:
            seen = audit["observations"]
            if "session_expired" in seen or "login_required" in seen:
                return {**common, "status": "needs_input", "reason": "session_expired"}
            if "invoice_missing" in seen:
                return {**common, "status": "pending_document", "reason": "invoice_unavailable"}
            return {**common, "status": "needs_review", "reason": "missing_or_ambiguous_download"}
        if len(files) != 1:
            return {**common, "status": "needs_review", "reason": "missing_or_ambiguous_download"}
        path = run_dir / "candidate.pdf"
        file = files[0]
        artifact_id = file.get("artifact_id")
        if artifact_id:
            if not re.fullmatch(r"[A-Za-z0-9_-]{1,150}", artifact_id):
                raise ValueError("Identificador de artefacto inválido")
            metadata = await client.get(f"{settings.skyvern}/v1/artifacts/{artifact_id}")
            metadata.raise_for_status()
            owner = metadata.json()
            if remote_id not in (owner.get("task_id"), owner.get("run_id")):
                raise ValueError("El artefacto no pertenece a la ejecución solicitada")
            url = f"{settings.skyvern}/v1/artifacts/{artifact_id}/content"
        else:
            url = file["url"]
        await _download_local(client, url, settings, path)
        if file.get("checksum") and hashlib.sha256(path.read_bytes()).hexdigest() != file["checksum"]:
            raise ValueError("El contenido del artefacto no coincide con su checksum")
        return {**common, "status": "downloaded", "candidate": str(path), "reason": "downloaded"}
