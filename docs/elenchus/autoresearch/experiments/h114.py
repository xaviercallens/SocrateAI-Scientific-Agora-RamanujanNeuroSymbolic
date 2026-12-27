#!/usr/bin/env python3
"""H114 (round 10). CsCl, ZnS, diamond in the lab's coordinates, by enumeration of Z^3, against NaCl and r_3:
2 a_zns(n) - a_cscl(n) = a_nacl(n/4); a_dia(n) + a_zns(n) = r_3(n/4) + a_nacl(n/4);
a_cscl(n) = r_3(n/4) - [n = 3 mod 8] r_3(n); a_zns(n) = [8 | n] r_3(n/4) - [n = 3 mod 8] r_3(n)/2, for 1 <= n <= 1200. One JSON line."""
import sys
import time
from fractions import Fraction as F

from round5_lib import emit
from round10_lib import ball3

T0 = time.time()
N = 1200
r3 = [0] * (N + 1)
nacl = [0] * (N + 1)
cs = [0] * (N + 1)
zn = [0] * (N + 1)
dia = [0] * (N + 1)
for x, y, z, n in ball3(N):
    r3[n] += 1
    nacl[n] += -1 if (x + y + z) % 2 else 1
    ex, ey, ez = x % 2, y % 2, z % 2
    if ex == ey == ez:
        if ex == 0:
            cs[n] += 1
            if ((x + y + z) // 2) % 2 == 0:           # v = 2 w, w in D3
                zn[n] += 1
                dia[n] += 1
        else:
            cs[n] -= 1
            if (x + y + z - 3) % 4 == 0:              # v - (1,1,1) in 2 D3
                zn[n] -= 1
                dia[n] += 1


def q4(a: list, n: int) -> int:
    return a[n // 4] if n % 4 == 0 else 0


R = range(1, N + 1)
ok_a = all(2 * zn[n] - cs[n] == q4(nacl, n) for n in R)
ok_b = all(dia[n] + zn[n] == q4(r3, n) + q4(nacl, n) for n in R)


def cs_formula(n: int, mod: int = 8) -> int:
    return q4(r3, n) - (r3[n] if n % mod == 3 else 0)


def zn_formula(n: int, half: F = F(1, 2)) -> F:
    return (q4(r3, n) if n % 8 == 0 else 0) - (r3[n] * half if n % 8 == 3 else 0)


ok_c = all(cs[n] == cs_formula(n) for n in R)
ok_d = all(zn[n] == zn_formula(n) for n in R)
ok = ok_a and ok_b and ok_c and ok_d
nz = (sum(1 for n in R if cs[n]), sum(1 for n in R if zn[n]))
controls = {"K1 a_zns - a_cscl = a_nacl(n/4)": all(zn[n] - cs[n] == q4(nacl, n) for n in R),
            "K2 the factor 1/2 dropped in a_zns": all(zn[n] == zn_formula(n, F(1)) for n in R),
            "K3 n = 3 mod 4 in place of 3 mod 8 in a_cscl": all(cs[n] == cs_formula(n, 4) for n in R)}
cf = sum(1 for v in controls.values() if not v)
detail = {"a_cscl at n = 3, 4, 8, 11, 12": [cs[n] for n in (3, 4, 8, 11, 12)], "a_zns at the same n": [zn[n] for n in (3, 4, 8, 11, 12)],
          "a_dia at the same n": [dia[n] for n in (3, 4, 8, 11, 12)], "the four parts": [ok_a, ok_b, ok_c, ok_d],
          "|a_dia(n)| = |a_zns(n)| for all n": all(abs(dia[n]) == abs(zn[n]) for n in R),
          "non-zero coefficients (cscl, zns) (non-vacuity)": nz, "controls (True = perturbed statement still holds)": controls}
emit("H114", ok, "1 <= n <= 1200", 4 * N, cf, len(controls), T0, detail)
if not (min(nz) >= 100 and cf == len(controls)):
    sys.exit(1)
if not ok:
    sys.exit(2)
