"""K12 P2 first test service: one static page, /healthz and /version."""
import http.server
import json
import os
from pathlib import Path

PAGE = Path(__file__).with_name('index.html').read_bytes()
COMMIT = os.environ.get('K12_COMMIT', '')


class Handler(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/healthz': code, body, kind = 200, b'{"ok":true}', 'application/json'
        elif self.path == '/version': code, body, kind = 200, json.dumps({'version': COMMIT}).encode(), 'application/json'
        elif self.path in ('/', '/index.html'): code, body, kind = 200, PAGE, 'text/html; charset=utf-8'
        else: code, body, kind = 404, b'not found', 'text/plain'
        self.send_response(code); self.send_header('Content-Type', kind); self.send_header('Content-Length', str(len(body))); self.end_headers(); self.wfile.write(body)

    def log_message(self, fmt, *args): print(self.address_string(), fmt % args, flush=True)


http.server.ThreadingHTTPServer(('0.0.0.0', 8080), Handler).serve_forever()
