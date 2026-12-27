"""EXPLORATION (tier X, 130-digit decimals, no certified error bound): is

    psi1(e^-t) = M(t) [ phi0(-p^2) + ((sqrt 5 - 1)/2) p^(-4/5) phi1(-p^2) ] - e^(11t/60) J(t),   p = e^(-pi^2/t),

an exact identity?  psi1(q) = sum q^(n(n+1)/2) (-q;q)_n,  phi0(q) = sum q^(n^2) (-q;q^2)_n,
phi1(q) = sum q^((n+1)^2) (-q;q^2)_n  (Ramanujan's fifth-order mock theta functions),
J(t) = pi^(-1/2) int e^(-x^2) cosh(3wx)/(2cosh(10wx) - 1) dx,  w = sqrt(t/15).
Large t makes many terms of phi0 and phi1 count, so it tests the whole series and not only the first terms.
"""
import sys
from decimal import Decimal as D, getcontext
from pathlib import Path
src = (Path(__file__).resolve().parent / "explore_mordell.py").read_text().split('print("t ')[0]
sys.argv = [sys.argv[0]] + sys.argv[1:]
exec(src)
PHI = (D(5).sqrt() - 1) / 2


def phi01(q):
    """phi0(q) and phi1(q) for |q| < 1 (q may be negative)."""
    s0 = D(1); s1 = D(0); prod = D(1); n = 0
    while True:
        # term n of phi1 uses (-q;q^2)_n, term n+1 of phi0 uses (-q;q^2)_(n+1)
        s1 += q ** ((n + 1) ** 2) * prod
        prod *= 1 + q ** (2 * n + 1)
        n += 1
        t0 = q ** (n * n) * prod
        s0 += t0
        if abs(q) ** (n * n) < D(10) ** -125:
            return s0, s1


rows = []
for ts in (sys.argv[1:] or ["64", "32", "16", "8", "4", "2", "1", "1/2"]):
    num, _, den = ts.partition("/")
    t = D(num) / D(den or 1)
    p = (-PI * PI / t).exp()
    f0, f1 = phi01(-p * p)
    m = M(t)
    rhs = m * (f0 + PHI * f1 / p ** D("0.8")) - (11 * t / 60).exp() * J(t)
    g = G(t)
    rows.append((ts, g, rhs))
    print(f"t = {ts:4s}  p^2 = {float(p*p):.4f}  psi1 = {str(g)[:28]}  right side = {str(rhs)[:28]}  difference = {float(g - rhs): .3e}")
