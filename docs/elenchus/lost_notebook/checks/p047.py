"""Exact checks for lost notebook page 47 (image lost_nb_p-083.jpg). x of the manuscript is q here."""
from qcheck import PS, q, qpoch, agree

x = q


def E(m):
    return qpoch(x**m, None, x**m)


def lam(a, b, c, e=0):
    """sum_{n>=0} x^(a n + e) / (1 - x^(b n + c))"""
    return sum(x**(a*n + e) / (1 - x**(b*n + c)) for n in range(60) if a*n + e < 60)


def lam2(expo, m):
    """sum_{n>=0} x^expo(n) (1 + x^m(n)) / (1 - x^m(n))"""
    return sum(x**expo(n) * (1 + x**m(n)) / (1 - x**m(n)) for n in range(8) if expo(n) < 60)


u = lambda: sum(x**(n*n) / qpoch(x, n) for n in range(8))
v = lambda: sum(x**(n*n+n) / qpoch(x, n) for n in range(8))
T0 = lambda: E(3)**3 / E(1)
T1 = lambda: E(5)**2 * u()
T2 = lambda: E(5)**2 * v()
T3 = lambda: E(5)**2 * u()**2 / v()
T4 = lambda: E(5)**2 * v()**2 / u()


def rr_cf():
    t = PS([1])
    for k in range(60, 0, -1):
        t = 1 + x**k / t
    return 1 / t


def L1():
    return lam(1, 5, 2) - lam(4, 5, 3, 2)      # (1), Lambert form of p047-03


def L2():
    return lam(3, 5, 1) - lam(2, 5, 4, 1)      # (2), p047-04


def L3():
    return lam(1, 5, 1) - lam(4, 5, 4, 3)      # (3), p047-05


def L4():
    return lam(2, 5, 2) - lam(3, 5, 3, 1)      # (4), p047-06


def c12():
    """Second reader: all four members of the chain, with (1)..(4) taken from their Lambert series
    (independent of u, v): C = (2)/(1), C^2 = (2)/(3), C^2 = (4)/(1), C^3 = (4)/(3), and C = v/u."""
    C = rr_cf()
    pairs = [(C * L1(), L2()), (C**2 * L3(), L2()), (C**2 * L1(), L4()), (C**3 * L3(), L4())]
    for l, r in pairs:
        if agree(l, r) < PS.N:
            return l, r
    return C, v() / u()


CHECKS = {
    "p047-01": lambda: (T0(), lam(1, 3, 1) - lam(2, 3, 2, 1)),
    "p047-03": lambda: (T1(), lam(1, 5, 2) - lam(4, 5, 3, 2)),
    "p047-04": lambda: (T2(), lam(3, 5, 1) - lam(2, 5, 4, 1)),
    "p047-05": lambda: (T3(), lam(1, 5, 1) - lam(4, 5, 4, 3)),
    "p047-06": lambda: (T4(), lam(2, 5, 2) - lam(3, 5, 3, 1)),
    "p047-07": lambda: (T0(), lam2(lambda n: n*(3*n+2), lambda n: 3*n+1)
                        - lam2(lambda n: (n+1)*(3*n+1), lambda n: 3*n+2)),
    "p047-08": lambda: (T1(), lam(2, 5, 1) - lam(3, 5, 4, 2)),
    "p047-09": lambda: (T2(), lam(1, 5, 3) - lam(4, 5, 2, 1)),
    "p047-10": lambda: (T3(), lam2(lambda n: n*(5*n+2), lambda n: 5*n+1)
                        - lam2(lambda n: (n+1)*(5*n+3), lambda n: 5*n+4)),
    "p047-11": lambda: (T4(), lam2(lambda n: n*(5*n+4), lambda n: 5*n+2)
                        - lam2(lambda n: (n+1)*(5*n+1), lambda n: 5*n+3)),
    "p047-12": c12,
    "p047-13": lambda: (T1(), lam(4, 10, 1) - lam(6, 10, 9, 5)),
    "p047-14": lambda: (T2(), lam(2, 10, 3) - lam(8, 10, 7, 5)),
}
