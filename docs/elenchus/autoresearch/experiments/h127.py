#!/usr/bin/env python3
"""H127 (round 10). The form x^2 + 5 y^2 (class number 2).
(i) r(n) = #{(x, y): x^2 + 5 y^2 = n} = sum_{d|n} chi_-20(d) + sum_{d|n} chi_5(d) chi_-4(n/d) for n <= 20000 (exact).
(ii) The Epstein zeta function is zeta(s) L(s, chi_-20) + L(s, chi_5) L(s, chi_-4); it vanishes iff the quotient of the two products is -1;
the quotient is ((1 + X)/(1 - X)) at the prime 2 times ((1 + y)/(1 - y))^2 at the primes p = 3, 7 mod 20 (y = p^(-s)), and
|arg((1 + w)/(1 - w))| <= 2 arctan |w| for |w| < 1. So no zero where A(sigma) = 2 arctan(2^(-sigma)) + 4 sum_{p = 3, 7 mod 20} arctan(p^(-sigma)) < pi.
Statement: A(6/5) < pi < A(11/10).
Certified: primes below 10^6 with rational intervals; for the upper bound the primes above 10^6 are bounded by all integers of the two
classes: sum_{n > X, n = a mod 20} n^(-s) <= (X - 20)^(1-s) / (20 (s - 1)); arctan t <= t. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit, primes_upto
from round6_lib import RI, pi_iv
from round10_lib import npow, atan_iv, chi4

T0 = time.time()
NR = 20000


def chi5(n: int) -> int:
    return (0, 1, -1, -1, 1)[n % 5]


def chi20(n: int) -> int:
    return chi5(n) * chi4(n)


r = [0] * (NR + 1)
y = 0
while 5 * y * y <= NR:
    x = 0
    while x * x + 5 * y * y <= NR:
        r[x * x + 5 * y * y] += (1 if x == 0 else 2) * (1 if y == 0 else 2)
        x += 1
    y += 1
f1 = [0] * (NR + 1)
f2 = [0] * (NR + 1)
f2bad = [0] * (NR + 1)
for d in range(1, NR + 1):
    for m in range(d, NR + 1, d):
        f1[m] += chi20(d)
        f2[m] += chi5(d) * chi4(m // d)
        f2bad[m] += chi5(d) * chi4(d)
ok_i = all(r[n] == f1[n] + f2[n] for n in range(1, NR + 1))
k1 = all(r[n] == f1[n] + f2bad[n] for n in range(1, NR + 1))

X = 10 ** 6
PR = primes_upto(X)


def A(s: F, classes: tuple, with_tail: bool) -> RI:
    acc = atan_iv(npow(2, s), 12) * 2
    for p in PR:
        if p % 20 in classes:
            acc = acc + atan_iv(npow(p, s), 12 if p < 100 else 2) * 4
    if with_tail:
        t = npow(X - 20, s - 1) * F(4 * len(classes), 20) / (s - 1)
        acc = RI(acc.lo, acc.hi + t.hi)
    return acc


pi = pi_iv()
a12 = A(F(6, 5), (3, 7), True)
a11 = A(F(11, 10), (3, 7), False)
ok_ii = a12.hi < pi.lo and a11.lo > pi.hi
k2v = A(F(6, 5), (3, 7, 13, 17), True)
controls = {"K1 (i) with chi_5(d) chi_-4(d)": k1,
            "K2 A(1.2) < pi with the primes 3, 7, 13, 17 mod 20": not k2v.lo > pi.hi,
            "K3 pi < A(1.2)": not a12.hi < pi.lo}
cf = sum(1 for v in controls.values() if not v)
ok = ok_i and ok_ii
detail = {"r(1..12)": r[1:13], "(i) for n <= 20000": ok_i, "A(6/5) with tail (display)": a12.fl(), "A(11/10), primes below 10^6 only (display)": a11.fl(),
          "pi (display)": pi.fl(), "float estimates written before the statement was fixed": "A(1.2) about 2.71 + tail below 0.13; A(1.1) about 3.32",
          "K2 value (display)": k2v.fl(), "primes used (classes 3, 7 mod 20)": sum(1 for p in PR if p % 20 in (3, 7)),
          "controls (True = perturbed statement still holds)": controls}
emit("H127", ok, "n <= 20000 (i); sigma = 6/5 and 11/10, primes below 10^6 (ii)", NR + 2, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
