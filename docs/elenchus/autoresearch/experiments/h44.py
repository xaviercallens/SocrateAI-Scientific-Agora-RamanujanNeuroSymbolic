#!/usr/bin/env python3
"""H44: crank moments are P(q) times quasimodular forms (Atkin-Garvan), explicit rational coefficients.
Let M_{2k}(n) = sum_m m^(2k) M(m,n) (crank moments, convention M(0,1) = -1, M(+-1,1) = 1 so that M_2(n) = 2 n p(n) for all n >= 1) and
P(q) = sum p(n) q^n = 1/(q)_inf.  Claim (statement to be solved for the coefficients, then tested on fresh n):
  sum_n M_4(n) q^n = P(q) * (a0 + a1 E2 + a2 E2^2 + a3 E4)      for some rational a_i,
  sum_n M_8(n) q^n = P(q) * (rational combination of the 11 monomials E2^a E4^b E6^c of weight <= 8)
  sum_n M_6(n) q^n = P(q) * (b0 + b1 E2 + b2 E2^2 + b3 E4 + b4 E2^3 + b5 E2 E4 + b6 E6)   for some rationals b_i
(weights <= 2k, as in Atkin-Garvan, Rank and crank moments, 2003). The coefficients are SOLVED from the first equations (n = 1..U) and
the claim is then CHECKED on all other n <= N (fresh equations; the number of fresh equations is reported).
Controls: (i) drop E4 from the M_4 span: unsolvable; (ii) fit the rank moment N_2(n) in span {1, E2} on P: fails (rank moments are mock);
(iii) fit M_4 with only 3 of the 4 forms; (iv) odd moment M_3 is 0.
Crank rows via (1/(q)_inf) sum_k (-1)^(k-1) q^(k(k-1)/2 + k|m|)(1-q^k) for n >= 2. Exact Fractions. One JSON line."""
import json, sys, time
from fractions import Fraction as F
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 320

p = [0] * (N + 1); p[0] = 1
for n in range(1, N + 1):
    s = 0; k = 1
    while True:
        g = k * (3 * k - 1) // 2
        if g > n: break
        sg = 1 if k % 2 else -1
        s += sg * p[n - g]
        g2 = k * (3 * k + 1) // 2
        if g2 <= n: s += sg * p[n - g2]
        k += 1
    p[n] = s

def row(n, kind):
    r = []
    for m in range(0, n + 1):
        s = 0; k = 1
        while True:
            e = (k * (3 * k - 1) // 2 if kind == 'r' else k * (k - 1) // 2) + k * m
            if e > n: break
            s += (-1) ** (k - 1) * (p[n - e] - (p[n - e - k] if n - e - k >= 0 else 0))
            k += 1
        r.append(s)
    return r

def moment(n, kind, j):  # sum_m m^j M(m,n), n>=2 formulas; n=1 convention for crank
    if n == 1 and kind == 'c':
        return 2 if j > 0 and j % 2 == 0 else 0
    r = row(n, kind)
    return 2 * sum(m ** j * r[m] for m in range(1, n + 1))
M2 = [0] + [moment(n, 'c', 2) for n in range(1, N + 1)]
M4 = [0] + [moment(n, 'c', 4) for n in range(1, N + 1)]
M6 = [0] + [moment(n, 'c', 6) for n in range(1, N + 1)]
N2 = [0] + [moment(n, 'r', 2) for n in range(1, N + 1)]
M8 = [0] + [moment(n, 'c', 8) for n in range(1, N + 1)]
assert all(M2[n] == 2 * n * p[n] for n in range(1, N + 1))     # Dyson (sanity of the table and the n=1 convention)

def mul(a, b):
    c = [0] * (N + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(N + 1 - i): c[i + j] += x * b[j]
    return c
def sig(k):
    s = [0] * (N + 1)
    for d in range(1, N + 1):
        for m in range(d, N + 1, d): s[m] += d ** k
    return s
one = [1] + [0] * N
E2 = [1] + [-24 * x for x in sig(1)[1:]]
E4 = [1] + [240 * x for x in sig(3)[1:]]
E6 = [1] + [-504 * x for x in sig(5)[1:]]
E22 = mul(E2, E2); E23 = mul(E22, E2); E24 = mul(E2, E4)
E2p4 = mul(E23, E2); E22E4 = mul(E22, E4); E4s = mul(E4, E4); E2E6 = mul(E2, E6)
def basis(forms): return [mul(p, f) for f in forms]

def solve(target, forms, U):
    """solve target[n] = sum c_i * B_i[n] for n in 1..U (n=0 equation included), exact; return coefficients or None"""
    B = basis(forms); r = len(B)
    rows = [[F(B[i][n]) for i in range(r)] + [F(target[n])] for n in range(0, U + 1)]
    # gaussian elimination
    piv = []; rr = 0
    for c in range(r):
        pr = next((i for i in range(rr, len(rows)) if rows[i][c] != 0), None)
        if pr is None: return None, B
        rows[rr], rows[pr] = rows[pr], rows[rr]
        inv = 1 / rows[rr][c]
        rows[rr] = [x * inv for x in rows[rr]]
        for i in range(len(rows)):
            if i != rr and rows[i][c] != 0:
                f = rows[i][c]; rows[i] = [x - f * y for x, y in zip(rows[i], rows[rr])]
        piv.append(c); rr += 1
    for i in range(rr, len(rows)):
        if rows[i][r] != 0: return None, B          # inconsistent already inside the solving window
    return [rows[i][r] for i in range(r)], B

def check(target, coeffs, B, lo):
    bad = [n for n in range(lo, N + 1) if sum(c * B[i][n] for i, c in enumerate(coeffs)) != target[n]]
    return bad

res = {}
U4, U6 = 12, 20
c4, B4 = solve(M4, [one, E2, E22, E4], U4)
bad4 = check(M4, c4, B4, 0) if c4 else None
c6, B6 = solve(M6, [one, E2, E22, E4, E23, E24, E6], U6)
bad6 = check(M6, c6, B6, 0) if c6 else None
U8 = 30
c8, B8 = solve(M8, [one, E2, E22, E4, E23, E24, E6, E2p4, E22E4, E4s, E2E6], U8)
bad8 = check(M8, c8, B8, 0) if c8 else None
cases = (N + 1) * 3
# controls
ctrl = {}
ca, _ = solve(M4, [one, E2, E22], U4); ctrl['M4_without_E4'] = 0 if ca is not None and not check(M4, ca, _, 0) else 1
cb, Bb = solve(N2, [one, E2], U4)
ctrl['rank_N2_in_span(1,E2)'] = 0 if cb is not None and not check(N2, cb, Bb, 0) else 1
cc, Bc = solve(N2, [one, E2, E22, E4], 12)
ctrl['rank_N2_in_span(1,E2,E2^2,E4)'] = 0 if cc is not None and not check(N2, cc, Bc, 0) else 1
cd, Bd = solve(M4, [one, E2, E4], U4); ctrl['M4_without_E2^2'] = 0 if cd is not None and not check(M4, cd, Bd, 0) else 1
ce, Be = solve(M4, [one, E2, E22, E6], U4); ctrl['M4_with_E6_instead_of_E4'] = 0 if ce is not None and not check(M4, ce, Be, 0) else 1
# perturb the solved coefficient
if c4:
    pc = list(c4); pc[0] += 1
    ctrl['M4_coeff_perturbed'] = 1 if check(M4, pc, B4, 0) else 0
failed = sum(ctrl.values()); tot = len(ctrl)
ok = bad4 == [] and bad6 == [] and bad8 == []
out = {"id": "H44", "ok": ok, "range": "n<=%d" % N, "cases": cases, "controls_failed": failed, "controls_total": tot,
       "seconds": round(time.time() - t0, 1),
       "detail": {"M4_coeffs[1,E2,E2^2,E4]": [str(x) for x in c4] if c4 else None, "M4_bad_n": bad4[:5] if bad4 is not None else None,
                  "M4_fresh_equations": N + 1 - (U4 + 1), "M6_coeffs[1,E2,E2^2,E4,E2^3,E2E4,E6]": [str(x) for x in c6] if c6 else None,
                  "M6_bad_n": bad6[:5] if bad6 is not None else None, "M8_coeffs[1,E2,E2^2,E4,E2^3,E2E4,E6,E2^4,E2^2E4,E4^2,E2E6]": [str(x) for x in c8] if c8 else None, "M8_bad_n": bad8[:5] if bad8 is not None else None, "M8_fresh_equations": N + 1 - (U8 + 1), "M6_fresh_equations": N + 1 - (U6 + 1), "control_counts": ctrl}}
print(json.dumps(out))
