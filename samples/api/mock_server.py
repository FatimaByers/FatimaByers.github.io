"""Hamfest Inference API: a local mock for the documentation samples.

Run it with:  python3 mock_server.py
It listens on http://localhost:8080 and uses only the Python standard library.
"""
import json
import uuid
from http.server import BaseHTTPRequestHandler, HTTPServer

API_KEY = "hamfest_demo_key"
PORT = 8080

MODELS = [
    {"id": "hamfest-small-1", "context_window": 4096, "gpu": "L4"},
    {"id": "hamfest-large-1", "context_window": 32768, "gpu": "H100"},
]
MODEL_IDS = {m["id"] for m in MODELS}


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body):
        data = json.dumps(body, indent=2).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _error(self, status, code, message):
        self._send(status, {"error": {"code": code, "message": message}})

    def _authorized(self):
        if self.headers.get("Authorization") != f"Bearer {API_KEY}":
            self._error(401, "unauthorized", "Missing or invalid API key.")
            return False
        return True

    def do_GET(self):
        if not self._authorized():
            return
        if self.path == "/v1/models":
            self._send(200, {"data": MODELS})
        else:
            self._error(404, "not_found", f"No route for GET {self.path}.")

    def do_POST(self):
        if not self._authorized():
            return
        if self.path != "/v1/completions":
            self._error(404, "not_found", f"No route for POST {self.path}.")
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            req = json.loads(self.rfile.read(length) or b"{}")
        except json.JSONDecodeError:
            self._error(400, "invalid_request", "Request body must be valid JSON.")
            return

        model = req.get("model")
        prompt = req.get("prompt")
        max_tokens = req.get("max_tokens", 64)

        if not isinstance(prompt, str) or not prompt.strip():
            self._error(400, "invalid_request", "'prompt' is required and must be a non-empty string.")
            return
        if model not in MODEL_IDS:
            self._error(404, "model_not_found", f"Model '{model}' does not exist.")
            return
        if not isinstance(max_tokens, int) or not 1 <= max_tokens <= 512:
            self._error(400, "invalid_request", "'max_tokens' must be an integer from 1 to 512.")
            return

        # The mock "model" echoes the prompt. One word counts as one token.
        words = prompt.split()
        output_words = (["Echo:"] + words)[:max_tokens]
        self._send(200, {
            "id": "cmpl_" + uuid.uuid4().hex[:12],
            "model": model,
            "output": " ".join(output_words),
            "usage": {"prompt_tokens": len(words), "output_tokens": len(output_words)},
        })

    def log_message(self, fmt, *args):
        print(f"{self.command} {self.path} -> {args[1]}")


if __name__ == "__main__":
    print(f"Hamfest mock API running at http://localhost:{PORT}  (Ctrl+C to stop)")
    HTTPServer(("", PORT), Handler).serve_forever()
