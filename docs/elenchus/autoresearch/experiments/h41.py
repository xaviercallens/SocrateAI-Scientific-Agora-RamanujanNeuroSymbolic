#!/usr/bin/env python3
"""H41: log-concavity of k-coloured partition numbers p_k(n) = [q^n] prod (1-q^m)^(-k) (k=24: heterotic black-hole degeneracy, shifted).
Claim (pre-registered after a 300-term probe of k in {1,2,3,4,24}, so it is FITTED to that probe, fresh range tested here):
  for every integer k >= 3 and every n >= 1:  p_k(n)^2 >= p_k(n-1) p_k(n+1)  (indeed strict);
  k = 2: the only exceptions n >= 1 are n = 1 and n = 5;  k = 1: exceptions are exactly n <= 25 odd-or-even subset recorded below
  (DeSalvo-Pak: p(n) log-concave for n > 25).
Tested: k = 1..100 for n <= 1100 and k = 101..600 (step 1) for n <= 240. Exact integers. One JSON line."""
import json, sys, time
t0 = time.time()
N1, KM1 = 1100, 100
N2, KM2 = 240, 600

def sigma(N):
    s = [0] * (N + 1)
    for d in range(1, N + 1):
        for m in range(d, N + 1, d): s[m] += d
    return s
S1 = sigma(N1)

def pk(k, N, sig):
    a = [0] * (N + 1); a[0] = 1
    for n in range(1, N + 1):
        s = 0
        for j in range(1, n + 1): s += sig[j] * a[n - j]
        a[n] = k * s // n
    return a

def exc(a, N):  # n in 1..N-1 where log-concavity fails
    return [n for n in range(1, N) if a[n] * a[n] < a[n - 1] * a[n + 1]]

exceptions = {}
cases = 0
for k in range(1, KM1 + 1):
    a = pk(k, N1, S1); cases += N1 - 1
    e = exc(a, N1)
    if e: exceptions[k] = e
S2 = S1[:N2 + 1]
for k in range(KM1 + 1, KM2 + 1):
    a = pk(k, N2, S2); cases += N2 - 1
    e = exc(a, N2)
    if e: exceptions[k] = e
ok = (set(exceptions) == {1, 2}) and exceptions[2] == [1, 5] and max(exceptions[1]) == 25
# independent method for k=2..5 up to n=200: repeated convolution of Euler's p(n)
def p_euler(M):
    p = [0] * (M + 1); p[0] = 1
    for n in range(1, M + 1):
        s = 0; k = 1
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n: break
            sg = 1 if k % 2 else -1
            s += sg * p[n - g1]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n: s += sg * p[n - g2]
            k += 1
        p[n] = s
    return p
M = 200
pe = p_euler(M); cur = pe; agree = True
for k in range(2, 6):
    c = [0] * (M + 1)
    for i, x in enumerate(cur):
        for j in range(M + 1 - i): c[i + j] += x * pe[j]
    cur = c
    agree = agree and cur == pk(k, M, S1[:M + 1])
# controls (each is a perturbed statement and must be REFUTED, i.e. have >= 1 violation)
a24 = pk(24, N1, S1); a3 = pk(3, N1, S1)
ctrl = {}
ctrl['reversed_inequality_k24'] = sum(1 for n in range(1, N1) if a24[n] ** 2 > a24[n - 1] * a24[n + 1])  # reversed: p^2 <= ... should fail
ctrl['strengthen_by_(1+1/n)_k24'] = sum(1 for n in range(1, N1) if a24[n] ** 2 * n < (n + 1) * a24[n - 1] * a24[n + 1])
ctrl['k2_all_n_logconcave'] = len(exceptions.get(2, []))
ctrl['k1_all_n_logconcave'] = len(exceptions.get(1, []))
ctrl['decreasing_claim_a(n+1)<=a(n)'] = sum(1 for n in range(0, N1) if a24[n + 1] > a24[n])
tot = len(ctrl); failed = sum(1 for v in ctrl.values() if v > 0)
out = {"id": "H41", "ok": ok and agree, "range": "k<=100,n<=%d; k<=%d,n<=%d" % (N1, KM2, N2), "cases": cases,
       "controls_failed": failed, "controls_total": tot, "seconds": round(time.time() - t0, 1),
       "detail": {"exceptions_by_k": exceptions, "independent_method_agrees": agree, "control_violation_counts": ctrl}}
print(json.dumps(out))
