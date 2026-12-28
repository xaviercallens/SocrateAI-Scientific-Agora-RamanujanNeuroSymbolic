#!/usr/bin/env python3
"""H149 (round 11). Signs and zeros of the coefficients of u = (q,q^4;q^5)/(q^2,q^3;q^5) and v = 1/u, residue by
residue modulo 5, for 0 <= m <= 2000. Exact integers. One JSON line."""
import sys
import time

from round5_lib import emit
from r11_page50 import uv

T0 = time.time()
M = 2001
u, v = uv(5 * M)
U = {k: [u[5 * m + k] for m in range(M)] for k in range(5)}
V = {k: [v[5 * m + k] for m in range(M)] for k in range(5)}


def zeros(s):
    return [m for m, c in enumerate(s) if c == 0]


checks = {
    "u_(5m) > 0": all(c > 0 for c in U[0]), "u_(5m+1) < 0": all(c < 0 for c in U[1]),
    "u_(5m+2) > 0": all(c > 0 for c in U[2]), "u_(5m+4) < 0": all(c < 0 for c in U[4]),
    "u_(5m+3) = 0 exactly at 0,1,2,4, else < 0": zeros(U[3]) == [0, 1, 2, 4] and all(c <= 0 for c in U[3]),
    "v_(5m) > 0": all(c > 0 for c in V[0]), "v_(5m+1) > 0": all(c > 0 for c in V[1]),
    "v_(5m+3) < 0": all(c < 0 for c in V[3]),
    "v_(5m+2) = 0 exactly at 0, else < 0": zeros(V[2]) == [0] and all(c <= 0 for c in V[2]),
    "v_(5m+4) = 0 exactly at 0,1, else < 0": zeros(V[4]) == [0, 1] and all(c <= 0 for c in V[4]),
}
ok = all(checks.values())
k1 = zeros(U[3]) == [0, 1, 2]
k2 = all(c < 0 for c in V[4][1:])
k3 = all(U[1][m] <= -(m + 1) for m in range(M))
controls = {"K1 zeros of u_(5m+3) only at 0,1,2": k1, "K2 v_(5m+4) < 0 for m >= 1": k2, "K3 u_(5m+1) <= -(m+1)": k3}
cf = sum(1 for x in controls.values() if not x)
detail = {"checks": checks, "zeros": {f"u{k}": zeros(U[k])[:10] for k in range(5)} | {f"v{k}": zeros(V[k])[:10] for k in range(5)},
          "digits of |u_10000| and |v_10000|": [len(str(abs(u[10000]))), len(str(abs(v[10000])))],
          "controls (True = perturbed statement still holds)": controls}
emit("H149", ok, "0 <= m <= 2000 (u, v to x^10004)", 10 * M, cf, len(controls), T0, detail)
if cf != len(controls):
    sys.exit(1)
if not ok:
    sys.exit(2)
