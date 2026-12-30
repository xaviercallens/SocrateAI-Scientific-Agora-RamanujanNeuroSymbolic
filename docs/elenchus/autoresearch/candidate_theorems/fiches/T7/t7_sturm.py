# T7: numbers for the Waldherr/Sturm route.
# (a) where the non-holomorphic part of H_2(6 tau) lives (Waldherr Lemma 4.3: exponents -k^2,
#     k = 1 mod 3), seen on omega's indexing 3n+2 = -k^2: which n mod 8, which Legendre sign.
# (b) Waldherr's own numbers (l = 5): index of Gamma_0(86400), weight 144 + 1/2, bound -> 832320.
# (c) the same recipe with 5 replaced by 7 (ANALOGY, cusp analysis NOT redone here):
#     N = 86400*49/25, cusp form eta(168 tau)^336 Delta(tau)^2, conditions of Ono Thm 1.64.
# Run: python -I t7_sturm.py
from fractions import Fraction
from math import gcd


def primes(n):
    out, d = [], 2
    while d * d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: out.append(n)
    return out


def index_gamma0(N):
    r = Fraction(N)
    for p in primes(N): r *= Fraction(p + 1, p)
    return int(r)


def leg(a, p):
    a %= p
    if a == 0: return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


print("(a) shadow support: 3n+2 = -k^2, k = 1 mod 3")
cls = {}
for k in range(1, 3000):
    if k % 3 != 1: continue
    m = -k * k
    if (m - 2) % 3: continue
    n8 = ((m - 2) // 3) % 8
    cls.setdefault(n8, set()).add(k % 2)
print("    n mod 8 reached by the shadow:", {r: sorted(v) for r, v in sorted(cls.items())},
      "(values: parities of k)")
for l in (5, 7, 11, 13):
    print(f"    l={l}: Legendre sign of 3n+2=-k^2 (l not | k):", {leg(-k * k, l) for k in range(1, 200) if k % l})

def eta_conditions(N, rs):
    w = sum(rs.values()) // 2
    c1 = sum(d * r for d, r in rs.items()) % 24 == 0
    c2 = sum((N // d) * r for d, r in rs.items()) % 24 == 0
    s = 1
    for d, r in rs.items(): s *= d ** r
    sq = int(round(s ** 0.5)) if s < 10**300 else None
    # square test without floats
    prod_exp = {}
    for d, r in rs.items():
        for p in primes(d):
            e = 0; dd = d
            while dd % p == 0: dd //= p; e += 1
            prod_exp[p] = prod_exp.get(p, 0) + e * r
    trivial_char = all(v % 2 == 0 for v in prod_exp.values()) and w % 2 == 0
    order_inf = Fraction(sum(d * r for d, r in rs.items()), 24)
    return {"weight": w, "sum d r_d = 0 mod 24": c1, "sum (N/d) r_d = 0 mod 24": c2,
            "character trivial": trivial_char, "order at infinity": str(order_inf)}

print("(b) Waldherr, l = 5")
N5 = 86400; I5 = index_gamma0(N5); k5 = Fraction(144) + Fraction(1, 2)
B5 = k5 / 12 * I5
print("    N =", N5, "=", primes(N5), " index =", I5, " weight =", k5, " bound on exponent 3n+2:", B5,
      " -> n <=", (B5 - 2) / 3, " (Waldherr Prop. 4.9 states 832320)")
print("    eta(120t)^240 Delta^2 on Gamma_0(86400):", eta_conditions(N5, {120: 240, 1: 48}))

print("(c) analogue for l = 7 (recipe by analogy, cusp lemma not redone)")
N7 = 86400 * 49 // 25; I7 = index_gamma0(N7); k7 = Fraction(192) + Fraction(1, 2)
B7 = k7 / 12 * I7
print("    N =", N7, "=", primes(N7), " index =", I7, " weight =", k7, " bound on exponent 3n+2:", B7,
      " -> n <=", (B7 - 2) // 3)
print("    eta(168t)^336 Delta^2 on Gamma_0(%d):" % N7, eta_conditions(N7, {168: 336, 1: 48}))
print("(d) level-2 route (t7_wang.py): X(tau) = q^2 W(q^3) = sum w(b) q^{3b+2}, on Gamma_0(144);")
Nd = 144 * 4 * 49   # sieve s = 7 mod 8 by characters mod 8 (level 576), remove 7 | s (x 49)
Id = index_gamma0(Nd)
print("    sieved level N =", Nd, " index =", Id, " Sturm bound on s=3b+2 for weight k+1/2: (k+1/2)/12*index =",
      Id // 12, "* (k+1/2)")
smax = 3 * 2_100_000 + 2
print("    our check reaches s =", smax, "-> covers any multiplier weight k <=", int(Fraction(smax, Id // 12) - Fraction(1, 2)))
print("    number of cusps of Gamma_0(N7):", sum(
    __import__('math').gcd(d, N7 // d) and sum(1 for x in range(1, gcd(d, N7 // d) + 1) if gcd(x, gcd(d, N7 // d)) == 1)
    for d in range(1, N7 + 1) if N7 % d == 0))
