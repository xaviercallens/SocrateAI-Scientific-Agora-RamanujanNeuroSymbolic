#!/usr/bin/env python3
"""Independent V2 check of O1 at two fresh points (t = 11/7 and t = 2/9) using 60-digit mpmath quadrature.

Compares:
  1. J(t) = pi^(-1/2) * int_{-inf}^{inf} exp(-x^2) * cosh(3*w*x) / (2*cosh(10*w*x) - 1) dx, w = sqrt(t/15),
     computed via finite-interval substitution x = tan(theta) on (-pi/2, pi/2) with Gauss-Legendre quadrature;
  2. sqrt(3*alpha / (2*pi)) * J_McI(2/5, alpha) with alpha = 10*t,
     computed directly on [0, inf) from McIntosh's integrand with Tanh-Sinh mpmath.quad;
  3. Both formulas (F) for psi_1(e^-t) and (L) for M(q^4, q^10) at these two fresh points.
"""
import sys
from mpmath import mp, mpf, pi, sqrt, exp, cosh, sin, cos, tan, sec, quad, inf

mp.dps = 60


def J_orig_tan_gl(t: mpf) -> mpf:
    """Evaluate J(t) by mapping R -> (-pi/2, pi/2) via x = tan(theta) and Gauss-Legendre quadrature."""
    w = sqrt(t / 15)
    half_pi = pi / 2

    def integrand(theta: mpf) -> mpf:
        x = tan(theta)
        if abs(x) > 30:
            return mpf(0)
        dx = 1 / (cos(theta) ** 2)
        return exp(-x * x) * cosh(3 * w * x) / (2 * cosh(10 * w * x) - 1) * dx

    # Even integrand: integrate on [0, pi/2] and double
    val = 2 * quad(integrand, [0, mpf("1.2"), mpf("1.5"), half_pi], method="gauss-legendre")
    return val / sqrt(pi)


def J_mcintosh_ts(r: mpf, alpha: mpf) -> mpf:
    """Evaluate McIntosh's J(r, alpha) directly on [0, inf) using Tanh-Sinh mpmath.quad."""
    def integrand(x: mpf) -> mpf:
        return (
            exp(-mpf(3) * alpha * x * x / 2)
            * (cosh((3 * r - 2) * alpha * x) + cosh((3 * r - 1) * alpha * x))
            / cosh(mpf(3) * alpha * x / 2)
        )

    return quad(integrand, [0, 1, 5, inf], method="tanh-sinh")


def series_psi1(q: mpf) -> mpf:
    s = mpf(1)
    prod = mpf(1)
    for n in range(1, 400):
        prod *= 1 + q ** n
        term = q ** (n * (n + 1) // 2) * prod
        s += term
        if abs(term) < mpf("1e-58"):
            break
    return s


def series_phi01(x: mpf) -> tuple[mpf, mpf]:
    s0 = mpf(1)
    s1 = mpf(0)
    prod = mpf(1)
    for n in range(0, 400):
        t1 = x ** ((n + 1) ** 2) * prod
        s1 += t1
        prod *= 1 + x ** (2 * n + 1)
        m = n + 1
        t0 = x ** (m * m) * prod
        s0 += t0
        if abs(t0) < mpf("1e-58") and abs(t1) < mpf("1e-58"):
            break
    return s0, s1


def series_M(x: mpf, Q: mpf) -> mpf:
    den = (1 - x) * (1 - Q / x)
    s = 1 / den
    for n in range(1, 400):
        den *= (1 - x * Q ** n) * (1 - Q ** (n + 1) / x)
        term = Q ** (n * (n + 1)) / den
        s += term
        if abs(term) < mpf("1e-58"):
            break
    return s


def series_N(r: mpf, u: mpf) -> mpf:
    c = cos(2 * pi * r)
    s = mpf(1)
    den = mpf(1)
    for n in range(1, 400):
        den *= 1 - 2 * c * u ** n + u ** (2 * n)
        term = u ** (n * n) / den
        s += term
        if abs(term) < mpf("1e-58"):
            break
    return s


def main() -> int:
    pts = [("11/7", mpf(11) / 7), ("2/9", mpf(2) / 9)]
    phi = (sqrt(mpf(5)) - 1) / 2
    c_main = sqrt(2 / (5 - sqrt(mpf(5))))
    ok = True
    print(f"V2 independent O1 check (mp.dps = {mp.dps})")
    for label, t in pts:
        alpha = 10 * t
        r = mpf(2) / 5
        j_lhs = J_orig_tan_gl(t)
        j_rhs = sqrt(3 * alpha / (2 * pi)) * J_mcintosh_ts(r, alpha)
        diff_j = abs(j_lhs - j_rhs)

        q = exp(-t)
        p = exp(-pi * pi / t)
        psi1_val = series_psi1(q)
        f0, f1 = series_phi01(-p * p)
        Mt = c_main * sqrt(pi / t) * exp(pi * pi / (60 * t) + 11 * t / 60)
        rhs_F = Mt * (f0 + phi * p ** (-mpf(4) / 5) * f1) - exp(11 * t / 60) * j_lhs
        diff_F = abs(psi1_val - rhs_F)

        Q = exp(-alpha)
        Q1 = exp(-pi * pi / alpha)
        M_val = series_M(exp(-4 * t), Q)
        N_val = series_N(r, Q1 ** 4)
        lhs_L = exp(-alpha * (mpf(191) / 600)) * M_val
        rhs_L = sqrt(pi / (2 * alpha)) / sin(pi * r) * exp(pi * pi / (6 * alpha)) * N_val - j_rhs
        diff_L = abs(lhs_L - rhs_L)

        print(f"Point t = {label} (alpha = 10t = {mp.nstr(alpha, 12)}):")
        print(f"  J(t) [tan + Gauss-Legendre]          = {mp.nstr(j_lhs, 52)}")
        print(f"  sqrt(3a/2pi)*J_McI(2/5,a) [TanhSinh] = {mp.nstr(j_rhs, 52)}")
        print(f"  |J(t) - sqrt(3a/2pi)*J_McI(2/5,a)|   = {mp.nstr(diff_j, 6)}")
        print(f"  |F residual (psi_1)|                 = {mp.nstr(diff_F, 6)}")
        print(f"  |L residual (Gordon-McIntosh)|       = {mp.nstr(diff_L, 6)}")
        if not (diff_j < mpf("1e-50") and diff_F < mpf("1e-50") and diff_L < mpf("1e-50")):
            ok = False
    print("STATUS:", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
