# T7: structure of the splitting c(8N-1) = (r(2N) - a_f(N))/2.
# (1) check exactly the 4-dissection step: sum_n R(4n) q^n = th3(q)^3/(q;q)^2 (APSY Lemma 3.1, G_0)
# (2) product exponents of E(q) = sum_N r(2N) q^N  (is it an eta quotient?)
# (3) for primes l, test "l | a_f(N) - r(2N)" on classes (24N-1 | l) = eps
# (4) where the shadow lives: (-k^2 | l) for the prime l.
# Reads t7_data.json written by t7_verify.py.  Run: python -I t7_structure.py
import json
D = json.load(open("t7_data.json"))
c = [int(x) for x in D["c"]]; af = [int(x) for x in D["af"]]; R = [int(x) for x in D["R"]]
NMAX = len(c) - 1


def theta3(N):
    t = [0] * (N + 1); k = 0
    while k * k <= N:
        t[k * k] += 1 if k == 0 else 2; k += 1
    return t


def mul(a, b, N):
    out = [0] * (N + 1)
    for i, v in enumerate(a[:N + 1]):
        if v:
            for j in range(0, N + 1 - i):
                out[i + j] += v * b[j]
    return out


def div_euler(S, N):
    pent = []; k = 1
    while True:
        g1 = k * (3 * k - 1) // 2; g2 = k * (3 * k + 1) // 2
        if g1 > N: break
        s = -1 if k % 2 else 1
        pent.append((g1, s))
        if g2 <= N: pent.append((g2, s))
        k += 1
    out = [0] * (N + 1)
    for i in range(N + 1):
        v = S[i]
        for d, s in pent:
            if d > i: break
            v -= s * out[i - d]
        out[i] = v
    return out


M = NMAX // 4
t = theta3(M)
G0 = div_euler(div_euler(mul(t, mul(t, t, M), M), M), M)
ok1 = all(G0[n] == R[4 * n] for n in range(M + 1))
print("(1) sum R(4n)q^n == th3^3/(q;q)^2 on n <=", M, ":", ok1)

# (2) product exponents: E = prod (1-q^n)^{-b_n}; via log-derivative recursion
L = 400
E = [G0[2 * N] for N in range(L + 1)]
assert E[0] == 1
# n E_n = sum_{k=1}^n s_k E_{n-k}, s_k = sum_{d|k} d b_d
s = [0] * (L + 1)
for n in range(1, L + 1):
    s[n] = n * E[n] - sum(s[k] * E[n - k] for k in range(1, n))
b = [0] * (L + 1)
from fractions import Fraction
for n in range(1, L + 1):
    tot = s[n] - sum(d * b[d] for d in range(1, n) if n % d == 0)
    b[n] = Fraction(tot, n)
print("(2) first exponents b_n (E = prod (1-q^n)^{-b_n}), n=1..48:")
print([str(x) for x in b[1:49]])
per = None
for P in (8, 16, 24, 32, 48, 64, 96):
    if all(b[n] == b[n - P] for n in range(P + 1, L + 1)):
        per = P; break
print("    periodic exponents (eta quotient) with period:", per)

# (3) law  l | a_f(N) - r(2N)  on (24N-1 | l) = eps
def leg(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

NN = NMAX // 8
print("(3) N <=", NN, ": fraction of N with l | a_f(N)-r(2N), by sign eps=(24N-1|l)")
for l in (3, 5, 7, 11, 13, 17, 19, 23):
    row = []
    for eps in (1, -1):
        tot = div = 0
        for N in range(1, NN + 1):
            if leg(24 * N - 1, l) == eps:
                tot += 1; div += ((R[8 * N] - af[N]) % l == 0)
        row.append(f"eps={eps:+d}: {div}/{tot}")
    print(f"    l={l:2d}  (-1|l)={leg(-1, l):+d}  ", "  ".join(row))
# also f alone and r alone
for l in (7,):
    for name, seq in (("a_f(N)", lambda N: af[N]), ("r(2N)", lambda N: R[8 * N])):
        tot = div = 0
        for N in range(1, NN + 1):
            if leg(24 * N - 1, l) == 1:
                tot += 1; div += (seq(N) % l == 0)
        print(f"    l=7, {name} alone divisible on eps=+1: {div}/{tot}")

# (4) shadow support: exponents 24N-1 = -k^2 need k odd, 3 not | k; Legendre value
print("(4) (-k^2 | l) for 7 not dividing k: always", {leg(-k * k, 7) for k in range(1, 200) if k % 7})
