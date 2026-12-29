"""H167: hard (Baxter hard hexagons, ordered phase) vs soft (A2 Gaussian theta) sublattice fractions.

Statement: docs/elenchus/autoresearch/hypotheses/H167.md (fixed before this script was first run).
Run: python h167_hard_soft.py   (needs mpmath). Writes ../results/H167.json.
"""
import json, os, time
import mpmath as mp

mp.mp.dps = 30
T0 = time.time()

def qp(a, q):
    return mp.qp(a, q)

def f(a, x):  # (x^a, x^(5-a), x^5; x^5)_inf
    return qp(x ** a, x ** 5) * qp(x ** (5 - a), x ** 5) * qp(x ** 5, x ** 5)

def rho(x):
    Q3 = qp(x ** 3, x ** 3)
    f1, f2, f19 = f(1, x), f(2, x), f(1, x ** 9)
    r1 = f1 * (f2 + x ** 2 * f19) / Q3 ** 2
    r2 = x ** 2 * f1 * f19 / Q3 ** 2
    return r1, r2

def thetas(q, mod=3, form="A2"):
    # radius: q^N < 10^-40
    N = int(mp.ceil(40 * mp.log(10) / (-mp.log(q)))) + 2
    M = int(mp.sqrt(4 * N / 3)) + 2
    th = [mp.mpf(0)] * mod
    for m in range(-M, M + 1):
        for n in range(-M, M + 1):
            if form == "A2":
                e = m * m - m * n + n * n
                k = (-(m + n)) % 3
            else:  # Z^2, classes (m+n) mod 2
                e = m * m + n * n
                k = (m + n) % 2
            if e <= N:
                th[k] += q ** e
    return th

def r_H(s):
    x = mp.exp(-2 * mp.pi * s)
    r1, r2 = rho(x)
    return r1 / (r1 + 2 * r2)

def r_S(s):
    q = mp.exp(-2 * mp.pi * s)
    t = thetas(q)
    return t[0] / (t[0] + 2 * t[1])

out = {"statement": "H167", "checks": {}}
ok = True

# P0 controls
for s in (mp.mpf("0.3"), mp.mpf(1)):
    q = mp.exp(-2 * mp.pi * s)
    t = thetas(q)
    full = sum(t)
    rel12 = abs(t[1] - t[2]) / t[1]
    out["checks"][f"P0_theta1_eq_theta2_s{float(s)}"] = float(rel12)
    ok &= rel12 < mp.mpf("1e-25")
    relsum = abs(t[0] + 2 * t[1] - full) / full
    out["checks"][f"P0_theta0_plus_2theta1_s{float(s)}"] = float(relsum)
    ok &= relsum < mp.mpf("1e-25")
x = mp.exp(-mp.pi)  # s = 0.5
y = x ** 3
def j(r):
    return qp(y ** r, y ** 15) * qp(y ** (15 - r), y ** 15) * qp(y ** 15, y ** 15)
j1, j2, j3, j4, j5, j6, j7 = (j(r) for r in range(1, 8))
P = j1 * j4 * j5 ** 2 * j6 / (j2 * j3 ** 2 * j7)
A0, A2 = (j7 - y * j2) / P, j3 / P
rH_closed = A0 / (A0 + 2 * x ** 2 * A2)
rel = abs(r_H(mp.mpf("0.5")) - rH_closed) / rH_closed
out["checks"]["P0_rH_equals_H161_components_s0.5"] = float(rel)
ok &= rel < mp.mpf("1e-20")
out["P0"] = bool(ok)

# P1 limits
lo, hi = mp.mpf("0.02"), mp.mpf(3)
p1 = {"rH(0.02)": float(r_H(lo)), "rS(0.02)": float(r_S(lo)), "1-rH(3)": float(1 - r_H(hi)), "1-rS(3)": float(1 - r_S(hi))}
P1 = abs(r_H(lo) - mp.mpf(1) / 3) < 1e-3 and abs(r_S(lo) - mp.mpf(1) / 3) < 1e-3 and 1 - r_H(hi) < 1e-6 and 1 - r_S(hi) < 1e-6
out["P1"] = bool(P1); out["P1_values"] = p1

# P2 rates
xh = mp.exp(-2 * mp.pi * hi)
a = (1 - r_H(hi)) / xh ** 2; b = (1 - r_S(hi)) / xh
out["P2_values"] = {"(1-rH)/x^2": float(a), "(1-rS)/x": float(b)}
out["P2"] = bool(abs(a - 2) < 0.02 and abs(b - 6) < 0.06)

# P3 sign changes on the grid
grid = [mp.mpf(i) / 1000 for i in range(20, 3001)]
d = [r_H(s) - r_S(s) for s in grid]
changes = [i for i in range(1, len(d)) if (d[i - 1] > 0) != (d[i] > 0)]
out["P3_sign_changes"] = len(changes)
out["P3_change_brackets"] = [[float(grid[i - 1]), float(grid[i])] for i in changes][:10]
out["P3"] = len(changes) == 1
out["d_min_max"] = [float(min(d)), float(max(d))]
out["d_samples"] = {str(float(grid[i])): float(d[i]) for i in range(0, len(grid), 200)}

# P4 root and symmetry points
cands = {"1/sqrt15": 1 / mp.sqrt(15), "1/sqrt3": 1 / mp.sqrt(3), "1/sqrt5": 1 / mp.sqrt(5), "1": mp.mpf(1)}
if out["P3"]:
    i = changes[0]
    sstar = mp.findroot(lambda s: r_H(s) - r_S(s), (grid[i - 1], grid[i]), solver="bisect", tol=mp.mpf("1e-14"))
    out["s_star"] = mp.nstr(sstar, 16)
    out["r_at_s_star"] = mp.nstr(r_H(sstar), 16)
    dist = {k: float(abs(sstar - v)) for k, v in cands.items()}
    out["P4_distances"] = dist
    out["P4"] = min(dist.values()) < 1e-8
else:
    out["P4"] = None

# Mutants (must fail)
r1, r2 = rho(mp.exp(-2 * mp.pi * lo))
out["M1_two_classes_rH_lim"] = float(r1 / (r1 + r2))
out["M1_fails_P1"] = bool(abs(r1 / (r1 + r2) - mp.mpf(1) / 3) >= 1e-3)
r1, r2 = rho(xh)
m2 = (1 - r1 / (r1 + 2 * xh * r2)) / xh ** 2
out["M2_rate"] = float(m2)
out["M2_fails_P2"] = bool(abs(m2 - 2) >= 0.02)
tz = thetas(mp.exp(-2 * mp.pi * lo), mod=2, form="Z2")
out["M3_Z2_frac_lim"] = float(tz[0] / sum(tz))
out["M3_fails_P1"] = bool(abs(tz[0] / sum(tz) - mp.mpf(1) / 3) >= 1e-3)

out["seconds"] = round(time.time() - T0, 1)
here = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(here, "..", "results", "H167.json")
with open(path, "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=1)
print(json.dumps(out, indent=1))
