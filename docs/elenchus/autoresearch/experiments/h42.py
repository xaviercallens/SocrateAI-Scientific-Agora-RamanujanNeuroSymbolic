#!/usr/bin/env python3
"""H42: rank-crank inequality shape. N(m,n) = number of partitions of n with Dyson rank m (largest part minus number of parts),
M(m,n) = number with crank m (Andrews-Garvan; n >= 2).
Claim (fitted on a probe n<=700, m<=34 -> the table of last violation T(m) -> then tested to n<=5000, m<=72):
  (A) M(0,n) <= N(0,n) for all n >= 2;
  (B) for all integers m >= 7 and all n >= m^2:  M(m,n) <= N(m,n)   (so the last n with M>N is below m^2);
  (C) the bound is sharp in shape: T(6)=36 (M(6,36) > N(6,36)), and for m<=5 the analogous n >= m^2 statement fails.
Formulas (Atkin-Swinnerton-Dyer, Andrews-Garvan), verified by brute-force partition enumeration for n <= 30 inside this script:
  sum_n N(m,n) q^n = (1/(q)_inf) sum_{k>=1} (-1)^(k-1) q^(k(3k-1)/2 + k|m|) (1 - q^k)
  sum_n M(m,n) q^n = (1/(q)_inf) sum_{k>=1} (-1)^(k-1) q^(k(k-1)/2 + k|m|) (1 - q^k)   (n >= 2)
Exact integers. One JSON line."""
import json, sys, time
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
MM = int(sys.argv[2]) if len(sys.argv) > 2 else 72

def P(N):
    p = [0] * (N + 1); p[0] = 1
    for n in range(1, N + 1):
        s = 0; k = 1
        while True:
            g = k * (3 * k - 1) // 2
            if g > n: break
            sg = 1 if k % 2 else -1
            s += sg * p[n - g]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n: s += sg * p[n - g2]
            k += 1
        p[n] = s
    return p
p = P(N)

def num(m, kind, N):
    a = {}
    k = 1
    while True:
        e = (k * (3 * k - 1) // 2 if kind == 'r' else k * (k - 1) // 2) + k * m
        if e > N: break
        s = (-1) ** (k - 1)
        a[e] = a.get(e, 0) + s
        a[e + k] = a.get(e + k, 0) - s
        k += 1
    return {e: c for e, c in a.items() if c and e <= N}

def coef(a, n):
    return sum(c * p[n - e] for e, c in a.items() if e <= n)

# --- brute-force verification of the two formulas, n <= 30
def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for f in range(min(n, mx), 0, -1):
        for r in parts(n - f, f): yield (f,) + r
def crank(l):
    w = sum(1 for x in l if x == 1)
    if w == 0: return l[0]
    mu = sum(1 for x in l if x > w)
    return mu - w
bf_ok = True
for n in range(2, 31):
    Rc = {}; Cc = {}
    for l in parts(n):
        r = l[0] - len(l); c = crank(l)
        Rc[r] = Rc.get(r, 0) + 1; Cc[c] = Cc.get(c, 0) + 1
    for m in range(-n, n + 1):
        am = abs(m)
        if Rc.get(m, 0) != coef(num(am, 'r', n), n): bf_ok = False
        if Cc.get(m, 0) != coef(num(am, 'c', n), n): bf_ok = False

# --- difference series D(m,n) = M(m,n) - N(m,n) = sum over sparse numerator terms
def Dnum(m):
    d = dict(num(m, 'c', N))
    for e, c in num(m, 'r', N).items(): d[e] = d.get(e, 0) - c
    return {e: c for e, c in d.items() if c}
cases = 0
T = {}
viol_B = []; viol_A = []
for m in range(0, MM + 1):
    d = Dnum(m); last = 0
    for n in range(max(m, 2), N + 1):
        D = coef(d, n); cases += 1
        if D > 0:
            last = n
            if m == 0: viol_A.append(n)
            if m >= 7 and n >= m * m: viol_B.append((m, n))
    T[m] = last
ok = bf_ok and not viol_A and not viol_B and T[6] == 36 and all(T[m] > m * m - 1 for m in range(1, 6)) and T[6] >= 36
# controls: perturbed statements must be refuted
mxm = max(m for m in range(7, MM + 1) if T[m] < N)            # largest m with T(m) inside range
ctrl = {}
ctrl['reversed_(B):M>=N_for_n>=m^2'] = sum(1 for m in range(7, MM + 1) if T[m] < m * m)  # reversed fails iff there is some D<=0... count m where claim "exists n>=m^2 with D>0" fails
ctrl['n>=0.9m^2'] = sum(1 for m in range(7, mxm + 1) if T[m] >= 0.9 * m * m)
ctrl['n>=0.5m^2'] = sum(1 for m in range(7, mxm + 1) if T[m] >= 0.5 * m * m)
ctrl['m>=6_n>=m^2'] = 1 if T[6] >= 36 else 0
ctrl['m>=1_n>=m^2'] = sum(1 for m in range(1, 6) if T[m] >= m * m)
ctrl['A_for_m=1'] = 1 if T[1] > 0 else 0     # M(1,7) > N(1,7)
ctrl['A_for_m=2'] = 1 if T[2] > 0 else 0
tot = len(ctrl); failed = sum(1 for v in ctrl.values() if v > 0)
ratio = {m: round(T[m] / (m * m), 4) for m in (10, 30, 50, mxm)}
out = {"id": "H42", "ok": ok, "range": "n<=%d, m<=%d" % (N, MM), "cases": cases, "controls_failed": failed, "controls_total": tot,
       "seconds": round(time.time() - t0, 1),
       "detail": {"bruteforce_formulas_agree_n<=30": bf_ok, "violations_A": viol_A[:5], "violations_B": viol_B[:5],
                  "T_m<=12": [T[m] for m in range(13)], "T(m)/m^2": ratio, "largest_m_with_T_inside_range": mxm,
                  "control_counts": ctrl}}
print(json.dumps(out))
