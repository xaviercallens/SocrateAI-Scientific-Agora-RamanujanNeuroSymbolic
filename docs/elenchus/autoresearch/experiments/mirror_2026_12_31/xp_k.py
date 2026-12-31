"""Expérience K (PREREG_K.md). Palier X."""
import json, math, time
import numpy as np
from mpmath import mp, mpf, exp as mexp, pi as mpi
from xp_c import A, normalize, enumerate_norms
from xp_e import lll
SG = np.geomspace(1.02, 40, 300)
def prep(G0, C=9.5):
    Gn = normalize(G0); L = np.linalg.cholesky(Gn); Bt = lll(L); Gn = Bt @ Bt.T
    f = lambda G: np.sort(enumerate_norms(G, C)[1])
    return len(Gn), f(Gn), f(normalize(np.linalg.inv(Gn)))
def th(N, s): return float(np.sum(np.exp(-math.pi * s * N)))
def analyse(G0):
    n, N1, N2 = prep(G0)
    J = float(np.sum((n / 2 - 2 * math.pi * N1) * np.exp(-math.pi * N1)))
    J2 = float(np.sum((n / 2 - 2 * math.pi * N2) * np.exp(-math.pi * N2)))
    P1, P2 = N1[N1 > 1e-12], N2[N2 > 1e-12]
    E1 = np.exp(-math.pi * np.outer(SG, P1)).sum(1); E2 = np.exp(-math.pi * np.outer(SG, P2)).sum(1)
    d = E1 - E2; idx = np.where(np.abs(d) > 1e-9 * (E1 + E2))[0]
    flips = 0
    if len(idx):
        sg = np.sign(d[idx])
        for i in range(len(idx) - 1):
            if sg[i] != sg[i + 1]:
                mp.dps = 50
                v = [sum(mexp(-mpi * mpf(float(SG[k])) * mpf(float(x))) for x in P1) - sum(mexp(-mpi * mpf(float(SG[k])) * mpf(float(x))) for x in P2) for k in (idx[i], idx[i + 1])]
                flips += int(v[0] * v[1] < 0)
    m1, m2 = P1[0], P2[0]
    if abs(m1 - m2) > 1e-9: hard = math.copysign(1, m2 - m1)
    else:
        k1, k2 = int(np.sum(P1 < m1 + 1e-9)), int(np.sum(P2 < m2 + 1e-9))
        hard = 0 if k1 == k2 else math.copysign(1, k1 - k2)
    return {"n": n, "J": J, "J_dual": J2, "hard": hard, "flips": flips, "N1": N1, "N2": N2}
t0 = time.time(); out = {}
# témoins
rng = np.random.default_rng(300); tj = []
for _ in range(5):
    B = rng.normal(size=(3, 3)); r = analyse(B.T @ B); h = 1e-4
    num = ((th(r["N1"], 1 + h) - th(r["N2"], 1 + h)) - (th(r["N1"], 1 - h) - th(r["N2"], 1 - h))) / (2 * h)
    tj.append({"J": r["J"], "num": num, "ok": abs(num - r["J"]) <= 1e-6 * abs(r["J"]) and abs(r["J"] + r["J_dual"]) < 1e-9})
a3 = analyse(A(3))
T = {"T_J": all(x["ok"] for x in tj), "T_J_detail": [{k: v for k, v in x.items()} for x in tj],
     "T_A3": (a3["hard"] != 0 and math.copysign(1, a3["J"]) == a3["hard"] and a3["flips"] == 0)}
out["temoins"] = T
# K1, K2, K4
per = {}; correct = mut = dbl = 0; errs = []
for n, seed in ((3, 203), (4, 204), (5, 205), (6, 206)):
    rng = np.random.default_rng(seed); c = 0
    for i in range(200):
        B = rng.normal(size=(n, n)); r = analyse(B.T @ B)
        has = r["flips"] >= 1; c += has; dbl += r["flips"] >= 2
        pred = None if r["hard"] == 0 else (math.copysign(1, r["J"]) != r["hard"])
        ok = pred is not None and pred == has; correct += ok
        mut += (pred is not None and (not pred) == has)
        if not ok and len(errs) < 8: errs.append({"n": n, "i": i, "flips": r["flips"], "pred": pred})
    per[str(n)] = int(c)
out["K1"] = {"correct": int(correct), "of": 800, "verdict": "tient" if correct >= 760 else ("réfutée" if correct < 680 else "non concluant"), "errors_sample": errs}
out["mutant_accuracy"] = mut / 800; out["mutant_fails"] = mut / 800 < 0.5
out["K2"] = {"count_per_dim": per, "verdict": "tient" if per["5"] > per["3"] and per["6"] > per["3"] else "réfutée"}
out["K4"] = {"double": int(dbl), "verdict": "tient" if dbl < 8 else "réfutée"}
# K3
fam = {}
for k in range(1, 41):
    t = round(1 + 0.05 * k, 2); r = analyse(np.diag([t * t, t * t, t ** -4]))
    if r["flips"]: fam[str(t)] = r["flips"]
out["K3"] = {"t_with_second_equilibrium": fam, "verdict": "tient" if fam else "réfutée"}
if not (T["T_J"] and T["T_A3"] and out["mutant_fails"]):
    for k in ("K1", "K2", "K3", "K4"): out[k]["verdict"] = "rien n'est conclu"
out["seconds"] = round(time.time() - t0, 1)
json.dump(out, open("results_k.json", "w"), indent=1, ensure_ascii=False, default=float)
print(json.dumps(out, indent=1, ensure_ascii=False, default=float))
