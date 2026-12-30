#!/usr/bin/env python3
"""T3 / H135, m registries: the limit x -> 1 of the Hermite certificate.

As x -> 1 the Hermite data at the node u_1 = cos(2 pi/m) dominate (Theta(u_j) ~ exp(-pi^2 j^2/(m^2 eps)) and the
derivative/value ratio at u_1 grows like 1/eps), so the sign pattern of the Chebyshev coefficients of Q tends to that of
    l(u) = (T_m(u) - 1) / ((u - 1)(u - u_1)),
the Hermite basis polynomial for the derivative datum at u_1 (up to a positive constant).
We print the Chebyshev coefficients of l (exact rational arithmetic is not needed: mpmath 50 digits, Chebyshev fit by
interpolation at m-1 generic points).  Run:  python -I t3_mcycle_limit.py > t3_mcycle_limit.txt
"""
import mpmath as mp

mp.mp.dps = 50
for m in range(3, 17):
    u1 = mp.cos(2 * mp.pi / m)
    deg = m - 2

    def ell(u):
        if abs(u - 1) < mp.mpf("1e-40"):
            return mp.mpf(m * m) / (1 - u1)          # (T_m - 1)/(u - 1) -> T_m'(1) = m^2
        return (mp.chebyt(m, u) - 1) / ((u - 1) * (u - u1))

    N = deg + 1
    pts = [mp.cos(mp.pi * (i + mp.sqrt(2) / 3) / N) for i in range(N)]     # generic points (avoid the node u_1)
    A = mp.matrix([[mp.chebyt(k, p) for k in range(N)] for p in pts])
    sol = mp.lu_solve(A, mp.matrix([ell(p) for p in pts]))
    coef = [sol[k] for k in range(N)]
    c0 = coef[0]
    rel = [c / c0 for c in coef[1:]]
    print(f"m={m:2d}: Chebyshev coefficients b_k/b_0 (k=1..{deg}) of (T_m-1)/((u-1)(u-u_1)):",
          [mp.nstr(r, 4) for r in rel], " all >= 0:", all(r >= -mp.mpf("1e-30") for r in rel))

