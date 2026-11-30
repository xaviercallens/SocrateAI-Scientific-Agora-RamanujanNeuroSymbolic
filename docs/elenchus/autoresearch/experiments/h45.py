#!/usr/bin/env python3
"""H45: seventh-order mock theta functions: coefficient ordering and positivity.
F0(q) = sum_{n>=0} q^(n^2)/(q^(n+1);q)_n,  F1(q) = sum_{n>=1} q^(n^2)/(q^n;q)_n (n=0 term 1),  F2(q) = sum_{n>=0} q^(n(n+1))/(q^(n+1);q)_(n+1),
with coefficients a0(n), a1(n), a2(n).
Claim (fitted on n <= 2500 in a scratch probe, fresh range tested here up to N):
  (1) a0(n) <= a1(n) <= a2(n) for ALL n >= 0;
  (2) equality a0 = a1 holds exactly for n in {0,1,3,5,7,11}; equality a1 = a2 holds exactly for n in {0,1,3,4,7,9,13};
  (3) a1(n) > 0 and a2(n) > 0 for all n; a0(n) > 0 for all n except n = 2 and n = 6, where a0 = 0.
Exact integers; the sums are expanded term by term by repeated division by (1-q^m) (dp: a[i] += a[i-m]).
Independent method (n <= 450): F0 = sum q^(n^2) (q;q)_n/(q;q)_(2n), F1 = sum q^(n^2) (q;q)_(n-1)/(q;q)_(2n-1), F2 = sum q^(n(n+1)) (q;q)_n/(q;q)_(2n+1).
One JSON line."""
import json, sys, time
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 6000

def series(kind, N):
    tot = [0] * (N + 1)
    n = 0
    while True:
        e = n * n if kind in (0, 1) else n * (n + 1)
        if e > N: break
        a = [0] * (N + 1); a[e] = 1
        ms = range(n + 1, 2 * n + 1) if kind == 0 else (range(n, 2 * n) if kind == 1 else range(n + 1, 2 * n + 2))
        for m in ms:
            for i in range(m, N + 1): a[i] += a[i - m]
        for i in range(N + 1): tot[i] += a[i]
        n += 1
    return tot
S = [series(k, N) for k in range(3)]

# independent method
def polymul(a, m, N):   # multiply by (1 - q^m)
    b = list(a)
    for i in range(N, m - 1, -1): b[i] -= a[i - m]
    return b
def qpoch_poly(n, N):
    a = [1] + [0] * N
    for m in range(1, n + 1): a = polymul(a, m, N)
    return a
def div(a, k, N):       # divide by (q;q)_k
    b = list(a)
    for m in range(1, k + 1):
        for i in range(m, N + 1): b[i] += b[i - m]
    return b
M = 450
ind = [[0] * (M + 1) for _ in range(3)]
n = 0
while n * n <= M:
    for kind in range(3):
        e = n * n if kind < 2 else n * (n + 1)
        if e > M: continue
        if kind == 0: num, den = n, 2 * n
        elif kind == 1: num, den = max(n - 1, 0), max(2 * n - 1, 0)
        else: num, den = n, 2 * n + 1
        a = qpoch_poly(num, M)
        a = [0] * e + a[:M + 1 - e]
        a = div(a, den, M)
        for i in range(M + 1): ind[kind][i] += a[i]
    n += 1
indep_ok = all(ind[k] == S[k][:M + 1] for k in range(3))

order01 = [n for n in range(N + 1) if S[0][n] > S[1][n]]
order12 = [n for n in range(N + 1) if S[1][n] > S[2][n]]
eq01 = [n for n in range(N + 1) if S[0][n] == S[1][n]]
eq12 = [n for n in range(N + 1) if S[1][n] == S[2][n]]
zeros = [[n for n in range(N + 1) if S[k][n] <= 0] for k in range(3)]
ok = (not order01 and not order12 and eq01 == [0, 1, 3, 5, 7, 11] and eq12 == [0, 1, 3, 4, 7, 9, 13] and zeros == [[2, 6], [], []] and indep_ok)
ctrl = {}
ctrl['reversed_a0>=a1'] = sum(1 for n in range(N + 1) if S[0][n] < S[1][n])           # reversed claim: violations = strict cases (many)
ctrl['strict_a0<a1_all_n'] = len(eq01)
ctrl['strict_a1<a2_all_n'] = len(eq12)
ctrl['a1(n)<=a2(n-1)'] = sum(1 for n in range(1, N + 1) if S[1][n] > S[2][n - 1])
ctrl['a0>0_all_n'] = len(zeros[0])
ctrl['a1(n)<=a0(n+1)'] = sum(1 for n in range(N) if S[1][n] > S[0][n + 1])
ctrl['a2(n)<=a0(n)+7'] = sum(1 for n in range(N + 1) if S[2][n] > S[0][n] + 7)
tot = len(ctrl); failed = sum(1 for v in ctrl.values() if v > 0)
fresh = N - 2500
out = {"id": "H45", "ok": ok, "range": "n<=%d (probe n<=2500, fresh %d)" % (N, fresh), "cases": 3 * (N + 1), "controls_failed": failed, "controls_total": tot,
       "seconds": round(time.time() - t0, 1),
       "detail": {"order_violations_a0>a1": order01[:5], "order_violations_a1>a2": order12[:5], "equal_a0_a1": eq01, "equal_a1_a2": eq12,
                  "nonpositive_n": zeros, "independent_method_agrees_n<=450": indep_ok, "control_counts": ctrl}}
print(json.dumps(out))
