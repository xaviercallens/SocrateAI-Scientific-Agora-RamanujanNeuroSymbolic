#!/usr/bin/env python3
"""Checks the bookkeeping of PROOF.md (H161). Standard library only, exact arithmetic.

Symbolic parts: quadratic exponents, exponent vectors of the brackets [1]..[15], polynomial
identities in x, j1..j7. The power-series part is a sanity check and proves nothing.
Exit code 0 if every check holds and every altered statement is rejected, 1 otherwise.
"""
from fractions import Fraction as F
import json
import sys

FAIL, LOG = [], []


def check(name, ok):
    LOG.append((name, bool(ok)))
    if not ok:
        FAIL.append(name)


# ---------------------------------------------------------------- quadratics in k
def sub(al, be, ga, step, s):
    """(al n^2 + be n + ga) at n = step*k + s, as coefficients (k^2, k, 1)."""
    return (al * step * step, 2 * al * step * s + be * step, al * s * s + be * s + ga)


def theta_index(quad):
    """quad = exponent of x as (k^2, k, 1). Returns r with quad = (15k^2 + (2r-15)k)/2 + const."""
    assert quad[0] == F(15, 2)
    r = quad[1] + F(15, 2)
    assert r.denominator == 1
    return int(r), quad[2]


def fold(r):
    assert 0 <= r <= 15
    return 0 if r in (0, 15) else min(r, 15 - r)


def split_mod3(al, be):
    """sum (-1)^n q^(al n^2 + be n), n = 3k+s -> {s: (sign, exponent of q outside, j index)}."""
    out = {}
    for s in (0, 1, -1):
        q = sub(al, be, F(0), 3, s)
        r, _ = theta_index((q[0] / 3, q[1] / 3, F(0)))
        out[s] = ((-1) ** (s % 2), q[2], fold(r))
    return out


def section1(tN, tT):
    return split_mod3(F(5, 2), F(-3, 2)) == tN and split_mod3(F(5, 2), F(-1, 2)) == tT


TN = {0: (1, 0, 6), 1: (-1, 1, 4), -1: (-1, 4, 1)}
TT = {0: (1, 0, 7), 1: (-1, 2, 3), -1: (-1, 3, 2)}
check("1: splitting of N and T modulo 3", section1(TN, TT))


# ---------------------------------------------------------------- section 2
def lattice_ok(amap=((2, 1), (1, -2)), inverse=((2, 1), (1, -2))):
    """a = 2m+n, b = m-2n. Linear forms are pairs (coefficient of m, of n); quadratics are dicts on monomials."""
    def lin_mul(p, q):
        return {"mm": p[0] * q[0], "mn": p[0] * q[1] + p[1] * q[0], "nn": p[1] * q[1]}

    def comb(*terms):
        out = {}
        for c, d in terms:
            for k, v in d.items():
                out[k] = out.get(k, 0) + c * v
        return out
    a, b = amap
    # exponent: 3a^2 - 3a + 3b^2 + b = 5 (3m^2 - m + 3n^2 - n), as polynomials in m, n
    got = comb((3, lin_mul(a, a)), (3, lin_mul(b, b)), (1, {"m": -3 * a[0] + b[0], "n": -3 * a[1] + b[1]}))
    if got != {"mm": 15, "mn": 0, "nn": 15, "m": -5, "n": -5}:
        return False
    # sign: a + b = m + n modulo 2, coefficient by coefficient
    if (a[0] + b[0] - 1) % 2 or (a[1] + b[1] - 1) % 2:
        return False
    # inverse: 5m = 2a + b and 5n = a - 2b, by composing the two maps
    comp = [(inverse[i][0] * a[0] + inverse[i][1] * b[0], inverse[i][0] * a[1] + inverse[i][1] * b[1]) for i in (0, 1)]
    if comp != [(5, 0), (0, 5)]:
        return False
    # image: (2a+b)/5 and (a-2b)/5 are integers exactly when b = 3a (mod 5); depends on residues only
    for ra in range(5):
        for rb in range(5):
            integral = all((inverse[i][0] * ra + inverse[i][1] * rb) % 5 == 0 for i in (0, 1))
            if integral != ((rb - 3 * ra) % 5 == 0):
                return False
    return True


def section2():
    terms = {}
    for c in (0, 1, 2, -1, -2):
        d = next(d for d in (0, 1, 2, -1, -2) if (d - 3 * c) % 5 == 0)
        ra, ka = theta_index(sub(F(3, 10), F(-3, 10), F(0), 5, c))
        rb, kb = theta_index(sub(F(3, 10), F(1, 10), F(0), 5, d))
        if fold(ra) == 0 or fold(rb) == 0:
            continue
        e = ka + kb
        assert e.denominator == 1
        key = (int(e),) + tuple(sorted((fold(ra), fold(rb))))
        terms[key] = terms.get(key, 0) + (-1) ** ((c + d) % 2)
    return terms


check("2: index-5 lattice map, exponent, sign and image", lattice_ok())
check("2: E^2 = j6 j7 - x j2 j6 - x j3 j4 - x^2 j1 j3",
      section2() == {(0, 6, 7): 1, (1, 2, 6): -1, (1, 3, 4): -1, (2, 1, 3): -1})


# ---------------------------------------------------------------- exponent vectors of [1]..[15]
def br(d):
    v = [0] * 16
    for r, e in d.items():
        v[r] += e
    return tuple(v)


def jv(d):
    v = [0] * 16
    for r, e in d.items():
        for i in (r, 15 - r, 15):
            v[i] += e
    return tuple(v)


def plus(*vs):
    return tuple(map(sum, zip(*vs)))


def neg(v):
    return tuple(-a for a in v)


E2 = br({r: 2 for r in range(1, 16)})
P = {1: 1, 4: 1, 5: 2, 6: 1, 2: -1, 3: -2, 7: -1}
R = {2: 1, 3: 1, 5: 2, 7: 1, 1: -1, 4: -1, 6: -2}


def norm(residues):
    """prod over n = residues (mod 5) of prod_k (1 - (w^k q)^n), in brackets of x."""
    d = {}
    for n in range(1, 16):
        if n % 5 in residues and n % 3:
            d[n] = d.get(n, 0) + 1
    for m in range(1, 16):
        if (3 * m) % 5 in residues:
            d[m] = d.get(m, 0) + 3
    return br(d)


check("3: norm of T = E^2 P", norm({0, 2, 3}) == plus(E2, jv(P)))
check("3: norm of N = E^2 R", norm({0, 1, 4}) == plus(E2, jv(R)))

DA = br({1: 1, 4: 1, 5: 2, 6: 1, 9: 1, 10: 2, 11: 1, 14: 1})
DB = br({2: 1, 3: 1, 5: 2, 7: 1, 8: 1, 10: 2, 12: 1, 13: 1})
iP, iR = neg(jv(P)), neg(jv(R))
FORMS = {  # name: (vector from the proof, vector of the statement of H161)
    "A0, first term": (plus(jv({7: 1}), iP), plus(br({2: 1, 3: 2, 7: 2, 8: 2, 12: 2, 13: 1}), neg(DA))),
    "A0, second term": (plus(jv({2: 1}), iP), plus(br({2: 2, 3: 2, 7: 1, 8: 1, 12: 2, 13: 2}), neg(DA))),
    "A1": (plus(jv({2: 1, 7: 1, 3: -1}), iP), plus(br({2: 2, 3: 1, 7: 2, 8: 2, 12: 1, 13: 2}), neg(DA))),
    "A2": (plus(jv({3: 1}), iP), plus(br({2: 1, 3: 3, 7: 1, 8: 1, 12: 3, 13: 1}), neg(DA))),
    "B0": (plus(jv({6: 1}), iR), plus(br({1: 1, 4: 1, 6: 3, 9: 3, 11: 1, 14: 1}), neg(DB))),
    "B2": (plus(jv({1: 1, 4: 1, 6: -1}), iR), plus(br({1: 2, 4: 2, 6: 1, 9: 1, 11: 2, 14: 2}), neg(DB))),
    "B1, ratio": (jv({2: 1, 3: -1}), br({2: 1, 13: 1, 3: -1, 12: -1})),
    "B1, second term": (jv({1: 1, 6: 1, 5: -1, 7: -1}), br({1: 1, 6: 1, 9: 1, 14: 1, 5: -1, 7: -1, 8: -1, 10: -1})),
    "D": (jv({3: 1, 6: 1, 5: -2}), br({3: 1, 6: 1, 9: 1, 12: 1, 5: -2, 10: -2})),
}
for name, (a, b) in FORMS.items():
    check("6: " + name, a == b)


def eta(d, e=1):
    """(x^d; x^d)_inf^e as exponents of the brackets, d dividing 15."""
    return br({r: e for r in range(d, 16, d)})


check("6: D as an eta quotient, (x^3;x^3)(x^15;x^15)/(x^5;x^5)^2", FORMS["D"][1] == plus(eta(3), eta(15), eta(5, -2)))
# monomials in the j_r used in section 5
A1v = plus(jv({2: 1, 7: 1, 3: -1}), iP)
A2v, B0v, B2v = FORMS["A2"][0], FORMS["B0"][0], FORMS["B2"][0]
check("5: A1 B0 = j2 j6^2 j7 / j5^4", plus(A1v, B0v) == jv({2: 1, 6: 2, 7: 1, 5: -4}))
check("5: A2 B2 / x = j1 j3^2 j4 / j5^4", plus(A2v, B2v) == jv({1: 1, 3: 2, 4: 1, 5: -4}))
MULT = {1: 1, 6: 1, 2: -1, 3: -2, 5: -2, 7: -1}
check("5: multiplier of (C3)",
      plus(jv(MULT), jv({3: 1, 4: 1, 6: 1})) == iR
      and plus(jv(MULT), jv({2: 1, 4: 1, 6: 2})) == plus(B0v, jv({2: 1, 3: -1}))
      and plus(jv(MULT), jv({2: 1, 3: 2, 5: 1})) == jv({1: 1, 6: 1, 5: -1, 7: -1}))


# ---------------------------------------------------------------- polynomials in x, j1..j7
def J(*rs, x=0, c=1):
    e = [x] + [0] * 7
    for r in rs:
        e[r] += 1
    return {tuple(e): c}


def add(*ps):
    o = {}
    for p in ps:
        for k, v in p.items():
            o[k] = o.get(k, 0) + v
    return {k: v for k, v in o.items() if v}


def scal(p, c):
    return {k: c * v for k, v in p.items()}


def mul(*ps):
    o = {(0,) * 8: 1}
    for p in ps:
        n = {}
        for a, b in o.items():
            for c, d in p.items():
                k = tuple(i + j for i, j in zip(a, c))
                n[k] = n.get(k, 0) + b * d
        o = {k: v for k, v in n.items() if v}
    return o


def s_factor(r):
    """s(r) = sign * x^e * j_i with 1 <= i <= 7; None if s(r) = 0."""
    sg = 1
    while r < 0:
        r, sg = r + 15, -sg
    while r >= 15:
        r, sg = r - 15, -sg
    return None if r == 0 else (sg, F(r * r - 15 * r, 30), min(r, 15 - r))


def weierstrass(a, b, c, d, gcd):
    """The three-term relation, divided by its lowest power of x and by the j's in gcd."""
    ts = []
    for sg, rs in ((1, (a + b, a - b, c + d, c - d)), (-1, (a + c, a - c, b + d, b - d)), (1, (a + d, a - d, b + c, b - c))):
        fs = [s_factor(r) for r in rs]
        if None in fs:
            continue
        e = sum(f[1] for f in fs)
        for f in fs:
            sg *= f[0]
        idx = [f[2] for f in fs]
        for g in gcd:
            idx.remove(g)
        ts.append((sg, e, idx))
    low = min(t[1] for t in ts)
    assert all((t[1] - low).denominator == 1 for t in ts)
    return add(*[J(*i, x=int(e - low), c=sg) for sg, e, i in ts])


REL = {
    "R1": add(J(3, 4, 7), J(2, 6, 7, c=-1), J(1, 2, 3, x=2, c=-1)),
    "R2": add(J(3, 3, 6), J(1, 7, 7, c=-1), J(2, 2, 4, x=1, c=-1)),
    "R3": add(J(4, 4, 7), J(3, 6, 6, c=-1), J(1, 1, 2, x=3, c=-1)),
    "R4": add(J(2, 4, 6), J(1, 6, 7, c=-1), J(1, 3, 4, x=1, c=-1)),
    "R5": add(J(3, 4, 4, 6), J(1, 6, 6, 7, c=-1), J(2, 3, 3, 5, x=1, c=-1)),
    "R6": add(J(3, 5, 5, 6), J(2, 6, 6, 7, c=-1), J(1, 3, 3, 4, x=2, c=-1)),
}
INST = {"R1": ((6, 4, 2, 1), (5,)), "R2": ((6, 4, 3, 1), (5,)), "R3": ((6, 4, 1, 0), (5,)),
        "R4": ((6, 5, 4, 1), (5,)), "R5": ((6, 4, 3, 0), ()), "R6": ((6, 5, 3, 0), ())}


def is_instance(rel, name):
    w = weierstrass(*INST[name][0], INST[name][1])
    return w == rel or scal(w, -1) == rel


for n in REL:
    check("5: %s is an instance of the three-term relation" % n, is_instance(REL[n], n))

X = {(1,) + (0,) * 7: 1}
M, K = add(J(4), J(1, x=1)), add(J(7), J(2, x=1, c=-1))
W = add(mul(J(6), K), scal(mul(X, J(3), M), -1))
C1L = add(mul(J(3), add(mul(M, K, K), J(6, 3, 3, x=1, c=-1))), scal(mul(J(2, 7), W), -1))
C2L = add(mul(J(6), add(mul(K, M, M), J(3, 6, 6, c=-1))), scal(mul(X, J(1, 4), W), -1))
C3L = add(mul(M, J(3, 4, 6)), J(2, 4, 6, 6, c=-1), J(2, 3, 3, 5, x=1, c=-1))
C1R = add(mul(K, REL["R1"]), scal(mul(X, J(3), REL["R2"]), -1))
C2R = add(mul(J(6), REL["R3"]), scal(mul(X, M, REL["R4"]), -1))
C3R = add(REL["R5"], scal(mul(J(6), REL["R4"]), -1))
check("5: (C1)", C1L == C1R)
check("5: (C2)", C2L == C2R)
check("5: (C3)", C3L == C3R)


def geometric_parts():
    """Section 4: split the numerators by the power of q, with q^3 = x, q tracked by its exponent."""
    def qmul(a, b):
        o = {}
        for i, p in a.items():
            for k, r in b.items():
                t = mul(p, r)
                for _ in range((i + k) // 3):
                    t = mul(t, X)
                o[(i + k) % 3] = add(o.get((i + k) % 3, {}), t)
        return o
    N_, T_ = {0: J(6), 1: scal(M, -1)}, {0: K, 2: scal(J(3), -1)}
    a = qmul(N_, qmul({0: K, 2: J(3)}, {0: K}))          # N (K^2 + K y)
    b = qmul(N_, {1: mul(X, J(3, 3))})                    # N y^2, y^2 = q^4 j3^2 = q x j3^2
    A = {i: add(a.get(i, {}), b.get(i, {})) for i in range(3)}
    c = qmul(T_, {0: J(6, 6), 1: mul(J(6), M), 2: mul(M, M)})
    return (A[0] == mul(K, W) and A[1] == add(J(6, 3, 3, x=1), scal(mul(M, K, K), -1)) and A[2] == mul(J(3), W)
            and c[0] == mul(J(6), W) and c[1] == mul(M, W) and c[2] == add(mul(K, M, M), J(3, 6, 6, c=-1)))


check("4: the six components", geometric_parts())

# ---------------------------------------------------------------- power series, sanity only
L = 300


def smul(a, b):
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


def times_bracket(s, r, per, e):
    s = s[:]
    n = len(s)
    for _ in range(abs(e)):
        for k in range(r, n, per):
            rng = range(n - 1, k - 1, -1) if e > 0 else range(k, n)
            for i in rng:
                s[i] += -s[i - k] if e > 0 else s[i - k]
    return s


def ser(v, shift=0, c=1):
    s = [c] + [0] * (L - 1)
    for r in range(1, 16):
        s = times_bracket(s, r, 15, v[r])
    return ([0] * shift + s)[:L]


def evalp(p):
    o = [0] * L
    for k, c in p.items():
        t = ser(jv({i: k[i] for i in range(1, 8) if k[i]}), k[0], c)
        o = [a + b for a, b in zip(o, t)]
    return o


def quotient(num, den):
    s = [1] + [0] * (3 * L - 1)
    for r in num:
        s = times_bracket(s, r, 5, 1)
    for r in den:
        s = times_bracket(s, r, 5, -1)
    return s


ZERO = [0] * L
check("series: E^2 = W", evalp(W) == ser(E2))
for n in REL:
    check("series: %s = 0" % n, evalp(REL[n]) == ZERO)
u, iu = quotient((1, 4), (2, 3)), quotient((2, 3), (1, 4))
A, B = [u[i::3] for i in range(3)], [iu[i::3] for i in range(3)]


def lin(a, b, c=1):
    return [p + c * q for p, q in zip(a, b)]


S = {n: v[1] for n, v in FORMS.items()}
A0s = lin(ser(S["A0, first term"]), ser(S["A0, second term"], 1), -1)
A1s, A2s = ser(S["A1"], c=-1), ser(S["A2"])
B0s, B2s = ser(S["B0"]), ser(S["B2"], 1)
B1s = lin(smul(B0s, ser(S["B1, ratio"])), ser(S["B1, second term"], 1))
Ds = ser(S["D"], c=-1)
for n, got, want in (("A0", A[0], A0s), ("A1", A[1], A1s), ("A2", A[2], A2s), ("B0", B[0], B0s), ("B1", B[1], B1s), ("B2", B[2], B2s),
                     ("D", lin(smul(A[1], B[0]), ([0] + smul(A[2], B[2]))[:L], -1), Ds)):
    check("series: " + n, got == want)

# ---------------------------------------------------------------- altered statements, must be rejected
badTN = dict(TN)
badTN[1] = (1, 1, 4)
bad_R4 = add(J(2, 4, 6), J(1, 6, 7, c=-1), J(1, 3, 4, x=2, c=-1))
CONTROLS = {
    "section 1 with +q j4": section1(badTN, TT),
    "norm of T over residues {0,1,4}": norm({0, 1, 4}) == plus(E2, jv(P)),
    "P with j3 instead of j3^2": norm({0, 2, 3}) == plus(E2, jv({**P, 3: -1})),
    "R4 with x^2 instead of x": is_instance(bad_R4, "R4"),
    "(C1) without its R2 term": C1L == mul(K, REL["R1"]),
    "(C2) with R4 multiplied by j4 only": C2L == add(mul(J(6), REL["R3"]), scal(mul(X, J(4), REL["R4"]), -1)),
    "series: A0 with the other sign": A[0] == lin(ser(S["A0, first term"]), ser(S["A0, second term"], 1), 1),
    "section 2 with a = 2m - n": lattice_ok(amap=((2, -1), (1, -2))),
}
for n, accepted in CONTROLS.items():
    check("control rejected: " + n, not accepted)

N_SERIES = sum(1 for n, _ in LOG if n.startswith("series:"))
print(json.dumps({"ok": not FAIL, "checks": len(LOG), "exact": len(LOG) - N_SERIES - len(CONTROLS), "series": N_SERIES,
                  "controls": len(CONTROLS), "series_terms": L, "failed": FAIL}, indent=1))
if "-v" in sys.argv:
    for n, ok in LOG:
        print("ok  " if ok else "FAIL", n)
sys.exit(1 if FAIL else 0)
