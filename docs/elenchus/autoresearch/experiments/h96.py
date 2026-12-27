#!/usr/bin/env python3
"""H96 (round 9). The LPS graph X^(5,13): Cayley graph of PGL_2(F_13) with the six generators
[[a0 + i a1, a2 + i a3], [-a2 + i a3, a0 - i a1]], i = 5 (i^2 = -1 mod 13), (a0..a3) = (1, +-2, 0, 0), (1, 0, +-2, 0), (1, 0, 0, +-2).
Statement: connected, 6-regular, bipartite, 2184 vertices, and every eigenvalue other than 6, -6 has |lambda| <= 2 sqrt 5.

Certificate (exact integers). w_0 = indicator of the identity, w_(t+1)(v) = sum over the six neighbours of w_t; W_2m = sum_v w_m(v)^2
is the number of closed walks of length 2m at the identity; the graph is vertex transitive, so trace(A^(2m)) = n W_2m. A connected
bipartite 6-regular graph has the eigenvalues 6 and -6 with multiplicity exactly one, so
   S_m := n W_2m - 2 * 6^(2m) = sum over the other eigenvalues of lambda^(2m) >= max lambda^(2m),
and S_m <= 20^m proves |lambda| <= 2 sqrt 5. m is tried in the fixed order 500, 2000, 6000 (one iteration, three checkpoints).
If none certifies, the script prints ok = false with "inconclusive": true (the statement is then neither proved nor refuted here).
Controls (perturbed statements that must be false):
  K1 bound 4 in place of 2 sqrt 5: refuted when S_m > (n - 2) 16^m (then some eigenvalue has lambda^2 > 16);
  K2 the same certificate for the circulant C_2184(+-1, +-2, +-3) (one trivial eigenvalue): refuted when
     n W_2m - 6^(2m) > (n - 1) 20^m at m = 500.
The floating-point second eigenvalue (numpy) is printed for information only, tier X. One JSON line."""
import sys
import time

from round5_lib import emit

T0 = time.time()
Q, I5 = 13, 5


def norm(M):
    for x in M:
        if x % Q:
            inv = pow(x, Q - 2, Q)
            return tuple(y * inv % Q for y in M)
    raise ValueError


def mul(A, B):
    return norm((A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3]))


def gen(a0, a1, a2, a3):
    return norm(((a0 + I5 * a1) % Q, (a2 + I5 * a3) % Q, (-a2 + I5 * a3) % Q, (a0 - I5 * a1) % Q))


QUADS = [(1, 2, 0, 0), (1, -2, 0, 0), (1, 0, 2, 0), (1, 0, -2, 0), (1, 0, 0, 2), (1, 0, 0, -2)]
GENS = [gen(*q) for q in QUADS]
E = norm((1, 0, 0, 1))
sym = all(any(mul(g, h) == E for h in GENS) for g in GENS) and len(set(GENS)) == 6 and all(sum(x * x for x in q) == 5 for q in QUADS)

index = {E: 0}
order = [E]
colour = [0]
nbr = []
k = 0
bip = True
while k < len(order):
    row = []
    for g in GENS:
        v = mul(order[k], g)
        if v not in index:
            index[v] = len(order)
            order.append(v)
            colour.append(1 - colour[k])
        elif colour[index[v]] == colour[k]:
            bip = False
        row.append(index[v])
    nbr.append(row)
    k += 1
n = len(order)
struct = sym and n == 2184 and bip and all(len(set(r)) == 6 for r in nbr)


def walks(adj, checkpoints, budget):
    w = [0] * len(adj)
    w[0] = 1
    out = {}
    for t in range(1, max(checkpoints) + 1):
        w = [sum(w[u] for u in r) for r in adj]
        if t in checkpoints:
            out[t] = sum(x * x for x in w)
            yield t, out[t]
        if time.time() - T0 > budget:
            return


cert_m = None
S = {}
k1 = {}
for m, W in walks(nbr, (500, 2000, 6000), 240):
    S[m] = n * W - 2 * 6 ** (2 * m)
    k1[m] = S[m] > (n - 2) * 16 ** m
    if S[m] <= 20 ** m:
        cert_m = m
        break
ok = struct and cert_m is not None

circ = [[(v + d) % n for d in (1, 2, 3, -1, -2, -3)] for v in range(n)]
Wc = dict(walks(circ, (500,), 280))[500]
k2_refuted = n * Wc - 6 ** 1000 > (n - 1) * 20 ** 500
controls = {"K1 bound 4": not any(k1.values()), "K2 circulant passes the certificate": not k2_refuted}
cf = sum(1 for v in controls.values() if not v)

lam2 = None
try:
    import numpy as np
    A = np.zeros((n, n))
    for v, r in enumerate(nbr):
        for u in r:
            A[v, u] += 1
    ev = np.sort(np.abs(np.linalg.eigvalsh(A)))
    lam2 = float(ev[-3])
except Exception as exc:        # numpy is optional; the certificate does not use it
    lam2 = "numpy unavailable: %s" % exc


def root_bound(s, m):
    """Display only: floating value of s^(1/2m)."""
    import math
    return math.exp(math.log(s) / (2 * m)) if s > 0 else None


detail = {"vertices": n, "generators (normalised matrices)": GENS, "closed under inverse, six distinct, norms 5": sym, "bipartite": bip,
          "checkpoints tried": sorted(S), "certified at m": cert_m, "inconclusive": struct and cert_m is None,
          "S_m^(1/2m) (display only; upper bound of the non-trivial eigenvalues)": {m: root_bound(S[m], m) for m in S},
          "2 sqrt 5 (display only)": 2 * 5 ** 0.5, "float second eigenvalue, tier X, information only": lam2,
          "K1 refuted at m (S_m > (n-2) 16^m)": k1, "K2 refuted (circulant, m = 500)": k2_refuted,
          "controls (True = perturbed statement still holds)": controls}
emit("H96", ok, "X^(5,13), closed walks of length 2m", len(S), cf, len(controls), T0, detail)
if not (struct and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
