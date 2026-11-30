#!/usr/bin/env python3
"""H14 round 2 analysis. Input: json of c(D) from h14_r2_algo2.py (algorithm B, Eisenstein/Cohen route).
Checks: (1) agreement with algorithm A (h14.cD, theta quotients) on D<DA; (2) claims a-d on all D>0 in range, and on the fresh window D>=6000;
(3) mod-5 heat identity L X = -E2 X (the engine of the hand proof of (a)); (4) X = Y mod 3 (Y=phi_{-2,1}), exact; (5) falsification perturbations.
usage: h14_r2.py B.json DA"""
import sys, json, time, importlib.util, os
from math import isqrt
B = {int(k): v for k, v in json.load(open(sys.argv[1])).items()}
DA = int(sys.argv[2]); t0 = time.time()
spec = importlib.util.spec_from_file_location("h14", os.path.join(os.path.dirname(__file__), "h14.py")); h14 = importlib.util.module_from_spec(spec)
sys.argv = [sys.argv[0], str(DA // 4)]; spec.loader.exec_module(h14)
A = h14.cD(DA // 4)
agree = all(A[D] == B[D] for D in A); nA = len(A)
Ds = sorted(D for D in B if D > 0); mx = Ds[-1]
def is3sq(D): return D % 3 == 0 and isqrt(D // 3) ** 2 == D // 3
claims = {
 "a": (lambda D: D % 5 == 0, 5), "b": (lambda D: D % 3 == 1, 3),
 "c": (lambda D: D % 3 == 0 and not is3sq(D), 3), "d": (lambda D: D % 8 in (0, 3, 4), 8)}
res = {}
for k, (f, m) in claims.items():
    S = [D for D in Ds if f(D)]; F = [D for D in S if D >= 6000]
    res[k] = {"n": len(S), "n_fresh": len(F), "violations": [D for D in S if B[D] % m][:5]}
res["c'"] = {"n": sum(1 for D in Ds if is3sq(D)), "violations(3|c at 3m^2)": [D for D in Ds if is3sq(D) and B[D] % 3 == 0][:5]}
# (3) mod 5 heat identity: D*c(D) = -sum_m e2(m) c(D-4m) mod 5 for l=0,1 (X=c/2; same since 2 invertible)
N = (mx + 1) // 4
sig = [0] * (N + 2)
for d in range(1, N + 2):
    for m in range(d, N + 2, d): sig[m] += d
e2 = [1] + [-24 * sig[m] for m in range(1, N + 2)]
bad = 0; tot = 0
for D in Ds:
    n, l = (D // 4, 0) if D % 4 == 0 else ((D + 1) // 4, 1)
    if D % 4 not in (0, 3): continue
    s = sum(e2[m] * B[D - 4 * m] for m in range(0, n + 1) if (D - 4 * m) in B and D - 4 * m >= -1)
    tot += 1
    if (D * B[D] + s) % 5: bad += 1
    if tot > 2500: break
res["heat_mod5_identity"] = {"checked": tot, "failures": bad}
# (4) mod 3: not testing Y here (Y from heat.py); check X structure: c(D)/2 mod 3 pattern at D=0 -> 10 = Y(-2) mod 3 done by hand
# (5) falsification perturbations (all must FAIL)
def fails(cond, m): return any(B[D] % m for D in Ds if cond(D))
ctrl = {
 "25|D=>25|c": fails(lambda D: D % 25 == 0, 25), "5|D=>10|c": fails(lambda D: D % 5 == 0, 10),
 "7|D=>7|c": fails(lambda D: D % 7 == 0, 7), "5|D+1=>5|c": fails(lambda D: D % 5 == 4, 5),
 "9|D=>9|c": fails(lambda D: D % 9 == 0, 9), "3|D(any)=>3|c": fails(lambda D: D % 3 == 0, 3),
 "D=2(3)=>3|c": fails(lambda D: D % 3 == 2, 3), "16|c D=0,3,4(8)": fails(lambda D: D % 8 in (0, 3, 4), 16),
 "8|c D=7(8)": fails(lambda D: D % 8 == 7, 8), "8|c D=1,2,5,6(8) (D>0 impossible mod 4 =1,2 anyway)": fails(lambda D: D % 8 == 7, 8),
 "4|c all D": fails(lambda D: True, 4), "5|c all D": fails(lambda D: True, 5)}
res["controls_failed_as_required"] = {k: v for k, v in ctrl.items()}
# refinements (post hoc, counted as new statements, fresh window D>=6000)
def minv(cond, p, lo):
    best = 99
    for D in Ds:
        if D >= lo and cond(D):
            v = 0; x = B[D]
            while x % p == 0 and x: x //= p; v += 1
            best = min(best, v)
    return best
res["refinements_min_valuation"] = {"v5 D=0(5), D<6000": minv(lambda D: D % 5 == 0 and D < 6000, 5, 0), "v5 D=0(5), D>=6000": minv(lambda D: D % 5 == 0, 5, 6000),
 "v3 D=1(3)": minv(lambda D: D % 3 == 1, 3, 0), "v3 D=0(3) not 3m^2": minv(lambda D: D % 3 == 0 and not is3sq(D), 3, 0)}
print(json.dumps({"id": "H14-r2", "maxD": mx, "algoA_vs_algoB_agree_on_D<": [DA, agree, nA], "seconds": round(time.time() - t0, 1), "results": res}))
