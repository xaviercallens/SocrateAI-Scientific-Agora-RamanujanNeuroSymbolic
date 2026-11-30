#!/usr/bin/env python3
"""H40: Frobenius congruence for k-coloured partitions (heterotic 1/eta^24 degeneracies are the case k=24).
Claim: let p_k(n) = coeff of q^n in prod_{m>=1}(1-q^m)^(-k). For a prime p dividing k and every n >= 0:
   p_k(n) = p_{k/p}(n/p) (mod p) if p | n,   p_k(n) = 0 (mod p) if p does not divide n.
Refinement: for p^a | k, p_k(n) = p_{k/p}(n/p) (mod p^a) (n/p read as 0 coefficient when p does not divide n).
Exact integers; two methods (sigma recurrence, and repeated multiplication of Euler's series). Prints one JSON line."""
import json, sys, time
t0 = time.time()
N = int(sys.argv[1]) if len(sys.argv) > 1 else 900
KMAX = 48

sig = [0] * (N + 1)
for d in range(1, N + 1):
    for m in range(d, N + 1, d):
        sig[m] += d

def pk(k):
    a = [0] * (N + 1); a[0] = 1
    for n in range(1, N + 1):
        s = 0
        for j in range(1, n + 1):
            s += sig[j] * a[n - j]
        a[n] = k * s // n
    return a

# second method: Euler pentagonal recurrence for p(n), then repeated convolution
def p_euler(M):
    p = [0] * (M + 1); p[0] = 1
    for n in range(1, M + 1):
        s = 0; k = 1
        while True:
            g1 = k * (3 * k - 1) // 2
            if g1 > n: break
            sgn = 1 if k % 2 else -1
            s += sgn * p[n - g1]
            g2 = k * (3 * k + 1) // 2
            if g2 <= n: s += sgn * p[n - g2]
            k += 1
        p[n] = s
    return p

def conv(a, b, M):
    c = [0] * (M + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(0, M + 1 - i):
                c[i + j] += x * b[j]
    return c

PK = {k: pk(k) for k in range(1, KMAX + 1)}
M2 = 260
pe = p_euler(M2)
indep = {}
cur = pe
indep[1] = pe
for k in range(2, 13):
    cur = conv(cur, pe, M2); indep[k] = cur
indep_ok = all(PK[k][:M2 + 1] == indep[k] for k in indep)

def small_primes(k):
    return [p for p in (2, 3, 5, 7, 11, 13, 17, 19, 23) if k % p == 0]

cases = 0; fails = 0; first_fail = None
for k in range(2, KMAX + 1):
    for p in small_primes(k):
        j = k // p
        for n in range(0, N + 1):
            rhs = PK[j][n // p] if n % p == 0 else 0
            cases += 1
            if (PK[k][n] - rhs) % p:
                fails += 1; first_fail = first_fail or (k, p, n)
# prime-power refinement mod p^a, p^a | k
cases2 = 0; fails2 = 0
for k in range(2, KMAX + 1):
    for p in (2, 3, 5, 7):
        a = 1
        while k % (p ** (a + 1)) == 0: a += 1
        if k % p: continue
        for n in range(0, N + 1):
            rhs = PK[k // p][n // p] if n % p == 0 else 0
            cases2 += 1
            if (PK[k][n] - rhs) % (p ** a):
                fails2 += 1
# heterotic specialisation k = 24 (sanity, named consequences)
c24 = all(PK[24][n] % 2 == 0 for n in range(N + 1) if n % 8)   # p_24(n) even unless 8|n? (2^3 | 24: mod 2 gives p_24(n)=p_12(n/2) mod 2)
# controls: perturbed statements must FAIL
def frac_fail(stmt, rng):
    bad = sum(1 for x in rng if not stmt(x)); return bad
ctrl = {}
# (1) p does not divide k (k=1 mod ...): claim p_k(n)=p_{k/p}... meaningless; use k+1 instead
ctrl['wrong_k_p2'] = frac_fail(lambda t: (PK[t[0] + 1][t[1]] - (PK[(t[0] + 1) // 2][t[1] // 2] if t[1] % 2 == 0 else 0)) % 2 == 0 if (t[0] + 1) % 2 else True,
                               [(k, n) for k in range(2, 30, 2) for n in range(60)])
# (2) mod p^2 instead of p, k = p exactly
ctrl['mod_p2'] = frac_fail(lambda t: (PK[5][t] - (PK[1][t // 5] if t % 5 == 0 else 0)) % 25 == 0, range(200))
# (3) shifted index n -> n+1
ctrl['shift_index'] = frac_fail(lambda n: (PK[24][n + 1] - (PK[12][(n + 1) // 2] if (n + 1) % 2 == 0 else 0) + 1) % 2 == 0, range(200))
# (4) wrong target j: use k/p+1
ctrl['wrong_j'] = frac_fail(lambda n: (PK[24][n] - (PK[13][n // 2] if n % 2 == 0 else 0)) % 2 == 0, range(200))
# (5) mod p^(a+1) refinement beyond valuation: k = 2 so mod 4
ctrl['mod_p_a_plus_1'] = frac_fail(lambda n: (PK[2][n] - (PK[1][n // 2] if n % 2 == 0 else 0)) % 4 == 0, range(200))
controls_total = len(ctrl)
controls_failed = sum(1 for v in ctrl.values() if v > 0)   # a control "fails" (is refuted) when it has a violation
out = {"id": "H40", "ok": fails == 0 and fails2 == 0 and indep_ok, "range": "n<=%d, k<=%d" % (N, KMAX),
       "cases": cases + cases2, "controls_failed": controls_failed, "controls_total": controls_total,
       "seconds": round(time.time() - t0, 1),
       "detail": {"fails_mod_p": fails, "fails_mod_pa": fails2, "first_fail": first_fail, "independent_method_agrees_k_le_12_n_le_260": indep_ok,
                  "control_violation_counts": ctrl}}
print(json.dumps(out))
