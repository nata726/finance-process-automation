import asyncio
import hashlib
import time
from pathlib import Path
from typing import TypedDict

from langgraph.graph import END, START, StateGraph

from lab.config import ACCOUNT, ACTIVE_EXECUTOR, ORG, ROOT, Settings
from lab.audit import Audit
from lab.fixtures import CASES, INVOICE
from lab.store import Store
from lab.tools import collect_playwright, retrieve_procedure, validate_pdf

HARNESS_SHA256 = hashlib.sha256(b"".join((ROOT / "lab" / name).read_bytes() for name in
    ["graph.py", "tools.py", "store.py", "audit.py", "config.py"])).hexdigest()


class State(TypedDict, total=False):
    run_id: str
    case_id: str
    executor: str
    started: float
    procedure: dict
    observation: dict
    verified: dict
    result: dict


def build_graph(settings: Settings, store: Store, checkpointer):
    def event(state, node, detail):
        store.event(state["run_id"], node, detail)

    def prepare(state):
        procedure = retrieve_procedure(state["case_id"])
        event(state, "prepare", f"{procedure['id']}:{procedure['version']}")
        # Identity is server-owned, never supplied by a prompt or n8n input.
        return {"procedure": procedure, "started": time.time()}

    async def collect(state):
        if state["executor"] != ACTIVE_EXECUTOR:
            event(state, "executor_disabled", state["executor"])
            return {"observation": {"status": "blocked", "reason": "executor_disabled", "executor_ran": False}}
        run_dir = settings.data / "runs" / state["run_id"]
        run_dir.mkdir(parents=True, exist_ok=True, mode=0o700)
        event(state, "collect", state["executor"])
        try:
            async with asyncio.timeout(settings.timeout):
                observation = await collect_playwright(settings, state["case_id"], run_dir)
            return {"observation": observation}
        except TimeoutError:
            return {"observation": {"status": "needs_review", "reason": "time_budget_exceeded", "executor_ran": None}}
        except Exception as error:
            # Never persist raw HTTP errors, URLs, credentials or headers.
            event(state, "collect_error", type(error).__name__)
            remote_id = store.get(state["run_id"])["remote_id"]
            return {"observation": {"status": "needs_review" if remote_id else "failed", "reason": "executor_error",
                                     "executor_ran": True if remote_id else None, "remote_id": remote_id,
                                     "error_type": type(error).__name__}}

    def verify(state):
        observation = state["observation"]
        event(state, "verify", observation["status"])
        if observation.get("executor_ran") is True:
            audit = Audit(settings.data).summary(state["run_id"], state["case_id"])
            observation = {**observation, "portal_audit": audit, "login_attempts": audit["login_posts"]}
            wrong = (not audit["case_seen"] or audit["login_posts"] > 0 or audit["receipt_downloads"] > 0
                     or audit["invoice_downloads"] > 1
                     or (observation["status"] == "downloaded" and audit["invoice_downloads"] != 1)
                     or (state["case_id"] == "T05" and (audit["login_posts"] or audit["invoice_downloads"]))
                     or (state["case_id"] == "T03" and audit["invoice_downloads"]))
            if wrong and observation["status"] in {"downloaded", "pending_document", "needs_input"}:
                return {"observation": {**observation, "status": "rejected", "reason": "portal_audit_policy_failed"}}
        if observation["status"] != "downloaded":
            return {"observation": observation}
        try:
            return {"observation": observation, "verified": validate_pdf(Path(observation["candidate"]).read_bytes())}
        except Exception as error:
            event(state, "verification_rejected", type(error).__name__)
            return {"observation": {**observation, "status": "rejected", "reason": "pdf_verification_failed"}}

    def persist(state):
        observation = state["observation"]
        if observation["status"] != "downloaded":
            return {}
        content = Path(observation["candidate"]).read_bytes()
        if hashlib.sha256(content).hexdigest() != state["verified"]["sha256"]:
            return {"observation": {**observation, "status": "rejected", "reason": "candidate_changed"}}
        try:
            doc, reused = store.save_document(state["executor"], INVOICE["document_id"], content)
        except ValueError:
            return {"observation": {**observation, "status": "needs_review", "reason": "document_conflict"}}
        # The candidate is temporary; keep exactly one canonical PDF per engine.
        Path(observation["candidate"]).unlink(missing_ok=True)
        event(state, "persist", "reused" if reused else "stored")
        return {"observation": {**observation, "status": "completed", "document": doc, "deduplicated": reused}}

    def report(state):
        o = state["observation"]
        status = o["status"]
        expected = CASES[state["case_id"]]["expected"]
        observed = o.get("executor_ran") is True
        passed = observed and status == expected
        if state["case_id"] == "T04":
            passed = passed and o.get("deduplicated") is True
        if state["case_id"] == "T05":
            passed = passed and o.get("login_attempts") == 0
        # Case verdict includes independent portal observations, not just model output.
        verdict = "pass" if passed else ("not_run" if o.get("executor_ran") is False else "fail")
        result = {"run_id": state["run_id"], "case_id": state["case_id"], "executor": state["executor"],
                  "status": status, "reason": o.get("reason"), "organization": ORG, "account": ACCOUNT,
                  "data_classification": "fictitious", "case_verdict": verdict,
                  "business_completed": status == "completed", "executor_ran": o.get("executor_ran"),
                  "elapsed_seconds": round(time.time() - state["started"], 3),
                  "document_count": store.document_count(state["executor"]),
                  "procedure": {k: state["procedure"][k] for k in ("id", "version", "sha256")},
                  "harness_sha256": HARNESS_SHA256,
                  "model_cost": 0,
                  "document": o.get("document"), "deduplicated": o.get("deduplicated", False),
                  "login_attempts": o.get("login_attempts"), "remote_id": o.get("remote_id"),
                  "step_count": o.get("step_count"),
                  "evidence": o.get("evidence"), "portal_audit": o.get("portal_audit"), "message": o.get("message")}
        event(state, "report", status)
        store.finish(state["run_id"], result)
        return {"result": result}

    graph = StateGraph(State)
    for name, function in [("prepare", prepare), ("collect", collect), ("verify", verify),
                           ("persist", persist), ("report", report)]:
        graph.add_node(name, function)
    graph.add_edge(START, "prepare")
    graph.add_edge("prepare", "collect")
    graph.add_edge("collect", "verify")
    graph.add_conditional_edges("verify", lambda state: "persist" if state["observation"]["status"] == "downloaded" else "report",
                                {"persist": "persist", "report": "report"})
    graph.add_edge("persist", "report")
    graph.add_edge("report", END)
    return graph.compile(checkpointer=checkpointer)
