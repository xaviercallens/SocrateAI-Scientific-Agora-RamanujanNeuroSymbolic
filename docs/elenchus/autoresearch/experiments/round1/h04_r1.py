"""H04 round1: the original claim is FALSE (kept). Here we test follow-up observations as NEW statements (not reusing the claim):
S1: for m in {11,13} (fit data) a pair has a zero at n>=300 (n<1800) iff b = +-a/2 (mod m).
S2 (out of sample, never used to form S1): m in {17,19,23,29} same rule, window n<1500, late = n>=300.
S3: for b=+-a/2, m=5,7: no late zeros (so the condition is necessary-looking but not sufficient)."""
import sys, os, time, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _qint import theta_ratio
def half(a, m): return (a * pow(2, -1, m)) % m
def run(m, N, late):
    rows = []
    for a in range(1, (m - 1) // 2 + 1):
        for b in range(1, (m - 1) // 2 + 1):
            if a == b: continue
            s = theta_ratio(N, m, a, b)
            z = [n for n in range(late, N) if s[n] == 0]
            h = half(a, m); pm = b in (h, m - h)
            rows.append((m, a, b, pm, len(z) > 0, z[-1] if z else None))
    return rows
t0 = time.time(); out = {}
allrows = {}
for m, N, late in ((5, 1800, 300), (7, 1800, 300), (11, 1800, 300), (13, 1800, 300), (17, 1500, 300), (19, 1500, 300), (23, 1200, 300), (29, 1000, 300)):
    r = run(m, N, late); allrows[m] = r
    tot = len(r)
    agree = sum(1 for x in r if x[3] == x[4])
    both = sum(1 for x in r if x[3] and x[4]); pm_only = sum(1 for x in r if x[3] and not x[4]); late_only = sum(1 for x in r if x[4] and not x[3])
    out[m] = dict(pairs=tot, rule_agrees=agree, pm_and_late=both, pm_but_no_late=pm_only, late_not_pm=late_only,
                  N=N, seconds=round(time.time() - t0, 1))
out["total_pairs"] = sum(v["pairs"] for k, v in out.items() if isinstance(k, int))
print(json.dumps(out))
