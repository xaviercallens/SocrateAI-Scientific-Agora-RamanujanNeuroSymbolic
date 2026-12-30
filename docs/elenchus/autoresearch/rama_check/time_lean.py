import subprocess, sys, time, glob, os
files = sorted(glob.glob(os.path.join(sys.argv[1], "*.lean")))
lim = float(sys.argv[2]) if len(sys.argv) > 2 else 90
for f in files:
    t = time.time()
    try:
        r = subprocess.run([r"D:\.elan\bin\elan.exe", "run", "leanprover/lean4:v4.33.0-rc2", "lean", f],
                           capture_output=True, text=True, encoding="utf-8", timeout=lim)
        out = (r.stdout + r.stderr).strip()
        errs = [l for l in out.splitlines() if "error" in l][:3]
        st = "OK" if r.returncode == 0 and not errs else "FAIL"
    except subprocess.TimeoutExpired:
        st, errs = "TIMEOUT", []
    print(f"{os.path.basename(f):45s} {st:8s} {time.time()-t:6.1f}s {' | '.join(errs)[:300]}", flush=True)
