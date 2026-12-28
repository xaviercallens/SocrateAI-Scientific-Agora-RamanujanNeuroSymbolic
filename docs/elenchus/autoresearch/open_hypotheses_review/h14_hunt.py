"""Coefficients c(D) of phi_{0,1} = 4 sum_i (theta_i(tau,z)/theta_i(tau,0))^2, modulo MOD, D = 4n - l^2 < 4N; test H14 for 2 phi_{0,1}."""
import sys
import numpy as np

N = int(sys.argv[1])          # q-exponents n < N
MOD = int(sys.argv[2]) if len(sys.argv) > 2 else 0   # 0: exact Python ints (small N only)
U = 2 * N                     # u = q^(1/2), indices k < U
L = int(2 * N ** 0.5) + 3     # |l| <= L

def new() -> np.ndarray:
    if MOD == 0:
        a = np.empty((U, 2 * L + 1), dtype=object); a.fill(0); return a
    return np.zeros((U, 2 * L + 1), dtype=np.int64)

def red(a):
    return a if MOD == 0 else a % MOD

def theta_sq(kind: int) -> np.ndarray:
    """numerator theta_i(z)^2 as array [u-index, l + L] (for kind 2 without the factor q^(1/4) and with y^(r+s+1))."""
    a = new()
    R = int((2 * U) ** 0.5) + 2
    for r in range(-R, R + 1):
        for s in range(-R, R + 1):
            if kind == 2:
                e = (r * r + r + s * s + s)      # u-exponent = 2 * (r^2+r+s^2+s)/2
                l = r + s + 1
                sign = 1
            else:
                e = r * r + s * s                # q^{(r^2+s^2)/2} = u^{r^2+s^2}
                l = r + s
                sign = (1 if (r + s) % 2 == 0 else -1) if kind == 4 else 1
            if e < U and abs(l) <= L:
                a[e, l + L] += sign
    return red(a)

def theta0(kind: int) -> list[tuple[int, int]]:
    """sparse series in u of theta_i(0) (kind 2: sum_{r>=0} q^{(r^2+r)/2}, i.e. without 2 q^{1/8})."""
    t = {}
    R = int((2 * U) ** 0.5) + 2
    for r in range(-R, R + 1):
        if kind == 2:
            if r < 0: continue
            e = r * r + r
            c = 1
        else:
            e = r * r
            c = (1 if r % 2 == 0 else -1) if kind == 4 else 1
        if e < U:
            t[e] = t.get(e, 0) + c
    return sorted(t.items())

def divide(a: np.ndarray, f: list[tuple[int, int]]) -> np.ndarray:
    """a / f along the u axis; f[0] = (0, 1)."""
    assert f[0] == (0, 1)
    out = a.copy()
    for k in range(U):
        acc = out[k]
        for e, c in f[1:]:
            if e > k: break
            acc = acc - c * out[k - e]
        out[k] = red(acc)
    return out

total = new()
for kind in (2, 3, 4):
    num = theta_sq(kind)
    f = theta0(kind)
    q = divide(divide(num, f), f)
    if kind == 2:
        total = red(total + q)          # 4 theta2(z)^2/theta2(0)^2 = num / f^2  (the 4 cancels the 2^2)
    else:
        total = red(total + 4 * q)
# total is phi_{0,1}; odd u-indices must vanish
assert not np.any(total[1::2] != 0), "half-integral powers of q did not cancel"
c = {}
for n in range(N):
    for l in range(-L, L + 1):
        D = 4 * n - l * l
        v = total[2 * n, l + L]
        if D < -1:
            if v != 0: raise SystemExit(f"nonzero coefficient at D={D}")
            continue
        if D in c:
            if c[D] != v: raise SystemExit(f"c(D) not well defined at D={D}")
        else:
            c[D] = int(v)
Dmax = 4 * (N - 1) - 0
c2 = {D: (2 * v if MOD == 0 else (2 * v) % MOD) for D, v in c.items()}   # Z_K3 = 2 phi_{0,1}
if MOD == 0:
    print("c(-1..40):", [(D, c2[D]) for D in range(-1, 41) if D in c2])
import math
viol = {"a": [], "b": [], "c": [], "d": []}
count = dict.fromkeys(viol, 0)
for D, v in sorted(c2.items()):
    if D <= 0 or D >= 4 * N - 4: continue
    def dv(m): return v % m == 0
    if D % 5 == 0:
        count["a"] += 1
        if not dv(5): viol["a"].append(D)
    if D % 3 == 1:
        count["b"] += 1
        if not dv(3): viol["b"].append(D)
    if D % 3 == 0:
        count["c"] += 1
        m = math.isqrt(D // 3)
        square = 3 * m * m == D
        if dv(3) == square: viol["c"].append(D)
    if D % 8 in (0, 3, 4):
        count["d"] += 1
        if not dv(8): viol["d"].append(D)
print("N =", N, "D < ", 4 * N - 4, "tested", count, "violations", {k: v[:12] for k, v in viol.items()})
