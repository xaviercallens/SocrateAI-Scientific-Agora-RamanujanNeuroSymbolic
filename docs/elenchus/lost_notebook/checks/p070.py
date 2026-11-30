"""Exact checks for lost-notebook manuscript page 070 (image lost_nb_p-106.jpg).

Run through tools/lost_notebook/validate_ledger.py (qcheck on sys.path, precision 60).

The page lists ten terms q^(r/11) * (quotient), each with a small integer written at the right.
No left-hand side is written. Two things are checked for each term, both with the page's own
notation as fixed by its first (struck) line:
    (11) = (q^11; q^11)_inf,   (a, 11-a) = (q^a; q^11)_inf (q^(11-a); q^11)_inf.

"a" ids (identification, not written on the page): the 11-dissection of the crank generating
function F(z, q) = (q;q)_inf / ((zq;q)_inf (q/z;q)_inf) at z = an 11th root of unity.
With M(k,11,n) the number of partitions of n with crank = k mod 11 (generating-function
convention), the component of residue r is
    sum_n sum_k M(k,11,11n+r) z^k q^n = sum_{k=1..5} (z^k + z^-k) * D_k(q),
    D_k(q) = sum_n (M(k,11,11n+r) - M(0,11,11n+r)) q^n.
The check returns lhs = sum_k 2^(k-1) D_k(q) and rhs = (sum_k 2^(k-1) c_k) * q^s * quotient,
where the integers c_k (table LEAD) are the first non-zero coefficients of the D_k. They were
obtained by computation, so the first coefficient agrees by construction; the other 59 do not.
Since the five D_k are checked through one fixed integer combination, this is a necessary
condition for "component r = c_r(z) * quotient", strong but not the full statement.

"b" ids (the integer written at the right of each term): the congruence
    sum_n p(11n+r) q^n = label * q^s * quotient   (mod 11),
checked exactly by reducing both sides to residues 0..10.

A finite agreement is evidence for the reading, not a proof.
"""
from qcheck import PS, q, qpoch, agree

N = 60
P = 11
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
    """(a, 11-a) = (q^a; q^11)_inf (q^(11-a); q^11)_inf ; a = 0 gives (11) = (q^11; q^11)_inf."""
    if a == 0:
        return qpoch(q ** P, None, q ** P)
    return qpoch(q ** a, None, q ** P) * qpoch(q ** (P - a), None, q ** P)


def quot(num, den):
    r = pair(0)
    for a in num:
        r = r * pair(a)
    for a in den:
        r = r / pair(a)
    return r


# residue r -> (shift s, numerator pairs, denominator pairs, label on the page, LEAD c_1..c_5)
TERMS = {
    0: (0, [], [1], None, (-1, -1, -1, -1, -1)),
    1: (0, [5], [2, 3], 1, (2, 1, 1, 1, 1)),
    2: (0, [3], [1, 4], 2, (0, 1, 0, 0, 0)),
    3: (0, [2], [1, 3], 3, (-1, -1, 0, -1, -1)),
    4: (0, [], [2], 5, (-1, 0, -1, 0, -1)),
    5: (0, [4], [2, 5], 7, (0, -1, 0, -1, 0)),
    7: (0, [], [3], 4, (1, 0, 0, 1, 0)),
    8: (1, [1], [4, 5], 6, (1, 0, 1, 1, 0)),
    9: (0, [], [4], 8, (1, 1, 1, 0, 1)),
    10: (0, [], [5], 9, (0, 0, -1, 0, 0)),
}


def crank(r):
    def f():
        s, num, den, _, lead = TERMS[r]
        _, d = _data()
        lhs = [sum(2 ** (k - 1) * d[k][P * n + r] for k in d) for n in range(N)]
        c = sum(2 ** (k - 1) * lead[k - 1] for k in d)
        return PS(lhs), c * q ** s * quot(num, den)
    return f


def label(r):
    def f():
        s, num, den, lab, _ = TERMS[r]
        part, _ = _data()
        lhs = [part[P * n + r] % P for n in range(N)]
        rhs = (lab * q ** s * quot(num, den)).ints()
        return PS(lhs), PS([x % P for x in rhs])
    return f


IDS = {0: "02", 1: "03", 2: "04", 3: "05", 4: "06", 5: "07", 7: "08", 8: "09", 9: "10", 10: "11"}
CHECKS = {}
for _r, _i in IDS.items():
    CHECKS["p070-%sa" % _i] = crank(_r)
    if TERMS[_r][3] is not None:
        CHECKS["p070-%sb" % _i] = label(_r)
