#!/usr/bin/env python3
"""H99 (round 9). Convergents of 1 + q/(1 + q^2/(1 + ...)): P_n = P_(n-1) + q^n P_(n-2), Q_n = Q_(n-1) + q^n Q_(n-2),
P_(-1) = P_0 = Q_0 = 1, Q_(-1) = 0. Statement: for every m <= 100 divisible by 5, in Z[x]/Phi_m(x):
P_(m-2) = 0, Q_(m-1) = 0, P_(m-1) Q_(m-2) = -1, and N = P_(m-1)(x) P_(m-1)(1/x) satisfies N^2 - 3N + 1 = 0.
(An identity in Z[x]/Phi_m holds at every primitive m-th root of unity.) Exact integers: arithmetic modulo x^m - 1, then the
remainder modulo the monic Phi_m. One JSON line. "controls_failed" counts the perturbed statements that are FALSE."""
import sys
import time

from round5_lib import emit

T0 = time.time()


def cyclotomic(m: int) -> list:
    """Phi_m, low degree first, by Phi_m = (x^m - 1) / prod_{d | m, d < m} Phi_d."""
    num = [-1] + [0] * (m - 1) + [1]
    for d in range(1, m):
        if m % d == 0:
            den = cyclotomic(d)
            q = [0] * (len(num) - len(den) + 1)
            r = list(num)
            for i in range(len(q) - 1, -1, -1):
                q[i] = r[i + len(den) - 1]
                for j, c in enumerate(den):
                    r[i + j] -= q[i] * c
            assert not any(r)
            num = q
    return num


def rem(a: list, phi: list) -> list:
    r = list(a)
    dp = len(phi) - 1
    for i in range(len(r) - 1, dp - 1, -1):
        c = r[i]
        if c:
            for j, v in enumerate(phi):
                r[i - dp + j] -= c * v
    return r[:dp]


def cmul(a: list, b: list, m: int) -> list:
    out = [0] * m
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if y:
                    out[(i + j) % m] += x * y
    return out


def rot(a: list, k: int, m: int) -> list:
    k %= m
    return a[-k:] + a[:-k] if k else list(a)


def convergents(m: int, upto: int):
    one = [1] + [0] * (m - 1)
    P = {-1: one, 0: one}
    Q = {-1: [0] * m, 0: one}
    for n in range(1, upto + 1):
        P[n] = [x + y for x, y in zip(P[n - 1], rot(P[n - 2], n, m))]
        Q[n] = [x + y for x, y in zip(Q[n - 1], rot(Q[n - 2], n, m))]
    return P, Q


def check(m: int) -> dict:
    phi = cyclotomic(m)
    P, Q = convergents(m, m)
    z = lambda a: not any(rem(a, phi))
    one = [1] + [0] * (m - 1)
    pq = cmul(P[m - 1], Q[m - 2], m)
    N = cmul(P[m - 1], [P[m - 1][(-i) % m] for i in range(m)], m)
    N2 = cmul(N, N, m)
    return {"P_(m-2) = 0": z(P[m - 2]), "Q_(m-1) = 0": z(Q[m - 1]), "P_(m-1) Q_(m-2) = -1": z([x + y for x, y in zip(pq, one)]),
            "N^2 - 3N + 1 = 0": z([a - 3 * b + c for a, b, c in zip(N2, N, one)]),
            "ctl P_(m-1) = 0": z(P[m - 1]), "ctl N^2 - 3N - 1 = 0": z([a - 3 * b - c for a, b, c in zip(N2, N, one)])}


MS = list(range(5, 101, 5))
RES = {m: check(m) for m in MS}
KEYS = ["P_(m-2) = 0", "Q_(m-1) = 0", "P_(m-1) Q_(m-2) = -1", "N^2 - 3N + 1 = 0"]
ok = all(RES[m][k] for m in MS for k in KEYS)
other = {m: check(m)["P_(m-2) = 0"] for m in (7, 12, 16)}
controls = {"K1 P_(m-2) = 0 for m = 7, 12, 16": all(other.values()),
            "K2 P_(m-1) = 0 for the 20 values of m": all(RES[m]["ctl P_(m-1) = 0"] for m in MS),
            "K3 N^2 - 3N - 1 = 0 for the 20 values of m": all(RES[m]["ctl N^2 - 3N - 1 = 0"] for m in MS)}
cf = sum(1 for v in controls.values() if not v)
P5, _ = convergents(5, 5)
pos = (not any(rem([a - b for a, b in zip(P5[4], [1, 1, 0, 0, 1])], cyclotomic(5))) and P5[4] == [2, 2, 1, 1, 2]
       and cyclotomic(5) == [1, 1, 1, 1, 1] and cyclotomic(12) == [1, 0, -1, 0, 1])
detail = {"m tested": MS, "failures (m, relation)": [(m, k) for m in MS for k in KEYS if not RES[m][k]],
          "K1 per m": other, "m with P_(m-1) = 0": [m for m in MS if RES[m]["ctl P_(m-1) = 0"]],
          "positive control (P_4 = 2 + 2x + x^2 + x^3 + 2x^4 = 1 + x + x^4 modulo Phi_5; Phi_5, Phi_12)": pos,
          "controls (True = perturbed statement still holds)": controls}
emit("H99", ok, "m = 5, 10, ..., 100", 4 * len(MS), cf, len(controls), T0, detail)
if not (pos and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
