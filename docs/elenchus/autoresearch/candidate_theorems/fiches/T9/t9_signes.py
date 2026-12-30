#!/usr/bin/env python3
"""T9 (H42) -- ou se trouvent les changements de signe de n -> D(m,n) = M(m,n) - N(m,n) ?
Pour m = 1..72, n <= 5000 : positions des changements de signe (zeros ignores), plus grand
n de changement de signe rapporte a m et a m^2, et zeros D(m,n) = 0 pour n >= m^2."""
import importlib.util, sys, os
sys.argv = [sys.argv[0], "5000", "72"]
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, "t9_numerique.py"), encoding="utf8").read()
src = src.split("# ---- 1. enumeration brute")[0]          # seulement p(n), dnum, D
ns = {"__file__": os.path.join(here, "t9_numerique.py")}
exec(src, ns)
D, dnum = ns["D"], ns["dnum"]
NMAX = 5000
zeros_tail = []
print(" m  changements de signe (n ou le signe change) ; dernier changement / m^2")
for m in range(1, 73):
    num = dnum(m, NMAX); prev = None; pos = []
    for n in range(m, NMAX + 1):
        d = D(m, n, num)
        if d == 0:
            if n >= m * m: zeros_tail.append((m, n))
            continue
        sg = 1 if d > 0 else -1
        if prev is not None and sg != prev: pos.append(n)
        prev = sg
    if m <= 12 or m % 10 == 0 or m == 72:
        print(f"{m:3d} {pos[:12]}{' ...' if len(pos) > 12 else ''} ; dernier = {pos[-1]} = {pos[-1]/m/m:.4f} m^2 ;"
              f" avant-dernier = {pos[-2] if len(pos) > 1 else None}")
print("zeros D(m,n) = 0 avec n >= m^2, 1 <= m <= 72, n <= 5000 :", zeros_tail[:20], len(zeros_tail))
