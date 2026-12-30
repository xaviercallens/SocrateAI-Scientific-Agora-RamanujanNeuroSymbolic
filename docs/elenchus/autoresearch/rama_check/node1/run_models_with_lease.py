"""Model pass of rama-check (PR #39 code, unchanged) with node1 safety: shared GPU lease for the whole pass, VRAM floor 4300 MiB
(checked every 2 s; the pass stops after the current candidate if it is crossed), 600 s generation timeout, results line by line."""
import json, os, subprocess, sys, threading, time
sys.path.insert(0, sys.argv[1])
from src.lean import rama_check as rc
LEASE, HOLDER, FLOOR = "<path>", "rama-check-models", 4300
cands = rc.load_candidates(sys.argv[2]); out = sys.argv[3]
def free():
    return int(subprocess.run(["nvidia-smi", "--query-gpu=memory.free", "--format=csv,noheader,nounits"], capture_output=True, text=True).stdout.strip())
env = os.environ.get
cascade = [("jepa", [rc.OllamaProver(env("RAMA_CHECK_JEPA_MODEL", "callensxavier/jepa-leanlm:v3"), timeout=600)]),
           ("fallback", [rc.OllamaProver(env("RAMA_CHECK_GOEDEL_MODEL", "hf.co/mradermacher/Goedel-Prover-V2-8B-GGUF:Q6_K"), timeout=600),
                         rc.OllamaProver(env("RAMA_CHECK_PYTHAGORAS_MODEL", "pythagoras-prover:4b-q8_0"), timeout=600)])]
checker = rc.RamaCheck(rc.ServerBackend(timeout=900.0), tactics=(), model_cascade=cascade)
while subprocess.run([sys.executable, LEASE, "acquire", "--holder", HOLDER, "--purpose", "rama-check model pass (owner)", "--ttl", "21600", "--pid", str(os.getpid())]).returncode:
    print(time.strftime("%H:%M:%S"), "lease busy", flush=True); time.sleep(60)
state = {"min": 15360, "breach": False, "end": False}
def watch():
    while not state["end"]:
        f = free(); state["min"] = min(state["min"], f)
        if f < FLOOR:
            state["breach"] = True
        time.sleep(2)
threading.Thread(target=watch, daemon=True).start()
try:
    done = set()
    if os.path.exists(out):
        done = {json.loads(l)["name"] for l in open(out)}
    for c in cands:
        if c.name in done:
            continue
        if state["breach"]:
            print(time.strftime("%H:%M:%S"), f"VRAM floor crossed (min {state['min']} MiB): pass stopped", flush=True); break
        ps = json.loads(subprocess.run(["curl", "-s", "http://127.0.0.1:11434/api/ps"], capture_output=True, text=True).stdout or "{}").get("models", [])
        own = {p.name for _, ps_ in cascade for p in ps_}
        while [m for m in ps if m.get("name") not in own]:
            print(time.strftime("%H:%M:%S"), "foreign model resident, waiting", flush=True); time.sleep(30)
            ps = json.loads(subprocess.run(["curl", "-s", "http://127.0.0.1:11434/api/ps"], capture_output=True, text=True).stdout or "{}").get("models", [])
        t0 = time.time()
        try:
            d = checker.check(c).to_json()
        except Exception as exc:
            d = {"name": c.name, "status": rc.STATUS_UNVERIFIED, "reason": f"runner error: {exc!r}", "attempts": []}
        d["wall_s"] = round(time.time() - t0, 1); d["min_free_vram_mib_so_far"] = state["min"]
        with open(out, "a") as f:
            f.write(json.dumps(d, ensure_ascii=False) + "\n")
        print(time.strftime("%H:%M:%S"), c.name, d["status"], d.get("stage"), d.get("prover"), d.get("reason", "")[:80], d["wall_s"], "minfree", state["min"], flush=True)
finally:
    state["end"] = True
    subprocess.run([sys.executable, LEASE, "release", "--holder", HOLDER])
