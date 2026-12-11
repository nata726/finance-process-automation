"""Actual end-to-end tests through the same HTTP interface used by n8n."""
import argparse
import json
import sys
import time
import uuid
from pathlib import Path

import httpx

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lab.config import LAB_TOKEN, ROOT


def run_suite(executor, base="http://127.0.0.1:8766", case_id=None):
    if executor != "playwright":
        raise ValueError("El piloto utiliza únicamente Playwright")
    results = []
    suite = f"smoke-{uuid.uuid4()}"
    with httpx.Client(base_url=base, headers={"Authorization": f"Bearer {LAB_TOKEN}"},
                      timeout=15, trust_env=False) as client:
        for index, case in enumerate([case_id] if case_id else ["T01", "T03", "T04", "T04", "T05"]):
            payload = {"case_id": case, "executor": executor, "idempotency_key": f"{suite}-{index}"}
            request = client.post("/lab/runs", json=payload)
            request.raise_for_status()
            run_id = request.json()["run_id"]
            # A retry with the SAME request key must return the same job.
            same = client.post("/lab/runs", json=payload)
            same.raise_for_status()
            assert same.json()["run_id"] == run_id and same.json()["created"] is False
            deadline = time.monotonic() + 630
            while time.monotonic() < deadline:
                response = client.get(f"/lab/runs/{run_id}")
                response.raise_for_status()
                job = response.json()
                if job["status"] not in ("queued", "running"):
                    break
                time.sleep(0.5)
            else:
                raise TimeoutError(run_id)
            result = job["result"]
            results.append(result)
            print(f"{executor} {case}: {result['status']} | {result.get('case_verdict')} | "
                  f"{result.get('elapsed_seconds')}s", flush=True)
    folder = ROOT / "artifacts"
    folder.mkdir(exist_ok=True)
    output = folder / f"{executor}{'-' + case_id if case_id else ''}-results.json"
    output.write_text(json.dumps({"suite": suite, "results": results}, indent=2, ensure_ascii=False))
    if executor == "playwright":
        assert all(r["case_verdict"] == "pass" for r in results), "Hay casos fallidos; revisar el informe"
        if not case_id:
            assert all(r["document_count"] == 1 for r in results)
            assert results[2]["document"]["path"] == results[3]["document"]["path"]
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--executor", choices=["playwright"], default="playwright")
    parser.add_argument("--base", default="http://127.0.0.1:8766")
    parser.add_argument("--case", choices=["T01", "T03", "T04", "T05"], default=None)
    args = parser.parse_args()
    results = run_suite(args.executor, args.base, args.case)
    if any(r.get("case_verdict") != "pass" for r in results):
        raise SystemExit(1)
