import json
import os
import hmac
from http.server import BaseHTTPRequestHandler
from main import handle_update

class handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"SALMAN TIKTOK DOWNLOADER is running."
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        expected = os.environ.get("WEBHOOK_SECRET", "")
        received = self.headers.get("X-Telegram-Bot-Api-Secret-Token", "")
        if not expected or not hmac.compare_digest(received, expected):
            self.send_response(403)
            self.end_headers()
            self.wfile.write(b"Forbidden")
            return

        try:
            length = int(self.headers.get("Content-Length", "0"))
            update = json.loads(self.rfile.read(length) or b"{}")
            handle_update(update)
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")
        except Exception as exc:
            print("Webhook error:", repr(exc))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"OK")
