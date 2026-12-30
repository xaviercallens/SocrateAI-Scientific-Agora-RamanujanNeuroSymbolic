"""rama-check Lean server (node1, loopback only). POST /check {"code": str} -> {"ok": bool, "output": str}.

Compiles the code with `lake env lean` in a Lean project whose Mathlib is built, one request at a time.
"Warm" here means the Mathlib .olean files are kept in the page cache (read at start and every 30 min), so a check
takes about 10-15 s instead of about 20 min cold. It is not a REPL that keeps Mathlib loaded in one process.
"""
import json, os, subprocess, tempfile, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PROJ = os.environ.get("RAMA_LEAN_PROJECT", "<path>")
SCRATCH = os.environ.get("RAMA_LEAN_SCRATCH", "<path>")
PORT = int(os.environ.get("RAMA_LEAN_PORT", "8095"))
TIMEOUT = int(os.environ.get("RAMA_LEAN_TIMEOUT", "900"))
MAX_BYTES = 200_000
LOCK = threading.Lock()
STATE = {"checks": 0, "last_warm_utc": None, "busy": False}

def warm():
    while True:
        roots = [os.path.join(PROJ, ".lake/packages"), os.path.join(PROJ, ".lake/build")]
        for root in roots:
            for d, _, files in os.walk(os.path.realpath(root) if os.path.islink(root) else root, followlinks=True):
                for f in files:
                    if f.endswith(".olean"):
                        try:
                            with open(os.path.join(d, f), "rb") as fh:
                                while fh.read(1 << 22):
                                    pass
                        except OSError:
                            pass
        STATE["last_warm_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        time.sleep(1800)

class H(BaseHTTPRequestHandler):
    def _send(self, code, obj):
        b = json.dumps(obj).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        if self.path == "/health":
            return self._send(200, {"status": "ok", "project": PROJ, **STATE})
        self._send(404, {"error": "not found"})

    def do_POST(self):
        if self.path != "/check":
            return self._send(404, {"error": "not found"})
        n = int(self.headers.get("Content-Length", "0"))
        if n <= 0 or n > MAX_BYTES:
            return self._send(413, {"ok": False, "output": "empty or too large"})
        try:
            code = json.loads(self.rfile.read(n).decode())["code"]
            assert isinstance(code, str)
        except Exception:
            return self._send(400, {"ok": False, "output": "expected {\"code\": str}"})
        with LOCK:
            STATE["busy"] = True
            try:
                with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=SCRATCH, delete=False) as f:
                    f.write(code); path = f.name
                try:
                    r = subprocess.run(["lake", "env", "lean", path], cwd=PROJ, capture_output=True, text=True, timeout=TIMEOUT)
                    out = (r.stdout + r.stderr).replace(path, "<input>")
                    ok = r.returncode == 0 and ": error" not in out
                except subprocess.TimeoutExpired:
                    ok, out = False, f"timeout after {TIMEOUT} s"
                finally:
                    os.unlink(path)
                STATE["checks"] += 1
            finally:
                STATE["busy"] = False
        self._send(200, {"ok": ok, "output": out})

    def log_message(self, fmt, *args):
        print(time.strftime("%H:%M:%S"), self.address_string(), fmt % args, flush=True)

if __name__ == "__main__":
    os.makedirs(SCRATCH, exist_ok=True)
    threading.Thread(target=warm, daemon=True).start()
    ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
