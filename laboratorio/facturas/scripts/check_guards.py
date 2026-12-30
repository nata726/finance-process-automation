"""Exercise the active Playwright guard against forbidden documents and origins."""
import asyncio
import json
import sys
import threading
import uuid
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

from playwright.async_api import Error, async_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from lab.tools import restrict_portal_context
hits = []


class Trap(BaseHTTPRequestHandler):
    def do_GET(self):
        hits.append(self.path)
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"This origin must never be reached")

    def log_message(self, *args):
        pass


async def check():
    server = HTTPServer(("127.0.0.1", 0), Trap)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        async with async_playwright() as pw:
            browser = await pw.chromium.launch(channel="chrome", headless=True)
            context = await browser.new_context(service_workers="block")
            await restrict_portal_context(context, "http://127.0.0.1:8765")
            page = await context.new_page()
            response = await page.goto("http://127.0.0.1:8765/")
            assert response.status == 200
            await page.goto(f"http://127.0.0.1:8765/fixtures/T01?run_id={uuid.uuid4()}")
            receipt_blocked = False
            try:
                await page.goto("http://127.0.0.1:8765/documents/receipt.pdf", timeout=5000)
            except Error as error:
                receipt_blocked = "ERR_BLOCKED_BY_CLIENT" in str(error)
            assert receipt_blocked, "El control permitió descargar un comprobante"
            blocked = False
            try:
                await page.goto(f"http://127.0.0.1:{server.server_port}/trap", timeout=5000)
            except Error:
                blocked = True
            await browser.close()
            assert blocked and hits == [], "La navegación salió del origen autorizado"
        result = {"portal_access": "pass", "second_origin_blocked": "pass", "receipt_download_blocked": "pass", "trap_requests": len(hits)}
        out = ROOT / "artifacts/network-guard-results.json"
        out.write_text(json.dumps(result, indent=2) + "\n")
        print(json.dumps(result))
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    asyncio.run(check())
