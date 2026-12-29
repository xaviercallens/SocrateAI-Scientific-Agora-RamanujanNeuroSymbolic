"""H168: rates at which the hard (hard hexagons) and soft (A2 Gaussian) sublattice fractions reach 1/3.

Statement: docs/elenchus/autoresearch/hypotheses/H168.md (fixed before this script was first run).
Run: python h168_rates.py  (needs mpmath). Writes ../results/H168.json.
"""
import json, os, time
import mpmath as mp

T0 = time.time()

def f(a, x):
    return mp.qp(x ** a, x ** 5) * mp.qp(x ** (5 - a), x ** 5) * mp.qp(x ** 5, x ** 5)

def r_H(s):
    x = mp.exp(-2 * mp.pi * s)
    Q3 = mp.qp(x ** 3, x ** 3)
    f1, f2, f19 = f(1, x), f(2, x), f(1, x ** 9)
    r1 = f1 * (f2 + x ** 2 * f19) / Q3 ** 2
    r2 = x ** 2 * f1 * f19 / Q3 ** 2
    return r1 / (r1 + 2 * r2)

def r_S(s):
    q = mp.exp(-2 * mp.pi * s)
    N = int(mp.ceil((mp.mp.dps + 10) * mp.log(10) / (-mp.log(q)))) + 2
    M = int(mp.sqrt(4 * N / 3)) + 2
    t = [mp.mpf(0)] * 3
    for m in range(-M, M + 1):
        for n in range(-M, M + 1):
            e = m * m - m * n + n * n
            if e <= N:
                t[(-(m + n)) % 3] += q ** e
    return t[0] / (t[0] + 2 * t[1])

inv = [80, 100, 120, 140, 160]

def values(dps):
    mp.mp.dps = dps
    third = mp.mpf(1) / 3
    return [(r_H(mp.mpf(1) / k) - third, r_S(mp.mpf(1) / k) - third) for k in inv]

hi = values(120)
lo = values(90)
mp.mp.dps = 120
out = {"statement": "H168", "inv_s": inv}
prec_ok = all(abs(a - b) <= abs(a) * mp.mpf("1e-40") for (a, _), (b, _) in zip(hi, lo)) and \
          all(abs(a - b) <= abs(a) * mp.mpf("1e-40") for (_, a), (_, b) in zip(hi, lo))
pos = all(h > 0 and s > 0 for h, s in hi)
out["values_rH_minus_third"] = [mp.nstr(h, 12) for h, _ in hi]
out["values_rS_minus_third"] = [mp.nstr(s, 12) for _, s in hi]

def rates(vals):
    g = [-mp.log(v) for v in vals]
    return [(g[i + 1] - g[i]) / (inv[i + 1] - inv[i]) for i in range(len(inv) - 1)]

cH = rates([h for h, _ in hi]); cS = rates([s for _, s in hi])
out["local_rates_hard"] = [mp.nstr(c, 12) for c in cH]
out["local_rates_soft"] = [mp.nstr(c, 12) for c in cS]

def monotone(c):
    d = [c[i + 1] - c[i] for i in range(len(c) - 1)]
    return all(x >= -mp.mpf("1e-6") for x in d) or all(x <= mp.mpf("1e-6") for x in d)

out["Q0"] = bool(prec_ok and pos and monotone(cH) and monotone(cS))
out["Q0_parts"] = {"precision": bool(prec_ok), "positive": bool(pos), "monotone_hard": bool(monotone(cH)), "monotone_soft": bool(monotone(cS))}
c_H, c_S = cH[-1], cS[-1]
ratio = c_S / c_H
out["c_H"] = mp.nstr(c_H, 12); out["c_S"] = mp.nstr(c_S, 12); out["ratio"] = mp.nstr(ratio, 12)
out["2pi/45"] = mp.nstr(2 * mp.pi / 45, 12); out["2pi/9"] = mp.nstr(2 * mp.pi / 9, 12)
out["Q1"] = bool(abs(c_H - 2 * mp.pi / 45) < mp.mpf("1e-3"))
out["Q2"] = bool(abs(c_S - 2 * mp.pi / 9) < mp.mpf("1e-3"))
out["Q3"] = bool(abs(ratio - 5) < mp.mpf("0.01"))
out["N1_ratio3_holds"] = bool(abs(ratio - 3) < mp.mpf("0.01"))
out["N2_ratio9_holds"] = bool(abs(ratio - 9) < mp.mpf("0.01"))
out["N3_rate_2pi15_holds"] = bool(abs(c_H - 2 * mp.pi / 15) < mp.mpf("1e-3"))
out["seconds"] = round(time.time() - T0, 1)
here = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(here, "..", "results", "H168.json"), "w", encoding="utf-8") as fh:
    json.dump(out, fh, indent=1)
print(json.dumps(out, indent=1))
