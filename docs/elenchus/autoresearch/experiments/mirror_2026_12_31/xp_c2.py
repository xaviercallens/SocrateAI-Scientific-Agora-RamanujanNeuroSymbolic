"""Expérience C' (PREREG_C2.md, sha256 508a62f4...). Palier X."""
import json, math, time
import numpy as np
from xp_c import cartan, A, D, E8, Z, normalize, enumerate_norms, theta, minimal, ball, S_LIST, C_NORM

def E6(): return cartan([(0, 2), (2, 3), (3, 4), (4, 5), (1, 3)], 6)
def E7(): return cartan([(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (1, 3)], 7)
def rnd(seed):
    B = np.random.default_rng(seed).normal(size=(4, 4))
    return B.T @ B

if __name__ == '__main__':
    base = {"E6": E6(), "E7": E7(), "A7": A(7), "D7": D(7), "R1": rnd(1), "R2": rnd(2)}
    LATS = {}
    for k, G in base.items():
        LATS[k] = G; LATS[k + "*"] = np.linalg.inv(G)
    t0 = time.time()
    def analyse(G0):
        G = normalize(G0); Gd = normalize(np.linalg.inv(G))
        V, N = enumerate_norms(G, C_NORM); Vd, Nd = enumerate_norms(Gd, C_NORM)
        Dv = [math.log(theta(N, s)) - math.log(theta(Nd, s)) for s in S_LIST]
        m, k, tau = minimal(V, N, G); n = len(G)
        return {"n": n, "mu": max(abs(d) for d in Dv), "sigma": Dv[2], "min_norm": m, "kissing": k, "tau": tau,
                "density": ball(n) * (math.sqrt(m) / 2) ** n}
    res = {k: analyse(G) for k, G in LATS.items()}
    ctl = {"Z5": analyse(Z(5)), "E8": analyse(E8())}
    secs = time.time() - t0
    T1 = ctl["Z5"]["mu"] < 1e-9 and ctl["E8"]["mu"] < 1e-9
    T2 = all(abs(res[k]["mu"] - res[k + "*"]["mu"]) < 1e-9 for k in base)
    T3 = all(res[k]["kissing"] == v for k, v in {"E6": 72, "E7": 126, "A7": 56, "D7": 84}.items())
    ind = [res[k]["mu"] > 1e-6 for k in res]
    T4 = any(ind)
    C1 = sum(int((r["tau"] > 0) == (r["mu"] > 1e-6)) for r in res.values())
    swap = {k: (res[k]["tau"] > 0) != (res[k + "*"]["tau"] > 0) for k in base}
    S = sum(swap.values())
    signs, dens = [], []
    for k, ok in swap.items():
        if not ok: continue
        f, u = (k, k + "*") if res[k]["tau"] > 0 else (k + "*", k)
        signs.append(1 if res[f]["sigma"] > 0 else -1)
        dens.append(1 if res[f]["density"] > res[u]["density"] else -1)
    same = lambda l: max(l.count(1), l.count(-1)) if l else 0
    controls_ok = T1 and T2 and T3 and T4
    v1 = "tient" if C1 >= 11 else ("réfutée" if C1 <= 8 else "non concluant")
    vS = "tient" if S >= 5 else ("réfutée" if S <= 3 else "non concluant")
    nC2 = len(signs)
    if nC2 == 0: v2 = "sans objet"
    elif same(signs) == nC2: v2 = "confondu" if same(dens) == nC2 else "tient"
    elif same(signs) <= (2 * nC2) // 3: v2 = "réfutée"
    else: v2 = "non concluant"
    out = {"controls": {"T1": T1, "T2": T2, "T3": T3, "T4": T4, "all": controls_ok},
           "C1": {"score": C1, "of": 12, "verdict": v1 if controls_ok else "rien n'est conclu"},
           "S": {"score": S, "of": 6, "per_pair": swap, "verdict": vS if controls_ok else "rien n'est conclu"},
           "C2": {"same_sign": same(signs), "of": nC2, "density_same": same(dens), "verdict": v2 if controls_ok else "rien n'est conclu"},
           "seconds": round(secs, 1),
           "table": {k: {a: (round(b, 6) if isinstance(b, float) else b) for a, b in r.items()} for k, r in res.items()}}
    json.dump(out, open("results_c2.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps({k: out[k] for k in ("controls", "C1", "S", "C2", "seconds")}, indent=1, ensure_ascii=False))
    for k, r in res.items():
        print(f"{k:4s} mu={r['mu']:.3e} sigma={r['sigma']:+.3e} tau={r['tau']:.4f} kiss={r['kissing']:4d} dens={r['density']:.4f}")
