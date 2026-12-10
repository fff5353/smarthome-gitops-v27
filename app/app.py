from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import os
import signal
import sys
import time

START = time.time()
PORT = int(os.environ.get("PORT", "8107"))
APP_NAME = os.environ.get("APP_NAME", "alerts")
APP_VERSION = os.environ.get("APP_VERSION", "0.1.0")
NAMESPACE = os.environ.get("APP_NAMESPACE", "gitops27")
STUDENT_ID = os.environ.get("STU_ID", "230262")
STUDENT_SLUG = os.environ.get("STU_SLUG", "230262-v27")


def log(msg: str) -> None:
    ts = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    print(f"[{ts}] {msg}", flush=True)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/health":
            payload = {"status": "ok", "app": APP_NAME, "version": APP_VERSION}
            code = 200
        elif self.path == "/api/v1/alerts":
            payload = {
                "app": APP_NAME,
                "version": APP_VERSION,
                "namespace": NAMESPACE,
                "alerts": [
                    {"id": "a1", "type": "temperature_high", "severity": "warning", "value": 28.7},
                    {"id": "a2", "type": "door_open", "severity": "info", "value": True},
                ],
            }
            code = 200
        elif self.path == "/":
            payload = {
                "service": "smarthome-alerts",
                "app": APP_NAME,
                "version": APP_VERSION,
                "namespace": NAMESPACE,
                "student_id": STUDENT_ID,
                "student_slug": STUDENT_SLUG,
                "uptime_seconds": round(time.time() - START, 2),
                "endpoints": ["/", "/health", "/api/v1/alerts"],
            }
            code = 200
        else:
            payload = {"error": "not found", "path": self.path}
            code = 404

        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        log(f"{self.address_string()} {format % args}")


def main() -> None:
    server = HTTPServer(("0.0.0.0", PORT), Handler)

    def shutdown(signum, frame):
        log(f"received signal {signum}, shutting down")
        server.server_close()
        sys.exit(0)

    signal.signal(signal.SIGTERM, shutdown)
    signal.signal(signal.SIGINT, shutdown)

    log(f"starting {APP_NAME} v{APP_VERSION} on port {PORT} (namespace={NAMESPACE}, slug={STUDENT_SLUG})")
    server.serve_forever()


if __name__ == "__main__":
    main()
