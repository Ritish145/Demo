"""Tiny web app used to practice CI/CD and Helm.

Endpoints:
  /        -> greeting (configurable through environment variables)
  /health  -> used by Kubernetes liveness/readiness probes
"""
import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer


def build_response(path):
    """Return (status_code, body_dict) for a request path."""
    if path == "/health":
        return 200, {"status": "ok"}
    if path == "/":
        return 200, {
            "message": os.getenv("GREETING", "Hello from the demo app"),
            "environment": os.getenv("APP_ENV", "local"),
            "version": os.getenv("APP_VERSION", "dev"),
        }
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = build_response(self.path)
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        self.end_headers()
        self.wfile.write(payload)

    def log_message(self, fmt, *args):  # keep container logs tidy
        print(fmt % args, flush=True)


def main():
    port = int(os.getenv("PORT", "8080"))
    print(f"Listening on port {port}", flush=True)
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()


if __name__ == "__main__":
    main()
