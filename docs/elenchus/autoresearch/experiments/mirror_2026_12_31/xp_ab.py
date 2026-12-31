"""Expériences A et B (PREREG.md, sha256 175e1be0...). Palier X."""
import json, time
from mpmath import mp, mpf, exp, pi, sqrt, log, cos, sin, tan, findpoly, polyval

def qpoch_terms(x, a, m, N):  # prod_{n>=0} (1 - x^(a+m n)), a>0
    p = mpf(1)
    for n in range(N):
        e = a + m * n
        t = x ** e
        if t < mpf(10) ** (-(mp.dps + 20)):
            break
        p *= 1 - t
    return p

def jac(x, a, l, N=100000):  # (x^a, x^(l-a), x^l ; x^l)_inf
    return qpoch_terms(x, a, l, N) * qpoch_terms(x, l - a, l, N) * qpoch_terms(x, l, l, N)

def euler(x, k, N=100000):
    return qpoch_terms(x, k, k, N)

out = {}
t0 = time.time()
# ---------------- A ----------------
mp.dps = 400
phi = (1 + sqrt(5)) / 2
x1 = exp(-2 * pi)
R1 = x1 ** (mpf(1) / 5) * qpoch_terms(x1, 1, 5, 10**6) * qpoch_terms(x1, 4, 5, 10**6) / (qpoch_terms(x1, 2, 5, 10**6) * qpoch_terms(x1, 3, 5, 10**6))
ram = sqrt((5 + sqrt(5)) / 2) - phi
out["A0_diff"] = float(abs(R1 - ram)); out["A0"] = abs(R1 - ram) < mpf(10) ** -390
zs = R1 ** -5
out["zstar"] = str(+zs)[:30]
pz = findpoly(zs, 4, maxcoeff=10**12)
out["A1_poly"] = pz
out["A1"] = bool(pz) and abs(polyval(pz, zs)) < mpf(10) ** -380
out["A3"] = bool(zs > 100 * phi ** 5); out["zc"] = float(phi ** 5)
pz_mut = findpoly(zs + mpf(10) ** -60, 4, maxcoeff=10**12)
out["A_N2_fails"] = not pz_mut

mp.dps = 600
x1 = exp(-2 * pi)
P1 = euler(x1, 1) * euler(x1, 5) / euler(x1, 3) ** 2
pp = findpoly(P1, 16, maxcoeff=10**15)
out["A2_poly"] = pp
ok2 = False
if pp:
    mp.dps = 1000
    x1b = exp(-2 * pi)
    P1b = euler(x1b, 1) * euler(x1b, 5) / euler(x1b, 3) ** 2
    out["A2_residual_log10"] = float(log(abs(polyval(pp, P1b)) + mpf(10) ** -2000, 10))
    ok2 = abs(polyval(pp, P1b)) < mpf(10) ** -550
    mp.dps = 600
out["A2"] = ok2
out["P1"] = str(+P1)[:30]
pm = findpoly(P1 + mpf(10) ** -60, 16, maxcoeff=10**15)
out["A_N1_fails"] = not pm
out["A_seconds"] = round(time.time() - t0, 1)

# ---------------- B ----------------
cases = {
    "RR_l5": (5, 1, 2, mpf(1) / 5, lambda: 1 / ((1 + sqrt(5)) / 2)),
    "McL_l7": (7, 2, 1, mpf(-2) / 7, lambda: 2 * cos(pi / 7)),
    "GG_l8": (8, 1, 3, mpf(1) / 2, lambda: tan(pi / 8)),
}
pts = [80, 100, 120, 140, 160]

def F(case, inv_s):
    l, a, b, kap, _ = cases[case]
    s = mpf(1) / inv_s
    x = exp(-2 * pi * s)
    return x ** kap * jac(x, a, l) / jac(x, b, l)

def soft(inv_s):  # H168 soft: r_S - 1/3 = (2/3) b/a with b = eta^3(tau)/eta(3tau), a = theta0 + 2 theta1
    s = mpf(1) / inv_s; x = exp(-2 * pi * s)
    # a(q) = 1 + 6 sum (q^(3n+1)/(1-q^(3n+1)) - q^(3n+2)/(1-q^(3n+2)))
    A = mpf(1); n = 0
    while True:
        t1 = x ** (3 * n + 1); t2 = x ** (3 * n + 2)
        if t1 < mpf(10) ** (-(mp.dps + 20)): break
        A += 6 * (t1 / (1 - t1) - t2 / (1 - t2)); n += 1
    B = x ** (mpf(3) / 24 - mpf(3) / 24) * euler(x, 1) ** 3 / euler(x, 3)  # q-power: 3/24 - 3/24 = 0
    return mpf(2) / 3 * B / A

def rates(fun, L):
    vals = {}
    for dps in (120, 90):
        mp.dps = dps
        vals[dps] = [fun(p) for p in pts]
    mp.dps = 120
    prec_ok = all(abs(vals[120][i] - vals[90][i]) <= mpf(10) ** -40 * abs(vals[120][i]) for i in range(5))
    Lv = L() if callable(L) else L
    dev = [abs(v - Lv) for v in vals[120]]
    g = [-log(d) for d in dev]
    c = [(g[i + 1] - g[i]) / (pts[i + 1] - pts[i]) for i in range(4)]
    return dev, c, prec_ok

out["B"] = {}
for case, (l, a, b, kap, L) in cases.items():
    dev, c, pok = rates(lambda p, case=case: F(case, p), L)
    target = 2 * pi / l
    r = {
        "rates": [float(v) for v in c],
        "B0_pos": all(d > 0 for d in dev), "B0_prec": pok,
        "B0_const": float(max(c) - min(c)) < 1e-6,
        "B1": float(abs(c[-1] - target)) < 1e-6, "B1_err": float(abs(c[-1] - target)),
        "B2": float(dev[-1]) < 1e-5, "dev_last": float(dev[-1]),
        "mut_l+1_fails": not (float(abs(c[-1] - 2 * pi / (l + 1))) < 1e-6),
        "mut_l-1_fails": not (float(abs(c[-1] - 2 * pi / (l - 1))) < 1e-6),
    }
    if l == 7:
        mp.dps = 120
        r["mut_limit_fails"] = not (abs(F(case, 160) - 2 * cos(2 * pi / 7)) < mpf(10) ** -5)
    out["B"][case] = r
dev, c, pok = rates(soft, mpf(0))
out["B_P_soft"] = {"rates": [float(v) for v in c], "ok": float(abs(c[-1] - 2 * pi / 9)) < 1e-6, "prec": pok}
out["seconds_total"] = round(time.time() - t0, 1)
print(json.dumps(out, indent=1, default=str))
json.dump(out, open("results_ab.json", "w"), indent=1, default=str)
