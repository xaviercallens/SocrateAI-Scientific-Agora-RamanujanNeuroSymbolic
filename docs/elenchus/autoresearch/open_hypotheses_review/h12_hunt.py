"""Coefficients c(n) of omega(q) = sum q^{2n(n+1)}/(q;q^2)_{n+1}^2 modulo 385 = 5*7*11, n < N; test H12."""
import sys
import numpy as np

def div_one_minus_qk(a: np.ndarray, k: int, mod: int) -> None:
    """a <- a / (1 - q^k) in place, modulo mod (cumulative sums along residue classes mod k)."""
    n = len(a)
    rows = -(-n // k)
    b = np.zeros(rows * k, dtype=np.int64)
    b[:n] = a
    b = b.reshape(rows, k)
    # cumulative sum with reduction every few rows to avoid overflow: values < mod, rows <= n
    c = np.cumsum(b, axis=0) % mod
    a[:] = c.reshape(-1)[:n]

def omega_mod(N: int, mod: int) -> np.ndarray:
    K = 1
    while 4 * K < N:
        K += 1
    R = np.zeros(N, dtype=np.int64); R[0] = 1
    for n in range(K, 0, -1):
        T = R.copy()
        div_one_minus_qk(T, 2 * n + 1, mod); div_one_minus_qk(T, 2 * n + 1, mod)
        S = np.zeros(N, dtype=np.int64)
        s = 4 * n
        if s < N:
            S[s:] = T[: N - s]
        S[0] += 1
        R = S % mod
    div_one_minus_qk(R, 1, mod); div_one_minus_qk(R, 1, mod)
    return R

def exact_small(N: int) -> list[int]:
    from fractions import Fraction
    c = [0] * N
    n = 0
    while 2 * n * (n + 1) < N:
        t = [0] * N; t[2 * n * (n + 1)] = 1
        for j in range(n + 1):
            k = 2 * j + 1
            for _ in range(2):
                for i in range(k, N):
                    t[i] += t[i - k]
        for i in range(N): c[i] += t[i]
        n += 1
    return c

def leg(a: int, p: int) -> int:
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

N = int(sys.argv[1])
ex = exact_small(400)
r = omega_mod(N, 385)
assert all(ex[i] % 385 == r[i] for i in range(400)), "fast method disagrees with exact"
print("first exact:", ex[:15])
viol = {5: [], 7: [], 11: []}
tested = {5: 0, 7: 0, 11: 0}
for n in range(N):
    for p, res, sgn in ((5, 3, -1), (7, 7, 1), (11, 3, 1)):
        if n % 8 == res and leg(3 * n + 2, p) == sgn:
            tested[p] += 1
            if r[n] % p:
                viol[p].append(n)
print("N =", N, "tested", tested, "violations", {p: v[:10] for p, v in viol.items()}, {p: len(v) for p, v in viol.items()})
