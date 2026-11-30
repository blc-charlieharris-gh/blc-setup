# Static server for docs/mockups plus POST /save?name=<file> that writes into one export folder.
# usage: python3 save_server.py PORT STATIC_DIR EXPORT_DIR
import os, re, sys, http.server, functools, urllib.parse
port, static, out = int(sys.argv[1]), sys.argv[2], os.path.realpath(sys.argv[3])
class H(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        name = q.get('name', [''])[0]
        if not re.fullmatch(r'[A-Za-z0-9_\-/]+\.(svg|png)', name) or '..' in name:
            self.send_error(400); return
        dest = os.path.realpath(os.path.join(out, name))
        if not dest.startswith(out + os.sep):
            self.send_error(400); return
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        n = int(self.headers.get('Content-Length', 0))
        with open(dest, 'wb') as f: f.write(self.rfile.read(n))
        self.send_response(200); self.end_headers(); self.wfile.write(b'ok')
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def log_message(self, *a): pass
http.server.ThreadingHTTPServer(('127.0.0.1', port), functools.partial(H, directory=static)).serve_forever()
