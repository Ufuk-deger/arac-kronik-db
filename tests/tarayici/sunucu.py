"""Yerel deneme sunucusu: site klasörünü _headers içindeki CSP ile sunar, olmayan adreste 404.html döner.

Kullanım: python3 tests/tarayici/sunucu.py site 8123
"""
import functools
import http.server
import re
import sys
from pathlib import Path
CSP = re.search(r"Content-Security-Policy: (.+)", (Path(sys.argv[1]) / "_headers").read_text(encoding="utf-8")).group(1)


class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Content-Security-Policy", CSP)
        super().end_headers()
    def log_message(self, *a): pass
    def send_error(self, code, message=None, explain=None):
        if code == 404:
            body = open(self.directory + "/404.html", "rb").read()
            self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(len(body))); self.end_headers(); self.wfile.write(body); return
        super().send_error(code, message, explain)
http.server.ThreadingHTTPServer(("127.0.0.1", int(sys.argv[2])), functools.partial(H, directory=sys.argv[1])).serve_forever()
