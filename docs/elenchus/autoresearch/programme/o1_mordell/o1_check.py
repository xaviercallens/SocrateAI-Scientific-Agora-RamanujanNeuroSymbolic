"""O1: is the correction term e^(11t/60) J(t) of the psi_1 formula a known Mordell integral?

Checks (exit code 1 if a check fails or a control does not fail):

  F  (the formula of the article, tier X before this script)
       psi1(e^-t) = M(t) [ phi0(-p^2) + ((sqrt5-1)/2) p^(-4/5) phi1(-p^2) ] - e^(11t/60) J(t),   p = e^(-pi^2/t)
  L  (the transformation law for M(q^r, q) of Gordon and McIntosh, Ramanujan J. 7 (2003), as restated in
      R. J. McIntosh, Canad. J. Math. 64 (2012) 935-960, Section 4, p. 948; read there, not in the 2003 paper)
       Q^(3r(1-r)/2 - 1/24) M(Q^r, Q) = sqrt(pi/(2a)) csc(pi r) Q1^(-1/6) N(e^(2 pi i r), Q1^4) - sqrt(3a/(2pi)) J_McI(r, a),
       Q = e^-a, Q1 = e^(-pi^2/a),  J_McI(r,a) = int_0^inf e^(-3a x^2/2) [cosh((3r-2)a x) + cosh((3r-1)a x)] / cosh(3a x/2) dx,
       M(x,q) = sum q^(n(n+1)) / ((x;q)_(n+1) (q/x;q)_(n+1)),  N(y,q) = sum q^(n^2) / ((yq;q)_n (q/y;q)_n),
      taken at r = 2/5, a = 10 t (so Q = q^10, Q^r = q^4).
  The exact change of variables x = sqrt(15 t) u (README) gives  J(t) = sqrt(3a/(2pi)) J_McI(2/5, a)  with a = 10t,
  i.e. the integral term of F is, term for term, the integral term of L.

Certified part: every series is enclosed with mpmath.iv (interval arithmetic) plus an explicit tail bound;
J(t) is enclosed by a trapezoid sum in interval arithmetic plus (i) the strip bound 2M/(e^(2 pi d/h) - 1)
of the trapezoid rule for a function analytic in |Im x| < d and (ii) a Gaussian truncation bound.
Not certified: the cross-checks marked [float] (mpmath.quad, no error bound).
"""
import sys
from mpmath import iv, mp, mpf

iv.dps = 100
mp.dps = 80
TOL = mpf("1e-60")         # a check passes if the enclosure of the difference lies in [-TOL, TOL]
CONTROL_MIN = mpf("1e-30")    # a control fails (as it must) if |difference| >= CONTROL_MIN (10^30 times TOL), certified
PI = iv.pi
SQ5 = iv.sqrt(iv.mpf(5))
PHI = (SQ5 - 1) / 2
FRESH = ["3", "7/10", "1/3", "13/2", "5/4"]   # none is 2^k or 1/(10 2^j)

failures = []


def rat(s):
    n, _, d = s.partition("/")
    return iv.mpf(n) / iv.mpf(d or "1")


def tail(B):
    """the interval [-B, B] for a nonnegative interval or number B (upper end used)."""
    b = hi(B)
    return iv.mpf([-b, b])


def lo(x):
    """exact lower endpoint of an interval, as an mp number."""
    return mp.make_mpf(iv.mpf(x)._mpi_[0])


def hi(x):
    """exact upper endpoint of an interval, as an mp number."""
    return mp.make_mpf(iv.mpf(x)._mpi_[1])


def upper(x):
    return hi(x)


def mag(x):
    """certified upper bound of |x|."""
    return max(abs(lo(x)), abs(hi(x)))


def lower_abs(x):
    """certified lower bound of |x| (0 if the interval contains 0)."""
    if lo(x) > 0:
        return lo(x)
    if hi(x) < 0:
        return -hi(x)
    return mpf(0)


def psi1(q, eps=iv.mpf("1e-95")):
    """psi1(q) = sum q^(n(n+1)/2) (-q;q)_n, 0 < q < 1, with tail bound:
    (-q;q)_n <= exp(q/(1-q)) and sum_{n>N} q^(n(n+1)/2) <= q^((N+1)(N+2)/2) / (1 - q^(N+2))."""
    P = iv.exp(q / (1 - q))
    s = iv.mpf(1); prod = iv.mpf(1); n = 0
    while True:
        n += 1
        prod *= 1 + q ** n
        s += q ** (n * (n + 1) // 2) * prod
        B = P * q ** ((n + 1) * (n + 2) // 2) / (1 - q ** (n + 2))
        if upper(B) < lo(eps):
            return s + tail(B)


def phi01(x, eps=iv.mpf("1e-95")):
    """phi0(x) = sum x^(n^2) (-x;x^2)_n, phi1(x) = sum x^((n+1)^2) (-x;x^2)_n, |x| < 1, with tail bound:
    |(-x;x^2)_n| <= exp(|x|/(1-|x|^2)),  sum_{m>=M} |x|^(m^2) <= |x|^(M^2) / (1 - |x|^(2M+1))."""
    ax = abs(x)
    P = iv.exp(ax / (1 - ax * ax))
    s0 = iv.mpf(1); s1 = iv.mpf(0); prod = iv.mpf(1); n = 0
    while True:
        s1 += x ** ((n + 1) ** 2) * prod          # phi1 term n
        prod *= 1 + x ** (2 * n + 1)
        n += 1
        s0 += x ** (n * n) * prod                 # phi0 term n
        # remaining phi0 terms m >= n+1, remaining phi1 terms m >= n (exponent (m+1)^2 >= (n+1)^2)
        m = n + 1
        B = P * ax ** (m * m) / (1 - ax ** (2 * m + 1))
        if upper(B) < lo(eps):
            return s0 + tail(B), s1 + tail(B)


def M_mcintosh(Qr, Q, eps=iv.mpf("1e-95")):
    """M(x,Q) = sum Q^(n(n+1)) / ((x;Q)_(n+1) (Q/x;Q)_(n+1)) for x = Qr, 0 < Q < x < 1, with tail bound:
    after the term n the factors still to come satisfy prod_{k>n}(1 - x Q^k)(1 - Q^(k+1)/x) >= L :=
    1 - (x + Q/x) Q^(n+1)/(1 - Q), so for m > n  |term_m| <= Q^(m(m+1)) / (den_n L), and
    sum_{m>n} Q^(m(m+1)) <= Q^((n+1)(n+2)) / (1 - Q^(2n+4))."""
    x = Qr
    den = (1 - x) * (1 - Q / x)
    s = 1 / den; n = 0
    while True:
        n += 1
        den *= (1 - x * Q ** n) * (1 - Q ** (n + 1) / x)
        s += Q ** (n * (n + 1)) / den
        L = 1 - (x + Q / x) * Q ** (n + 1) / (1 - Q)
        if lo(L) <= 0:
            continue
        B = Q ** ((n + 1) * (n + 2)) / ((1 - Q ** (2 * n + 4)) * den * L)
        if upper(B) < lo(eps):
            return s + tail(B)


def N_mcintosh(c, u, eps=iv.mpf("1e-95")):
    """N(y,u) = sum u^(n^2) / prod_{k=1..n} (1 - 2c u^k + u^(2k)),  y = e^(2 pi i r), c = cos(2 pi r) <= 0:
    every factor is >= 1, so the tail after n is <= u^((n+1)^2) / (1 - u^(2n+3))."""
    assert hi(c) <= 0
    s = iv.mpf(1); den = iv.mpf(1); n = 0
    while True:
        n += 1
        den *= 1 - 2 * c * u ** n + u ** (2 * n)
        s += u ** (n * n) / den
        B = u ** ((n + 1) ** 2) / (1 - u ** (2 * n + 3))
        if upper(B) < lo(eps):
            return s + tail(B)


def J_cert(t, a3=3):
    """Enclosure of J(t) = pi^(-1/2) int_R e^(-x^2) cosh(a3 w x) / (2 cosh(10 w x) - 1) dx, w = sqrt(t/15), a3 <= 10.
    f(z) = pi^(-1/2) e^(-z^2) cosh(a3 w z) cosh(5 w z) / cosh(15 w z) is analytic in |Im z| < pi/(30 w); on
    |Im z| <= d := pi/(60 w):  |e^(-z^2)| <= e^(d^2) e^(-x^2),  |cosh(a3 w z) cosh(5 w z)| <= cosh(15 w x),
    |cosh(15 w z)| >= cosh(15 w x)/sqrt 2,  so int |f(x + i b)| dx <= Mb := sqrt2 e^(d^2).
    Trapezoid on R with step h: error <= 2 Mb / (e^(2 pi d / h) - 1) (Poisson summation, README).
    Truncation at |x| <= X = K h: |sum_{|k|>K} h f(kh)| <= e^(-X^2) / (X sqrt pi)  (since |f(x)| <= e^(-x^2)/sqrt pi)."""
    w = iv.sqrt(t / 15)
    d = PI / (60 * w)
    h = 2 * PI * d / 200
    h = iv.mpf(lo(h))                        # a fixed exact step, slightly below the target value
    X_target = mpf(14.5)
    K = int(X_target / lo(h)) + 1
    X = K * h
    s = iv.mpf(0)
    for k in range(0, K + 1):
        x = k * h
        E = iv.exp(w * x)
        num = (E ** a3 + E ** (-a3)) / 2
        den = (E ** 10 + E ** (-10)) - 1
        val = iv.exp(-x * x) * num / den
        s += val if k == 0 else 2 * val
    s = s * h / iv.sqrt(PI)
    Mb = iv.sqrt(iv.mpf(2)) * iv.exp(d * d)
    err_disc = 2 * Mb / (iv.exp(2 * PI * d / h) - 1)
    err_trunc = iv.exp(-X * X) / (X * iv.sqrt(PI))
    err = err_disc + err_trunc
    return s + tail(err), upper(err), K


def Mt(t):
    return iv.sqrt(2 / (5 - SQ5)) * iv.sqrt(PI / t) * iv.exp(PI * PI / (60 * t) + 11 * t / 60)


def report(name, diff, must_vanish, out):
    up = mag(diff)
    low = lower_abs(diff)
    if must_vanish:
        ok = up <= TOL
        out.append(f"    {name:58s} |diff| <= {mp.nstr(up, 3):>10s}   {'PASS' if ok else 'FAIL'}")
    else:
        ok = low >= CONTROL_MIN
        out.append(f"    {name:58s} |diff| >= {mp.nstr(low, 6):>10s}   {'control fails as required' if ok else 'CONTROL DID NOT FAIL'}")
    if not ok:
        failures.append(name)


def float_crosschecks(ts, out):
    """[float] uncertified: J(t) by mpmath.quad, McIntosh's J_McI(2/5, 10t) by quad, and the form with Zwegers'
    Mordell integral h(z; tau') = int_R e^(pi i tau' x^2 - 2 pi z x) / cosh(pi x) dx  (thesis, Definition 1.1)."""
    from mpmath import quad, inf, exp, cosh, sqrt, pi
    t = mpf(ts.split("/")[0]) / mpf(ts.split("/")[1]) if "/" in ts else mpf(ts)
    w = sqrt(t / 15)
    J = quad(lambda x: exp(-x * x) * cosh(3 * w * x) / (2 * cosh(10 * w * x) - 1), [-inf, 0, inf]) / sqrt(pi)
    a = 10 * t; r = mpf(2) / 5
    JM = quad(lambda x: exp(-1.5 * a * x * x) * (cosh((3 * r - 2) * a * x) + cosh((3 * r - 1) * a * x)) / cosh(1.5 * a * x), [0, inf])
    # tau' = i pi / (15 t), so pi i tau' x^2 = -pi^2 x^2 / (15 t); h is even in z, so use cosh(2 pi z x)
    hz = lambda z: quad(lambda x: exp(-pi * pi * x * x / (15 * t)) * cosh(2 * pi * z * x) / cosh(pi * x), [-inf, 0, inf])
    Jh = sqrt(pi / (15 * t)) / 2 * (hz(mpf(1) / 15) + hz(mpf(4) / 15))
    out.append(f"    [float] J(t) - sqrt(15t/pi) J_McI(2/5,10t) = {mp.nstr(J - sqrt(15 * t / pi) * JM, 3)};"
               f"  J(t) - (1/2) sqrt(-i tau') [h(1/15) + h(4/15)] = {mp.nstr(J - Jh, 3)}")


def main():
    out = []
    out.append("O1 check: psi_1 correction term vs the Mordell integral of the Gordon-McIntosh law for M(q^r, q)")
    out.append(f"interval arithmetic: mpmath {__import__('mpmath').__version__} iv, {iv.dps} digits; "
               f"pass if |diff| <= {mp.nstr(TOL, 2)}; control must give |diff| >= {mp.nstr(CONTROL_MIN, 2)}")
    for ts in FRESH:
        t = rat(ts)
        q = iv.exp(-t)
        p = iv.exp(-PI * PI / t)
        out.append(f"t = {ts}   (q = e^-t ~ {mp.nstr(lo(q), 6)},  p^2 ~ {mp.nstr(lo(p * p), 6)})")
        P1 = psi1(q)
        f0, f1 = phi01(-p * p)
        J, Jerr, K = J_cert(t)
        out.append(f"    psi1(q)  in [{mp.nstr(lo(P1), 40)}, +{mp.nstr(hi(P1) - lo(P1), 2)}]")
        out.append(f"    J(t)     in [{mp.nstr(lo(J), 40)}, +{mp.nstr(hi(J) - lo(J), 2)}] (quadrature error bound {mp.nstr(Jerr, 2)}, {2 * K + 1} nodes)")
        main_term = Mt(t) * (f0 + PHI * p ** (-iv.mpf(4) / 5) * f1)
        rhsF = main_term - iv.exp(11 * t / 60) * J
        report("F: psi1 - [M(t)(phi0 + phi p^-4/5 phi1) - e^(11t/60) J]", P1 - rhsF, True, out)

        a = 10 * t; r = iv.mpf(2) / 5
        Q = iv.exp(-a); Q1 = iv.exp(-PI * PI / a)
        Mq = M_mcintosh(iv.exp(-4 * t), Q)                       # M(q^4, q^10)
        Nq = N_mcintosh(iv.cos(2 * PI * r), Q1 ** 4)             # N(e^(4 pi i/5), Q1^4), real
        lhsL = iv.exp(-a * (iv.mpf(3) / 2 * r * (1 - r) - iv.mpf(1) / 24)) * Mq
        modL = iv.sqrt(PI / (2 * a)) / iv.sin(PI * r) * iv.exp(PI * PI / (6 * a)) * Nq
        # sqrt(3a/(2pi)) J_McI(2/5, a) = J(t) exactly (change of variables x = sqrt(15t) u, README)
        report("L: Q^(191/600) M(Q^2/5,Q) - [sqrt(pi/2a) csc(2pi/5) Q1^-1/6 N - J]", lhsL - (modL - J), True, out)
        # integral-free consequence of F and L (the two integrals cancel):
        conseq = q ** (iv.mpf(11) / 60) * P1 - q ** (iv.mpf(191) / 60) * Mq - (iv.exp(-11 * t / 60) * main_term - modL)
        report("F-L: q^(11/60)(psi1 - q^3 M(q^4,q^10)) - [modular parts]", conseq, True, out)

        # controls
        report("control: 13t/60 in place of 11t/60", P1 - (main_term - iv.exp(13 * t / 60) * J), False, out)
        report("control: factor (sqrt5-1)/2 dropped",
               P1 - (Mt(t) * (f0 + p ** (-iv.mpf(4) / 5) * f1) - iv.exp(11 * t / 60) * J), False, out)
        J2, _, _ = J_cert(t, a3=2)
        report("control: cosh(2wx) in place of cosh(3wx)", P1 - (main_term - iv.exp(11 * t / 60) * J2), False, out)
        report("control: correction omitted", P1 - main_term, False, out)
        float_crosschecks(ts, out)
    # control on r: float only (uncertified), the r = 1/5 integral is not J(t)
    from mpmath import quad, inf, exp, cosh, sqrt, pi
    t = mpf(3); a = 10 * t; w = sqrt(t / 15)
    J = quad(lambda x: exp(-x * x) * cosh(3 * w * x) / (2 * cosh(10 * w * x) - 1), [-inf, 0, inf]) / sqrt(pi)
    for rr in (mpf(1) / 5, mpf(1) / 10, mpf(3) / 10):
        JM = quad(lambda x: exp(-1.5 * a * x * x) * (cosh((3 * rr - 2) * a * x) + cosh((3 * rr - 1) * a * x)) / cosh(1.5 * a * x), [0, inf])
        dlt = J - sqrt(3 * a / (2 * pi)) * JM
        ok = abs(dlt) > 1e-8
        out.append(f"[float] control t = 3, r = {mp.nstr(rr, 3)} in place of 2/5: J(t) - sqrt(3a/2pi) J_McI(r, 10t) = {mp.nstr(dlt, 6)}"
                   f"   {'control fails as required' if ok else 'CONTROL DID NOT FAIL'}")
        if not ok:
            failures.append(f"float control r={rr}")
    JM5 = quad(lambda x: exp(-1.5 * 5 * t * x * x) * (cosh((3 * mpf(2) / 5 - 2) * 5 * t * x) + cosh((3 * mpf(2) / 5 - 1) * 5 * t * x)) / cosh(1.5 * 5 * t * x), [0, inf])
    dlt = J - sqrt(3 * 5 * t / (2 * pi)) * JM5
    ok = abs(dlt) > 1e-8
    out.append(f"[float] control t = 3, a = 5t in place of 10t: difference = {mp.nstr(dlt, 6)}   {'control fails as required' if ok else 'CONTROL DID NOT FAIL'}")
    if not ok:
        failures.append("float control a=5t")
    out.append("RESULT: " + ("all checks pass and all controls fail" if not failures else "FAILURES: " + ", ".join(failures)))
    print("\n".join(out))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
