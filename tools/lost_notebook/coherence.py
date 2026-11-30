#!/usr/bin/env python3
"""Cross-page coherence tests for the lost-notebook ledger (Layer 0: no model in the loop).

    python3 tools/lost_notebook/coherence.py          # all tests, exit 1 on any FAIL
    python3 tools/lost_notebook/coherence.py C07 C21  # selected tests

The ledger (docs/elenchus/lost_notebook/ledger/pNNN.json) checks each statement on its own page.
The tests here are NOT ledger rows: each one combines statements of two or more pages, in the
fixed notation of docs/elenchus/lost_notebook/MATHEMATICS.md, and tests

  * that a function written on two pages is the same power series,
  * that a relation of one page and a relation of another imply a third statement that holds
    (and, where it exists, that this third statement is the one written on a third page),
  * that a table written on one page agrees with a formula written on another.

Every series is an exact truncated power series (tools/lost_notebook/qcheck.py, 60 coefficients
unless a test says otherwise). Tables and polynomials "as written" are imported from the
existing checks/pNNN.py, so the readings tested here are those of the ledger.

A PASS says that the two sides agree on the stated finite range. It supports the readings and
the dictionary of notations. It proves no identity.
A FAIL is a finding: either a reading is wrong, or the dictionary is, or the page is.
The script is deterministic and uses only the standard library.
"""
import importlib.util
import os
import sys
import time
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "docs", "elenchus", "lost_notebook")
sys.path.insert(0, HERE)
import qcheck  # noqa: E402
from qcheck import PS, qpoch, agree  # noqa: E402

N = 60
q = qcheck.set_precision(N)
ZERO, ONE = PS([0]), PS([1])


# ----------------------------------------------------------------------------------------------
# existing checks, loaded as modules (their tables "as written" are reused, not retyped)
# ----------------------------------------------------------------------------------------------
_MODS = {}


def page(n):
    """The module checks/pNNN.py (loaded once, at precision 60)."""
    if n not in _MODS:
        path = os.path.join(ROOT, "checks", "p%03d.py" % n)
        spec = importlib.util.spec_from_file_location("coh_p%03d" % n, path)
        mod = importlib.util.module_from_spec(spec)
        qcheck.set_precision(N)
        spec.loader.exec_module(mod)
        _MODS[n] = mod
    return _MODS[n]


def side(eid, k):
    """Side k (0 = left, 1 = right) of the ledger check of entry eid, as the ledger computes it."""
    qcheck.set_precision(N)
    return PS._lift(page(int(eid[1:4])).CHECKS[eid]()[k])


# ----------------------------------------------------------------------------------------------
# fixed notation (section 1 of MATHEMATICS.md)
# ----------------------------------------------------------------------------------------------
def qp(e):
    return PS([0] * e + [1]) if 0 <= e < N else PS([0])


def S(e, term, start=0):
    """sum over n >= start of q^e(n) * term(n); e must be increasing."""
    out, n = PS([0]), start
    while e(n) < N:
        out = out + qp(e(n)) * term(n)
        n += 1
    return out


def rf(A, B, sa=1, sb=1):
    """Ramanujan's f(a, b) = sum_{n in Z} a^(n(n+1)/2) b^(n(n-1)/2) with a = sa q^A, b = sb q^B."""
    c = [0] * N
    for n in range(-N - 2, N + 3):
        e = A * n * (n + 1) // 2 + B * n * (n - 1) // 2
        if 0 <= e < N:
            c[e] += sa ** (n * (n + 1) // 2) * sb ** (n * (n - 1) // 2)
    return PS(c)


def fm(m=1):
    """f(-q^m) = (q^m; q^m)_inf."""
    return qpoch(q ** m, None, q ** m)


def phi(m=1, s=1):
    """phi(s q^m) = sum_{n in Z} (s q^m)^(n^2)."""
    return rf(m, m, s, s)


def psi(m=1):
    """psi(q^m) = sum_{n >= 0} q^(m n(n+1)/2)."""
    return rf(m, 3 * m)


def prodres(res, m, power=1):
    """prod over k >= 1 with k mod m in res of (1 - q^k)^power."""
    r = PS([1])
    for k in range(1, N):
        if k % m in res:
            r = r * (1 - qp(k))
    return r ** power


def neg(s):
    """q -> -q."""
    return PS([(-1) ** i * c for i, c in enumerate(PS._lift(s).c)])


def sub(s, m):
    """q -> q^m."""
    return PS._lift(s).subs_pow(m)


_memo = {}


def memo(fn):
    def w(*a):
        k = (fn.__name__,) + a
        if k not in _memo:
            _memo[k] = fn(*a)
        return _memo[k]
    w.__name__ = fn.__name__
    return w


def poch(a_exp, n, base=1, sign=1):
    """(sign * q^a_exp; q^base)_n"""
    return qpoch(sign * q ** a_exp, n, q ** base)


# Rogers-Ramanujan functions
@memo
def G():
    return 1 / prodres((1, 4), 5)


@memo
def H():
    return 1 / prodres((2, 3), 5)


@memo
def Gsum():   # u of page 47 (p047-02)
    return S(lambda n: n * n, lambda n: 1 / poch(1, n))


@memo
def Hsum():   # v of page 47 (p047-02)
    return S(lambda n: n * n + n, lambda n: 1 / poch(1, n))


# Eisenstein series
def eis(k, c, m=1):
    """1 + c * sum_{n >= 1} n^(k-1) q^(mn) / (1 - q^(mn))."""
    out = [Fr(0)] * N
    out[0] = Fr(1)
    for n in range(1, N):
        j = 1
        while m * n * j < N:
            out[m * n * j] += c * n ** (k - 1)
            j += 1
    return PS(out)


P_ = lambda m=1: eis(2, -24, m)
Q_ = lambda m=1: eis(4, 240, m)
R_ = lambda m=1: eis(6, -504, m)


# the functions of pages 18-20 (fixed notation: capitals)
@memo
def Phi():    # p020-09 (with the -1); page 18 and page 77 write 1 + Phi
    return -1 + S(lambda n: 5 * n * n, lambda n: 1 / (poch(1, n + 1, 5) * poch(4, n, 5)))


@memo
def Psi():    # p020-10
    return -1 + S(lambda n: 5 * n * n, lambda n: 1 / (poch(2, n + 1, 5) * poch(3, n, 5)))


@memo
def A20():    # p020-05
    return rf(2, 3, -1, -1) / prodres((1, 4), 5, 2)


@memo
def D20():    # p020-08
    return rf(1, 4, -1, -1) / prodres((2, 3), 5, 2)


@memo
def B20():    # p020-06
    return fm(5) / prodres((1, 4), 5)


@memo
def C20():    # p020-07
    return fm(5) / prodres((2, 3), 5)


# fifth order, last letter (pages 130, 131)
@memo
def f0():     # p130-11
    return S(lambda n: n * n, lambda n: 1 / poch(1, n, 1, -1))


@memo
def phi0():   # p130-12
    return S(lambda n: n * n, lambda n: poch(1, n, 2, -1))


@memo
def psi0():   # p130-13
    return S(lambda n: (n + 1) * (n + 2) // 2, lambda n: poch(1, n, 1, -1))


@memo
def chi0():   # p130-14
    return S(lambda n: n, lambda n: 1 / poch(n + 1, n))


@memo
def F0():     # p131-01
    return S(lambda n: 2 * n * n, lambda n: 1 / poch(1, n, 2))


@memo
def f1():     # p131-07
    return S(lambda n: n * n + n, lambda n: 1 / poch(1, n, 1, -1))


@memo
def phi1():   # p131-08
    return S(lambda n: (n + 1) ** 2, lambda n: poch(1, n, 2, -1))


@memo
def psi1():   # p131-09
    return S(lambda n: n * (n + 1) // 2, lambda n: poch(1, n, 1, -1))


@memo
def chi1():   # p131-10
    return S(lambda n: n, lambda n: 1 / poch(n + 1, n + 1))


@memo
def F1():     # p131-11
    return S(lambda n: 2 * n * (n + 1), lambda n: 1 / poch(1, n + 1, 2))


# third order (pages 129, 130)
@memo
def f3():     # p129-02
    return S(lambda n: n * n, lambda n: 1 / poch(1, n, 1, -1) ** 2)


# sixth order (page 13)
@memo
def phi6():   # p013-07
    return S(lambda n: n * n, lambda n: (-1) ** n * poch(1, n, 2) / poch(1, 2 * n, 1, -1))


# ----------------------------------------------------------------------------------------------
# arithmetic in Z[zeta_p]: a vector of p integers (coefficients of z^0..z^(p-1)); two vectors
# represent the same number iff their difference is a constant vector (1 + z + ... + z^(p-1) = 0)
# ----------------------------------------------------------------------------------------------
def zvec(p, terms):
    """sum of c * z^e for (c, e) in terms, reduced modulo z^p = 1."""
    v = [0] * p
    for c, e in terms:
        v[e % p] += c
    return v


def a_k(p, k):
    return zvec(p, [(1, k), (1, -k)])


def zeq(u, v):
    d = [x - y for x, y in zip(u, v)]
    return all(x == d[0] for x in d)


def zscale(v, c):
    return [c * x for x in v]


def zadd(*vs):
    return [sum(t) for t in zip(*vs)]


def page58_lambda(n, p, ink21=False):
    """lambda_n as WRITTEN on page 58 (product of polynomials in a_k), evaluated at z = zeta_p."""
    m = page(58)
    factors = m.W21_INK if (n == 21 and ink21) else m.W[n]
    poly = m.prod(factors)                       # x^n * lambda_n(x), degree 2n <= 42
    return zvec(p, [(int(c), e - n) for e, c in enumerate(poly.c) if c])


def ints(s):
    return PS._lift(s).ints()


def partitions(n):
    p = [1] + [0] * n
    for k in range(1, n + 1):
        for m in range(k, n + 1):
            p[m] += p[m - k]
    return p


def pair(a, P):
    """(a, P-a) = (q^a; q^P)_inf (q^(P-a); q^P)_inf ; a = 0 gives (P) = (q^P; q^P)_inf."""
    if a == 0:
        return qpoch(q ** P, None, q ** P)
    return qpoch(q ** a, None, q ** P) * qpoch(q ** (P - a), None, q ** P)


def quot(P, num, den):
    r = pair(0, P)
    for a in num:
        r = r * pair(a, P)
    for a in den:
        r = r / pair(a, P)
    return r


# 7-dissection of page 71: residue -> (numerator pairs, denominator pairs, integer beside it,
# multiplier in a_1, a_2, a_3 and constant).  The multipliers are those of ledger rows
# p071-18c..23c; (7) is supplied in the last quotient as in p071-23c.
T7 = {
    0: ([3], [1, 2], 1, {0: 1}),
    1: ([], [1], 1, {1: 1, 0: -1}),
    2: ([2], [1, 3], 2, {2: 1}),
    3: ([], [2], 3, {3: 1, 0: 1}),
    4: ([], [3], 5, {1: -1}),
    6: ([1], [2, 3], 4, {2: -1, 0: -1}),
}


def mult_vec(p, d):
    v = [0] * p
    for k, c in d.items():
        v = zadd(v, zscale(a_k(p, k), c)) if k else zadd(v, zvec(p, [(c, 0)]))
    return v


# ----------------------------------------------------------------------------------------------
# the tests.  Each returns (ok, detail).
# ----------------------------------------------------------------------------------------------
def full(lhs, rhs, n=None):
    k = agree(lhs, rhs)
    nz = sum(1 for x in PS._lift(lhs).c if x)
    want = N if n is None else n
    ok = k >= want and nz >= 3
    return ok, "agree on %d of %d coefficients%s" % (min(k, want), want, "" if nz >= 3 else " (vacuous)")


def c01():
    # chi_0 of the last letter = the series of pages 20 and 23, in three shapes
    s20 = S(lambda n: 2 * n - 1, lambda n: 1 / poch(n, n), 1)          # p020-11, left side
    s23 = S(lambda n: n, lambda n: 1 / poch(n + 1, n), 1)              # p023-07, the series
    s60 = S(lambda n: 2 * n + 1, lambda n: 1 / poch(n + 1, n + 1))     # p060-03 / p130-15
    ok1, d1 = full(chi0() - 1, s20)
    ok2, d2 = full(s23, s60)
    ok3, d3 = full(side("p020-11", 0), chi0() - 1)
    return ok1 and ok2 and ok3, d1


def c02():
    # page 85's Lambert series is (q^5;q^5)(1 + Phi); put into page 19's formula for f_0
    L = PS([0])
    for n in range(-12, 13):
        e = 5 * n * (3 * n + 1) // 2
        if n >= 0:
            if e < N:
                L = L + (-1) ** n * qp(e) / (1 - qp(5 * n + 1))
        else:
            # 1/(1 - q^(5n+1)) with 5n+1 < 0 equals -q^(-5n-1)/(1 - q^(-5n-1))
            m = -(5 * n + 1)
            if e + m < N:
                L = L - (-1) ** n * qp(e + m) / (1 - qp(m))
    Phi85 = L / fm(5) - 1
    rhs = phi(5, -1) / prodres((1, 4), 5) - 2 * sub(Phi85, 2)
    return full(f0(), rhs)


def c03():
    # third order chi: table of page 69 = (1/4) f + (3/4) theta quotient (page 17), f of page 129;
    # the same relation is the marginal one of page 130
    table = PS(page(69).TABLE[:N])
    rhs17 = Fr(1, 4) * f3() + Fr(3, 4) * phi(3, -1) ** 2 / fm(1)
    chi3 = S(lambda n: n * n, lambda n: 1 / _prod_cyc(n))               # p130-06
    ok1, d1 = full(table, rhs17)
    ok2, _ = full(4 * chi3 - f3(), 3 * phi(3, -1) ** 2 / fm(1))
    ok3, _ = full(side("p017-02", 0), chi3)
    return ok1 and ok2 and ok3, d1 + " (64 cells on the page, 60 compared)"


def _prod_cyc(n):
    r = PS([1])
    for k in range(1, n + 1):
        r = r * (1 - qp(k) + qp(2 * k))
    return r


def c04():
    # pages 19, 20, 131: phi_0(-q) + chi_0(q) = 2 F_0(q) with the three page-19/20 evaluations
    # leaves a relation between theta quotients only
    lhs = A20()
    rhs = rf(2, 3) / prodres((2, 8), 10) + 2 * q * psi(5) / prodres((4, 6), 10)
    ok1, d1 = full(lhs, rhs)
    # the dictionary behind it: the left side of p020-13 is F_0 - 1
    ok2, _ = full(side("p020-13", 0), F0() - 1)
    return ok1 and ok2, d1


def c05():
    # second family: the relation the last letter does not write, chi_1 = 2 F_1 + phi_1(-q)/q,
    # and the theta relation it leaves after the page-19/20 evaluations
    ok1, d1 = full(q * chi1() - 2 * q * F1(), neg(phi1()))
    lhs = D20() + rf(1, 4) / prodres((4, 6), 10)
    rhs = 2 * psi(5) / prodres((2, 8), 10)
    ok2, d2 = full(lhs, rhs)
    ok3, _ = full(side("p020-12", 0), q * chi1())
    ok4, _ = full(side("p020-14", 0), q * F1())
    return ok1 and ok2 and ok3 and ok4, d1


def c06():
    # pages 19 and 131 give theta_4(q) + theta_4(q^5) as a product ...
    lhs = phi(1, -1) + phi(5, -1)
    rhs = 2 * rf(4, 6) * prodres((1, 4), 5) / prodres((4, 16), 20)
    return full(lhs, rhs)


def c07():
    # ... and that product is p056-08 with x -> -q
    p56 = 2 * rf(1, 9) * prodres((8, 12), 20) / prodres((4, 16), 20)   # p056-08, right side
    ok1, d1 = full(phi(1, -1) + phi(5, -1), neg(p56))
    ok2, _ = full(side("p056-08", 1), p56)
    return ok1 and ok2, d1


def c08():
    # f_0 + 2 Phi(q^2): page 19 (theta over product), page 79 (product), page 23 (with 1 + Phi)
    r19 = phi(5, -1) / prodres((1, 4), 5)
    r79 = fm(5) * qpoch(q ** 5, None, q ** 10) / prodres((1, 4), 5)
    l23 = f0() + 2 * S(lambda n: 10 * n * n, lambda n: 1 / (poch(2, n + 1, 10) * poch(8, n, 10)))
    ok1, d1 = full(r19, r79)
    ok2, _ = full(l23, 2 + r19)
    ok3, _ = full(f0() + 2 * sub(Phi(), 2), r79)
    return ok1 and ok2 and ok3, d1


def c09():
    # psi_0 - Phi(q^2): page 19 (theta over product) against page 79 (product in G, H)
    r19 = q * rf(1, 9, -1, -1) / prodres((2, 3), 5)
    r79 = q * fm(10) * H() * sub(H(), 2) / G()
    ok1, d1 = full(r19, r79)
    ok2, _ = full(psi0() - sub(Phi(), 2), r79)
    return ok1 and ok2, d1


def c10():
    # phi_0(-q) + Phi(q): page 19, page 23, page 79
    r19 = rf(2, 3) / prodres((2, 8), 10)
    r79 = fm(5) * sub(G(), 2) * H() / sub(H(), 2)
    ok1, d1 = full(r19, r79)
    ok2, _ = full(neg(phi0()) + Phi(), r79)
    ok3, _ = full(side("p023-10", 1), 1 + r19)
    return ok1 and ok2 and ok3, d1


def c11():
    # A(q) of page 20 = the quotient of page 60 = its second form, through A + B of page 54
    a60 = prodres((2, 3, 0), 5) / prodres((1, 4), 5, 2)                       # p060-03
    a60b = (rf(7, 8, -1, -1) + q * rf(2, 13, -1, -1)) * fm(5) / rf(1, 4, -1, -1)   # p060-06
    a54 = rf(2, 3, -1, -1) * fm(5) / rf(1, 4, -1, -1)                        # p054-01, right side
    ok1, d1 = full(A20(), a60)
    ok2, _ = full(a60b, a54 * fm(5) / rf(1, 4, -1, -1))
    ok3, _ = full(A20(), a60b)
    ok4, _ = full(chi0(), 2 + 3 * Phi() - a60)
    return ok1 and ok2 and ok3 and ok4, d1


def c12():
    # page 22 and the last letter state the same relation (first family)
    ok1, d1 = full(side("p022-05", 0), -side("p131-05", 0))
    ok2, _ = full(side("p022-05", 1), -side("p131-05", 1))
    ok3, _ = full(side("p022-05", 0), f0() - 2 * sub(neg(phi0()), 2))
    return ok1 and ok2 and ok3, d1


def c13():
    # p022-06 is p131-06; p022-04 is p131-03 with q -> -q
    l22 = psi0() - (sub(F0(), 2) - 1)
    ok1, d1 = full(side("p022-06", 0), l22)
    ok2, _ = full(side("p131-06", 0), l22)
    a = psi0() + sub(neg(phi0()), 2)                    # p022-04, left
    b = f0() + 2 * (sub(F0(), 2) - 1)                   # p022-04, middle
    ok3, _ = full(a, b)
    ok4, _ = full(side("p022-04", 0), a)
    ok5, _ = full(neg(side("p131-03", 0)), b)
    return ok1 and ok2 and ok3 and ok4 and ok5, d1


def c14():
    # page 22 holds the relations of the second family that page 131 only announces
    # T = -phi_1(-q^2)/q = sum (-1)^n q^(2(n+1)^2 - 1) (q^2; q^4)_n, built directly (no division by q)
    T = S(lambda n: 2 * (n + 1) ** 2 - 1, lambda n: (-1) ** n * poch(2, n, 4))
    ok0, _ = full(q * T, -sub(neg(phi1()), 2))
    t1 = full(side("p022-03", 0), psi1() - q * sub(F1(), 2))
    t2 = full(side("p022-02", 0), f1() - 2 * T)
    t3 = full(psi1() + T, f1() + 2 * q * sub(F1(), 2))
    t4 = full(side("p022-01", 0), psi1() + T)
    return ok0 and t1[0] and t2[0] and t3[0] and t4[0], t3[1]


def _crank_vs(p, comp):
    """lambda_n of page 58 (as written) at zeta_p against the dissection comp: r -> (vector, series)."""
    bad = []
    for n in range(0, 22):
        r, m = n % p, n // p
        if r in comp:
            vec, ser = comp[r]
            want = zscale(vec, int(PS._lift(ser).c[m]))
        else:
            want = [0] * p
        got = page58_lambda(n, p)
        if not zeq(got, want):
            bad.append(n)
    ink = zeq(page58_lambda(21, p, ink21=True), page58_lambda(21, p))
    return bad, ink


def c15():
    # crank coefficients of page 58 at a fifth root of unity = 5-dissection of pages 18/20
    p = 5
    comp = {
        0: (mult_vec(p, {0: 1}), A20()),
        1: (mult_vec(p, {2: -1, 0: -2}), B20()),       # -4cos^2(2pi/5) = -(a_2 + 2)
        2: (mult_vec(p, {2: 1}), C20()),               # 2cos(4pi/5) = a_2
        3: (mult_vec(p, {1: -1}), D20()),              # -2cos(2pi/5) = -a_1
    }
    bad, ink = _crank_vs(p, comp)
    return not bad, "22 coefficients (n = 0..21, a_3 restored at n = 21); differing: %s; inked q^21 line %s at zeta_5" % (
        bad or "none", "agrees" if ink else "differs")


def c16():
    # the same at a seventh root of unity = 7-dissection of page 71
    p = 7
    comp = {r: (mult_vec(p, t[3]), quot(p, t[0], t[1])) for r, t in T7.items()}
    bad, ink = _crank_vs(p, comp)
    # the table of page 85 (p085-03b): first coefficients at zeta_7
    t85 = [{0: 1}, {1: 1, 0: -1}, {2: 1}, {2: -1, 1: -1}, {1: -1}]
    ok85 = all(zeq(page58_lambda(n, p), mult_vec(p, d)) for n, d in enumerate(t85)) and zeq(page58_lambda(5, p), [0] * p)
    return not bad and ok85, "22 coefficients; differing: %s; inked q^21 line %s at zeta_7; table of p085-03b %s" % (
        bad or "none", "agrees" if ink else "differs", "agrees" if ok85 else "DIFFERS")


def c17():
    # the same at an eleventh root of unity = 11-dissection of page 70
    p = 11
    m = page(70)
    comp = {}
    for r, (s, num, den, _, lead) in m.TERMS.items():
        comp[r] = (mult_vec(p, {k + 1: c for k, c in enumerate(lead)}), qp(s) * quot(p, num, den))
    bad, ink = _crank_vs(p, comp)
    return not bad, "22 coefficients; differing: %s; inked q^21 line %s at zeta_11" % (
        bad or "none", "agrees" if ink else "differs")


def _table_cells():
    rows = dict(page(87).ROWS)
    rows.update(page(88).ROWS)
    return rows


def c18():
    # residue table of pages 87-88 (column mod 7, as read) against the quotients of page 71
    rows = _table_cells()
    series = {r: [x % 7 for x in ints(t[2] * quot(7, t[0], t[1]))] for r, t in T7.items()}
    n_ok = n_bad = 0
    bad = []
    for n, cells in sorted(rows.items()):
        c = cells[3]
        if c is None:
            continue
        r, m = n % 7, n // 7
        want = series[r][m] if r in series else 0
        if c == want:
            n_ok += 1
        else:
            n_bad += 1
            bad.append(n)
    return n_bad == 0 and n_ok >= 60, "%d legible cells agree, %d differ %s" % (n_ok, n_bad, bad or "")


def c19():
    # the same for the column mod 11 and the quotients of page 70 (the term of residue 0 carries
    # no integer on the page; 1 = p(0) is supplied)
    rows = _table_cells()
    m70 = page(70)
    series = {}
    for r, (s, num, den, lab, _) in m70.TERMS.items():
        series[r] = [x % 11 for x in ints((1 if lab is None else lab) * qp(s) * quot(11, num, den))]
    n_ok, bad = 0, []
    for n, cells in sorted(rows.items()):
        c = cells[4]
        if c is None:
            continue
        r, m = n % 11, n // 11
        want = series[r][m] if r in series else 0
        if c == want:
            n_ok += 1
        else:
            bad.append(n)
    return not bad and n_ok >= 60, "%d legible cells agree, %d differ %s" % (n_ok, len(bad), bad or "")


def c20():
    # the expansions written on pages 63 and 64 are the q^0 and q^(4/11) terms of page 70:
    # compared with p(11n) and 5^(-1) p(11n+4) modulo 11, on every coefficient written
    w63, w64 = page(63).W, page(64).W
    p = partitions(11 * len(w63) + 11)
    b63 = [n for n, w in enumerate(w63) if (w - p[11 * n]) % 11]
    b64 = [n for n, w in enumerate(w64) if (5 * w - p[11 * n + 4]) % 11]
    return not b63 and not b64, "%d + %d written coefficients; differing: %s %s" % (
        len(w63), len(w64), b63 or "none", b64 or "none")


def _q5(u, v):
    """element u + v sqrt5 of Q(sqrt5)[[q]] as a pair"""
    return (PS._lift(u), PS._lift(v))


def _q5eq(x, y):
    k = min(agree(x[0], y[0]), agree(x[1], y[1]))
    return k == N, "agree on %d of %d coefficients (rational and sqrt5 parts)" % (k, N)


def c21():
    # rank series at the second fifth root: p023-02 with chi_0 = 2 + 3 Phi - A (p020-11) is p080-06,
    # which is p020-04 at n = 2  (4 sin^2(2pi/5) = (5 + sqrt5)/2)
    X = chi0() - 2
    p23 = _q5(Fr(1, 6) * A20() - Fr(5, 6) * X, Fr(-1, 6) * A20() - Fr(1, 6) * X)
    p80 = _q5(A20() - Fr(5, 2) * Phi(), Fr(-1, 2) * Phi())
    return _q5eq(p23, p80)


def c22():
    # the same for the component 3 mod 5: p023-05 with q chi_1 = 3 Psi + q D (p020-12) gives
    # p074-12b, which is p020-04d at n = 2
    Pq = PS(Psi().c[1:] + [0])                         # Psi/q (Psi has no constant term)
    assert Psi().c[0] == 0
    p23 = _q5(Fr(1, 2) * D20(), Fr(1, 6) * D20() + Fr(1, 3) * chi1())
    p74 = _q5(Fr(1, 2) * D20(), Fr(1, 2) * D20() + Pq)
    k = min(agree(p23[0], p74[0]), agree(p23[1], p74[1]))
    return k >= N - 1, "agree on %d of %d coefficients (rational and sqrt5 parts; Psi/q is known to q^58)" % (min(k, N - 1), N - 1)


def c23():
    # the two tables of page 49, as written, are reciprocal power series: sum_k u_k v_(n-k) = 0
    m = page(49)

    def first_fail(tu, tv):
        for n in range(1, 101):
            if sum(tu[k] * tv[n - k] for k in range(n + 1)) != 0:
                return n
        return None
    ink = first_fail(m.TU, m.TV)
    tv = list(m.TV)
    tv[94] = -137
    one = first_fail(m.TU, tv)
    tu = list(m.TU)
    tu[98] = -58
    both = first_fail(tu, tv)
    ok = ink == 94 and one == 98 and both is None
    return ok, "as written: first failure at n = %s; with v_94 = -137: at n = %s; with also u_98 = -58: %s" % (
        ink, one, "none up to n = 100" if both is None else both)


def c24():
    # table of page 49 (as written, n <= 59) against the 5-dissection of page 50
    m = page(49)
    U = [(rf(34, 41, -1, -1) + qp(3) * rf(16, 59, -1, -1)),
         -(rf(31, 44, -1, -1) + qp(2) * rf(19, 56, -1, -1)),
         (rf(29, 46, -1, -1) + qp(7) * rf(4, 71, -1, -1)),
         -qp(3) * (rf(14, 61, -1, -1) - q * rf(11, 64, -1, -1)),
         -(rf(26, 49, -1, -1) + qp(8) * rf(1, 74, -1, -1))]
    V = [(rf(37, 38, -1, -1) + qp(4) * rf(13, 62, -1, -1)),
         (rf(32, 43, -1, -1) + qp(6) * rf(7, 68, -1, -1)),
         -q * (rf(23, 52, -1, -1) - qp(7) * rf(2, 73, -1, -1)),
         -(rf(28, 47, -1, -1) + q * rf(22, 53, -1, -1)),
         -qp(2) * (rf(17, 58, -1, -1) - qp(3) * rf(8, 67, -1, -1))]
    inv = 1 / fm(1)
    bad = []
    for name, tab, comp in (("u", m.TU, U), ("v", m.TV, V)):
        for r in range(5):
            c = ints(comp[r] * inv)
            for k in range(20):
                n = 5 * k + r
                if n <= 100 and tab[n] != c[k]:
                    bad.append("%s_%d" % (name, n))
    ok = set(bad) <= {"u_98", "v_94"}
    return ok, "202 cells (n = 0..100); differing: %s (the two recorded slips p049-05, p049-06)" % (", ".join(bad) or "none")


def c25():
    # the two theta quotients of page 50 are reciprocal; with A + B of page 54
    a = rf(4, 11, -1, -1) - q * rf(1, 14, -1, -1)       # numerator of p050-01
    b = rf(7, 8, -1, -1) + q * rf(2, 13, -1, -1)        # numerator of p050-02 = A + B of page 54
    ok1, d1 = full(a * b, fm(5) ** 2)
    ok2, _ = full(b, rf(2, 3, -1, -1) * fm(5) / rf(1, 4, -1, -1))
    ok3, _ = full(a / fm(5), H() / G())
    return ok1 and ok2 and ok3, d1


def c26():
    # Rogers-Ramanujan identities as the dictionary between page 47 (u, v as sums) and
    # page 20 (B, C as products)
    ok1, d1 = full(Gsum() * fm(5), B20())
    ok2, _ = full(Hsum() * fm(5), C20())
    return ok1 and ok2, d1


def c27():
    # p048-10, -11, -12 together give 1/rho^5 - 11 - rho^5 = f^6(-x)/(x f^6(-x^5)), i.e. p055-12
    u, v = Gsum(), Hsum()
    ok1, d1 = full(u ** 11 * v - q * q * u * v ** 11, 1 + 11 * q * u ** 6 * v ** 6)
    # the product of the two series of page 48, written with u, v:
    # rho = x^(1/5) v/u, so (3/rho^2 + rho^3) x^(2/5) = (3u^5 + x v^5)/(u^3 v^2), and
    # (1/rho^3 - 3 rho^2) x^(3/5) = (u^5 - 3x v^5)/(u^2 v^3)
    s1 = (3 * u ** 5 + q * v ** 5) / (u ** 3 * v ** 2) * fm(5) ** 3
    s2 = (u ** 5 - 3 * q * v ** 5) / (u ** 2 * v ** 3) * fm(5) ** 3
    ok2, _ = full(s1 * s2, 3 * fm(1) ** 6 + 25 * q * fm(5) ** 6)
    ok3, _ = full(s1, side("p048-10", 0))
    return ok1 and ok2 and ok3, d1


def c28():
    # page 44 (P at level 5, with the radical) + pages 48/55: 5 P(x^5) - P(x) = 4 f^4(-x) (G^10 + x^2 H^10)
    lam = q * fm(5) ** 6 / fm(1) ** 6
    rad2 = 1 + 22 * lam + 125 * lam * lam
    g = G() ** 10 + q * q * H() ** 10
    ok1, d1 = full((g * fm(5) / fm(1)) ** 2, rad2)
    ok2, _ = full(5 * P_(5) - P_(1), 4 * fm(1) ** 4 * g)
    return ok1 and ok2, d1


def c29():
    # Q of page 50 and R of page 51 at level 5: Q^3 - R^2 = 1728 x f^24(-x)
    X, Y, Z = fm(1) ** 10 / fm(5) ** 2, q * fm(1) ** 4 * fm(5) ** 4, q * q * fm(5) ** 10 / fm(1) ** 2
    Q50 = X + 250 * Y + 3125 * Z                                           # p050-22
    lam = q * fm(5) ** 6 / fm(1) ** 6
    br = fm(1) ** 15 / fm(5) ** 3 - 500 * q * fm(1) ** 9 * fm(5) ** 3 - 15625 * q * q * fm(1) ** 3 * fm(5) ** 9
    R2 = br * br * (1 + 22 * lam + 125 * lam * lam)                        # square of p051-11
    ok1, d1 = full(Q50 ** 3 - R2, 1728 * q * fm(1) ** 24)
    ok2, _ = full(Q50, Q_(1))
    return ok1 and ok2, d1


def c30():
    # the same at level 7 (page 53): holds with the denominator f(-x) of the corrected rows,
    # fails with the f(-x^7) written in the ink
    def qr(den):
        X, Y, Z = fm(1) ** 7 / fm(7), q * fm(1) ** 3 * fm(7) ** 3, q * q * fm(7) ** 7 / den
        q3 = (X + 245 * Y + 2401 * Z) ** 3 * (X + 13 * Y + 49 * Z)        # cube of p053-06
        a, b = X - 245 * Y - 7203 * Z, 98 * Y + 2744 * Z                 # p053-08: a - b sqrt7
        return q3 - (a * a - 7 * b * b) ** 2
    good = agree(qr(fm(1)), 1728 * q * fm(1) ** 24)
    ink = agree(qr(fm(7)), 1728 * q * fm(1) ** 24)
    return good == N and ink < N, "corrected: agree on %d of %d; as inked: first difference at x^%d" % (good, N, ink)


def c31():
    # page 116's phi(x) (not a theta function) in the fixed notation, and pages 116 + 117 combined
    p116 = eis_odd()
    ok1, d1 = full(p116, 2 * P_(2) - P_(1))
    ok2, _ = full(p116, phi() ** 4 + 16 * q * psi(2) ** 4)
    ok3, _ = full(p116 ** 2, 4 * Q_(2) - 3 * phi(1, -1) ** 8)             # from p116-04 and p117-01
    ok4, _ = full(Q_(2), phi(1, -1) ** 8 + 16 * q * psi() ** 8)           # from p117-01 and p117-02
    ok5, _ = full(49 * (Q_(1) + 4 * Q_(2)) ** 3, 125 * (8 * R_(2) - R_(1)) ** 2)   # from p116-04 and p116-05
    return ok1 and ok2 and ok3 and ok4 and ok5, d1


def eis_odd():
    """phi(x) of p116-01: 1 + 24 sum_{k odd} k x^k/(1 - x^k)."""
    c = [Fr(0)] * N
    c[0] = Fr(1)
    for k in range(1, N, 2):
        j = 1
        while k * j < N:
            c[k * j] += 24 * k
            j += 1
    return PS(c)


def c32():
    # the coefficients of 1/E_6 are written on page 104 and again on page 126
    t104, t126 = page(104).TABLE, page(126).PAGE
    bad = [i for i, (a, b) in enumerate(zip(t104, t126)) if a != b]
    return len(t104) == len(t126) == 13 and not bad, "13 integers (up to 33 digits); differing: %s" % (bad or "none")


def c33():
    # sixth order phi (page 13): page 2 and page 4 give two Lambert-series forms
    r2 = side("p002-02", 1) / fm(1)
    r4 = side("p004-05", 1) / rf(1, 2)
    ok1, d1 = full(r2, r4)
    ok2, _ = full(r2, phi6())
    return ok1 and ok2, d1


def c34():
    # pages 6 and 16 state the same three identities
    pairs = (("p006-01", "p016-06"), ("p006-04", "p016-04"), ("p006-05", "p016-05"))
    ok, det = True, ""
    for a, b in pairs:
        for k in (0, 1):
            o, det = full(side(a, k), side(b, k))
            ok = ok and o
    return ok, det + " (three identities, both sides)"


def c35():
    # one false theta series, three shapes: page 13, page 29 at a = 1, continued fraction of page 44
    ft = PS([0])
    n = 0
    while n * (n + 1) // 2 < N:
        ft = ft + (-1) ** n * qp(n * (n + 1) // 2)
        n += 1
    s13 = S(lambda n: n * (n + 1), lambda n: (-1) ** n * poch(1, n, 2) / poch(1, 2 * n + 1, 1, -1))   # p013-01
    s29 = S(lambda n: n, lambda n: (-1) ** n * poch(1, n, 2, -1) / poch(2, n, 2, -1))            # p029-01, a = 1
    # p044-06: 1/(1 + x/(1 + (x^2 - x)/(1 + x^3/(1 + (x^4 - x^2)/(1 + ...)))))
    cf = PS([1])
    for k in range(2 * N, 0, -1):
        num = qp(k) if k % 2 else qp(k) - qp(k // 2)
        cf = 1 + num / cf
    cf = 1 / cf
    ok1, d1 = full(s13, ft)
    ok2, _ = full(s29, s13)
    ok3, _ = full(cf, ft)
    return ok1 and ok2 and ok3, d1


def c36():
    # cubic theta functions: a(q) of the letter of page 93, c(q) of page 47, a^3 = b^3 + c^3 of p054-13
    a = PS([1])
    for n in range(1, N):
        chi = (0, 1, -1)[n % 3]
        if chi:
            a = a + 6 * chi * qp(n) / (1 - qp(n))                              # p093-04
    L47 = PS([0])
    for n in range(0, N):
        L47 = L47 + qp(n) / (1 - qp(3 * n + 1)) - qp(2 * n + 1) / (1 - qp(3 * n + 2))   # p047-01
    b = fm(1) ** 3 / fm(3)
    ok1, d1 = full(a ** 3, b ** 3 + 27 * q * L47 ** 3)
    ok2, _ = full(a, psi() ** 3 / psi(3) + 3 * q * psi(3) ** 3 / psi())        # p054-13, right side
    ok3, _ = full(L47, fm(3) ** 3 / fm(1))
    return ok1 and ok2 and ok3, d1


def c37():
    # expansions written by hand on pages 60 and 79 (rows NOT_CHECKED in the ledger) against the
    # closed forms of pages 19 and 79
    w60 = list(page(60).W13[:9])                      # p060-13: 1 + 2q^2 + ... + 3q^8
    w79_07 = [1, 0, 2, 1, 2, 1, 2, 1, 3, 2]                                      # p079-07
    w79_05 = [1, 1, 1, 1, 2, 0, 1, 1, 2, 1]                                      # p079-05 (after the "2 +")
    w79_01 = [0, 1, -1, 1, 0, 0, 0, 1, 0, 1, -1, 1, -1, 2]                       # p079-01
    t1 = ints(rf(2, 3) / prodres((2, 8), 10))                                   # p019-01: phi_0(-q) + Phi
    t2 = ints(phi(5, -1) / prodres((1, 4), 5))                                  # p019-05: f_0 + 2 Phi(q^2)
    t3 = ints(q * rf(1, 9, -1, -1) / prodres((2, 3), 5))                        # p019-03: psi_0 - Phi(q^2)
    res = [w60 == t1[:9], w79_07 == t1[:10], w79_05 == t2[:10], w79_01 == t3[:14]]
    return all(res), "9 + 10 + 10 + 14 written coefficients; p060-13 %s, p079-07 %s, p079-05 %s, p079-01 %s" % tuple(
        "agrees" if r else "DIFFERS" for r in res)


def c38():
    # engine: quintuple product, sum_n (-1)^n q^(n(3n-1)/2) z^(3n) (1 + z q^n)
    #         = (q;q)_inf (z^2, q/z^2; q)_inf / (z, q/z; q)_inf,
    # at (q, z) = (x^5, x) and (x^5, x^2): the two pairs "A, B" of page 54 and the numerators of page 50
    def lhs(Q, z):
        out = PS([0])
        for n in range(-12, 13):
            e = Q * n * (3 * n - 1) // 2 + 3 * z * n
            if 0 <= e < N:
                out = out + (-1) ** n * qp(e)
            if 0 <= e + z + Q * n < N:
                out = out + (-1) ** n * qp(e + z + Q * n)
        return out

    def rhs(Q, z):
        qq = q ** Q
        return (qpoch(qq, None, qq) * qpoch(q ** (2 * z), None, qq) * qpoch(q ** (Q - 2 * z), None, qq)
                / (qpoch(q ** z, None, qq) * qpoch(q ** (Q - z), None, qq)))
    ok1, d1 = full(lhs(5, 1), rhs(5, 1))
    ok2, _ = full(lhs(5, 2), rhs(5, 2))
    ok3, _ = full(lhs(5, 1), rf(7, 8, -1, -1) + q * rf(2, 13, -1, -1))            # A + B of p054-01; p050-02; p060-06
    ok4, _ = full(lhs(5, 2), rf(4, 11, -1, -1) - q * rf(1, 14, -1, -1))           # A - B of p054-07; p050-01
    ok5, _ = full(side("p054-01", 0), lhs(5, 1))
    ok6, _ = full(side("p054-07", 0), lhs(5, 2))
    return ok1 and ok2 and ok3 and ok4 and ok5 and ok6, d1


def c39():
    # engine: Bailey's lemma in the limit form  sum a^n q^(n^2) beta_n = (1/(aq;q)_inf) sum a^n q^(n^2) alpha_n
    # with a = 1, alpha_0 = 1, alpha_n = (-1)^n q^(n(3n-1)/2) (1 + q^n), beta_n = sum_r alpha_r/((q)_(n-r) (q)_(n+r));
    # then beta_n = 1/(q;q)_n and the lemma is the first Rogers-Ramanujan identity (u of page 47, B of page 20)
    alpha = [PS([1])] + [(-1) ** n * (qp(n * (3 * n - 1) // 2) + qp(n * (3 * n + 1) // 2)) for n in range(1, 9)]
    ok = True
    for n in range(0, 8):
        beta = sum((alpha[r] / (poch(1, n - r) * poch(1, n + r)) for r in range(n + 1)), PS([0]))
        ok = ok and agree(beta, 1 / poch(1, n)) == N
    lhs = Gsum()
    rhs = sum((qp(n * n) * alpha[n] for n in range(0, 8)), PS([0])) / fm(1)
    ok2, d2 = full(lhs, rhs)
    ok3, _ = full(rhs, G())
    return ok and ok2 and ok3, d2


def c40():
    # engine: Heine's transformation  2phi1(a, b; c; q, z) = (b, az; q)_inf/(c, z; q)_inf * 2phi1(c/b, z; az; q, b)
    # at a = 2, b = 3q, c = 5q^2, z = q/7 (b and z of positive order, so both sides are formal power series)
    a, b, c, z = PS([2]), 3 * q, 5 * q * q, q * Fr(1, 7)

    def phi21(A, B, C, Z):
        out, term = PS([0]), PS([1])
        for n in range(0, N + 1):
            out = out + term
            qn = qp(n) if n < N else PS([0])
            term = term * (1 - A * qn) * (1 - B * qn) / ((1 - qn * q) * (1 - C * qn)) * Z
        return out
    lhs = phi21(a, b, c, z)
    rhs = qpoch(b) * qpoch(a * z) / (qpoch(c) * qpoch(z)) * phi21(c / b, z, a * z, b)
    return full(lhs, rhs)


TESTS = [
    ("C01", "p020-11 p023-07 p060-03 p130-14 p130-15", "chi_0 of the last letter is the series of pages 20, 23 and 60", c01),
    ("C02", "p085-01 p019-05 p130-11", "Lambert series of page 85 for 1 + Phi, put into the formula of page 19 for f_0", c02),
    ("C03", "p017-02 p069-01 p129-02 p130-06 p130-10", "third order chi: table of page 69 = relation of page 17 = margin of page 130", c03),
    ("C04", "p019-01 p020-11 p020-13 p131-01 p131-02", "phi_0(-q) + chi_0 = 2 F_0 with pages 19, 20 leaves a theta relation for A(q)", c04),
    ("C05", "p019-02 p020-12 p020-14 p131-08 p131-10 p131-11", "second family: chi_1 = 2 F_1 + phi_1(-q)/q (not written in the letter) and its theta relation for D(q)", c05),
    ("C06", "p019-01 p019-05 p131-05", "pages 19 and 131 give theta_4(q) + theta_4(q^5) as a product", c06),
    ("C07", "p056-08 p019-01 p019-05 p131-05", "that product is p056-08 with x -> -q", c07),
    ("C08", "p019-05 p023-09 p079-05b", "f_0 + 2 Phi(q^2): pages 19, 23, 79 give the same function", c08),
    ("C09", "p019-03 p079-01b", "psi_0 - Phi(q^2): pages 19 and 79", c09),
    ("C10", "p019-01 p023-10 p079-07b", "phi_0(-q) + Phi(q): pages 19, 23, 79", c10),
    ("C11", "p020-05 p020-11 p054-01 p060-03 p060-06", "A(q) of page 20 = quotient of page 60 = its second form (A + B of page 54); chi_0 = 2 + 3 Phi - A", c11),
    ("C12", "p022-05 p131-05", "page 22 and the last letter: the same relation for f_0 and phi_0", c12),
    ("C13", "p022-04 p022-06 p131-03 p131-06", "p022-06 = p131-06 and p022-04 = p131-03 (q -> -q)", c13),
    ("C14", "p022-01 p022-02 p022-03 p131-07..11", "page 22 holds the second-family relations announced on page 131", c14),
    ("C15", "p058-01..18 p018-04 p020-03", "crank coefficients of page 58 at zeta_5 = 5-dissection of pages 18/20", c15),
    ("C16", "p058-01..18 p071-18c..23c p085-03b", "crank coefficients of page 58 at zeta_7 = 7-dissection of page 71 = table of page 85", c16),
    ("C17", "p058-01..18 p070-02a..11a", "crank coefficients of page 58 at zeta_11 = 11-dissection of page 70", c17),
    ("C18", "p087-04 p088-04 p071-18d..23d", "p(n) mod 7 as tabulated (pages 87-88) = integers x quotients of page 71", c18),
    ("C19", "p087-05 p088-05 p070-03b..11b", "p(n) mod 11 as tabulated (pages 87-88) = integers x quotients of page 70", c19),
    ("C20", "p063-02 p064-07 p070-02a p070-06b", "expansions of pages 63, 64 = terms q^0, q^(4/11) of page 70, via p(11n), p(11n+4) mod 11", c20),
    ("C21", "p020-04 p020-11 p023-02 p080-06", "rank at the second fifth root, component 0: pages 20, 23, 80", c21),
    ("C22", "p020-04d p020-12 p023-05 p074-12b", "rank at the second fifth root, component 3: pages 20, 23, 74", c22),
    ("C23", "p049-03 p049-04 p049-05 p049-06", "tables u_n, v_n of page 49 as written are reciprocal series; locates the two slips", c23),
    ("C24", "p049-03..06 p050-05..14", "table of page 49 as written = 5-dissection of page 50", c24),
    ("C25", "p050-01 p050-02 p054-01", "the two theta quotients of page 50 are reciprocal (A + B of page 54)", c25),
    ("C26", "p047-02 p020-06 p020-07", "Rogers-Ramanujan identities: u, v of page 47 (sums) = B, C of page 20 (products)", c26),
    ("C27", "p048-10 p048-11 p048-12 p055-12", "the three series relations of page 48 give the relation G^11 H - x^2 G H^11 of page 55", c27),
    ("C28", "p044-01 p044-02 p048-12 p055-12", "the radical of page 44 is (G^10 + x^2 H^10) f(-x^5)/f(-x); 5P(x^5) - P(x)", c28),
    ("C29", "p050-22 p051-11", "Q of page 50 and R of page 51 (level 5): Q^3 - R^2 = 1728 x f^24(-x)", c29),
    ("C30", "p053-06 p053-08", "Q, R of page 53 (level 7): Q^3 - R^2 = 1728 x f^24(-x) with f(-x), not with the inked f(-x^7)", c30),
    ("C31", "p116-01 p116-04 p116-05 p117-01 p117-02 p044-01", "phi(x) of page 116 = 2P(x^2) - P(x) = phi^4(x) + 16x psi^4(x^2); pages 116 + 117 combined", c31),
    ("C32", "p104-01 p126-01", "coefficients of 1/E_6: table of page 104 = table of page 126", c32),
    ("C33", "p002-02 p004-05 p013-07", "sixth order phi of page 13: Lambert-series forms of pages 2 and 4", c33),
    ("C34", "p006-01 p006-04 p006-05 p016-04 p016-05 p016-06", "pages 6 and 16 state the same three identities", c34),
    ("C35", "p013-01 p029-01 p044-06", "false theta 1 - q + q^3 - q^6 + ...: pages 13, 29 (a = 1), continued fraction of page 44", c35),
    ("C36", "p093-04 p047-01 p054-13", "cubic theta functions: a(q) (letter, page 93), c(q) (page 47), a^3 = b^3 + c^3 (page 54)", c36),
    ("C37", "p060-13 p079-01 p079-05 p079-07 p019-01 p019-03 p019-05", "hand expansions of pages 60 and 79 = closed forms of page 19", c37),
    ("C38", "p054-01 p054-07 p050-01 p050-02 p060-06", "engine: the quintuple product at (x^5, x), (x^5, x^2) gives A + B, A - B of page 54 and the numerators of page 50", c38),
    ("C39", "p047-02 p020-06", "engine: Bailey's lemma with the Rogers-Ramanujan pair (beta_n = 1/(q;q)_n) gives the first Rogers-Ramanujan identity", c39),
    ("C40", "(statement of section 2)", "engine: Heine's transformation as stated, at a = 2, b = 3q, c = 5q^2, z = q/7", c40),
]


# Negative controls: the same comparisons with one deliberate error. Each must be REJECTED; a
# control that is accepted means the comparison machinery is too weak, and the run fails.
def k01():
    # C02 with the convention of page 18 (no "-1" in Phi)
    return full(f0(), phi(5, -1) / prodres((1, 4), 5) - 2 * sub(Phi() + 1, 2))


def k02():
    # C06 with the product taken to the modulus 10 instead of 20
    return full(phi(1, -1) + phi(5, -1), 2 * rf(4, 6) * prodres((1, 4), 5) / prodres((4, 6), 10))


def k03():
    # C26 with the two Rogers-Ramanujan sums exchanged
    return full(Hsum() * fm(5), B20())


def k04():
    # C18 with the integers beside the quotients of page 71 shifted by one place
    rows = _table_cells()
    labs = [T7[r][2] for r in sorted(T7)]
    labs = labs[1:] + labs[:1]
    series = {r: [x % 7 for x in ints(l * quot(7, T7[r][0], T7[r][1]))] for r, l in zip(sorted(T7), labs)}
    bad = sum(1 for n, c in rows.items() if c[3] is not None and c[3] != (series[n % 7][n // 7] if n % 7 in series else 0))
    return bad == 0, "%d cells differ" % bad


CONTROLS = [
    ("K01", "C02 with Phi of page 18 (no -1)", k01),
    ("K02", "C06 with modulus 10 for 20", k02),
    ("K03", "C26 with u and v exchanged", k03),
    ("K04", "C18 with the integers of page 71 shifted", k04),
]


def main():
    only = set(sys.argv[1:])
    t0 = time.time()
    n_pass = n_fail = 0
    for name, ids, desc, fn in TESTS:
        if only and name not in only:
            continue
        qcheck.set_precision(N)
        try:
            ok, detail = fn()
        except Exception as ex:      # a test that crashes verifies nothing
            ok, detail = False, "raised %s: %s" % (type(ex).__name__, ex)
        if ok:
            n_pass += 1
        else:
            n_fail += 1
        print("%s %s | %s | %s | %s" % ("PASS" if ok else "FAIL", name, ids, desc, detail))
    n_ctrl = n_leak = 0
    for name, desc, fn in CONTROLS:
        if only and name not in only:
            continue
        qcheck.set_precision(N)
        ok, detail = fn()
        n_ctrl += 1
        n_leak += 1 if ok else 0
        print("%s %s | negative control: %s | %s" % ("LEAK" if ok else "REJECTED", name, desc, detail))
    print("coherence: %d tests, %d PASS, %d FAIL; %d negative controls, %d rejected, %d accepted by mistake (%.0f s)" % (
        n_pass + n_fail, n_pass, n_fail, n_ctrl, n_ctrl - n_leak, n_leak, time.time() - t0))
    return 1 if (n_fail or n_leak) else 0


if __name__ == "__main__":
    sys.exit(main())
