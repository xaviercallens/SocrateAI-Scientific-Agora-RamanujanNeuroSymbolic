"""Expérience D (PREREG_DE.md, sha256 54d49444...). Palier X."""
import json, math, time
import numpy as np
from xp_c import A, D, Z, normalize, enumerate_norms, theta, minimal, ball, S_LIST
C = 7.04
def rnd(n, seed):
    B = np.random.default_rng(seed).normal(size=(n, n)); return B.T @ B
base = {"A8": A(8), "A9": A(9), "A10": A(10), "D8": D(8), "D9": D(9), "D10": D(10), "R3": rnd(6, 3), "R4": rnd(8, 4)}
def analyse(G0):
    G = normalize(G0); Gd = normalize(np.linalg.inv(G))
    V, N = enumerate_norms(G, C); Vd, Nd = enumerate_norms(Gd, C)
    Dv = [math.log(theta(N, s)) - math.log(theta(Nd, s)) for s in S_LIST]
    m, k, tau = minimal(V, N, G); n = len(G)
    return {"n": n, "mu": max(abs(d) for d in Dv), "sigma": Dv[2], "kissing": k, "tau": tau,
            "density": ball(n) * (math.sqrt(m) / 2) ** n}
t0 = time.time(); res = {}
for k, G in base.items():
    res[k] = analyse(G); res[k + "*"] = analyse(np.linalg.inv(G))
z8 = analyse(Z(8)); secs = time.time() - t0
T = {"T1": z8["mu"] < 1e-9,
     "T2": all(abs(res[k]["mu"] - res[k + "*"]["mu"]) < 1e-9 for k in base),
     "T3": all(res[k]["kissing"] == v for k, v in {"A8": 72, "A9": 90, "A10": 110, "D8": 112, "D9": 144, "D10": 180}.items()),
     "T4": any(r["mu"] > 1e-6 for r in res.values())}
ok = all(T.values())
D1 = sum(int((r["tau"] > 0) == (r["mu"] > 1e-6)) for r in res.values())
swap = {k: (res[k]["tau"] > 0) != (res[k + "*"]["tau"] > 0) for k in base}; D2 = sum(swap.values())
signs, dens = [], []
for k, s_ in swap.items():
    if not s_: continue
    f, u = (k, k + "*") if res[k]["tau"] > 0 else (k + "*", k)
    signs.append(1 if res[f]["sigma"] > 0 else -1); dens.append(1 if res[f]["density"] > res[u]["density"] else -1)
same = lambda l: max(l.count(1), l.count(-1)) if l else 0
v1 = "tient" if D1 >= 14 else ("réfutée" if D1 <= 11 else "non concluant")
v2 = "tient" if D2 >= 7 else ("réfutée" if D2 <= 5 else "non concluant")
n3 = len(signs)
v3 = "sans objet" if n3 == 0 else (("confondu" if same(dens) == n3 else "tient") if same(signs) == n3 else ("réfutée" if same(signs) <= (2 * n3) // 3 else "non concluant"))
nc = "rien n'est conclu"
out = {"controls": T, "D1": {"score": D1, "of": 16, "verdict": v1 if ok else nc},
       "D2": {"score": D2, "of": 8, "per_pair": swap, "verdict": v2 if ok else nc},
       "D3": {"same_sign": same(signs), "of": n3, "density_same": same(dens), "verdict": v3 if ok else nc},
       "seconds": round(secs, 1), "table": {k: {a: (round(b, 6) if isinstance(b, float) else b) for a, b in r.items()} for k, r in res.items()}}
json.dump(out, open("results_d.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: out[k] for k in ("controls", "D1", "D2", "D3", "seconds")}, indent=1, ensure_ascii=False))
for k, r in res.items():
    print(f"{k:5s} mu={r['mu']:.3e} sigma={r['sigma']:+.3e} tau={r['tau']:.4f} kiss={r['kissing']:4d} dens={r['density']:.5f}")
