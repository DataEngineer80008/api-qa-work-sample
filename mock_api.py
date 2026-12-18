"""Fictional subscription REST API. Local practice only."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

DATA = {
    "sub-1001": {"id": "sub-1001", "status": "ACTIVE", "plan": "STANDARD"},
    "sub-1002": {"id": "sub-1002", "status": "EXPIRED", "plan": "STANDARD"},
}

def respond(method, path, auth):
    if auth != "Bearer demo-token":
        return 401, {"error": "UNAUTHORIZED"}
    parts = urlsplit(path).path.split("/")
    if len(parts) != 4 or parts[1:3] != ["v1", "subscriptions"]:
        return 404, {"error": "NOT_FOUND"}
    if method != "GET":
        return 405, {"error": "METHOD_NOT_ALLOWED"}
    item = DATA.get(parts[3])
    return (200, item) if item else (404, {"error": "SUBSCRIPTION_NOT_FOUND"})

class Handler(BaseHTTPRequestHandler):
    def handle_request(self):
        status, body = respond(self.command, self.path, self.headers.get("Authorization"))
        payload = json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(payload)))
        if status == 405:
            self.send_header("Allow", "GET")
        self.end_headers()
        self.wfile.write(payload)
    do_GET = do_POST = do_PUT = do_DELETE = handle_request

if __name__ == "__main__":
    print("Mock API running at http://127.0.0.1:8765", flush=True)
    HTTPServer(("127.0.0.1",8765),Handler).serve_forever()
