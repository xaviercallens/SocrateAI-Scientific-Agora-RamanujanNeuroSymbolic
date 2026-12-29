#!/usr/bin/env python3
"""H161 (round 13, frozen after the run of H154 and H155). The six closed forms of the 3-dissections of u and 1/u
and the Cramer determinant, on data not used to find them (coefficients 2000 to 2999 of each component), with u
computed by a different method: H(q)/G(q) from the Rogers-Ramanujan sums, and each closed form built from its
factors by r13_common.poch (not by rama_search or rama_v3). Exact. One JSON line."""
import time

from r13_common import poch, v
from round5_lib import emit

T0 = time.time()
M = 9000
K = M // 3
P = 15


def rr_sum(shift: int, n: int) -> list[int]:
    """sum_k q^(k^2 + shift k) / (q;q)_k modulo q^n (shift 0: G, shift 1: H), term by term."""
    out = [0] * n
    term = [1] + [0] * (n - 1)
    k = 0
    while True:
        for i in range(n):
            out[i] += term[i]
        k += 1
        step = 2 * k - 1 + shift            # q^(k^2 + s k) / q^((k-1)^2 + s (k-1))
        if k * k + shift * k >= n:
            break
        new = [0] * n
        for i in range(n - step):
            new[i + step] = term[i]
        for i in range(k, n):               # divide by (1 - q^k)
            new[i] += new[i - k]
        term = new
    return out


def form(num: list[int], den: list[int], c: int = 1, shift: int = 0, n: int = K) -> list[int]:
    """c x^shift prod_(r in num) (x^r; x^15) / prod_(r in den) (x^r; x^15), residues with multiplicity."""
    s = poch([(1, r, P, 1) for r in num] + [(1, r, P, -1) for r in den], n)
    return [0] * shift + [c * x for x in s[:n - shift]]


def add(a: list[int], b: list[int]) -> list[int]:
    return [x + y for x, y in zip(a, b)]


DEN_A = [1, 4, 5, 5, 6, 9, 10, 10, 11, 14]
DEN_B = [2, 3, 5, 5, 7, 8, 10, 10, 12, 13]
A1 = form([2, 2, 3, 7, 7, 8, 8, 12, 13, 13], DEN_A, -1)
A2 = form([2, 3, 3, 3, 7, 8, 12, 12, 12, 13], DEN_A)
# A0 = -A1 t3/t2 - x (2^2 3^2 7 8 12^2 13^2)/DEN_A  (H154: first term s r=1 * t3[15]/t2[15] with coefficient -1)
A0_first = form([2, 3, 3, 7, 7, 8, 8, 12, 12, 13], DEN_A)
A0_second = form([2, 2, 3, 3, 7, 8, 12, 12, 13, 13], DEN_A, -1, 1)
A0 = add(A0_first, A0_second)
B0 = form([1, 4, 6, 6, 6, 9, 9, 9, 11, 14], DEN_B)
B2 = form([1, 1, 4, 4, 6, 9, 11, 11, 14, 14], DEN_B, 1, 1)
# B1 = B0 t2/t3 + x (1 6 9 14)/(5 7 8 10)
B1_first = form([1, 2, 4, 6, 6, 6, 9, 9, 9, 11, 13, 14], DEN_B + [3, 12])
B1_second = form([1, 6, 9, 14], [5, 7, 8, 10], 1, 1)
B1 = add(B1_first, B1_second)
D = form([3, 6, 9, 12], [5, 5, 10, 10], -1)

G = rr_sum(0, M)
H = rr_sum(1, M)
u = v.mul(H, v.inverse(G, M), M)
iu = v.mul(G, v.inverse(H, M), M)
got = {"A0": u[0::3], "A1": u[1::3], "A2": u[2::3], "B0": iu[0::3], "B1": iu[1::3], "B2": iu[2::3]}
want = {"A0": A0, "A1": A1, "A2": A2, "B0": B0, "B1": B1, "B2": B2}
eq = {k: got[k][:K] == want[k] for k in want}
dcalc = [p - q for p, q in zip(v.mul(got["A1"], got["B0"], K), [0] + v.mul(got["A2"], got["B2"], K)[:K - 1])]
eq["D"] = dcalc == D
ok = all(eq.values())
k1 = got["A0"][:K] == add(A0_first, [-x for x in A0_second])
k2 = got["B1"][:K] == add(B1_first, form([1, 6, 9, 14], [5, 7, 8, 10], 1, 2))
k3 = dcalc == form([3, 6, 9, 12], [5, 5, 10], -1)
controls = {"K1 A0 with the sign of its second term changed agrees": k1,
            "K2 B1 with its second term at x^2 instead of x agrees": k2,
            "K3 D with (x^10;x^15)^2 replaced by (x^10;x^15) agrees": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"equal to x^2999": eq, "u from H/G equals 1/(1/u)": v.mul(u, iu, M)[:5] == [1, 0, 0, 0, 0],
          "controls": controls}
emit("H161", ok, f"u = H/G to q^{M - 1}; components to x^{K - 1}", 7, cf, 3, T0, detail)
raise SystemExit(1 if cf != 3 else (0 if ok else 2))
