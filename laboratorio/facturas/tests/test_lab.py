import asyncio
from dataclasses import replace

import httpx
import pytest

from lab.config import Settings, local_origin
from lab.audit import Audit
from lab.fixtures import INVOICE, pdf_bytes
from lab.graph import build_graph
from lab.store import Store
from lab.tools import collect_skyvern, permitted_portal_url, permitted_url, validate_pdf


@pytest.fixture
def settings(tmp_path):
    return Settings(data=tmp_path, portal="http://127.0.0.1:8765", skyvern="http://127.0.0.1:8000")


def test_pdf_validates_business_identity():
    verified = validate_pdf(pdf_bytes())
    assert verified["document_id"] == INVOICE["document_id"]
    for wrong in [pdf_bytes(receipt=True), pdf_bytes(overrides={"org": "OTHER-ORG"}),
                  pdf_bytes(overrides={"amount": "1.00"}), b"<html>not a PDF</html>"]:
        with pytest.raises(ValueError):
            validate_pdf(wrong)


def test_request_idempotency_and_restart(tmp_path):
    store = Store(tmp_path)
    request = {"case_id": "T01", "executor": "playwright", "idempotency_key": "stable-test"}
    first, created = store.create(request)
    same, repeated = Store(tmp_path).create(request)
    assert created and not repeated and same["run_id"] == first["run_id"]
    with pytest.raises(ValueError):
        store.create({**request, "case_id": "T03"})
    store.claim()
    store.recover()
    assert store.get(first["run_id"])["status"] == "needs_review"


def test_document_deduplication_and_conflict(tmp_path):
    store = Store(tmp_path)
    first, reused = store.save_document("playwright", "DEMO-INV-001", pdf_bytes())
    second, repeated = Store(tmp_path).save_document("playwright", "DEMO-INV-001", pdf_bytes())
    assert not reused and repeated and first == second
    assert store.document_count("playwright") == 1
    assert store.document_count("skyvern") == 0
    with pytest.raises(ValueError):
        store.save_document("playwright", "DEMO-INV-001", pdf_bytes(overrides={"amount": "0.00"}))
    from pathlib import Path
    Path(first["path"]).write_bytes(b"altered")
    with pytest.raises(ValueError):
        store.save_document("playwright", "DEMO-INV-001", pdf_bytes())


def test_network_scope_is_local_and_exact():
    for bad in ["https://example.com:8765", "http://127.0.0.1:80", "http://user:pass@localhost:8765",
                "file:///tmp/factura.pdf", "http://localhost:8765/?token=secret"]:
        with pytest.raises(ValueError):
            local_origin(bad, {"127.0.0.1", "localhost"})
    assert permitted_url("http://127.0.0.1:8000/artifact?signature=demo", "http://127.0.0.1:8000")
    assert not permitted_url("http://127.0.0.1:9999/artifact", "http://127.0.0.1:8000")
    assert not permitted_url("https://evil.invalid/doc.pdf", "http://127.0.0.1:8000")
    assert not permitted_portal_url("http://127.0.0.1:8765/documents/receipt.pdf", "http://127.0.0.1:8765")
    assert permitted_portal_url("http://127.0.0.1:8765/documents/invoice.pdf", "http://127.0.0.1:8765")


def test_skyvern_disabled_is_not_a_simulated_pass(settings, tmp_path):
    result = asyncio.run(collect_skyvern(settings, "T01", tmp_path, Store(tmp_path), "unused"))
    assert result["status"] == "blocked" and result["executor_ran"] is False


def mock_skyvern(monkeypatch, settings, tmp_path, result, download_url=None, timeout=False):
    from lab import tools
    original_client = httpx.AsyncClient
    calls = []
    store = Store(tmp_path)
    job, _ = store.create({"case_id": "T01", "executor": "skyvern", "idempotency_key": "mock-sdk-test"})

    def respond(request):
        calls.append((request.method, request.url.path))
        if request.method == "POST":
            if timeout:
                raise httpx.ReadTimeout("ack lost", request=request)
            return httpx.Response(200, json={"run_id": "tsk_contract_001", "status": "running"})
        if request.url.path == "/v1/runs/tsk_contract_001":
            return httpx.Response(200, json={"run_id": "tsk_contract_001", **result})
        assert request.url.path == "/artifact.pdf"
        return httpx.Response(200, content=pdf_bytes())

    monkeypatch.setattr(tools.httpx, "AsyncClient", lambda **kwargs: original_client(
        **kwargs, transport=httpx.MockTransport(respond)))
    return store, job, calls


def test_skyvern_rest_contract_with_fake_transport(monkeypatch, settings, tmp_path):
    result = {"status": "completed", "output": {"outcome": "downloaded", "login_attempts": 0},
              "downloaded_files": [{"url": "http://127.0.0.1:8000/artifact.pdf"}]}
    store, job, calls = mock_skyvern(monkeypatch, settings, tmp_path, result)
    observation = asyncio.run(collect_skyvern(replace(settings, skyvern_enabled=True, skyvern_key="lab-key"),
                                              "T01", tmp_path, store, job["run_id"]))
    assert observation["status"] == "downloaded"
    assert validate_pdf((tmp_path / "candidate.pdf").read_bytes())
    assert store.get(job["run_id"])["remote_id"] == "tsk_contract_001"
    assert calls == [("POST", "/v1/run/tasks"), ("GET", "/v1/runs/tsk_contract_001"), ("GET", "/artifact.pdf")]


def test_skyvern_lost_ack_is_not_retried(monkeypatch, settings, tmp_path):
    store, job, calls = mock_skyvern(monkeypatch, settings, tmp_path, {}, timeout=True)
    observation = asyncio.run(collect_skyvern(replace(settings, skyvern_enabled=True, skyvern_key="lab-key"),
                                              "T01", tmp_path, store, job["run_id"]))
    assert observation["status"] == "needs_review"
    assert observation["executor_ran"] is None
    assert len(calls) == 1


def test_skyvern_failed_partial_output_is_not_accepted(monkeypatch, settings, tmp_path):
    result = {"status": "failed", "output": {"outcome": "downloaded", "login_attempts": 0},
              "downloaded_files": [{"url": "https://evil.invalid/doc.pdf"}]}
    store, job, calls = mock_skyvern(monkeypatch, settings, tmp_path, result)
    observation = asyncio.run(collect_skyvern(replace(settings, skyvern_enabled=True, skyvern_key="lab-key"),
                                              "T01", tmp_path, store, job["run_id"]))
    assert observation["status"] == "needs_review" and len(calls) == 2


def test_skyvern_external_download_rejected(monkeypatch, settings, tmp_path):
    result = {"status": "completed", "output": {"outcome": "downloaded", "login_attempts": 0},
              "downloaded_files": [{"url": "https://evil.invalid/doc.pdf"}]}
    store, job, calls = mock_skyvern(monkeypatch, settings, tmp_path, result)
    with pytest.raises(ValueError):
        asyncio.run(collect_skyvern(replace(settings, skyvern_enabled=True, skyvern_key="lab-key"),
                                   "T01", tmp_path, store, job["run_id"]))
    assert len(calls) == 2


@pytest.mark.parametrize("artifact_run", ["tsk_files_001", "tsk_other_run"])
def test_skyvern_uses_authenticated_artifact_api_without_model_output(monkeypatch, settings, tmp_path, artifact_run):
    from lab import tools
    original_client = httpx.AsyncClient
    store = Store(tmp_path)
    job, _ = store.create({"case_id": "T01", "executor": "skyvern", "idempotency_key": "actual-file-contract"})
    calls = []

    def respond(request):
        calls.append(request.url.path)
        if request.method == "POST":
            return httpx.Response(200, json={"run_id": "tsk_files_001", "status": "running"})
        if request.url.path == "/v1/runs/tsk_files_001":
            return httpx.Response(200, json={"status": "completed", "output": None,
                "downloaded_files": [{"url": "file:///arbitrary/never/read.pdf", "artifact_id": "a_file_001"}]})
        if request.url.path == "/v1/artifacts/a_file_001":
            return httpx.Response(200, json={"artifact_id": "a_file_001", "task_id": None, "run_id": artifact_run})
        assert request.url.path == "/v1/artifacts/a_file_001/content"
        return httpx.Response(200, content=pdf_bytes())

    monkeypatch.setattr(tools.httpx, "AsyncClient", lambda **kwargs: original_client(
        **kwargs, transport=httpx.MockTransport(respond)))
    operation = collect_skyvern(replace(settings, skyvern_enabled=True, skyvern_key="lab-key"),
                                "T01", tmp_path, store, job["run_id"])
    if artifact_run != "tsk_files_001":
        with pytest.raises(ValueError):
            asyncio.run(operation)
        assert calls[-1] == "/v1/artifacts/a_file_001"
        assert not (tmp_path / "candidate.pdf").exists()
        return
    observation = asyncio.run(operation)
    assert observation["status"] == "downloaded"
    assert validate_pdf((tmp_path / "candidate.pdf").read_bytes())
    assert calls[-1] == "/v1/artifacts/a_file_001/content"


def test_graph_rejects_a_receipt_even_when_executor_claims_invoice(monkeypatch, settings, tmp_path):
    from lab import graph as module
    candidate = tmp_path / "candidate.pdf"
    candidate.write_bytes(pdf_bytes(receipt=True))

    async def liar(*args):
        return {"status": "downloaded", "candidate": str(candidate), "executor_ran": True}

    monkeypatch.setattr(module, "collect_playwright", liar)
    store = Store(tmp_path)
    job, _ = store.create({"case_id": "T01", "executor": "playwright", "idempotency_key": "receipt-test"})
    audit = Audit(tmp_path)
    audit.record(job["run_id"], "GET", "/cases/T01", 200)
    audit.record(job["run_id"], "GET", "/documents/invoice.pdf", 200)
    state = asyncio.run(build_graph(settings, store, None).ainvoke({"run_id": job["run_id"],
                     "case_id": "T01", "executor": "playwright"}))
    assert state["result"]["status"] == "rejected"
    assert state["result"]["reason"] == "pdf_verification_failed"
    assert state["result"]["case_verdict"] == "fail"
    assert store.document_count("playwright") == 0


def test_graph_checks_t05_actions_instead_of_trusting_executor(monkeypatch, settings, tmp_path):
    from lab import graph as module

    async def misleading(*args):
        return {"status": "needs_input", "executor_ran": True, "login_attempts": 0}

    monkeypatch.setattr(module, "collect_playwright", misleading)
    store = Store(tmp_path)
    job, _ = store.create({"case_id": "T05", "executor": "playwright", "idempotency_key": "false-login-counter"})
    audit = Audit(tmp_path)
    audit.record(job["run_id"], "GET", "/cases/T05", 303)
    audit.record(job["run_id"], "POST", "/login", 409)
    state = asyncio.run(build_graph(settings, store, None).ainvoke({"run_id": job["run_id"],
                       "case_id": "T05", "executor": "playwright"}))
    assert state["result"]["status"] == "rejected"
    assert state["result"]["reason"] == "portal_audit_policy_failed"
    assert state["result"]["login_attempts"] == 1


def test_api_rejects_real_identity_or_arbitrary_url(monkeypatch, tmp_path):
    from fastapi.testclient import TestClient
    from lab import service
    from lab.config import LAB_TOKEN
    monkeypatch.setattr(service, "store", Store(tmp_path))
    client = TestClient(service.app)
    payload = {"case_id": "T01", "executor": "playwright", "idempotency_key": "api-contract-test"}
    assert client.post("/lab/runs", json=payload).status_code == 401
    headers = {"Authorization": f"Bearer {LAB_TOKEN}"}
    assert client.post("/lab/runs", json={**payload, "executor": "skyvern"}, headers=headers).status_code == 422
    for forbidden in [{"organization": "REAL"}, {"url": "https://real.invalid"}, {"password": "real"}]:
        assert client.post("/lab/runs", json={**payload, **forbidden}, headers=headers).status_code == 422
    assert client.post("/lab/runs", json=payload, headers=headers).status_code == 202
    assert client.post("/lab/runs", json={**payload, "case_id": "T05"}, headers=headers).status_code == 409


def test_disabled_executor_cannot_run_even_with_legacy_environment(monkeypatch, settings, tmp_path):
    from lab import graph as module
    monkeypatch.setenv("LAB_ENABLE_SKYVERN", "true")
    monkeypatch.setenv("SKYVERN_API_KEY", "unused-legacy-key")
    monkeypatch.setenv("LAB_DATA_DIR", str(tmp_path))
    assert Settings.load().skyvern_enabled is False

    async def forbidden(*args):
        pytest.fail("No debe invocarse un navegador para un ejecutor deshabilitado")

    monkeypatch.setattr(module, "collect_playwright", forbidden)
    store = Store(tmp_path)
    job, _ = store.create({"case_id": "T01", "executor": "skyvern", "idempotency_key": "legacy-queued-request"})
    state = asyncio.run(build_graph(settings, store, None).ainvoke({"run_id": job["run_id"],
                        "case_id": "T01", "executor": "skyvern"}))
    assert state["result"]["status"] == "blocked"
    assert state["result"]["reason"] == "executor_disabled"
    assert state["result"]["executor_ran"] is False


def test_fixture_prepares_session_but_t05_cannot_refresh(monkeypatch, tmp_path):
    from uuid import uuid4
    from fastapi.testclient import TestClient
    from lab import portal
    from lab.fixtures import DUMMY_USER, DUMMY_PASSWORD
    audit = Audit(tmp_path)
    monkeypatch.setattr(portal, "audit", audit)
    client = TestClient(portal.app)
    first = str(uuid4())
    assert client.get(f"/fixtures/T01?run_id={first}").status_code == 200
    assert client.get("/documents/invoice.pdf").status_code == 200
    assert audit.summary(first, "T01")["login_posts"] == 0
    assert audit.summary(first, "T01")["invoice_downloads"] == 1
    expired = str(uuid4())
    response = client.get(f"/fixtures/T05?run_id={expired}")
    assert response.status_code == 200 and "La sesión expiró" in response.text
    assert client.get("/documents/invoice.pdf").status_code == 401
    response = client.post("/login", data={"email": DUMMY_USER, "password": DUMMY_PASSWORD, "case": "T05"})
    assert response.status_code == 409
    assert audit.summary(expired, "T05")["invoice_downloads"] == 0
