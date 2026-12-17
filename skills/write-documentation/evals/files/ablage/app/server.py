"""HTTP entry point. UI labels live in templates.py."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from . import config


class Handler(BaseHTTPRequestHandler):
    def client_ip(self):
        # First entry of X-Forwarded-For if present. The proxy appends to what the caller sent.
        forwarded = self.headers.get("X-Forwarded-For")
        return forwarded.split(",")[0].strip() if forwarded else self.client_address[0]

    def do_GET(self):
        if self.path == "/healthz":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
            return
        self.send_error(404)


if __name__ == "__main__":
    ThreadingHTTPServer(("", config.PORT), Handler).serve_forever()
