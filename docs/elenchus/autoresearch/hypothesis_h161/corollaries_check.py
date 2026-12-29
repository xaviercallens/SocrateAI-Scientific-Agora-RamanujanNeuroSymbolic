#!/usr/bin/env python3
"""Exact checks of the corollaries listed in IMPLICATIONS.md (H161). Standard library, integers only.

Each corollary follows from PROOF.md by algebra; this script checks it as power series to x^(L-1), which proves
nothing by itself. The modular equation of degree 3 and the sign pattern are quoted statements, checked here on
the same range. Exit code 0 if every check holds and every altered statement is rejected."""
import json
import sys

L = 400          # coefficients in x = q^3
Q = 3 * L        # coefficients in q
FAIL, LOG = [], []


def check(name, ok):
    LOG.append((name, bool(ok)))
    if not ok:
        FAIL.append(name)


def times(s, r, per, e):
    """s * (x^r; x^per)_inf^e, truncated to len(s)."""
    s, n = s[:], len(s)
    for _ in range(abs(e)):
        for k in range(r, n, per):
            for i in (range(n - 1, k - 1, -1) if e > 0 else range(k, n)):
                s[i] += -s[i - k] if e > 0 else s[i - k]
    return s


def prod(n, per, exps, shift=0, c=1):
    s = [c] + [0] * (n - 1)
    for r, e in exps.items():
        s = times(s, r, per, e)
    return ([0] * shift + s)[:n]


def mul(a, b):
    n = len(a)
    o = [0] * n
    nb = [(k, v) for k, v in enumerate(b) if v]
    for i, v in enumerate(a):
        if v:
            for k, t in nb:
                if i + k >= n:
                    break
                o[i + k] += v * t
    return o


def add(a, b, c=1):
    return [p + c * q for p, q in zip(a, b)]


def sh(a, k):
    return ([0] * k + a)[:len(a)]


def j(d):
    """product of j_r^e, j_r = [r][15-r][15], as exponents of the brackets [1]..[15]."""
    out = {}
    for r, e in d.items():
        for i in (r, 15 - r, 15):
            out[i] = out.get(i, 0) + e
    return out


u = prod(Q, 5, {1: 1, 4: 1, 2: -1, 3: -1})
v = prod(Q, 5, {2: 1, 3: 1, 1: -1, 4: -1})
A = [u[i::3] for i in range(3)]
B = [v[i::3] for i in range(3)]
X = lambda d, shift=0, c=1: prod(L, 15, j(d), shift, c)  # noqa: E731
ONE = [1] + [0] * (L - 1)
ZERO = [0] * L
D = add(mul(A[1], B[0]), sh(mul(A[2], B[2]), 1), -1)

# 1. u * (1/u) = 1, by residue class of the exponent of q
check("C0a: A0 B0 + x (A1 B2 + A2 B1) = 1", add(mul(A[0], B[0]), sh(add(mul(A[1], B[2]), mul(A[2], B[1])), 1)) == ONE)
check("C0b: A0 B1 + A1 B0 + x A2 B2 = 0", add(add(mul(A[0], B[1]), mul(A[1], B[0])), sh(mul(A[2], B[2]), 1)) == ZERO)
check("C0c: A0 B2 + A1 B1 + A2 B0 = 0", add(add(mul(A[0], B[2]), mul(A[1], B[1])), mul(A[2], B[0])) == ZERO)
# 2. products of two components
check("C1: A2 B0 = D^2", mul(A[2], B[0]) == mul(D, D))
check("C1': A2 B0 = (j3 j6)^2 / j5^4", mul(A[2], B[0]) == X({3: 2, 6: 2, 5: -4}))
check("C2: A1 B2 = -x j1 j2 j4 j7 / j5^4", mul(A[1], B[2]) == X({1: 1, 2: 1, 4: 1, 7: 1, 5: -4}, 1, -1))
check("C3: A0 / A2 = (j7 - x j2) / j3", mul(A[0], X({3: 1})) == mul(A[2], add(X({7: 1}), X({2: 1}, 1), -1)))
check("C4: B1 / B0 = (j4 + x j1) / j6", mul(B[1], X({6: 1})) == mul(B[0], add(X({4: 1}), X({1: 1}, 1))))
check("C5: D = -(x^3;x^3)(x^15;x^15)/(x^5;x^5)^2",
      D == times(times(times([-1] + [0] * (L - 1), 3, 3, 1), 15, 15, 1), 5, 5, -2))
# 3. quoted: Ramanujan's modular equation of degree 3, (v - u^3)(1 + u v^3) = 3 u^2 v^2 with u = R(q), v = R(q^3);
#    in terms of the series u: (w - u^3)(1 + q^2 u w^3) = 3 q u^2 w^2, w = u(q^3)
w = [0] * Q
for i in range(L):
    w[3 * i] = u[i]
u2, w2 = mul(u, u), mul(w, w)
lhs = mul(add(w, mul(u2, u), -1), add([1] + [0] * (Q - 1), sh(mul(u, mul(w2, w)), 2)))
rhs = [3 * t for t in sh(mul(u2, w2), 1)]
check("Q1 (quoted): the modular equation of degree 3 between R(q) and R(q^3)", lhs == rhs)
# 4. quoted: the sign of the coefficient u_n depends on n modulo 5 (Andrews; Hirschhorn), so the sign of the n-th
#    coefficient of A_i depends on (3n + i) modulo 5
pat = {}
ok = True
for n in range(40, Q):
    if u[n]:
        s = 1 if u[n] > 0 else -1
        ok &= pat.setdefault(n % 5, s) == s
check("Q2 (quoted): sign of u_n periodic modulo 5 for 40 <= n < %d" % Q, ok and len(pat) == 5)
zeros = {i: [n for n in range(L) if A[i][n] == 0] for i in range(3)}
zerosB = {i: [n for n in range(L) if B[i][n] == 0] for i in range(3)}

CONTROLS = {
    "C1 with D instead of D^2": mul(A[2], B[0]) == D,
    "C2 with the other sign": mul(A[1], B[2]) == X({1: 1, 2: 1, 4: 1, 7: 1, 5: -4}, 1, 1),
    "C3 with + x j2": mul(A[0], X({3: 1})) == mul(A[2], add(X({7: 1}), X({2: 1}, 1))),
    "Q1 with 2 instead of 3": lhs == [2 * t for t in sh(mul(u2, w2), 1)],
}
for n, accepted in CONTROLS.items():
    check("control rejected: " + n, not accepted)
print(json.dumps({"ok": not FAIL, "checks": len(LOG), "controls": len(CONTROLS), "terms_in_x": L, "failed": FAIL,
                  "sign_of_u_n_by_n_mod_5": {str(k): pat[k] for k in sorted(pat)},
                  "zero_coefficients_of_A": zeros, "zero_coefficients_of_B": zerosB}))
if "-v" in sys.argv:
    for n, okk in LOG:
        print("ok  " if okk else "FAIL", n)
sys.exit(1 if FAIL else 0)
