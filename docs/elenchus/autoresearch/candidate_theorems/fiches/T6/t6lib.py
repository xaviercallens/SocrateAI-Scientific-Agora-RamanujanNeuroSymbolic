"""T6 (H163) shared tools: exact integer power series, bracket products of period 21, the theta functions
J_r = (x^r, x^(21-r), x^21; x^21)_inf and their normalised versions s(r) = x^((r^2-21r)/42) J_r.
Standard library only (fractions). Written for fiche T6, 30 Dec 2026."""
from fractions import Fraction as Fr

P = 21


def mul(a, b, n):
    out = [0] * n
    for i, ai in enumerate(a[:n]):
        if ai:
            for j, bj in enumerate(b[:n - i]):
                if bj:
                    out[i + j] += ai * bj
    return out


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scal(c, a):
    return [c * x for x in a]


def shift(a, s, n):
    return ([0] * s + a)[:n] if s >= 0 else (a[-s:] + [0] * (-s))[:n]


def bracket(exps, n, p=P):
    """prod_r (x^r; x^p)_inf^exps[r] mod x^n, r in 1..p."""
    out = [1] + [0] * (n - 1)
    for r, e in exps.items():
        if e == 0:
            continue
        m = r
        while m < n:
            if e > 0:
                for _ in range(e):
                    for k in range(n - 1, m - 1, -1):
                        out[k] -= out[k - m]
            else:
                for _ in range(-e):
                    for k in range(m, n):
                        out[k] += out[k - m]
            m += p
    return out


def inv(a, n):
    assert a[0] in (1, -1)
    b = [0] * n
    b[0] = a[0]
    for k in range(1, n):
        s = 0
        for i in range(1, k + 1):
            if a[i]:
                s += a[i] * b[k - i]
        b[k] = -s * a[0]
    return b


def J(r, n):
    """J_r = (x^r, x^(21-r), x^21; x^21)_inf, 1 <= r <= 10, and J_7 = (x^7;x^7)_inf."""
    r = r % P
    r = min(r, P - r)
    e = {r: 1, P - r: 1, P: 1} if r != 0 else {}
    if r == 0:
        raise ValueError
    d = {}
    for k, v in e.items():
        d[k] = d.get(k, 0) + v
    return bracket(d, n)


def c(r):
    """x-exponent of the normalisation s(r) = x^c(r) J(x^r)."""
    return Fr(r * r - P * r, 2 * P)


def red(r):
    """s(r) = sign * s(r0) with r0 in 1..10, or (0, None) if 21 | r."""
    r0 = r % (2 * P)
    if r0 % P == 0:
        return 0, None
    sign = 1
    if r0 > P:
        r0 -= P
        sign = -1
    if r0 > P // 2:
        r0 = P - r0  # s(21 - r) = s(r)
    return sign, r0


def bracket_to_J(exps):
    """A bracket product (exponents on [r], r = 1..21, symmetric under r -> 21-r) as
    prod_{r<=10} J_r^e_r * J7^e7 * [21]^f. Returns (dict r->e over 1..10 and 7, f) or None if not symmetric."""
    for r in range(1, P):
        if exps.get(r, 0) != exps.get(P - r, 0):
            return None
    d = {r: exps.get(r, 0) for r in range(1, 11) if exps.get(r, 0)}
    tot = sum(d.values())
    f = exps.get(P, 0) - tot
    return d, f


def Jmono_series(d, f, n):
    """prod J_r^d[r] * [21]^f as a series."""
    e = {}
    for r, k in d.items():
        for rr in ({r, P - r} if r != 7 else {7, 14}):
            e[rr] = e.get(rr, 0) + k
        e[P] = e.get(P, 0) + k
    e[P] = e.get(P, 0) + f
    return bracket(e, n)


def dissect(a, m=3):
    return [a[i::m] for i in range(m)]
