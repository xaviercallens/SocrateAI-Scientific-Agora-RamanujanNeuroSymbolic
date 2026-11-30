"""H27 round 2 (deep test). Exact arithmetic only.
Algorithm B (independent of experiments/h27.py, which sums q-binomials and divides polynomials):
  the three-term recurrence  u(M+2) = u(M+1) + q^(M+1) u(M)   (L0: u0=u1=1 ; L1: u0=0,u1=1)
  evaluated at a primitive d-th root of unity zeta in F_P (P prime = 1 mod d, P > 2^40).
  Nonzero value at one root  =>  Phi_d does NOT divide (exact refutation).
  Zero value in two independent primes => candidate; candidates with d<=EXACT_D are re-verified
  exactly in Z[x]/(Phi_d) with Python integers (no modular arithmetic at all).
Prints one JSON line."""
import json, time, random, sys
from sympy import isprime, factorint, cyclotomic_poly, Poly, symbols
T0 = time.time(); random.seed(27)
D = int(sys.argv[1]) if len(sys.argv) > 1 else 2500      # all d <= D
N = int(sys.argv[2]) if len(sys.argv) > 2 else 2500      # all M <= N
EXACT_D = 120; EXACT_N = 400

def prime_for(d, start):
    k = start // d + 1
    while True:
        P = k * d + 1
        if isprime(P): return P
        k += 1
def root(d, P):
    fs = list(factorint(d))
    while True:
        z = pow(random.randrange(2, P - 1), (P - 1) // d, P)
        if z != 1 or d == 1:
            if all(pow(z, d // p, P) != 1 for p in fs): return z
def zeros(d, P, z, N, v0):
    """list of M<=N with u(M)=0 mod P, u(0)=v0,u(1)=1"""
    out = []; a, b = v0, 1; zp = 1   # a=u(n), b=u(n+1), zp = z^(n+1)
    if a == 0: out.append(0)
    if b == 0: out.append(1)
    for n in range(0, N - 1):
        zp = zp * z % P
        a, b = b, (b + zp * a) % P
        if b == 0: out.append(n + 2)
    return out
def pred0(M, d): return (d == M and M % 5 in (2, 3)) or (d % 5 == 0 and (M + 1) % d == 0)
def pred1(M, d): return (d == M + 1 and M % 5 in (0, 3)) or (d % 5 == 0 and M % d == 0 and M >= 1)

res = {"L0": {}, "L1": {}}
for d in range(1, D + 1):
    P1 = prime_for(d, 1 << 40); P2 = prime_for(d, 1 << 41)
    z1 = root(d, P1); z2 = root(d, P2)
    for name, v0 in (("L0", 1), ("L1", 0)):
        s1 = set(zeros(d, P1, z1, N, v0)); s2 = set(zeros(d, P2, z2, N, v0))
        res[name][d] = sorted(s1 & s2)
        if s1 != s2: res[name][d] = ("DISAGREE", sorted(s1 ^ s2))
bad = []
for name, pr in (("L0", pred0), ("L1", pred1)):
    for d in range(1, D + 1):
        r = res[name][d]
        if isinstance(r, tuple): bad.append((name, d, "primes disagree", r[1][:3])); continue
        # restrict to M>=2 (as in H27) and, for the d-range guarantee, all M<=N
        got = {M for M in r if M >= 2}
        exp = {M for M in range(2, N + 1) if pr(M, d)}
        if got != exp: bad.append((name, d, sorted(got ^ exp)[:5]))
t_mod = time.time() - T0

# exact verification (integers only) for d <= EXACT_D, M <= EXACT_N
x = symbols("x")
def exact_zero_set(d, v0, N):
    c = [int(t) for t in Poly(cyclotomic_poly(d, x), x).all_coeffs()[::-1]]; dd = len(c) - 1
    def red(r):  # reduce a length-d cyclic vector mod Phi_d -> length dd
        r = r[:]
        for i in range(d - 1, dd - 1, -1):
            t = r[i]
            if t:
                for j in range(dd + 1): r[i - dd + j] -= t * c[j]
        return r[:dd]
    a = [0] * d; a[0] = v0; b = [0] * d; b[0] = 1
    out = []
    if not any(red(a)): out.append(0)
    if not any(red(b)): out.append(1)
    for n in range(0, N - 1):
        # u(n+2) = u(n+1) + x^(n+1) u(n); keep vectors reduced mod Phi_d to bound size
        s = (n + 1) % d
        rot = a[-s:] + a[:-s] if s else a[:]
        nb = [p + q for p, q in zip(b, rot)]
        nb = red(nb) + [0] * (d - dd)
        a, b = b, nb
        if not any(b[:dd]): out.append(n + 2)
    return out
exact_bad = []; exact_cases = 0
for d in range(1, EXACT_D + 1):
    if time.time() - T0 > 230: EXACT_D = d - 1; break
    for name, v0, pr in (("L0", 1, pred0), ("L1", 0, pred1)):
        got = {M for M in exact_zero_set(d, v0, EXACT_N) if M >= 2}
        exp = {M for M in range(2, EXACT_N + 1) if pr(M, d)}
        exact_cases += 1
        if got != exp: exact_bad.append((name, d, sorted(got ^ exp)[:5]))
# controls: perturbed predictions must mismatch
def mism(pr, name):
    for d in range(1, min(D, 300) + 1):
        r = res[name][d]; got = {M for M in r if M >= 2} if not isinstance(r, tuple) else set()
        if got != {M for M in range(2, min(N, 300) + 1) if pr(M, d)} & {M for M in range(2, min(N, 300) + 1)} and got & set(range(2, 301)) != {M for M in range(2, 301) if pr(M, d)}: return True
    return False
ctrl = [mism(lambda M, d: (d == M and M % 5 in (1, 4)) or (d % 5 == 0 and (M + 1) % d == 0), "L0"),
        mism(lambda M, d: (d == M and M % 5 in (2, 3)) or (d % 5 == 0 and M % d == 0), "L0"),
        mism(lambda M, d: (d == M and M % 5 in (2, 3)) or ((M + 1) % d == 0), "L0"),
        mism(lambda M, d: (d == M and M % 5 in (2, 3)) or (d % 5 == 0 and (M + 1) % (2 * d) == 0), "L0"),
        mism(lambda M, d: (d == M + 1 and M % 5 in (1, 2)) or (d % 5 == 0 and M % d == 0 and M >= 1), "L1"),
        mism(lambda M, d: (d == M + 1 and M % 5 in (0, 3)) or (d % 10 == 0 and M % d == 0 and M >= 1), "L1")]
# structure: first M>=2 at which each d (any residue) gives a zero
first = {d: [M for M in res["L0"][d] if M >= 2][:1] for d in range(1, 60) if not isinstance(res["L0"][d], tuple)}
print(json.dumps({"id": "H27", "round": 2, "ok": not bad and not exact_bad,
    "range": "d<=%d, 2<=M<=%d (zero test at zeta in F_P, two primes; nonzero = exact refutation); exact Z[x]/Phi_d for d<=%d, M<=%d" % (D, N, EXACT_D, EXACT_N),
    "cases": 2 * D * (N - 1), "exact_cases": exact_cases, "controls_failed": sum(ctrl), "controls_total": len(ctrl),
    "seconds": round(time.time() - T0, 1), "seconds_modular": round(t_mod, 1), "mismatches": bad[:6], "exact_mismatches": exact_bad[:6],
    "ctrl_flags": ctrl}))
