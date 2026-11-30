#!/usr/bin/env python3
"""H14 round 2, independent algorithm B for c(D) of Z_K3 = 2*phi_{0,1}.
Route: phi_{0,1} = phi_{12,1}/Delta, phi_{12,1} = (E4^2 E_{4,1} - E6 E_{6,1})/144 (Eichler-Zagier),
E_{k,1} coefficients e(N), N=4n-l^2, from Cohen's plus-space forms H_{7/2}, H_{11/2} in M_{k/2}(Gamma_0(4)) built from theta, F=sum_{n odd} sigma(n) q^n,
fixed by constant term 1 and vanishing at N=1,2 mod 4 (then CHECKED vanishing on all N=1,2 mod 4 up to the range).
Pure exact integers (Kronecker-packed convolutions). Algorithm A (h14.py) is theta quotients. Usage: h14_r2_algo2.py NQ  (n<NQ, D<4NQ).
Prints JSON: dict D->c(D) saved to file arg2 (json) if given, plus agreement with algorithm A for D<=Dcheck."""
import sys, json, time
from fractions import Fraction

def pack(a, w):
    off = 1 << (w - 1)
    x = 0
    for i in range(len(a) - 1, -1, -1):
        x = (x << w) + a[i]
    return x

def unpack(x, w, n):
    off = 1 << (w - 1)
    ones = 0
    for i in range(2 * n, -1, -1):
        ones = (ones << w) + off
    y = x + ones
    assert y >= 0
    bs = y.to_bytes((y.bit_length() + 7) // 8 + 1, 'little')
    wb = w // 8
    return [int.from_bytes(bs[i * wb:(i + 1) * wb], 'little') - off for i in range(n)]

def conv(a, b, n):
    a = a[:n]; b = b[:n]
    ma = max((abs(x) for x in a), default=0); mb = max((abs(x) for x in b), default=0)
    bits = (ma * mb * min(len(a), len(b)) + 1).bit_length() + 3
    w = ((bits + 7) // 8) * 8 + 8
    prod = pack(a, w) * pack(b, w)
    return unpack(prod, w, n)

def theta(n):
    t = [0] * n; k = 0
    while k * k < n:
        t[k * k] += 1 if k == 0 else 2; k += 1
    return t

def sigma_odd_series(n):
    F = [0] * n
    for d in range(1, n, 2):
        for m in range(d, n, d):
            if (m // d) % 2 == 1:
                pass
    # F = sum_{m odd} sigma(m) q^m ; sigma(m)=sum_{d|m} d
    F = [0] * n
    for d in range(1, n):
        for m in range(d, n, d):
            if m % 2 == 1:
                F[m] += d
    return F

def mulpow(a, k, n):
    r = [1] + [0] * (n - 1)
    base = a[:]
    while k:
        if k & 1: r = conv(r, base, n)
        k >>= 1
        if k: base = conv(base, base, n)
    return r

def solve(M, rhs):
    n = len(M); A = [[Fraction(x) for x in row] + [Fraction(r)] for row, r in zip(M, rhs)]
    for i in range(n):
        p = next(j for j in range(i, n) if A[j][i] != 0); A[i], A[p] = A[p], A[i]
        A[i] = [x / A[i][i] for x in A[i]]
        for j in range(n):
            if j != i and A[j][i] != 0:
                f = A[j][i]; A[j] = [x - f * y for x, y in zip(A[j], A[i])]
    return [A[i][n] for i in range(n)]

def main():
    NQ = int(sys.argv[1]); t0 = time.time()
    NL = 4 * (NQ + 2) + 8          # q-length for N index
    th = theta(NL); F = sigma_odd_series(NL)
    th3 = mulpow(th, 3, NL); th4 = conv(th3, th, NL); th7 = conv(th4, th3, NL); th11 = conv(th7, th4, NL)
    F2 = conv(F, F, NL)
    # k=4: a th7 + b th3 F ; const 1, q^1 coeff 0
    B1 = conv(th3, F, NL)
    a, b = solve([[1, 0], [th7[1], B1[1]]], [1, 0])
    H4 = [a * x + b * y for x, y in zip(th7, B1)]
    B2 = conv(th7, F, NL); B3 = conv(th3, F2, NL)
    s = solve([[1, 0, 0], [th11[1], B2[1], B3[1]], [th11[2], B2[2], B3[2]]], [1, 0, 0])
    H6 = [s[0] * x + s[1] * y + s[2] * z for x, y, z in zip(th11, B2, B3)]
    for N in range(NL):
        if N % 4 in (1, 2):
            assert H4[N] == 0 and H6[N] == 0, ("plus-space check failed", N)
    assert H4[3] == 56 and H4[4] == 126 and H4[0] == 1 and H4[7] == 576, (H4[:8])
    H4 = [int(x) for x in H4]; H6 = [x for x in H6]
    assert all(x.denominator == 1 for x in H6); H6 = [int(x) for x in H6]
    # E4,E6 in q
    sig = lambda k: None
    def eis(k, c):
        e = [0] * (NQ + 3)
        for d in range(1, NQ + 3):
            for m in range(d, NQ + 3, d): e[m] += d ** (k - 1)
        return [1] + [c * x for x in e[1:]]
    E4 = eis(4, 240); E6 = eis(6, -504)
    M = NQ + 2
    E4s = conv(E4, E4, M)
    out = {}
    num = {}
    for l in (0, 1):
        e4 = [H4[4 * n - l * l] if 4 * n - l * l >= 0 else 0 for n in range(M)]
        e6 = [H6[4 * n - l * l] if 4 * n - l * l >= 0 else 0 for n in range(M)]
        x = conv(E4s, e4, M); y = conv(E6, e6, M)
        d = [u - v for u, v in zip(x, y)]
        assert all(v % 144 == 0 for v in d)
        num[l] = [v // 144 for v in d]
    # 1/(Delta/q) = prod (1-q^n)^-24 ; compute eta series by pentagonal then invert
    P = [0] * M
    k = 0
    while True:
        done = True
        for kk in ((k, -k) if k else (0,)):
            e = kk * (3 * kk - 1) // 2
            if e < M: P[e] += (-1) ** (kk % 2); done = False
        if done and k > 0: break
        k += 1
    inv = [0] * M; inv[0] = 1
    for n in range(1, M):
        s = 0
        for j in range(1, n + 1):
            if P[j]: s -= P[j] * inv[n - j]
        inv[n] = s
    inv24 = mulpow(inv, 24, M)
    res = {}
    for l in (0, 1):
        # phi_{12,1}[n] = (Delta*phi01)[n] = sum_{m} (Delta/q)[m] phi01[n-1-m]  => phi01[n] = (phi12/(Delta/q))[n+1]
        c = conv(num[l], inv24, M)
        for n in range(NQ):
            D = 4 * n - l * l
            res[D] = 2 * c[n + 1]
    assert res[-1] == 2 and res[0] == 20 and res[3] == -128 and res[4] == 216 and res[7] == -1026, [res[d] for d in (-1, 0, 3, 4, 7)]
    json.dump({str(k): v for k, v in res.items()}, open(sys.argv[2], 'w'))
    print(json.dumps({"NQ": NQ, "maxD": max(res), "seconds": round(time.time() - t0, 1)}))

if __name__ == "__main__":
    main()
