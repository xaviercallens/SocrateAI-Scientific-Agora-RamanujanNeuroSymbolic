#!/usr/bin/env python3
"""H17: sign pattern of coefficients of 1/E_k set by the dominant zero; ratio -> q0^-1 (certified by mpmath.iv)."""
import json, time
from fractions import Fraction
from mpmath import iv, mp
t0 = time.time(); N = 700
iv.dps = 40
def sigma_tab(s, N):
    t = [0]*N
    for d in range(1, N):
        ds = d**s
        for m in range(d, N, d): t[m] += ds
    return t
S = {s: sigma_tab(s, N) for s in (3, 5, 7, 9, 13)}
coef = {4: 240, 6: -504, 8: 480, 10: -264, 14: -24}
def inv(e):
    c = [1]+[0]*(N-1)
    for n in range(1, N): c[n] = -sum(e[j]*c[n-j] for j in range(1, n+1))
    return c
res = {}
pred = {4: lambda n: (-1)**n, 8: lambda n: (-1)**n, 6: lambda n: 1, 10: lambda n: 1, 14: lambda n: 1}
ok = True
two_pi = 2*iv.pi; sq3pi = iv.pi*iv.sqrt(3)
target = {6: iv.exp(two_pi), 10: iv.exp(two_pi), 14: iv.exp(two_pi), 4: -iv.exp(sq3pi)}
for k in (4, 6, 8, 10, 14):
    e = [1]+[coef[k]*S[k-1][n] for n in range(1, N)]
    c = inv(e)
    sign_ok = all((c[n] > 0) == (pred[k](n) > 0) and c[n] != 0 for n in range(1, N))
    r = {"sign_ok": sign_ok}
    if k in target:
        # ratio c(n+1)/c(n) within 1e-9 relative of target, certified enclosure, for 30<=n<N-1
        bad = 0
        for n in range(30, N-1):
            rat = iv.mpf(c[n+1])/iv.mpf(c[n])
            diff = abs(rat/target[k]-1)
            if not diff.b < iv.mpf('1e-9'): bad += 1
        r["ratio_bad"] = bad; sign_ok = sign_ok and bad == 0
    res[k] = r; ok &= sign_ok
# controls: wrong predicted patterns must fail; E_12 and E_16 (zeros off i, rho) must not show a constant or alternating sign
def wrong(k, f):
    e = [1]+[coef[k]*S[k-1][n] for n in range(1, 200)]
    N0 = 200; c = [1]+[0]*(N0-1)
    for n in range(1, N0): c[n] = -sum(e[j]*c[n-j] for j in range(1, n+1))
    return all((c[n] > 0) == (f(n) > 0) for n in range(1, N0))
ctrl = [wrong(4, lambda n: 1), wrong(6, lambda n: (-1)**n), wrong(10, lambda n: (-1)**n), wrong(14, lambda n: (-1)**n)]
# E_12 = 1 + (65520/691) sum sigma_11 : use 691*E_12 over Fractions; sign sequence
N12 = 300; s11 = sigma_tab(11, N12)
e12 = [Fraction(1)]+[Fraction(65520, 691)*s11[n] for n in range(1, N12)]
c12 = [Fraction(1)]+[Fraction(0)]*(N12-1)
for n in range(1, N12): c12[n] = -sum(e12[j]*c12[n-j] for j in range(1, n+1))
signs12 = [1 if c12[n] > 0 else -1 for n in range(1, N12)]
const12 = len(set(signs12)) == 1
alt12 = all(signs12[i] == (-1)**(i+1) for i in range(len(signs12)))
ctrl.append(const12 or alt12)   # control "passes wrongly" if E_12 is constant/alternating
failed = sum(1 for x in ctrl if x)
print(json.dumps({"id": "H17", "ok": ok, "range": f"n<{N} (E12 control n<{N12})", "cases": 5*(N-1), "controls_failed": failed, "controls_total": len(ctrl),
  "seconds": round(time.time()-t0, 2), "detail": {"per_k": res, "E12_signs_first30": signs12[:30], "E12_const": const12, "E12_alt": alt12}}))
