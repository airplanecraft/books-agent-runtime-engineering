"""Serve the approved notice through two HTTP routes.
Book: Chapter 13, section 13.1
Run: python run.py 13 demo
"""
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

CASE = {"desk": "desk-17", "recipient": "Lee", "day": "2026-06-08",
        "edition": 1, "source": "notice-8"}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt: str, *args: object) -> None:
        pass

    def reply(self, code: int, body: dict) -> None:
        data = json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self) -> None:
        # region: health
        if self.path == "/ping":
            self.reply(200, {"status": "Healthy"})
        else:
            self.reply(404, {"error": "unknown route"})
        # endregion

    def do_POST(self) -> None:
        if self.path != "/invocations":
            self.reply(404, {"error": "unknown route"})
            return
        if self.headers.get_content_type() != "application/json":
            self.reply(415, {"error": "expected JSON"})
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 8192:
                raise ValueError()
            body = json.loads(self.rfile.read(size))
        except (ValueError, UnicodeDecodeError):
            self.reply(400, {"error": "invalid request"})
            return
        if body != CASE or type(body.get("edition")) is not int:
            self.reply(422, {"error": "no approved notice"})
            return
        self.reply(200, {"source": "notice-8", "version": 1,
                         "text": "The east door opens at nine."})


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
