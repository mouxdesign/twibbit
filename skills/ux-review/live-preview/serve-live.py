#!/usr/bin/env python3
"""Serve the pages in one folder on this computer only, and refresh the page when a file changes.

Usage:  python3 serve-live.py [folder] [port]
Then open  http://localhost:PORT/your-page.html  (for example from a link in Buzz).
Stop it with Ctrl+C, or end the process.

What it serves, and to whom:
- Listens on 127.0.0.1 only, so other computers cannot reach it.
- Answers only requests addressed to localhost or 127.0.0.1 on this port, and refuses
  requests sent by other websites, so a web page you visit cannot read these files.
- Serves only page and image files (.html, .htm, .css, .png, .jpg, .jpeg, .webp, .gif, .svg)
  inside the folder you name. No hidden files, no folder listings, nothing outside the folder.
- Adds a small refresh script to HTML pages as they are served. Your files on disk are not changed.
"""
import http.server, os, sys, urllib.parse

FOLDER = os.path.realpath(sys.argv[1] if len(sys.argv) > 1 else ".")
PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 8080
MAX_FILES = 2000
TYPES = {
    ".html": "text/html; charset=utf-8", ".htm": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8", ".svg": "image/svg+xml",
    ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
    ".webp": "image/webp", ".gif": "image/gif",
}
HOSTS = {f"localhost:{PORT}", f"127.0.0.1:{PORT}"}
ORIGINS = {f"http://{h}" for h in HOSTS}

SNIPPET = (
    b"<script>(function(){var last=null;function t(){fetch('/__live',{cache:'no-store'})"
    b".then(function(r){return r.text()}).then(function(v){if(last!==null&&v!==last){location.reload()}"
    b"last=v}).catch(function(){})}setInterval(t,1000);t()})();</script>"
)


def servable(path):
    """The real path of a file this server may send, or None."""
    rel = urllib.parse.unquote(path).lstrip("/")
    if not rel or rel.endswith("/"):
        rel += "index.html"
    parts = rel.replace("\\", "/").split("/")
    if any(p in ("", ".", "..") or p.startswith(".") for p in parts):
        return None
    if os.path.splitext(parts[-1])[1].lower() not in TYPES:
        return None
    real = os.path.realpath(os.path.join(FOLDER, *parts))
    if os.path.commonpath([real, FOLDER]) != FOLDER or not os.path.isfile(real):
        return None
    return real


def newest_change():
    newest, n = 0.0, 0
    for root, dirs, files in os.walk(FOLDER):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "node_modules"]
        for f in files:
            if f.startswith(".") or os.path.splitext(f)[1].lower() not in TYPES:
                continue
            n += 1
            if n > MAX_FILES:
                return newest
            try:
                newest = max(newest, os.stat(os.path.join(root, f)).st_mtime)
            except OSError:
                pass
    return newest


class Handler(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def allowed(self):
        """Only this computer's own pages may ask: right Host, and no other site as sender."""
        if self.headers.get("Host", "").lower() not in HOSTS:
            return False
        origin = self.headers.get("Origin")
        if origin is not None and origin.lower() not in ORIGINS:
            return False
        return self.headers.get("Sec-Fetch-Site", "same-origin") in ("same-origin", "none")

    def send(self, code, body=b"", ctype="text/plain; charset=utf-8"):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cross-Origin-Resource-Policy", "same-origin")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_GET(self):
        if not self.allowed():
            return self.send(403, b"Forbidden")
        path = urllib.parse.urlsplit(self.path).path
        if path == "/__live":
            return self.send(200, str(newest_change()).encode())
        real = servable(path)
        if real is None:
            return self.send(404, b"Not found")
        with open(real, "rb") as fh:
            data = fh.read()
        ctype = TYPES[os.path.splitext(real)[1].lower()]
        if ctype.startswith("text/html"):
            i = data.lower().rfind(b"</body>")
            data = data[:i] + SNIPPET + data[i:] if i != -1 else data + SNIPPET
        self.send(200, data, ctype)

    do_HEAD = do_GET


if __name__ == "__main__":
    with http.server.ThreadingHTTPServer(("127.0.0.1", PORT), Handler) as srv:
        print(f"Serving pages in {FOLDER} at http://localhost:{PORT}/  (this computer only). Ctrl+C to stop.")
        srv.serve_forever()
