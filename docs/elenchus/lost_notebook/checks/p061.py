"""Exact checks for lost notebook page 61 (image lost_nb_p-097.jpg). See pages/p061.md and ledger/p061.json.

Tables (entries 01-08). lambda_n(x) is the coefficient of q^n in prod (1-q^k)/((1-x q^k)(1-q^k/x)),
a_k = x^k + x^-k. The lists on the page turn out to be the n <= NMAX for which lambda_n has a given residue
modulo a_2 (x^4 = -1) or modulo a_1 - 1 (x^2 = x - 1). A list is compared with the computed one as two
sequences: the k-th coefficient of each series is the k-th number of the list (so the 'series variable'
is only a position index; every list has fewer than 60 members and the comparison is exact and complete
for n <= NMAX = 320).
"""
from qcheck import PS, q, qpoch, agree  # noqa: F401

NMAX = 320
_R = {}


def residues(m):
    """lambda_n modulo the m-th cyclotomic polynomial, m = 8 (a_2) or 6 (a_1 - 1), for n <= NMAX."""
    if m not in _R:
        if m == 8:      # basis 1, x, x^2, x^3 ; x^4 = -1
            zero, one = (0, 0, 0, 0), (1, 0, 0, 0)
            up = lambda v: (-v[3], v[0], v[1], v[2])        # times x
            dn = lambda v: (v[1], v[2], v[3], -v[0])        # times 1/x
        else:           # basis 1, x ; x^2 = x - 1, 1/x = 1 - x
            zero, one = (0, 0), (1, 0)
            up = lambda v: (-v[1], v[0] + v[1])
            dn = lambda v: (v[0] + v[1], -v[0])
        add = lambda u, v: tuple(a + b for a, b in zip(u, v))
        sub = lambda u, v: tuple(a - b for a, b in zip(u, v))
        Fq = [zero] * (NMAX + 1)
        Fq[0] = one
        for k in range(1, NMAX + 1):
            for n in range(NMAX, k - 1, -1):
                Fq[n] = sub(Fq[n], Fq[n - k])
            for n in range(k, NMAX + 1):
                Fq[n] = add(Fq[n], up(Fq[n - k]))
            for n in range(k, NMAX + 1):
                Fq[n] = add(Fq[n], dn(Fq[n - k]))
        _R[m] = Fq
    return _R[m]


def cls(m, r):
    """All n with 1 <= n <= NMAX and lambda_n congruent to r."""
    R = residues(m)
    return [n for n in range(1, NMAX + 1) if R[n] == r]


def lists(m, r, written):
    return lambda: (PS(cls(m, r)), PS(sorted(written)))


T1 = [2, 8, 9, 10, 11, 15, 19, 21, 22, 25, 26, 27, 28, 30, 31, 34, 40, 42, 45, 46, 47, 50, 55, 57, 58, 59, 62,
      66, 70, 74, 75, 78, 79, 86, 94, 98, 106, 110, 122, 126, 130, 142, 154, 158, 170, 174, 206]
T2 = [14, 16, 18, 24, 32, 48, 56, 72, 82, 88, 90, 104, 114, 138, 146, 162, 178, 186, 194, 202, 210, 218, 226,
      234, 242, 250, 266]
T3 = [4, 6, 12, 20, 36, 38, 44, 52, 54, 60, 68, 76, 92, 102, 118, 134, 150, 166, 182, 190, 222, 238, 254, 270,
      286, 302]
T4 = [1, 7, 17, 23, 33, 39, 41, 49, 63, 71, 73, 81, 87, 89, 95, 105, 111, 119, 121, 127, 143, 159]
T5 = [3, 5, 13, 29, 35, 37, 43, 51, 53, 61, 67, 69, 77, 83, 85, 91, 93, 99, 107]
T5_STRUCK = [115, 123, 139, 155]
P1 = [12, 18, 24, 30, 42, 54] + [7, 31, 43, 49, 67, 73, 85, 10, 91, 97, 109] + [5, 11, 29, 35, 41, 47, 53, 59, 71]
M1 = [2, 20, 26, 32, 38, 56, 62, 68] + [3, 9, 15, 21, 27, 39] + [4, 16, 28, 40, 52, 64, 70, 130, 76, 94, 106, 118]
Z0 = [1, 6, 13, 19, 25, 37, 55, 61] + [8, 14, 44, 33] + [22, 34, 46, 58, 82]
Z0_STRUCK = [17, 23]

A1M = (-1, 1, 0, -1)     # a_1 - 1 = x + 1/x - 1 = -1 + x - x^3 modulo x^4 = -1


def trunc(s, d):
    return PS(PS._lift(s).c[: d + 1])


def part(r):
    """Component of (q^{1/3};q^{1/3})_inf = sum (-1)^n q^{n(3n-1)/6} on exponents congruent to r/3 mod 1,
    as a series in q with the factor q^{r/3} removed."""
    c = [0] * PS.N
    for n in range(-3 * PS.N, 3 * PS.N + 1):
        e = n * (3 * n - 1) // 2
        if e % 3 == r and (e - r) // 3 < PS.N:
            c[(e - r) // 3] += (-1) ** n
    return PS(c)


A0 = lambda: part(0)            # 1 - q^4 - q^5 + q^17 + q^19 - q^39 - q^42 + ...
A1 = lambda: -part(1)           # 1 - q^2 - q^7 + q^13 + q^23 - q^33 - q^48 + ...
A2 = lambda: -part(2)           # 1 - q - q^8 + q^11 + q^25 - q^30 - q^53 + ...
E = lambda: qpoch(q)


def poly(d):
    c = [0] * PS.N
    for e, v in d.items():
        c[e] = v
    return PS(c)


def dissect():
    """(q;q)_inf = A0(q^3) - q A1(q^3) - q^2 A2(q^3)."""
    return E(), A0().subs_pow(3) - q * A1().subs_pow(3) - q * q * A2().subs_pow(3)


def dissect_sq():
    """(q;q)_inf^2 = [A0^2 + 2 q A1 A2](q^3) - q [2 A0 A1 - q A2^2](q^3) - q^2 [2 A0 A2 - A1^2](q^3)."""
    a0, a1, a2 = A0(), A1(), A2()
    return E() * E(), ((a0 * a0 + 2 * q * a1 * a2).subs_pow(3) - q * (2 * a0 * a1 - q * a2 * a2).subs_pow(3)
                       - q * q * (2 * a0 * a2 - a1 * a1).subs_pow(3))


def zeros_cube():
    """Second reader. n <= NMAX with lambda_n = 0 at a primitive cube root of unity (a_1 + 1 = 0), i.e. the
    vanishing coefficients of (q;q)_inf^2/(q^3;q^3)_inf. Returned as [count, n_1, n_2, ...]."""
    N = NMAX + 1
    c = [0] * N
    c[0] = 1
    for k in range(1, N):
        for _ in range(2):
            for n in range(N - 1, k - 1, -1):
                c[n] -= c[n - k]
        if k % 3 == 0:
            for n in range(k, N):
                c[n] += c[n - k]
    z = [n for n in range(1, N) if c[n] == 0]
    return PS([len(z)] + z)


NUM12 = {0: 1, 1: 2, 2: -2, 3: -2, 5: -2, 8: -1}

CHECKS = {
    "p061-01": lists(8, (0, 0, 0, 0), T1),
    "p061-02": lists(8, (1, 0, 0, 0), T2),
    "p061-03": lists(8, (-1, 0, 0, 0), T3),
    "p061-03-corr": lists(8, (-1, 0, 0, 0), T3 + [214]),
    "p061-04": lists(8, A1M, T4),
    "p061-05": lists(8, tuple(-v for v in A1M), T5),
    "p061-05b": lists(8, tuple(-v for v in A1M), T5 + T5_STRUCK),
    "p061-06": lists(6, (1, 0), P1),
    "p061-07": lists(6, (-1, 0), M1),
    "p061-08": lists(6, (0, 0), Z0),
    "p061-08b": lists(6, (0, 0), Z0 + Z0_STRUCK),
    "p061-11": lambda: (trunc(E(), 39), poly({0: 1, 1: -1, 2: -1, 5: 1, 7: 1, 12: -1, 15: -1, 22: 1, 26: 1, 35: -1})),
    "p061-12": lambda: (trunc(poly(NUM12) / E(), 3), PS([1, 3, 2, 3])),
    "p061-12-id": lambda: (trunc(A0() * A0() + 2 * q * A1() * A2(), 8), poly(NUM12)),
    "p061-13-id": lambda: (trunc(2 * A0() * A2() - A1() * A1(), 3), PS([1, -2, 2])),
    "p061-14": dissect,
    "p061-15-id": dissect_sq,
    "p061-09": lambda: (zeros_cube(), PS([2, 14, 17])),
    # second reader: the fifth exponent is inked 20 (true value 23)
    "p061-16": lambda: (A1(), poly({0: 1, 2: -1, 7: -1, 13: 1, 20: 1, 33: -1, 48: -1})),
    "p061-16-corr": lambda: (A1(), poly({0: 1, 2: -1, 7: -1, 13: 1, 23: 1, 33: -1, 48: -1})),
    "p061-19-id": lambda: (trunc((1 - q ** 7) / (1 - q * q), 10), PS([1, 0, 1, 0, 1, 0, 1, -1, 1, -1, 1])),
    "p061-17": lambda: (A0(), poly({0: 1, 4: -1, 5: -1, 17: 1, 19: 1, 39: -1, 42: -1})),
    "p061-18": lambda: (trunc((2 * A0() * A2() - A1() * A1()) / E(), 3), PS([1, -1, 2, 1])),
}
