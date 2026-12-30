#!/usr/bin/env python3
"""T10 fiche: exact minimal numbers of terms w_F(n) for sums of squares of values of four
binary quadratic forms F, for 1 <= n <= N (default 10^7).  Exact boolean reachability
(numpy boolean arrays, no floating point).  Reports the exception lists, their decomposition
into 'roots' times powers of 16 (resp. 4), and checks the descent statements numerically.

Usage: python -I t10_tables.py [N]
"""
import sys, time
from math import isqrt
import numpy as np

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 7
FORMS = {  # name: (c1, c2) for a^2 + c1 ab + c2 b^2
    "H76 Loeschian a2+ab+b2": (1, 1),
    "H107 Gauss a2+b2": (0, 1),
    "H109 a2+ab+2b2": (1, 2),
    "H166 a2+2b2": (0, 2),
}


def norms(c1, c2, limit):
    s = set()
    R = 2 * isqrt(limit) + 2
    for a in range(-R, R + 1):
        for b in range(-R, R + 1):
            v = a * a + c1 * a * b + c2 * b * b
            if 0 < v <= limit:
                s.add(v)
    return sorted(s)


def table(c1, c2, N, kmax=12):
    T = [m * m for m in norms(c1, c2, isqrt(N))]
    w = np.full(N + 1, 255, dtype=np.uint8)
    reach = np.zeros(N + 1, dtype=bool)
    reach[0] = True
    w[0] = 0
    for k in range(1, kmax + 1):
        new = reach.copy()
        for t in T:
            np.logical_or(new[t:], reach[:-t], out=new[t:])
        w[new & ~reach] = k
        reach = new
        if reach.all():
            break
    return w, T


def root(n, q):
    j = 0
    while n % q == 0:
        n //= q
        j += 1
    return n, j


def main():
    t0 = time.time()
    print(f"N = {N}")
    out = {}
    for name, (c1, c2) in FORMS.items():
        w, T = table(c1, c2, N)
        mx = int(w[1:].max())
        print(f"\n=== {name}: max w on [1,N] = {mx}; |T cap [1,N]| = {len(T)}; first T: {T[:10]}")
        for k in range(mx, 0, -1):
            idx = np.nonzero(w[1:] == k)[0] + 1
            print(f"  w = {k}: {len(idx)} numbers; first {list(map(int, idx[:30]))}; largest {int(idx[-1]) if len(idx) else None}")
            if len(idx) > 30 and k >= mx - 2:
                pass
        out[name] = w
    # ---- H76: families and descent ----
    w = out["H76 Loeschian a2+ab+b2"]
    e8 = np.nonzero(w[1:] >= 8)[0] + 1
    roots = sorted({root(int(n), 16)[0] for n in e8})
    bad = [r for r in roots if r % 16 != 8]
    print(f"\nH76: numbers with w>=8: {len(e8)}; roots m (n=16^j m, 16 not | m) not = 8 mod 16: {bad}")
    print(f"H76: numbers with w = 9: {list(map(int, np.nonzero(w[1:] == 9)[0] + 1))}")
    # descent check: w(16m) >= 8 iff w(m) >= 8 ; and min(w(16m),8) vs min(w(m),8)
    m = np.arange(1, N // 16 + 1)
    a, b = np.minimum(w[16 * m], 8), np.minimum(w[m], 8)
    print(f"H76: min(w(16m),8) == min(w(m),8) for all m <= N/16: {bool((a == b).all())}")
    print(f"H76: m <= N/16 with w(16m) < w(m): {list(map(int, m[w[16*m] < w[m]][:10]))}")
    # classes mod 16 of the numbers needing exactly 7, and the largest one per class
    e7 = np.nonzero(w[1:] == 7)[0] + 1
    for r in range(16):
        sel = e7[e7 % 16 == r]
        if len(sel):
            print(f"  w=7, n = {r} mod 16: {len(sel)} numbers, largest {int(sel[-1])}")
    # ---- H107 / H166: 4-descent ----
    for name in ("H107 Gauss a2+b2", "H166 a2+2b2", "H109 a2+ab+2b2"):
        w = out[name]
        mx = int(w[1:].max())
        for k in (mx, mx - 1):
            ek = np.nonzero(w[1:] >= k)[0] + 1
            prim = sorted({root(int(n), 4)[0] for n in ek})
            print(f"\n{name}: w >= {k}: {len(ek)} numbers; distinct roots m (n = 4^a m, 4 not | m): {len(prim)}")
            print(f"   roots: {prim[:40]}{' ...' if len(prim) > 40 else ''}; largest root {prim[-1]}")
            # for each root: which a occur
            fam = {}
            for n in ek:
                r, j = root(int(n), 4)
                fam.setdefault(r, []).append(j)
            infinite_like = sorted(r for r, js in fam.items() if len(js) >= 3)
            print(f"   roots with >= 3 powers of 4 present ({len(infinite_like)}): {infinite_like[:40]}")
        m = np.arange(1, N // 4 + 1)
        ev = m[m % 2 == 0]
        thr = 4 if name != "H109 a2+ab+2b2" else 7
        a, b = np.minimum(w[4 * ev], thr + 1), np.minimum(w[ev], thr + 1)
        print(f"{name}: for even m <= N/4, min(w(4m),{thr+1}) == min(w(m),{thr+1}): {bool((a == b).all())}")
        od = m[m % 2 == 1]
        drop = od[(w[4 * od] <= thr) & (w[od] > thr)]
        print(f"{name}: odd m with w(m) > {thr} but w(4m) <= {thr}: {list(map(int, drop[:20]))}")
    # ---- per residue class: typical maximum on the top of the range, and the exceptions ----
    for name, M, skip in (("H76 Loeschian a2+ab+b2", 16, 16), ("H107 Gauss a2+b2", 48, 4),
                          ("H109 a2+ab+2b2", 48, None), ("H166 a2+2b2", 48, 4)):
        w = out[name]
        n = np.arange(N + 1)
        top = n >= N // 2
        keep = (n >= 1) if skip is None else ((n >= 1) & (n % skip != 0))
        print(f"\n{name}: per class r mod {M} (n not divisible by {skip}): "
              f"g_r = max w on [N/2, N]; exceptions = n <= N in the class with w > g_r")
        rows = []
        for r in range(M):
            cls = keep & (n % M == r)
            if not cls.any():
                continue
            g = int(w[cls & top].max())
            exc = n[cls & (w > g)]
            rows.append(f"r={r}: g={g}, #exc={len(exc)}, largest={int(exc[-1]) if len(exc) else '-'}")
        for i in range(0, len(rows), 3):
            print("   " + " | ".join(rows[i:i + 3]))
    print(f"\nruntime {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()

