"""H33: n is a sum of three triangular numbers <=> 8n+3 is a sum of three squares (elementary mod-8 argument); and by Legendre/Gauss both hold for all n.
Methods: direct enumeration of T_a+T_b+T_c; direct enumeration of x^2+y^2+z^2; Legendre criterion (m not of the form 4^a(8b+7))."""
import time, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _qint import emit
from math import isqrt
t0 = time.time()
N = 12000
M = 8 * N + 8
tri = bytearray(N)
Ts = []
a = 0
while a * (a + 1) // 2 < N:
    Ts.append(a * (a + 1) // 2); a += 1
for i, x in enumerate(Ts):
    for j in range(i, len(Ts)):
        y = Ts[j]
        if x + y >= N: break
        for k in range(j, len(Ts)):
            s = x + y + Ts[k]
            if s >= N: break
            tri[s] = 1
sq = bytearray(M)
r = isqrt(M)
for x in range(r + 1):
    for y in range(x, r + 1):
        if x * x + y * y >= M: break
        for z in range(y, r + 1):
            s = x * x + y * y + z * z
            if s >= M: break
            sq[s] = 1
def legendre(m):
    while m % 4 == 0 and m: m //= 4
    return m % 8 != 7
bad = [n for n in range(N) if not (tri[n] == sq[8 * n + 3] == legendre(8 * n + 3))]
nonrep = [n for n in range(N) if not tri[n]]
# also the odd-squares reduction: 8n+3 = x^2+y^2+z^2 forces x,y,z odd
odd_ok = True
for x in range(0, r + 1):
    for y in range(x, r + 1):
        if x * x + y * y >= M: break
        for z in range(y, r + 1):
            s = x * x + y * y + z * z
            if s >= M: break
            if s % 8 == 3 and not (x % 2 and y % 2 and z % 2): odd_ok = False
ctrl = {}
tri2 = bytearray(N)
for i, x in enumerate(Ts):
    for y in Ts[i:]:
        if x + y < N: tri2[x + y] = 1
        else: break
tripos = bytearray(N)
Tp = [t for t in Ts if t > 0]
for i, x in enumerate(Tp):
    for j in range(i, len(Tp)):
        y = Tp[j]
        if x + y >= N: break
        for k in range(j, len(Tp)):
            s_ = x + y + Tp[k]
            if s_ >= N: break
            tripos[s_] = 1
# 8n+1, 8n+2 are ALWAYS sums of 3 squares and every n is a sum of 3 triangular numbers, so they cannot discriminate: omitted.
for name, f in (("4n+3", lambda n: sq[4 * n + 3]), ("8n+4", lambda n: sq[8 * n + 4]), ("8n+7", lambda n: sq[8 * n + 7])):
    ctrl[name + " sum of 3 squares as criterion for 3 triangular"] = any(bool(tri[n]) != bool(f(n)) for n in range(N))
ctrl["2 triangular <=> 8n+3 sum of 3 squares"] = any(bool(tri2[n]) != bool(sq[8 * n + 3]) for n in range(N))
ctrl["3 POSITIVE triangular <=> 8n+3 sum of 3 squares"] = any(bool(tripos[n]) != bool(sq[8 * n + 3]) for n in range(N))
refuted = sum(1 for v in ctrl.values() if v)
emit(id="H33", ok=(not bad and odd_ok), range="n<%d" % N, cases=N, controls_failed=refuted, controls_total=len(ctrl),
     seconds=round(time.time() - t0, 2), detail=dict(mismatches=bad[:5], non_representable=nonrep[:5], odd_forced=odd_ok, controls_refuted=ctrl))
