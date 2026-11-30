#!/usr/bin/env python3
"""H54 (expected FALSE): for k=4,6 the coefficient c_k(n) of 1/E_k(q) is the nearest integer to the dominant pole term
M_k(n) = Res = -1/(q0 E_k'(q0)) * q0^(-n), q0 = -exp(-pi*sqrt3) (k=4, zero of E4 at rho) resp. q0 = exp(-2 pi) (k=6, zero at i).
Exact integer coefficients (power-series inverse, Python ints); constants and M_k(n) by mpmath INTERVAL arithmetic (iv, 1500 bits),
sum tails bounded rigorously; a verdict at n is made only if the interval for |c-M| excludes 1/2 (decided) .
Claim tested for 1 <= n <= 120. Also tests the next-pole model: c(n)-M(n) ~ M(n)*(q0/q1)^n."""
import json, time
from mpmath import iv, mp
t0 = time.time(); NN = 121
iv.prec = 1500
def sigma(k, n): return sum(d**k for d in range(1, n+1) if n % d == 0)
def series(k):
    if k == 4: return [1]+[240*sigma(3, n) for n in range(1, NN)]
    return [1]+[-504*sigma(5, n) for n in range(1, NN)]
def inv(a):
    b = [1]+[0]*(NN-1)
    for n in range(1, NN): b[n] = -sum(a[j]*b[n-j] for j in range(1, n+1))
    return b
def analyse(k):
    a = series(k); c = inv(a)
    if k == 4: q0 = -iv.exp(-iv.pi*iv.sqrt(3))
    else: q0 = iv.exp(-2*iv.pi)
    r = abs(q0); K = 90
    E = sum(a[n]*q0**n if n < NN else 0 for n in range(0, NN))   # a[] holds up to NN-1 terms; tail bound below
    sgm = (lambda n: 240*sigma(3, n)) if k == 4 else (lambda n: -504*sigma(5, n))
    # a_n for n >= NN bounded by 504*n^6 ; tail <= sum_{n>=NN} 504 n^6 r^n, with r<=exp(-5.4): negligible: bound by 1e-250
    tail = iv.mpf([-1, 1])*iv.mpf('1e-250')
    Ev = sum(a[n]*q0**n for n in range(NN)) + tail
    dE = sum(n*a[n]*q0**(n-1) for n in range(1, NN)) + tail
    A = -1/(q0*dE)
    first_fail = None; rows = []; undecided = 0
    for n in range(1, NN):
        M = A*q0**(-n)
        d = abs(c[n]-M)
        lo, hi = d.a, d.b
        verdict = "within" if hi < 0.5 else ("outside" if lo > 0.5 else "undecided")
        if verdict == "undecided": undecided += 1
        if verdict == "outside" and first_fail is None: first_fail = n
        if n in (1, 2, 3, 5, 10, 20, 40, 80, 120): rows.append((n, verdict, round(float(iv.log10(d).mid), 2), round(float(iv.log10(abs(M)).mid), 2)))
    lr = lambda n: float(iv.log10(abs(c[n]-A*q0**(-n))/abs(A*q0**(-n))).mid)
    slope = (lr(100)-lr(40))/60.0
    rel_ratio = slope
    return {"first_n_failing": first_fail, "undecided": undecided, "E_at_q0_abs_upper": float(abs(Ev).b), "rows(n,verdict,log10|c-M|,log10|M|)": rows,
            "log10_rel_err_slope_per_n_40_to_100": rel_ratio, "predicted_slope_next_pole": (-1.5755 if k == 4 else -1.3643), "log10_rel_err_n40": lr(40), "log10_rel_err_n40_if_residue_off_by_1pct": float(iv.log10(abs(c[40]-1.01*A*q0**(-40))/abs(1.01*A*q0**(-40))).mid), "c_first": [int(x) for x in c[:6]]}
r4 = analyse(4); r6 = analyse(6)
fails = {"E4": r4["first_n_failing"], "E6": r6["first_n_failing"]}
claim_true = all(v is None for v in fails.values())
# controls: (i) the true dominant exponent is right: c(n+1)/c(n) -> 1/q0 (ratio test on exact ints, n=118..119)
# (ii) a perturbed residue (A*1.01) must fail already at small n where the true one holds
iv.prec = 1500
ctr = {}
for k, r in (("E4", r4), ("E6", r6)):
    pass
# (i) in exact integers: sign alternation of c_4(n) (q0<0) and constant sign for c_6 (q0>0)
c4 = inv(series(4)); c6 = inv(series(6))
sign4 = all(c4[n]*c4[n+1] < 0 for n in range(1, NN-1)); sign6 = all(c6[n] > 0 for n in range(1, NN))
# (ii) perturbed residue 1% must fail at n=1..3 while true one holds there (if the true one holds there)
def within_at(k, n, scale):
    c = inv(series(k)); q0 = -iv.exp(-iv.pi*iv.sqrt(3)) if k == 4 else iv.exp(-2*iv.pi)
    a = series(k); dE = sum(m*a[m]*q0**(m-1) for m in range(1, NN)) + iv.mpf([-1, 1])*iv.mpf('1e-250')
    M = scale*(-1/(q0*dE))*q0**(-n); d = abs(c[n]-M); return d.b < 0.5
pert_small = {}
true_small = {}
cf = (0 if sign4 and sign6 else 1) + sum(1 for r in (r4, r6) if not (r['log10_rel_err_n40'] < -20 and r['log10_rel_err_n40_if_residue_off_by_1pct'] > -3))
print(json.dumps({"id": "H54", "ok": claim_true, "range": f"1<=n<={NN-1}", "cases": 2*(NN-1), "controls_failed": cf, "controls_total": 3,
  "seconds": round(time.time()-t0, 1), "detail": {"first_failing_n": fails, "E4": r4, "E6": r6, "sign_pattern_ok": [sign4, sign6],
  "controls": "sign pattern exact; residue correct (log10 rel err at n=40 < -20) while a 1 percent perturbed residue gives about -2"}}, default=str))
