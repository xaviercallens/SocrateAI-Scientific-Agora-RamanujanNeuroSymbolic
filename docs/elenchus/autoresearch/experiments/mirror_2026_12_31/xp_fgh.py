"""Expériences F, G, H (PREREG_FGH.md). Palier X."""
import json, math, time
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from mpmath import mp, mpf, exp as mexp, pi as mpi
from xp_c import A, D, Z, normalize, enumerate_norms
from xp_c2 import E6, E7
from xp_e import lll

def norms(G, C):
    V, N = enumerate_norms(normalize(G), C); return np.sort(N[N > 1e-12])

class Pair:
    def __init__(self, G, C=12.0):
        self.n = len(G); self.N1 = norms(G, C); self.N2 = norms(np.linalg.inv(G), C)
    def delta_ge1(self, s): return float(np.sum(np.exp(-math.pi * s * self.N1)) - np.sum(np.exp(-math.pi * s * self.N2)))
    def delta(self, s):
        return self.delta_ge1(s) if s >= 1 else -s ** (-self.n / 2) * self.delta_ge1(1 / s)
    def mellin(self, z, absval=False):
        f = (lambda t: abs(self.delta(math.exp(t))) * math.exp(z * t)) if absval else (lambda t: self.delta(math.exp(t)) * math.exp(z * t))
        tot = 0.0
        for a, b in ((-40, -3), (-3, 0), (0, 3), (3, 40)):
            tot += quad(f, a, b, epsabs=0, epsrel=1e-11, limit=400)[0]
        return tot

t0 = time.time(); out = {}
P3 = Pair(A(3))
# ---- F
scale = P3.mellin(0.75, absval=True)
F = {"M(3/4)": P3.mellin(0.75), "scale": scale}
F["F1"] = abs(F["M(3/4)"]) < 1e-9 * scale
Mz = {z: P3.mellin(z) for z in (0.1, 0.25, 0.5, 1, 1.5, 2, 3, 6)}
F["M"] = {str(k): v for k, v in Mz.items()}
F["F2"] = all(Mz[z] < 0 for z in (1, 1.5, 2, 3, 6)) and all(Mz[z] > 0 for z in (0.5, 0.25, 0.1))
a_ws = (3 / (4 * math.pi)) ** (1 / 3)
F["coulomb_fcc_minus_bcc"] = a_ws * 0.5 * Mz[0.5]
F["F3"] = abs(F["coulomb_fcc_minus_bcc"] - 5.56e-5) < 0.05e-5
P5, P7 = Pair(A(5), 10.0), Pair(E7(), 9.0)
F["A5_M(5/4)"] = P5.mellin(1.25); F["A5_scale"] = P5.mellin(1.25, True)
F["E7_M(7/4)"] = P7.mellin(1.75); F["E7_scale"] = P7.mellin(1.75, True)
F["F4"] = abs(F["A5_M(5/4)"]) < 1e-9 * F["A5_scale"] and abs(F["E7_M(7/4)"]) < 1e-9 * F["E7_scale"]
F["mut_z_half_fails"] = not (abs(Mz[0.5]) < 1e-9 * scale)
F["mut_z_one_fails"] = not (abs(Mz[1]) < 1e-9 * scale)
F["mut_A5_z34_fails"] = not (abs(P5.mellin(0.75)) < 1e-9 * P5.mellin(0.75, True))
out["F"] = F
# ---- G
def yuk(ka):
    k = ka / a_ws
    f = lambda t: P3.delta(math.exp(2 * t) / math.pi) * math.exp(-k * k / (4 * math.exp(2 * t))) * math.exp(t)
    tot = 0.0
    for a, b in ((-25, -2), (-2, 0.57), (0.57, 3), (3, 25)):
        tot += quad(f, a, b, epsabs=0, epsrel=1e-11, limit=400)[0]
    return a_ws * tot / math.sqrt(math.pi)
G = {}
direct = Pair(A(3), 40.0)
G["mirror_check"] = {str(s): abs(direct.delta_ge1(s) - P3.delta(s)) for s in (0.5, 0.7)}
G["temoin"] = all(v < 1e-10 for v in G["mirror_check"].values())
vals = {ka: yuk(ka) for ka in (0.2, 0.5, 0.9, 1.3, 2, 4)}
G["values"] = {str(k): v for k, v in vals.items()}
G["G1"] = all(vals[k] > 0 for k in (0.2, 0.5, 0.9)) and all(vals[k] < 0 for k in (1.3, 2, 4))
grid = np.geomspace(0.05, 8, 200); gv = [yuk(k) for k in grid]
ch = [i for i in range(199) if gv[i] * gv[i + 1] < 0]
G["sign_changes"] = len(ch); G["G2"] = len(ch) == 1
if len(ch) == 1:
    root = brentq(yuk, grid[ch[0]], grid[ch[0] + 1], xtol=1e-10); G["kappa_star_a"] = root
    G["G3"] = 1.00 <= root <= 1.15; G["mut_fails"] = not (root < 0.5)
else: G["G3"] = False
out["G"] = G
# ---- H
SG = np.geomspace(1.02, 40, 300)
def dtilde_signs(G0, C=9.5, reduce=False):
    Gn = normalize(G0)
    if reduce:
        L = np.linalg.cholesky(Gn); Bt = lll(L); Gn = Bt @ Bt.T
    N1 = norms(Gn, C); N2 = norms(np.linalg.inv(Gn), C)
    E1 = np.exp(-math.pi * np.outer(SG, N1)).sum(1); E2 = np.exp(-math.pi * np.outer(SG, N2)).sum(1)
    d = E1 - E2; det = np.abs(d) > 1e-9 * (E1 + E2)
    return d, det, N1, N2
def extra(G0, reduce=False):
    d, det, N1, N2 = dtilde_signs(G0, reduce=reduce)
    idx = np.where(det)[0]
    if len(idx) == 0: return 0, None, 0
    sg = np.sign(d[idx]); flips = [(idx[i], idx[i + 1]) for i in range(len(idx) - 1) if sg[i] != sg[i + 1]]
    conf = 0
    for i, j in flips:
        mp.dps = 50
        v = [sum(mexp(-mpi * mpf(float(SG[k])) * mpf(float(x))) for x in N1) - sum(mexp(-mpi * mpf(float(SG[k])) * mpf(float(x))) for x in N2) for k in (i, j)]
        conf += int(v[0] * v[1] < 0)
    return conf, (float(SG[flips[0][0]]), float(SG[flips[0][1]])) if flips else None, int(det.sum())
H = {}
named = {**{f"A{n}": A(n) for n in range(3, 11)}, **{f"D{n}": D(n) for n in range(5, 11)}, "E6": E6(), "E7": E7()}
H["named"] = {k: extra(G)[0] for k, G in named.items()}
H["H1"] = "tient" if sum(H["named"].values()) == 0 else "réfuté"
iso = {k: extra(G)[2] for k, G in {"Z3": Z(3), "Z4": Z(4), "D4": D(4)}.items()}
d3, det3, _, _ = dtilde_signs(A(3))
H["temoins"] = {"isoduaux_sans_signe": all(v == 0 for v in iso.values()), "A3_negatif_partout": bool(det3.all() and (d3 < 0).all())}
H["random"] = {}; examples = []
for n, seed in ((3, 103), (4, 104), (5, 105)):
    rng = np.random.default_rng(seed); cnt = 0
    for i in range(200):
        B = rng.normal(size=(n, n)); c, where, _ = extra(B.T @ B, reduce=True)
        if c:
            cnt += 1
            if len(examples) < 5: examples.append({"n": n, "seed": seed, "index": i, "between_s": where})
    H["random"][str(n)] = cnt
tot = sum(H["random"].values())
H["examples"] = examples; H["total_random"] = tot; H["fraction"] = tot / 600
H["H2"] = "tient" if tot >= 1 else "réfuté"
if not all(H["temoins"].values()): H["H1"] = H["H2"] = "rien n'est conclu"
out["H"] = H; out["seconds"] = round(time.time() - t0, 1)
json.dump(out, open("results_fgh.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps(out, indent=1, ensure_ascii=False))
