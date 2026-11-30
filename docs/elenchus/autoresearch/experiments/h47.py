#!/usr/bin/env python3
"""H47: monotonicity and increment bound for k-coloured partition numbers p_k(n) = [q^n] (q;q)_inf^(-k) (black-hole degeneracy: p_24(n+1)).
Claim, for all integers k >= 2 and m >= 0 (p_k(-1) := 0):
  (i)   p_k(m) >= p_k(m-1)                          (monotone in n)
  (ii)  p_k(m) - p_k(m-1) >= p_{k-1}(m)             (increment bound; equality at m = 0 and m = 1)
  (iii) p_k(m) - p_k(m-1) = sum_{j=0}^m p_{k-1}(j) r(m-j) exactly, r(i) = p(i) - p(i-1) (partitions of i with no part 1; r(0)=1, r(1)=0, r(i)>=1 for i>=2)
  (iv)  p_{k}(m) >= p_{k-1}(m)                      (monotone in k)
Derivation (hand proof): (1-q) P_k = P_{k-1} * prod_{m>=2}(1-q^m)^(-1), whose second factor has non-negative coefficients with constant term 1;
(i), (ii), (iv) follow, (iii) is the coefficient extraction.
Tested k = 2..60, m <= 700. Exact integers, sigma recurrence for p_k (independent check: repeated convolution for k <= 6, m <= 200).
Controls (must FAIL): increment >= p_{k-1}(m) + p_{k-1}(m-1); strict increase for k=1; p_k(m)-p_k(m-1) >= p_{k-1}(m)+1; p_k(m)<=p_k(m-1); (iii) with r replaced by p."""
import json, time
t0 = time.time()
N, KM = 700, 60
sig = [0] * (N + 1)
for d in range(1, N + 1):
    for m in range(d, N + 1, d): sig[m] += d
def pk(k, N=N):
    a = [0] * (N + 1); a[0] = 1
    for n in range(1, N + 1):
        s = 0
        for j in range(1, n + 1): s += sig[j] * a[n - j]
        a[n] = k * s // n
    return a
A = {k: pk(k) for k in range(1, KM + 1)}
A[0] = [1] + [0] * N
p = A[1]
r = [1, 0] + [p[i] - p[i - 1] for i in range(2, N + 1)]
r[1] = p[1] - p[0]
assert r[1] == 0
cases = 0; v = {'i': 0, 'ii': 0, 'iii': 0, 'iv': 0}
for k in range(2, KM + 1):
    a, b = A[k], A[k - 1]
    for m in range(0, N + 1):
        prev = a[m - 1] if m else 0
        d = a[m] - prev; cases += 1
        if d < 0: v['i'] += 1
        if d < b[m]: v['ii'] += 1
        if d != sum(b[j] * r[m - j] for j in range(m + 1)): v['iii'] += 1
        if a[m] < b[m]: v['iv'] += 1
# independent method
M = 200
def conv(x, y):
    c = [0] * (M + 1)
    for i, u in enumerate(x):
        if u:
            for j in range(M + 1 - i): c[i + j] += u * y[j]
    return c
cur = p[:M + 1]; agree = True
for k in range(2, 7):
    cur = conv(cur, p[:M + 1]); agree = agree and cur == A[k][:M + 1]
ctrl = {}
ctrl['increment>=p_{k-1}(m)+p_{k-1}(m-1)'] = sum(1 for k in range(2, KM + 1) for m in range(N + 1) if A[k][m] - (A[k][m - 1] if m else 0) < A[k - 1][m] + (A[k - 1][m - 1] if m else 0))
ctrl['strict_increase_k=1'] = sum(1 for m in range(1, N + 1) if A[1][m] <= A[1][m - 1])
ctrl['increment>=p_{k-1}(m)+1'] = sum(1 for k in range(2, KM + 1) for m in range(N + 1) if A[k][m] - (A[k][m - 1] if m else 0) < A[k - 1][m] + 1)
ctrl['decreasing'] = sum(1 for k in range(2, KM + 1) for m in range(1, N + 1) if A[k][m] > A[k][m - 1])
ctrl['iii_with_p_instead_of_r'] = sum(1 for k in range(2, 12) for m in range(0, 120) if A[k][m] - (A[k][m - 1] if m else 0) != sum(A[k - 1][j] * p[m - j] for j in range(m + 1)))
ctrl['k_decreasing_p_k(m)<=p_{k-1}(m)'] = sum(1 for k in range(2, KM + 1) for m in range(1, N + 1) if A[k][m] > A[k - 1][m])
failed = sum(1 for x in ctrl.values() if x > 0)
d24 = [A[24][n + 1] for n in range(0, 6)]
out = {"id": "H47", "ok": all(x == 0 for x in v.values()) and agree, "range": "k=2..%d, m<=%d" % (KM, N), "cases": cases,
       "controls_failed": failed, "controls_total": len(ctrl), "seconds": round(time.time() - t0, 1),
       "detail": {"violations": v, "independent_method_agrees": agree, "control_violation_counts": ctrl, "p24(1..6)": d24}}
print(json.dumps(out))
