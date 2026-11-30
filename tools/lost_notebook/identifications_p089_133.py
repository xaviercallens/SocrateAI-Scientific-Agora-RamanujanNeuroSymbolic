"""Layer-0 checks quoted in docs/elenchus/lost_notebook/IDENTIFICATIONS.md, sections 16 to 27
(lost notebook pages 89 to 133) and in the corrected notes of ledger/p019.json.

No model in the loop. Exact arithmetic where possible (qcheck, Fraction, integers); mpmath
where a formula has transcendental constants. Numbers attributed to a published source are
typed here from that source and named; the script only compares them with a computation.
A numerical or finite agreement is evidence for a reading or for a comparison, not a proof.

    python3 tools/lost_notebook/identifications_p089_133.py [N]

N (default 200000) is the range of the fourth-power count (check F1).
"""
import os
import sys
from fractions import Fraction as F
from math import gcd, factorial

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from qcheck import PS, q, qpoch, agree, set_precision  # noqa: E402
from mpmath import mp, mpf, cos, atan, sqrt, pi, exp, gamma  # noqa: E402

RESULTS = []


def report(label, ok, detail):
    RESULTS.append(ok)
    print(("PASS " if ok else "FAIL ") + label + ": " + detail)


def sigma(k, n):
    return sum(d ** k for d in range(1, n + 1) if n % d == 0)


# ---------------------------------------------------------------- A. page 19
set_precision(60)
lhs1 = sum((-1) ** n * q ** (n * n) * qpoch(q, n, q ** 2) for n in range(9))
lhs2 = sum((-1) ** n * q ** ((n + 1) ** 2) * qpoch(q, n, q ** 2) for n in range(9))
mq = PS([0, -1])
phi0 = lambda x: sum(x ** (n * n) * qpoch(-x, n, x ** 2) for n in range(9))  # fifth order phi_0
phi1 = lambda x: sum(x ** ((n + 1) ** 2) * qpoch(-x, n, x ** 2) for n in range(9))  # fifth order phi_1
tenth = [
    sum(q ** (n * (n + 1) // 2) / qpoch(q, n + 1, q ** 2) for n in range(12)),
    sum(q ** ((n + 1) * (n + 2) // 2) / qpoch(q, n + 1, q ** 2) for n in range(12)),
    sum((-1) ** n * q ** (n * n) / qpoch(-q, 2 * n) for n in range(9)),
    sum((-1) ** n * q ** ((n + 1) ** 2) / qpoch(-q, 2 * n + 1) for n in range(9)),
]
flip = lambda f: PS([(-1) ** i * c for i, c in enumerate(f.c)])
best10 = max(agree(l, s * g) for l in (lhs1, lhs2) for f in tenth for g in (f, flip(f)) for s in (1, -1))
report("A1 p019-01 = phi_0(-q)", agree(lhs1, phi0(mq)) == 60, "60 coefficients")
report("A2 p019-02 = -phi_1(-q)", agree(lhs2, -phi1(mq)) == 60, "60 coefficients")
report("A3 neither is a tenth order function", best10 <= 5,
       "best agreement with +-phi, psi, X, chi of order 10 at q or -q: %d coefficients" % best10)

# ------------------------------------------------- B. coefficients of 1/E_6 (pages 97-104, 123-126)
set_precision(70)
E6 = PS([1] + [-504 * sigma(5, n) for n in range(1, 70)])
E4 = PS([1] + [240 * sigma(3, n) for n in range(1, 70)])
p = (1 / E6).ints()
beta = (1 / E4).ints()
# table printed in Hardy and Ramanujan 1918, section 6
HR_TABLE = [1, 504, 270648, 144912096, 77599626552, 41553943041744, 22251789971649504,
            11915647845248387520, 6380729991419236488504, 3416827666558895485479576,
            1829682703808504464920468048, 979779820147442370107345764512,
            524663917940510191509934144603104]
report("B1 table p_0..p_12 of the 1918 paper", HR_TABLE == p[:13], "equals the exact coefficients of 1/E_6")
# bounds printed in the 1918 paper, section 7; and the reading 552, 573 of p123-11
low = all(F(535 ** (n + 1) - (-31) ** (n + 1), 566) <= p[n] for n in range(60))
up = lambda a, b, n: (a * F(1071, 2) ** n + 21 * F(-24) ** n) / b
report("B2 bounds of the 1918 paper", low and all(p[n] <= up(352, 373, n) for n in range(60)),
       "(535^(n+1)-(-31)^(n+1))/566 <= p_n <= (352 (535.5)^n + 21 (-24)^n)/373 for n < 60; "
       "upper/p_59 = %.6f with 352, 373 and %.6f with 552, 573" % (float(up(352, 373, 59) / p[59]),
                                                                   float(up(552, 573, 59) / p[59])))
mp.dps = 160
C = 1 + 480 * sum(mpf(k) ** 7 / (exp(2 * pi * k) - 1) for k in range(1, 80))
report("B3 constant C", abs(C - 9 * pi ** 4 / (16 * gamma(mpf(3) / 4) ** 16)) < mpf(10) ** -100
       and abs(2 / C - mpf("0.94373")) < mpf("0.00001"), "C = 9 pi^4/(16 Gamma(3/4)^16), 2/C = %s" % mp.nstr(2 / C, 8))


def third_term(n):  # (C p_n/2 - e^{2n pi} - (-1)^n e^{n pi}/2^4) 5^4 e^{-2n pi/5}
    return (C * p[n] / 2 - exp(2 * n * pi) - (-1) ** n * exp(n * pi) / 16) * 625 / exp(2 * n * pi / 5)


e4 = max(abs(third_term(n) - 2 * cos(4 * n * pi / 5 + 8 * atan(2))) for n in (20, 21, 22, 23))
e2 = max(abs(third_term(n) - 2 * cos(2 * n * pi / 5 + 8 * atan(2))) for n in (20, 21, 22, 23))
report("B4 c_5(n) = 2cos(4n pi/5 + 8 arctan 2)", e4 < mpf("0.001") and e2 > 1,
       "n = 20..23: deviation %s with 4n pi/5 (1918 paper), %s with 2n pi/5 (page 97 as read)"
       % (mp.nstr(e4, 3), mp.nstr(e2, 3)))


def c_lambda(lam, n):  # coefficient of e^{2n pi/lam}/lam^4 from the poles of 1/E_6 (Theorem 3 of the 1918 paper)
    # one pair of conjugate poles for each representation lam = a^2 + b^2 with 0 < a < b coprime
    tot = mpf(0)
    for a in range(1, 61):
        for b in range(a + 1, 61):
            if a * a + b * b == lam and gcd(a, b) == 1:
                c, d = next((c, d) for c in range(-70, 71) for d in range(-70, 71) if a * d - b * c == 1)
                tot += 2 * (mpf(lam) ** 4 / mp.mpc(a, b) ** 8 * mp.expjpi(mpf(-2 * n * (a * c + b * d)) / lam)).real
    return tot


terms12 = [2 / C * (c_lambda(l, 12) if l > 2 else 1) * exp(24 * pi / l) / mpf(l) ** 4
           for l in (1, 2, 5, 10, 13, 17)]
printed = ["524663917940510190119197271938395.329", "1390736872662028.140", "2680.418", "0.130", "-0.014", "-0.003"]
dev = [abs(t - mpf(s)) for t, s in zip(terms12, printed)]
report("B5 the six terms for p_12", max(dev[1:5]) < mpf("0.0006") and sum(F(s) for s in printed) == p[12],
       "computed last digits: " + ", ".join(mp.nstr(t - mp.floor(t) if t > 1 else t, 6) for t in terms12)
       + "; printed .329 and -.003 are off by one unit (computed .328051 and -.001902), the printed column sums to p_12")
prod1105 = lambda n, m: (2 * cos(m * n * pi / 5 - 8 * atan(2)) * 2 * cos(6 * n * pi / 13 - 8 * atan(5))
                         * 2 * cos(3 * n * pi / 17 + 8 * atan(4)))
d1 = max(abs(prod1105(n, 1) - c_lambda(1105, n)) for n in range(1, 5))
d2 = max(abs(prod1105(n, 2) - c_lambda(1105, n)) for n in range(1, 5))
report("B6 c_1105 as a product (p125-04)", d1 < mpf(10) ** -50 and d2 > mpf("0.1"),
       "first factor with n pi/5: deviation %s; with 2n pi/5 as read: %s" % (mp.nstr(d1, 3), mp.nstr(d2, 3)))

# ------------------------------------------------- C. coefficients of 1/E_4 (pages 103, 114, 115)
mp.dps = 80
qq = -exp(-pi * sqrt(3))
E6rho = 1 - 504 * sum(k ** 5 * qq ** k / (1 - qq ** k) for k in range(1, 60))
omega_const = (gamma(mpf(1) / 3) / gamma(mpf(2) / 3)) ** 1.5 / sqrt(6 * pi)
report("C1 constant of pages 103, 114", abs(E6rho - 24 * sqrt(3) * omega_const ** 6) < mpf(10) ** -60
       and abs(E6rho - (pi / 3) ** 6 * 2 ** 9 / gamma(mpf(2) / 3) ** 18) < mpf(10) ** -60,
       "C = E_6(rho) = 24 sqrt3 Omega^6 (arXiv:1603.07079) = (pi/3)^6 2^9/Gamma(2/3)^18 (p114-10) = %s" % mp.nstr(E6rho, 15))


def sols(lam):
    return [(c, d) for c in range(-40, 41) for d in range(-40, 41) if c * c - c * d + d * d == lam and gcd(c, d) == 1]


def h(c, d, n, lam):  # h_(c,d)(n) of arXiv:1603.07079, formula after (1.3)
    a, b = next((a, b) for a in range(-60, 61) for b in range(-60, 61) if a * d - b * c == 1)
    return 2 * cos((a * d + b * c - 2 * a * c - 2 * b * d + lam) * pi * n / lam - 6 * atan(c * sqrt(3) / (2 * d - c)))


PAGE = {7: lambda n: 2 * cos(2 * n * pi / 7 + 6 * atan(3 * sqrt(3))),
        13: lambda n: 2 * cos(6 * n * pi / 13 + 6 * atan(2 * sqrt(3))),
        19: lambda n: 2 * cos(4 * n * pi / 19 - 6 * atan(5 * sqrt(3))),
        21: lambda n: -2 * cos(4 * n * pi / 7 + 6 * atan(3 * sqrt(3)))}
C21_MINUS = lambda n: -2 * cos(4 * n * pi / 7 - 6 * atan(3 * sqrt(3)))
dev = {lam: max(abs(h(c, d, n, lam) - PAGE[lam](n)) for (c, d) in sols(lam) if 2 * d != c for n in range(1, 8))
       for lam in PAGE}
dev21 = max(abs(h(c, d, n, 21) - C21_MINUS(n)) for (c, d) in sols(21) if 2 * d != c for n in range(1, 8))
report("C2 c_7, c_13, c_19 of page 115 = h of the source", max(dev[7], dev[13], dev[19]) < mpf(10) ** -60,
       "all 12 representations, n = 1..7")
report("C3 c_21 (p115-06)", dev[21] > 1 and dev21 < mpf(10) ** -60,
       "as read (+6 arctan 3 sqrt3) deviates from the source formula by %s; with -6 arctan 3 sqrt3 it agrees" % mp.nstr(dev[21], 4))


def classes(lam):
    seen, out = set(), []
    for (c, d) in sols(lam):
        if 2 * d == c or (c, d) in seen:
            continue
        out.append((c, d))
        seen |= {(c, d), (-c, -d), (d, c), (-d, -c), (c - d, c), (d - c, -c), (c, c - d), (-c, d - c),
                 (d, d - c), (-d, c - d), (c - d, -d), (d - c, d)}
    return out


LAMS = [l for l in range(1, 400) if sols(l)]


def beta_series(n, h3):
    tot = mpf(0)
    for lam in LAMS:
        t = mpf(1) if lam == 1 else (h3(n) if lam == 3 else sum(h(c, d, n, lam) for (c, d) in classes(lam)))
        tot += t / mpf(lam) ** 3 * exp(pi * n * sqrt(3) / lam)
    return (-1) ** n * 3 / E6rho * tot


r_page = abs(beta_series(10, lambda n: mpf(-1)) - beta[10])
r_src = abs(beta_series(10, lambda n: mpf(-1) ** n) - beta[10])
report("C4 series (1.3) of the source against the exact coefficient of 1/E_4, n = 10", r_page < mpf("1e-6") and r_src > 1,
       "error %s with the term of modulus 3 equal to -1 (page 115: c_3 = -1); %s with (-1)^n "
       "(h_(2,1)(n) as displayed in the arXiv version)" % (mp.nstr(r_page, 3), mp.nstr(r_src, 3)))

# ------------------------------------------------- D. Gaussian lattice sums (pages 110, 111)
HURWITZ = [F(1, 10), F(3, 10), F(567, 130)]  # Hurwitz numbers E_1, E_2, E_3 (from memory, see the document)
PAGE110 = [F(1, 12), F(1, 84), F(1, 6 * 11 * 13)]
report("D1 lambda_4, lambda_8, lambda_12 of page 110",
       all(F(5 ** k * 16 ** k, 4 * factorial(4 * k)) * HURWITZ[k - 1] == PAGE110[k - 1] for k in (1, 2, 3)),
       "lambda_{4k} = 80^k E_k/(4 (4k)!) with E_1, E_2, E_3 = 1/10, 3/10, 567/130")

# ------------------------------------------------- E. partitions (pages 121, 122)
NP = 3000
part = [1] + [0] * NP
for k in range(1, NP + 1):
    for n in range(k, NP + 1):
        part[n] += part[n - k]
ok = {m: all(part[n] % m == 0 for n in range(NP + 1) if 24 * n % m == 1) for m in (5, 25, 125, 7, 49, 343, 11, 121)}
report("E1 p(n) = 0 mod m whenever 24n = 1 mod m, n <= 3000",
       all(ok[m] for m in (5, 25, 125, 7, 49, 11, 121)) and not ok[343],
       "true for m = 5, 25, 125, 7, 49, 11, 121; false for m = 343: p(243) = %d = %d mod 343" % (part[243], part[243] % 343))

# ------------------------------------------------- F. fourth powers (pages 93-96)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 200000
need = bytearray(N + 1)
bases = [k ** 4 for k in range(1, 40) if k ** 4 <= N]
for n in range(1, N + 1):
    m = 99
    for b in bases:
        if b > n:
            break
        if need[n - b] < m:
            m = need[n - b]
    need[n] = m + 1
n19 = [n for n in range(N + 1) if need[n] == 19]
last17 = max(n for n in range(N + 1) if need[n] > 16)
report("F1 fourth powers up to %d" % N,
       max(need) == 19 and n19 == [79, 159, 239, 319, 399, 479, 559] and max(need[n] for n in range(0, N + 1, 2)) == 18,
       "at most 19 are needed, 19 only for 79, 159, ..., 559; even numbers need at most 18; "
       "the largest n needing more than 16 is %d" % last17)
report("F2 mu^4 + nu^4 + (mu+nu)^4 = 2(mu^2 + mu nu + nu^2)^2",
       all(a ** 4 + b ** 4 + (a + b) ** 4 == 2 * (a * a + a * b + b * b) ** 2 for a in range(-9, 10) for b in range(-9, 10)),
       "361 integer pairs (a quartic identity in two variables is fixed by 25 general points)")

print("%d checks, %d failed" % (len(RESULTS), RESULTS.count(False)))
sys.exit(0 if all(RESULTS) else 1)
