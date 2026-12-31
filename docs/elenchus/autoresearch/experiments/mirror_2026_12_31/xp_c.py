"""Expérience C (PREREG_C.md, sha256 d8e730b1...). Palier X."""
import json, math, time
import numpy as np

S_LIST = [1.25, 1.5, 2.0, 3.0, 4.0]
C_NORM = 10.5   # e^{-pi*1.25*10.5} ~ 1e-18: theta known to < 1e-15 relative

def cartan(edges, n):
    G = 2 * np.eye(n)
    for i, j in edges:
        G[i, j] = G[j, i] = -1
    return G

def A(n): return cartan([(i, i + 1) for i in range(n - 1)], n)
def D(n):
    B = np.zeros((n, n))
    for i in range(n - 1):
        B[i, i], B[i, i + 1] = 1, -1
    B[n - 1, n - 2], B[n - 1, n - 1] = 1, 1
    return B @ B.T
def E8():  # Bourbaki: chain 1-3-4-5-6-7-8, node 2 on node 4 (0-indexed)
    return cartan([(0, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (1, 3)], 8)
def Z(n): return np.eye(n)

def normalize(G):
    n = len(G)
    return G / np.linalg.det(G) ** (1.0 / n)

def enumerate_norms(G, C):
    """Fincke-Pohst: all integer x with x^T G x <= C. Returns (vectors, norms)."""
    n = len(G)
    R = np.linalg.cholesky(G).T  # G = R^T R, R upper
    q = np.zeros((n, n))
    for i in range(n):
        q[i, i] = R[i, i] ** 2
        for j in range(i + 1, n):
            q[i, j] = R[i, j] / R[i, i]
    out = []
    x = [0] * n
    def rec(i, rem):
        c = -sum(q[i, j] * x[j] for j in range(i + 1, n))
        r = math.sqrt(max(rem, 0) / q[i, i])
        for xi in range(math.ceil(c - r - 1e-12), math.floor(c + r + 1e-12) + 1):
            t = q[i, i] * (xi - c) ** 2
            if t <= rem + 1e-12:
                x[i] = xi
                if i == 0:
                    out.append(list(x))
                else:
                    rec(i - 1, rem - t)
        x[i] = 0
    rec(n - 1, C)
    V = np.array(out, dtype=float)
    N = np.einsum("ij,jk,ik->i", V, G, V)
    return V, N

def theta(N, s): return float(np.sum(np.exp(-math.pi * s * N)))

def minimal(V, N, G):
    nz = N > 1e-9
    m = N[nz].min()
    S = V[nz & (np.abs(N - m) < 1e-9)]
    k = len(S)
    diff = S[:, None, :] - S[None, :, :]
    dn = np.einsum("abi,ij,abj->ab", diff, G, diff)
    tri = int(np.sum(np.abs(dn - m) < 1e-9))
    tau = tri / (k * (k - 1))
    return m, k, tau

def ball(n): return math.pi ** (n / 2) / math.gamma(n / 2 + 1)

if __name__ == '__main__':
    LATS = {
        "Z2": Z(2), "A2": A(2), "Z3": Z(3), "A3": A(3), "A3*": np.linalg.inv(A(3)), "Z4": Z(4), "D4": D(4),
        "A4": A(4), "A4*": np.linalg.inv(A(4)), "A5": A(5), "A5*": np.linalg.inv(A(5)), "A6": A(6),
        "A6*": np.linalg.inv(A(6)), "D5": D(5), "D5*": np.linalg.inv(D(5)), "D6": D(6), "D6*": np.linalg.inv(D(6)),
        "E8": E8(),
    }
    t0 = time.time()
    res = {}
    for name, G0 in LATS.items():
        G = normalize(G0); Gd = normalize(np.linalg.inv(G))
        V, N = enumerate_norms(G, C_NORM); Vd, Nd = enumerate_norms(Gd, C_NORM)
        Dv = [math.log(theta(N, s)) - math.log(theta(Nd, s)) for s in S_LIST]
        Dself = [0.0 for s in S_LIST]  # mutant T4: dual replaced by the lattice itself
        m, k, tau = minimal(V, N, G)
        n = len(G)
        res[name] = {"n": n, "mu": max(abs(d) for d in Dv), "sigma": Dv[2], "D": Dv, "min_norm": m, "kissing": k,
                     "tau": tau, "density": ball(n) * (math.sqrt(m) / 2) ** n, "vectors": len(N),
                     "theta_s1_check": math.log(theta(N, 1.0)) - math.log(theta(Nd, 1.0))}
    secs = time.time() - t0

    # controls
    T1 = all(res[z]["mu"] < 1e-9 for z in ("Z2", "Z3", "Z4", "E8"))
    pairs = [("A3", "A3*"), ("A4", "A4*"), ("A5", "A5*"), ("A6", "A6*"), ("D5", "D5*"), ("D6", "D6*")]
    T2 = all(abs(res[a]["mu"] - res[b]["mu"]) < 1e-9 for a, b in pairs)
    expect_k = {"A2": 6, "A3": 12, "A3*": 8, "D4": 24, "A4": 20, "E8": 240, "Z2": 4, "Z3": 6, "Z4": 8}
    T3 = all(res[x]["kissing"] == v for x, v in expect_k.items())
    def agree(mu_key):
        sc = 0
        for x, r in res.items():
            frus = r["tau"] > 0
            imperfect = r[mu_key] > 1e-6
            sc += int(frus == imperfect)
        return sc
    C1 = agree("mu")
    for r in res.values(): r["mu_mut"] = 0.0
    C1_mut = agree("mu_mut")
    T4 = C1_mut != C1
    # C2
    signs, dens_signs, excluded = [], [], []
    for a, b in pairs:
        fa, fb = res[a]["tau"] > 0, res[b]["tau"] > 0
        if fa == fb:
            excluded.append((a, b)); continue
        f, u = (a, b) if fa else (b, a)
        signs.append(math.copysign(1, res[f]["sigma"]))
        dens_signs.append(1 if res[f]["density"] > res[u]["density"] else -1)
    def same(lst): return max(lst.count(1), lst.count(-1))
    C2 = same(signs); C2_dens = same(dens_signs)
    verdict_C1 = "tient" if C1 >= 16 else ("réfutée" if C1 <= 12 else "non concluant")
    verdict_C2 = "tient" if C2 == len(pairs) else ("réfutée" if C2 <= 4 else "non concluant")
    if verdict_C2 == "tient" and C2_dens == len(pairs):
        verdict_C2 = "confondu (la densité donne le même tri)"
    out = {"controls": {"T1": T1, "T2": T2, "T3": T3, "T4": T4, "C1_mutant_score": C1_mut},
           "C1": {"score": C1, "of": len(res), "verdict": verdict_C1},
           "C2": {"same_sign": C2, "of": len(signs), "signs": signs, "density_same": C2_dens,
                  "excluded": excluded, "verdict": verdict_C2},
           "seconds": round(secs, 1),
           "table": {x: {k: (round(v, 6) if isinstance(v, float) else v) for k, v in r.items() if k not in ("D", "mu_mut")}
                     for x, r in res.items()}}
    json.dump(out, open("results_c.json", "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("controls", "C1", "C2", "seconds")}, indent=1))
    print(f"{'réseau':6s} {'mu':>10s} {'sigma':>10s} {'tau':>7s} {'kiss':>5s} {'dens':>7s}")
    for x, r in res.items():
        print(f"{x:6s} {r['mu']:10.3e} {r['sigma']:10.3e} {r['tau']:7.4f} {r['kissing']:5d} {r['density']:7.4f}")
