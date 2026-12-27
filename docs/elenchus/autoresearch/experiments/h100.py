#!/usr/bin/env python3
"""H100 (round 9). A(n) = sum_k C(n,k)^2 C(n+k,k)^2 (Apery; the sequence of the dual-scale certificate S12_vs_K3),
sum a(n) q^n = q prod (1 - q^(2n))^4 (1 - q^(4n))^4. Statement: A((p-1)/2) = a(p) modulo p^2 for every prime 3 <= p < 1000
(Beukers' conjecture, theorem of Ahlgren and Ono). Exact integers. One JSON line.
"controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time
from math import comb

from round5_lib import emit, primes_upto
from round9_lib import eta_quotient_coeffs

T0 = time.time()
PR = [p for p in primes_upto(999) if p >= 3]
NA = 501
A = [sum(comb(n, k) ** 2 * comb(n + k, k) ** 2 for k in range(n + 1)) for n in range(NA)]
B = [sum(comb(n, k) ** 2 * comb(n + k, k) for k in range(n + 1)) for n in range(NA)]
# second method for A: Apery's recurrence n^3 A_n = (34n^3 - 51n^2 + 27n - 5) A_(n-1) - (n-1)^3 A_(n-2)
second = all(n ** 3 * A[n] == (34 * n ** 3 - 51 * n ** 2 + 27 * n - 5) * A[n - 1] - (n - 1) ** 3 * A[n - 2] for n in range(2, NA))
ETA = eta_quotient_coeffs((0, 4, 0, 4), 1000)
a = lambda n: ETA[n - 1]


def holds(seq, p, e, shift=-1):
    return (seq[(p + shift) // 2] - a(p)) % p ** e == 0


bad = [p for p in PR if not holds(A, p, 2)]
ok = not bad
p3 = [p for p in PR if holds(A, p, 3)]
controls = {"K1 modulo p^3 for all these p": len(p3) == len(PR),
            "K2 with the Apery numbers of zeta(2)": all(holds(B, p, 2) for p in PR),
            "K3 with A((p+1)/2)": all(holds(A, p, 2, +1) for p in PR)}
cf = sum(1 for v in controls.values() if not v)
pos = A[:6] == [1, 5, 73, 1445, 33001, 819005] and [a(n) for n in range(1, 8)] == [1, 0, -4, 0, -2, 0, 24]
detail = {"primes tested": len(PR), "primes where the statement fails": bad[:5], "primes where it also holds modulo p^3": p3[:20],
          "number of primes where zeta(2) numbers satisfy the congruence": sum(1 for p in PR if holds(B, p, 2)),
          "a(1..12)": [a(n) for n in range(1, 13)],
          "positive control (A(0..5) as in the certificate, a(1..7))": pos, "second method (Apery recurrence) for A": second,
          "controls (True = perturbed statement still holds)": controls}
emit("H100", ok, "primes 3 <= p < 1000", len(PR), cf, len(controls), T0, detail)
if not (pos and second and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
