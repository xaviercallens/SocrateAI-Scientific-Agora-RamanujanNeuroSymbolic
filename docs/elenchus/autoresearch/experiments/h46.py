#!/usr/bin/env python3
"""H46: third-order mock theta functions modulo 2 (Euler/Frobenius collapse).
Notation: P(q) = 1/(q;q)_inf, T(q) = sum_{k>=0} q^(3k(k+1)/2).
  f(q)   = sum_{n>=0} q^(n^2)/(-q;q)_n^2
  phi(q) = sum_{n>=0} q^(n^2)/(-q^2;q^2)_n
  nu(q)  = sum_{n>=0} q^(n(n+1))/(-q;q^2)_(n+1)
Claim (the nu part was FITTED on a scratch probe n <= 120; f, phi parts were derived by hand first):
  (a) f(q)   = P(q)        (mod 2)      i.e. alpha(n) = p(n) (mod 2)      [(1+x)^2 = 1+x^2 and Euler: sum z^n q^(n(n-1))/(q^2;q^2)_n = (-z;q^2)_inf]
  (a') f(q) = P(q) (mod 4)   [alpha(n) - p(n) = -2 N_odd(n) and N(m,n) = N(-m,n) makes N_odd even]
  (b) phi(q) = P(q)        (mod 2)
  (c) nu(q)  = T(q) P(q)   (mod 2)   i.e. p_nu(n) = sum_{k>=0} p(n - 3k(k+1)/2) (mod 2).
Perturbed controls must FAIL: psi, chi, omega, rho (the other third-order functions) against P and against T P; (a), (b) mod 3; (c) with
T replaced by sum q^(k(k+1)/2) and by sum q^(3k(k-1)/2 + 1).
Independent method for (a): f(q) = R(-1,q), i.e. alpha(n) = sum_m (-1)^m N(m,n) with the Atkin-Swinnerton-Dyer rank formula, n <= 200.
Exact integers. One JSON line."""
import json, sys, time
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 1200

def divide(a, terms):
    b = list(a)
    for i in range(N + 1):
        s = b[i]
        for m, c in terms:
            if i >= m: s -= c * b[i - m]
        b[i] = s
    return b
def mulf(a, terms):
    b = list(a)
    for i in range(N, -1, -1):
        for m, c in terms:
            if i >= m: b[i] += c * a[i - m]
    return b
def term(e, num, den):
    a = [0] * (N + 1)
    if e > N: return a
    a[e] = 1
    for t in num: a = mulf(a, t)
    for t in den: a = divide(a, t)
    return a
def tot(gen, n0=0):
    s = [0] * (N + 1); n = n0
    while True:
        e, num, den = gen(n)
        if e > N: break
        t = term(e, num, den); s = [x + y for x, y in zip(s, t)]; n += 1
    return s
B = lambda m, c: [(m, c)]
F = {}
F['f'] = tot(lambda n: (n * n, [], [B(k, 1) for k in range(1, n + 1) for _ in (0, 1)]))
F['phi'] = tot(lambda n: (n * n, [], [B(2 * k, 1) for k in range(1, n + 1)]))
F['nu'] = tot(lambda n: (n * (n + 1), [], [B(2 * k + 1, 1) for k in range(n + 1)]))
F['psi'] = tot(lambda n: (n * n, [], [B(2 * k - 1, -1) for k in range(1, n + 1)]), 1)
F['chi'] = tot(lambda n: (n * n, [], [[(k, -1), (2 * k, 1)] for k in range(1, n + 1)]))
F['omega'] = tot(lambda n: (2 * n * (n + 1), [], [B(2 * k + 1, -1) for k in range(n + 1) for _ in (0, 1)]))
F['rho'] = tot(lambda n: (2 * n * (n + 1), [B(2 * k + 1, -1) for k in range(n + 1)], [[(2 * k + 1, 1), (4 * k + 2, 1)] for k in range(n + 1)]))

# P(q) by Euler recurrence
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
def conv_sparse(exps):   # sum_{e in exps} q^e * P(q), exact
    r = [0] * (N + 1)
    for e in exps:
        for i in range(N + 1 - e): r[i + e] += p[i]
    return r
def tri(a, b, kmin=0):    # exponents a*k(k+1)/2 + b? helper
    out = []; k = kmin
    while True:
        e = a * k * (k + 1) // 2 + b
        if e > N: break
        out.append(e); k += 1
    return out
TP = conv_sparse(tri(3, 0))
def mod_equal(x, y, m): return all((u - v) % m == 0 for u, v in zip(x, y))

res = {}
res['a_f_eq_P_mod2'] = mod_equal(F['f'], p, 2)
res['a2_f_eq_P_mod4_(rank_symmetry:_alpha-p=-2N_odd,_N_odd_even)'] = mod_equal(F['f'], p, 4)
res['b_phi_eq_P_mod2'] = mod_equal(F['phi'], p, 2)
res['c_nu_eq_TP_mod2'] = mod_equal(F['nu'], TP, 2)
# independent method for alpha(n) = sum_m (-1)^m N(m,n)
M = 200
def numr(m):
    a = {}; k = 1
    while True:
        e = k * (3 * k - 1) // 2 + k * m
        if e > M: break
        s = (-1) ** (k - 1); a[e] = a.get(e, 0) + s; a[e + k] = a.get(e + k, 0) - s; k += 1
    return a
def Nmn(m, n): return sum(c * p[n - e] for e, c in numr(abs(m)).items() if e <= n)
indep = all(F['f'][n] == sum((-1) ** m * Nmn(m, n) for m in range(-n, n + 1)) for n in range(1, M + 1)) and F['f'][0] == 1
res['independent_alpha_equals_rank_difference_n<=200'] = indep
cases = 3 * (N + 1)
# controls
ctrl = {}
for k in ('psi', 'chi', 'omega', 'rho'):
    ctrl[k + '_eq_P_mod2'] = 0 if mod_equal(F[k], p, 2) else 1
    ctrl[k + '_eq_TP_mod2'] = 0 if mod_equal(F[k], TP, 2) else 1
ctrl['f_eq_P_mod3'] = 0 if mod_equal(F['f'], p, 3) else 1
ctrl['phi_eq_P_mod3'] = 0 if mod_equal(F['phi'], p, 3) else 1
ctrl['f_eq_P_mod8'] = 0 if mod_equal(F['f'], p, 8) else 1
ctrl['phi_eq_P_mod4'] = 0 if mod_equal(F['phi'], p, 4) else 1
ctrl['nu_eq_P_mod2'] = 0 if mod_equal(F['nu'], p, 2) else 1
ctrl['nu_eq_T1P_mod2_(k(k+1)/2)'] = 0 if mod_equal(F['nu'], conv_sparse(tri(1, 0)), 2) else 1
ctrl['nu_eq_T3(k-1)P_mod2'] = 0 if mod_equal(F['nu'], conv_sparse([3 * k * (k - 1) // 2 + 1 for k in range(0, 60) if 3 * k * (k - 1) // 2 + 1 <= N]), 2) else 1
tot_c = len(ctrl); failed = sum(ctrl.values())
ok = all(res.values())
# first index where the controls diverge from the claim, for the record
first_div = {k: next((n for n in range(N + 1) if (F[k][n] - p[n]) % 2), None) for k in ('psi', 'chi', 'omega', 'rho')}
out = {"id": "H46", "ok": ok, "range": "n<=%d" % N, "cases": cases, "controls_failed": failed, "controls_total": tot_c,
       "seconds": round(time.time() - t0, 1), "detail": {"results": res, "first_n_where_control_differs_from_P_mod2": first_div, "control_counts": ctrl}}
print(json.dumps(out))
