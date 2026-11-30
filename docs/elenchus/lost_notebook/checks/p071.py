"""Exact checks for lost-notebook manuscript page 071 (image lost_nb_p-107.jpg).

Run through tools/lost_notebook/validate_ledger.py (qcheck on sys.path, precision 60).

The lower right of the page carries (written upside down) a list numbered 0, 1, 2, 3, 4, 6 of
quotients in the notation of manuscript page 70, here to the modulus 7:
    (7) = (q^7; q^7)_inf,   (a, 7-a) = (q^a; q^7)_inf (q^(7-a); q^7)_inf,
each followed by a small integer. No left-hand side is written. As on page 70:

"a"/"c" ids (identification, not written on the page): residue-r component of the crank
generating function at a 7th root of unity z,
    sum_n sum_k M(k,7,7n+r) z^k q^n = sum_{k=1..3} (z^k + z^-k) D_k(q),
    D_k(q) = sum_n (M(k,7,7n+r) - M(0,7,7n+r)) q^n.
lhs = sum_k 2^(k-1) D_k(q), rhs = (sum_k 2^(k-1) c_k) * quotient, the c_k (table LEAD) being
the first coefficients of the D_k, obtained by computation: the first coefficient agrees by
construction, the other 59 do not. One fixed integer combination of the D_k is tested, which
is a necessary condition for "component r = c_r(z) * quotient".

"b"/"d" ids (the integer written beside each quotient): the congruence
    sum_n p(7n+r) q^n = label * quotient   (mod 7), both sides reduced to residues 0..6.

Entry 6 is checked twice: as written, without the factor (7) (ids 23a, 23b), and with the
factor (7) supplied (ids 23c, 23d). Entry 0 has its numerator struck out; ids 18c, 18d use the
numerator (3,4)(7), first supplied by computation; the second reader finds the ink under the
strokes compatible with it ((3 [?], 4)(7) [?]), see p071-18.

A finite agreement is evidence for the reading, not a proof.
"""
from qcheck import PS, q, qpoch, agree

N = 60
P = 7
L = P * (N + 2)


def _mul(a, b):
    out = [0] * L
    for i, x in enumerate(a):
        if x:
            for j in range(L - i):
                y = b[j]
                if y:
                    out[i + j] += x * y
    return out


def _partitions():
    p = [0] * L
    p[0] = 1
    for k in range(1, L):
        for n in range(k, L):
            p[n] += p[n - k]
    return p


_CACHE = {}


def _data():
    """PART[n] = p(n); D[k][n] = M(k,P,n) - M(0,P,n) for k = 1..(P-1)/2."""
    if not _CACHE:
        part = _partitions()
        # sum_n M(m,n) q^n = (1/(q;q)_inf) sum_{j>=1} (-1)^(j-1) q^(j(j-1)/2 + j|m|) (1 - q^j)
        s = [[0] * L for _ in range(P)]
        for m in range(-L, L + 1):
            j = 1
            while True:
                e = j * (j - 1) // 2 + j * abs(m)
                if e >= L:
                    break
                sg = 1 if j % 2 else -1
                s[m % P][e] += sg
                if e + j < L:
                    s[m % P][e + j] -= sg
                j += 1
        d = {}
        for k in range(1, P // 2 + 1):
            d[k] = _mul([x - y for x, y in zip(s[k], s[0])], part)
        _CACHE["part"], _CACHE["d"] = part, d
    return _CACHE["part"], _CACHE["d"]


def pair(a):
    """(a, 7-a) = (q^a; q^7)_inf (q^(7-a); q^7)_inf ; a = 0 gives (7) = (q^7; q^7)_inf."""
    if a == 0:
        return qpoch(q ** P, None, q ** P)
    return qpoch(q ** a, None, q ** P) * qpoch(q ** (P - a), None, q ** P)


def quot(num, den, eta=1):
    r = pair(0) ** eta
    for a in num:
        r = r * pair(a)
    for a in den:
        r = r / pair(a)
    return r


# id -> (residue r, numerator pairs, denominator pairs, power of (7), label, LEAD c_1..c_3)
TERMS = {
    "18": (0, [3], [1, 2], 1, 1, (-1, -1, -1)),   # numerator partly legible, see docstring
    "19": (1, [], [1], 1, 1, (2, 1, 1)),
    "20": (2, [2], [1, 3], 1, 2, (0, 1, 0)),
    "21": (3, [], [2], 1, 3, (-1, -1, 0)),
    "22": (4, [], [3], 1, 5, (-1, 0, 0)),
    "23w": (6, [1], [2, 3], 0, 4, (1, 0, 1)),     # as written: no factor (7)
    "23": (6, [1], [2, 3], 1, 4, (1, 0, 1)),      # factor (7) supplied
}


def crank(key):
    def f():
        r, num, den, eta, _, lead = TERMS[key]
        _, d = _data()
        lhs = [sum(2 ** (k - 1) * d[k][P * n + r] for k in d) for n in range(N)]
        c = sum(2 ** (k - 1) * lead[k - 1] for k in d)
        return PS(lhs), c * quot(num, den, eta)
    return f


def label(key):
    def f():
        r, num, den, eta, lab, _ = TERMS[key]
        part, _ = _data()
        lhs = [part[P * n + r] % P for n in range(N)]
        rhs = (lab * quot(num, den, eta)).ints()
        return PS(lhs), PS([x % P for x in rhs])
    return f


CHECKS = {
    "p071-18c": crank("18"), "p071-18d": label("18"),
    "p071-19a": crank("19"), "p071-19b": label("19"),
    "p071-20a": crank("20"), "p071-20b": label("20"),
    "p071-21a": crank("21"), "p071-21b": label("21"),
    "p071-22a": crank("22"), "p071-22b": label("22"),
    "p071-23a": crank("23w"), "p071-23b": label("23w"),
    "p071-23c": crank("23"), "p071-23d": label("23"),
}
