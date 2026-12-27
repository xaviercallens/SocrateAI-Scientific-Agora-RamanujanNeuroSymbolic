#!/usr/bin/env python3
"""H68 (round 5): completeness of the crank tables of lost notebook p. 61 beyond n = 320.
lambda_n = coefficient of q^n in prod (1-q^k)/((1-xq^k)(1-q^k/x)), evaluated exactly
  at a primitive 8th root of unity, in Z[r]/(r^2 - 2), r = x + 1/x  (n <= 5000),
  at a primitive 6th root of unity: E(q^2) E(q^3)/E(q^6)                (n <= 10000),
  at a primitive cube root of unity: E(q)^2/E(q^3)                      (n <= 10000),
with E(q) = prod (1 - q^k). One process, one JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
from __future__ import annotations

import time

from round5_lib import emit, euler_series, kmul, sinv_newton

T0 = time.time()
N8 = 5000
N6 = 10000

L8 = {
    "0": [2, 8, 9, 10, 11, 15, 19, 21, 22, 25, 26, 27, 28, 30, 31, 34, 40, 42, 45, 46, 47, 50, 55, 57, 58,
          59, 62, 66, 70, 74, 75, 78, 79, 86, 94, 98, 106, 110, 122, 126, 130, 142, 154, 158, 170, 174, 206],
    "1": [14, 16, 18, 24, 32, 48, 56, 72, 82, 88, 90, 104, 114, 138, 146, 162, 178, 186, 194, 202, 210, 218,
          226, 234, 242, 250, 266],
    "-1": [4, 6, 12, 20, 36, 38, 44, 52, 54, 60, 68, 76, 92, 102, 118, 134, 150, 166, 182, 190, 214, 222,
           238, 254, 270, 286, 302],
    "r-1": [1, 7, 17, 23, 33, 39, 41, 49, 63, 71, 73, 81, 87, 89, 95, 105, 111, 119, 121, 127, 143, 159],
    "1-r": [3, 5, 13, 29, 35, 37, 43, 51, 53, 61, 67, 69, 77, 83, 85, 91, 93, 99, 107, 115, 123, 139, 155],
}
PAGE_M1_AS_WRITTEN = [n for n in L8["-1"] if n != 214]
L6 = {
    "1": [12, 18, 24, 30, 42, 54, 7, 31, 43, 49, 67, 73, 85, 10, 91, 97, 109, 5, 11, 29, 35, 41, 47, 53, 59, 71],
    "-1": [2, 20, 26, 32, 38, 56, 62, 68, 3, 9, 15, 21, 27, 39, 4, 16, 28, 40, 52, 64, 70, 130, 76, 94, 106, 118],
    "0": [1, 6, 13, 19, 25, 37, 55, 61, 8, 14, 44, 33, 22, 34, 46, 58, 82, 17, 23],
}
L3_ZERO = [14, 17]
VAL8 = {"0": (0, 0), "1": (1, 0), "-1": (-1, 0), "r-1": (-1, 1), "1-r": (1, -1)}


def crank_zeta8(n: int):
    """Coefficients (u, v) of lambda_m = u + v r, m <= n, via prod (1-q^k)(1 + r q^k + q^2k)/(1+q^4k)."""
    U = [1] + [0] * n
    V = [0] * (n + 1)
    for k in range(1, n + 1):
        k2 = 2 * k
        # new = old + r * old[.-k] + old[.-2k];  r*(u + v r) = 2v + u r
        nu = U[:k] + [U[j] + 2 * V[j - k] for j in range(k, min(k2, n + 1))] + \
            [U[j] + 2 * V[j - k] + U[j - k2] for j in range(k2, n + 1)]
        nv = V[:k] + [V[j] + U[j - k] for j in range(k, min(k2, n + 1))] + \
            [V[j] + U[j - k] + V[j - k2] for j in range(k2, n + 1)]
        U, V = nu, nv
    # divide by prod (1 + q^(4k)) = multiply by prod_{m odd} (1 - q^(4m))
    for m in range(1, n // 4 + 1, 2):
        s = 4 * m
        for j in range(n, s - 1, -1):
            U[j] -= U[j - s]
            V[j] -= V[j - s]
    # multiply by prod (1 - q^k)
    E = euler_series(n + 1)
    terms = [(e, c) for e, c in enumerate(E) if c]
    U2 = [0] * (n + 1)
    V2 = [0] * (n + 1)
    for e, c in terms:
        for j in range(e, n + 1):
            U2[j] += c * U[j - e]
            V2[j] += c * V[j - e]
    return U2, V2


def crank_zeta8_direct(n: int):
    """Independent method: E(q) divided by D(q) = prod (1 - r q^k + q^2k), by long division in Z[r]."""
    DU = [1] + [0] * n
    DV = [0] * (n + 1)
    for k in range(1, n + 1):
        for j in range(n, k - 1, -1):
            u = DU[j] - 2 * DV[j - k] + (DU[j - 2 * k] if j >= 2 * k else 0)
            v = DV[j] - DU[j - k] + (DV[j - 2 * k] if j >= 2 * k else 0)
            DU[j], DV[j] = u, v
    E = euler_series(n + 1)
    QU = [0] * (n + 1)
    QV = [0] * (n + 1)
    for m in range(n + 1):
        su, sv = E[m], 0
        for j in range(1, m + 1):
            # subtract D[j] * Q[m-j]
            a, b, c, d = DU[j], DV[j], QU[m - j], QV[m - j]
            su -= a * c + 2 * b * d
            sv -= a * d + b * c
        QU[m], QV[m] = su, sv
    return QU, QV


U, V = crank_zeta8(N8)
found8 = {name: [n for n in range(1, N8 + 1) if (U[n], V[n]) == val] for name, val in VAL8.items()}
ok8 = {name: found8[name] == sorted(L8[name]) for name in L8}
NCHK = 400
DU, DV = crank_zeta8_direct(NCHK)
indep8 = (DU == U[:NCHK + 1]) and (DV == V[:NCHK + 1])

E1 = euler_series(N6 + 1)


def dil(series: list[int], d: int, n: int) -> list[int]:
    r = [0] * n
    for i, c in enumerate(series):
        if c and i * d < n:
            r[i * d] = c
    return r


z6 = kmul(kmul(dil(E1, 2, N6 + 1), dil(E1, 3, N6 + 1), N6 + 1), sinv_newton(dil(E1, 6, N6 + 1), N6 + 1), N6 + 1)
z3 = kmul(kmul(E1, E1, N6 + 1), sinv_newton(dil(E1, 3, N6 + 1), N6 + 1), N6 + 1)
found6 = {"1": [n for n in range(1, N6 + 1) if z6[n] == 1],
          "-1": [n for n in range(1, N6 + 1) if z6[n] == -1],
          "0": [n for n in range(1, N6 + 1) if z6[n] == 0]}
ok6 = {name: found6[name] == sorted(L6[name]) for name in L6}
zeros3 = [n for n in range(1, N6 + 1) if z3[n] == 0]
ok3 = zeros3 == L3_ZERO

# consistency between the roots of unity: at x = zeta_8 the norm to Z of lambda_n is u^2 - 2 v^2
smallest_abs8 = min(abs(U[n] * U[n] - 2 * V[n] * V[n]) for n in range(303, N8 + 1))

controls = {
    "the list p061-03 as written on the page (without 214) is complete": found8["-1"] == sorted(PAGE_M1_AS_WRITTEN),
    "no n > 250 has value 1 or -1 at the 8th root": all(n <= 250 for n in found8["1"] + found8["-1"]),
    "the cube-root zeros are {14, 17, 21, 24}": zeros3 == [14, 17, 21, 24],
}
cf = sum(1 for v in controls.values() if not v)
ok = all(ok8.values()) and all(ok6.values()) and ok3 and indep8
detail = {
    "8th root, lists complete for 1 <= n <= 5000": ok8,
    "8th root, largest member of each computed list": {k: (max(v) if v else None) for k, v in found8.items()},
    "8th root, sizes": {k: len(v) for k, v in found8.items()},
    "8th root, independent long division agrees for n <= 400": indep8,
    "8th root, least |norm| of lambda_n for 303 <= n <= 5000": smallest_abs8,
    "6th root, lists complete for 1 <= n <= 10000": ok6,
    "6th root, largest member of each computed list": {k: (max(v) if v else None) for k, v in found6.items()},
    "6th root, least |lambda_n| for 131 <= n <= 10000": min(abs(z6[n]) for n in range(131, N6 + 1)),
    "cube root, zeros for 1 <= n <= 10000": zeros3,
    "cube root, least |lambda_n| for 18 <= n <= 10000": min(abs(z3[n]) for n in range(18, N6 + 1)),
    "differences (computed minus page), 8th root": {k: sorted(set(found8[k]) ^ set(L8[k])) for k in L8},
    "differences, 6th root": {k: sorted(set(found6[k]) ^ set(L6[k])) for k in L6},
    "controls_hold(should be false)": controls,
    "statements_tried": 5 + 3 + 1 + len(controls),
}
emit("H68", ok, f"8th root: 1 <= n <= {N8}; 6th and cube roots: 1 <= n <= {N6}", N8 + 2 * N6,
     cf, len(controls), T0, detail)
