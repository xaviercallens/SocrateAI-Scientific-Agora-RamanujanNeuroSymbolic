"""Expérience E (PREREG_DE.md, sha256 54d49444...). Palier X."""
import itertools, json, math, time
import numpy as np
from scipy.optimize import minimize
from xp_c import A, D, normalize, enumerate_norms, minimal

def lll(B, delta=0.75):
    B = B.copy().astype(float); n = len(B)
    def gso():
        Q = np.zeros_like(B); mu = np.zeros((n, n))
        for i in range(n):
            Q[i] = B[i]
            for j in range(i):
                mu[i, j] = B[i] @ Q[j] / (Q[j] @ Q[j]); Q[i] -= mu[i, j] * Q[j]
        return Q, mu
    k = 1; Q, mu = gso(); it = 0
    while k < n and it < 500:
        it += 1
        for j in range(k - 1, -1, -1):
            r = round(mu[k, j])
            if r:
                B[k] -= r * B[j]; Q, mu = gso()
        if Q[k] @ Q[k] >= (delta - mu[k, k - 1] ** 2) * (Q[k - 1] @ Q[k - 1]):
            k += 1
        else:
            B[[k, k - 1]] = B[[k - 1, k]]; Q, mu = gso(); k = max(k - 1, 1)
    return B

GRID = {}
def grid(n):
    if n not in GRID:
        K = {2: 8, 3: 6, 4: 5}[n]
        GRID[n] = np.array(list(itertools.product(range(-K, K + 1), repeat=n)), dtype=float)
    return GRID[n]

def gram_from_basis(B):
    G = B @ B.T
    return G / np.linalg.det(G) ** (1.0 / len(G))

def theta_fast(B, s):
    G = gram_from_basis(lll(B)); X = grid(len(G))
    return float(np.sum(np.exp(-math.pi * s * np.einsum("ij,jk,ik->i", X, G, X))))

def theta_exact(G, s):
    G = normalize(G); C = 13 * math.log(10) / (math.pi * s)
    V, N = enumerate_norms(G, C)
    return float(np.sum(np.exp(-math.pi * s * N))), (V, N, G)

def basis_from_params(p, n):
    R = np.zeros((n, n)); idx = 0
    for i in range(n):
        for j in range(i, n):
            R[i, j] = math.exp(p[idx]) if i == j else p[idx]; idx += 1
    return R

def search(n, s, ref_theta, n_rand, n_desc, seed):
    rng = np.random.default_rng(seed)
    best = (float("inf"), None); beaten = []
    def consider(B):
        nonlocal best
        t = theta_fast(B, s)
        if t < ref_theta + 1e-6:
            te, _ = theta_exact(B @ B.T, s)
            if te < ref_theta - 1e-10: beaten.append(te)
            t = te
        if t < best[0]: best = (t, B.copy())
    for _ in range(n_rand):
        consider(rng.normal(size=(n, n)))
    for _ in range(n_desc):
        p0 = rng.normal(scale=0.5, size=n * (n + 1) // 2)
        r = minimize(lambda p: theta_fast(basis_from_params(p, n), s), p0, method="Nelder-Mead",
                     options={"xatol": 1e-10, "fatol": 1e-13, "maxiter": 4000, "maxfev": 4000})
        consider(basis_from_params(r.x, n))
    te, (V, N, G) = theta_exact(best[1] @ best[1].T, s)
    m, k, tau = minimal(V, N, G)
    return {"best_theta": te, "gap_to_ref": te - ref_theta, "kissing": k, "beaten": beaten}

if __name__ == '__main__':
    t0 = time.time(); out = {}
    refs = {2: {"A2": A(2)}, 3: {"CFC": A(3), "CC": np.linalg.inv(A(3))}, 4: {"D4": D(4)}}
    budget = {2: (2000, 40), 3: (2000, 40), 4: (500, 20)}
    # E2: bascule
    th = lambda G, s: theta_exact(G, s)[0]
    E2 = {str(s): th(A(3), s) - th(np.linalg.inv(A(3)), s) for s in (0.25, 0.5, 0.9, 1.0, 1.1, 1.5, 2.0, 4.0)}
    out["E2_diff_CFC_minus_CC"] = E2
    out["E2"] = all(E2[str(s)] < 0 for s in (1.1, 1.5, 2.0, 4.0)) and all(E2[str(s)] > 0 for s in (0.9, 0.5, 0.25)) and abs(E2["1.0"]) < 1e-12
    out["E_N1_fails"] = not (E2["1.0"] < -1e-9)
    def theta_raw(G, s):
        V, N = enumerate_norms(G, 13 * math.log(10) / (math.pi * s) / min(1.0, np.linalg.eigvalsh(G).min()) + 5)
        return float(np.sum(np.exp(-math.pi * s * N)))
    raw = theta_raw(A(3), 1.0) - theta_raw(np.linalg.inv(A(3)), 1.0)
    out["E_N2_raw_diff_s1"] = raw; out["E_N2_fails"] = not (abs(raw) < 1e-6)
    # searches
    out["search"] = {}
    for n in (2, 3, 4):
        nr, nd = budget[n]
        for s in (2.0, 0.5):
            if n == 3: name, G = ("CFC", A(3)) if s > 1 else ("CC", np.linalg.inv(A(3)))
            else: name, G = next(iter(refs[n].items()))
            ref = th(G, s)
            r = search(n, s, ref, nr, nd, 10 + n); r["ref"] = name; r["ref_theta"] = ref
            out["search"][f"n{n}_s{s}"] = r
    S = out["search"]
    ok = lambda k: (not S[k]["beaten"]) and abs(S[k]["gap_to_ref"]) < 1e-8
    out["temoin_positif_A2"] = ok("n2_s2.0")
    out["E1"] = ok("n3_s2.0") and ok("n3_s0.5")
    out["E3"] = ok("n2_s2.0") and ok("n2_s0.5") and ok("n4_s2.0") and ok("n4_s0.5")
    out["kissing_pattern"] = {k: v["kissing"] for k, v in S.items()}
    any_beaten = any(v["beaten"] for v in S.values())
    out["E4"] = "réfuté" if any_beaten else ("tient" if (out["E1"] and out["E2"] and out["E3"]) else "non concluant")
    if not out["temoin_positif_A2"]: out["E4"] = "rien n'est conclu (témoin A2)"
    out["seconds"] = round(time.time() - t0, 1)
    json.dump(out, open("results_e.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(out, indent=1, ensure_ascii=False))
