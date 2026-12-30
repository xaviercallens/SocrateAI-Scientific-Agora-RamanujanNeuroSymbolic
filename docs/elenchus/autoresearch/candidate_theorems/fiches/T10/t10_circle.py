#!/usr/bin/env python3
"""T10 fiche: the Hardy-Littlewood heuristic for sums of s squares of Loeschian numbers.

R_s(n) = #{(x_i, y_i) in Z^{2s} : sum_i F(x_i, y_i)^2 = n}, F = x^2 + xy + y^2 (exact, int64,
by repeated sparse convolution; values stay far below 2^63 for n <= N).
Heuristic main term: S(n) J_s(n) with
   J_s(n) = (A/2)^s Gamma(1/2)^s / Gamma(s/2) n^{s/2 - 1},  A = 2 pi / sqrt(3)  (area of F <= 1),
   S(n)  = prod_p delta_p(n),  delta_p(n) = p^{-e(2s-1)} #{(x_i,y_i) mod p^e : sum F^2 = n mod p^e}.
delta_2, delta_3, delta_5, delta_7 are computed with e = 8, 5, 3, 2 (exact integers, floats only for the
final ratio); for 11 <= p < 2000, e = 1 (exact for p not dividing n; an approximation when p | n);
primes >= 2000 are ignored.  The ratio R_s / (S J) is a floating-point diagnostic, not a proof.
Also checked exactly: R_s(16 m) = R_s(m) for s <= 7.
Usage: python -I t10_circle.py [N]
"""
import sys, math
import numpy as np
from math import isqrt

N = int(sys.argv[1]) if len(sys.argv) > 1 else 4 * 10 ** 5
A = 2 * math.pi / math.sqrt(3)


def F(x, y):
    return x * x + x * y + y * y


def r_F_upto(M):
    r = np.zeros(M + 1, dtype=np.int64)
    R = 2 * isqrt(M) + 2
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            v = F(x, y)
            if v <= M:
                r[v] += 1
    return r


def R_layers(N, smax):
    rf = r_F_upto(isqrt(N))
    r1 = np.zeros(N + 1, dtype=np.int64)
    for m in range(isqrt(N) + 1):
        r1[m * m] += rf[m]
    nz = [(t, int(r1[t])) for t in range(N + 1) if r1[t]]
    layers = {1: r1}
    cur = r1
    for s in range(2, smax + 1):
        nxt = np.zeros(N + 1, dtype=np.int64)
        for t, c in nz:
            nxt[t:] += c * cur[:N + 1 - t]
        layers[s] = nxt
        cur = nxt
    return layers


def dist(p, e):
    M = p ** e
    x = np.arange(M, dtype=np.int64)
    X, Y = np.meshgrid(x, x)
    v = ((X * X + X * Y + Y * Y) % M) ** 2 % M
    return np.bincount(v.ravel(), minlength=M).astype(object)


def conv_power(d, s):
    M = len(d)
    out = [0] * M
    out[0] = 1
    for _ in range(s):
        new = [0] * M
        for i, a in enumerate(out):
            if a:
                for j in range(M):
                    if d[j]:
                        new[(i + j) % M] += a * d[j]
        out = new
    return out


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0] = s[1] = 0
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(n + 1) if s[i]]


def local_tables(s):
    tabs = {}
    for p, e in ((2, 8), (3, 5), (5, 3), (7, 2)):
        Ne = conv_power(dist(p, e), s)
        tabs[p] = (p ** e, [Ne[r] / (p ** e) ** (2 * s - 1) for r in range(p ** e)])
    for p in primes_upto(2000):
        if p <= 7:
            continue
        # counts of F = a mod p (p not dividing disc = -3): p - chi for a != 0, p + (p-1) chi for a = 0
        chi = 1 if p % 3 == 1 else -1
        d = np.zeros(p, dtype=np.float64)
        d[0] = p + (p - 1) * chi
        for a in range(1, p):
            d[a * a % p] += p - chi
        f = np.fft.rfft(d)
        Ne = np.fft.irfft(f ** s, n=p)
        tabs[p] = (p, list(Ne / p ** (2 * s - 1)))
    return tabs


def singular(n, tabs):
    S = 1.0
    for p, (M, t) in tabs.items():
        S *= t[n % M]
    return S


def main():
    smax = 7
    L = R_layers(N, smax)
    m = np.arange(1, N // 16 + 1)
    for s in range(1, smax + 1):
        print(f"R_{s}(16m) == R_{s}(m) for all m <= N/16: {bool((L[s][16 * m] == L[s][m]).all())}")
    for s in (5, 7):
        tabs = local_tables(s)
        d2 = tabs[2][1]
        print(f"\ns = {s}: delta_2 by class mod 16 (min over residues mod 256 in the class):")
        print("   ", {r: round(min(d2[x] for x in range(256) if x % 16 == r), 4) for r in range(16)})
        J = (A / 2) ** s * math.gamma(0.5) ** s / math.gamma(s / 2)
        for lo, hi in ((N // 100, N // 50), (N // 2, N)):
            ratios = {}
            for n in range(lo, hi + 1, 7):  # a thinned sample of the window
                if n % 16 in (0, 8):
                    continue
                Sg = singular(n, tabs)
                if Sg == 0:
                    continue
                ratios.setdefault(n % 16, []).append(L[s][n] / (Sg * J * n ** (s / 2 - 1)))
            allr = [x for v in ratios.values() for x in v]
            print(f"  window [{lo}, {hi}], n not 0, 8 mod 16, S(n) > 0: {len(allr)} values; "
                  f"mean ratio R/(S J) = {np.mean(allr):.4f}, min = {min(allr):.4f}, max = {max(allr):.4f}")
        zero = [n for n in range(1, 2000) if n % 16 not in (0,) and singular(n, tabs) == 0]
        print(f"  n < 2000, 16 not | n, with S(n) = 0: classes mod 16 = {sorted({n % 16 for n in zero})}")
        bad = [n for n in range(N // 2, N + 1) if n % 16 not in (0, 8) and L[s][n] == 0]
        print(f"  n in [N/2, N], n not 0, 8 mod 16, R_{s}(n) = 0: {len(bad)}; classes mod 16: {sorted({n % 16 for n in bad})}")


if __name__ == "__main__":
    main()

