#!/usr/bin/env python3
"""T10 fiche: stability in e of the 2-adic density delta_2 (s = 7 squares of Loeschian numbers):
for e = 6..9, min over residues r mod 2^e with r mod 16 not in {0, 8} of
2^{-13 e} #{(x_i, y_i) mod 2^e : sum (x^2+xy+y^2)^2 = r}.  Exact integers.
Usage: python -I t10_delta2.py"""
from fractions import Fraction
import numpy as np


def dist(M):
    x = np.arange(M, dtype=np.int64)
    X, Y = np.meshgrid(x, x)
    v = ((X * X + X * Y + Y * Y) % M) ** 2 % M
    return [int(c) for c in np.bincount(v.ravel(), minlength=M)]


def conv_power(d, s):
    M = len(d)
    nz = [(j, c) for j, c in enumerate(d) if c]
    out = [0] * M
    out[0] = 1
    for _ in range(s):
        new = [0] * M
        for i, a in enumerate(out):
            if a:
                for j, c in nz:
                    new[(i + j) % M] += a * c
        out = new
    return out


s = 7
for e in range(6, 10):
    M = 2 ** e
    Ne = conv_power(dist(M), s)
    vals = {r: Fraction(Ne[r], M ** (2 * s - 1)) for r in range(M) if r % 16 not in (0, 8)}
    rmin = min(vals, key=vals.get)
    print(f"e = {e}: min delta_2 = {float(vals[rmin]):.6f} at r = {rmin} (r mod 16 = {rmin % 16}); "
          f"max = {float(max(vals.values())):.4f}")
