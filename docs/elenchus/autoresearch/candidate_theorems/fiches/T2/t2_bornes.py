# T2 -- quantitative forms of the sandwich, checked on all words (floating point, 50 digits; NOT certified).
# Notation: D_s(x) = sum_{k>=1} (rho_k(s) - [3|k]) x^(k^2),   U_s(x) = sum_{k>=1} (rho_k(s) - [2|k]) x^(k^2).
# c(x) = Theta''(-1) = theta_4(x) * ((sum t_n)^2 - sum t_n^2),  t_n = 2 y/(1-y)^2, y = x^(2n-1).
# Claims proved in the fiche (strong convexity, Theta'' >= c on [-1,1]):
#   (B1) Barlow words:      D_s >= rho_2 * c / 8
#   (B2) Barlow words:     -U_s >= (1 - rho_2) * c / 8
#   (B3) all words (H132):  D_s >= (rho_1/2) Theta'(-1/2) + c (rho_2 + 2 rho_1) / 8
# Checked: Barlow words of length <= 14, all words of length <= 11, x = j/20, j = 1..19.
# Also: Markov (Jagodzinski-type) disordered Barlow stackings, p = probability that the
# orientation of the step is kept (p = 1 cubic, p = 0 hexagonal), rho_k by transfer matrix.
# Run: python -I t2_bornes.py > t2_bornes.txt
import itertools
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 50
XS = [mp.mpf(j) / 20 for j in range(1, 20)]

def consts(x):
    tol = mp.mpf(10) ** -60
    th4 = mp.mpf(1); k = 1
    while x ** (k * k) > tol:
        th4 += 2 * (-1) ** k * x ** (k * k); k += 1
    S1 = S2 = mp.mpf(0); n = 1
    while True:
        y = x ** (2 * n - 1); t = 2 * y / (1 - y) ** 2
        S1 += t; S2 += t * t
        if t < tol: break
        n += 1
    c = th4 * (S1 * S1 - S2)
    # Theta(-1/2) and Theta'(-1/2)
    thh = mp.mpf(1); k = 1
    while x ** (k * k) > tol:
        thh += 2 * x ** (k * k) * (1 if k % 3 == 0 else mp.mpf(-1) / 2); k += 1
    T1 = mp.mpf(0); n = 1
    while True:
        y = x ** (2 * n - 1); t = 2 * y / (1 - y + y * y)   # 1 + 2y(-1/2) + y^2
        T1 += t
        if t < tol: break
        n += 1
    return c, thh * T1

def kmax(x):
    K = 1
    while x ** (K * K) > mp.mpf(10) ** -60: K += 1
    return K

def rho(word):
    L = len(word)
    return tuple(Fraction(sum(1 for i in range(L) if word[i] == word[(i + k) % L]), L) for k in range(L))

def D_U(r, x, K):
    L = len(r); D = mp.mpf(0); U = mp.mpf(0)
    for k in range(1, K + 1):
        rk = mp.mpf(r[k % L].numerator) / r[k % L].denominator
        w = x ** (k * k)
        D += (rk - (1 if k % 3 == 0 else 0)) * w
        U += (rk - (1 if k % 2 == 0 else 0)) * w
    return D, U

def classes(maxL, barlow):
    seen = {}
    for L in range(1, maxL + 1):
        for tail in itertools.product('ABC', repeat=L - 1):
            w = 'A' + ''.join(tail)
            if barlow and any(w[i] == w[(i + 1) % L] for i in range(L)):
                continue
            r = rho(w)
            # canonical key: rho as a function on Z (period L); store the shortest representative
            key = (L, r)
            if key not in seen:
                seen[key] = w
    # merge classes with the same rho-sequence on Z (a word and its repetitions)
    uniq = {}
    for (L, r), w in seen.items():
        # minimal period of rho
        for p in range(1, L + 1):
            if L % p == 0 and all(r[k] == r[k % p] for k in range(L)):
                break
        uniq.setdefault(tuple(r[:p]), w)
    return uniq

pre = {x: (consts(x), kmax(x)) for x in XS}

for barlow, maxL in [(True, 14), (False, 11)]:
    U_ = classes(maxL, barlow)
    print(f"{'Barlow' if barlow else 'unconstrained'} words, length <= {maxL}: {len(U_)} classes of rho-sequences")
    viol = {'D<0': 0, 'U>0': 0, 'B1': 0, 'B2': 0, 'B3': 0}
    ratio = {'B1': None, 'B2': None, 'B3': None}
    for r, w in U_.items():
        L = len(r)
        for x in XS:
            (c, thp), K = pre[x]
            D, U = D_U(r, x, K)
            r1 = mp.mpf(r[1 % L].numerator) / r[1 % L].denominator
            r2 = mp.mpf(r[2 % L].numerator) / r[2 % L].denominator
            if D < -mp.mpf(10) ** -45: viol['D<0'] += 1
            if barlow:
                if U > mp.mpf(10) ** -45: viol['U>0'] += 1
                b1 = r2 * c / 8; b2 = (1 - r2) * c / 8
                if D < b1 - mp.mpf(10) ** -45: viol['B1'] += 1
                if -U < b2 - mp.mpf(10) ** -45: viol['B2'] += 1
                if b1 > 0:
                    q = D / b1
                    if ratio['B1'] is None or q < ratio['B1'][0]: ratio['B1'] = (q, w, x)
                if b2 > 0:
                    q = -U / b2
                    if ratio['B2'] is None or q < ratio['B2'][0]: ratio['B2'] = (q, w, x)
            b3 = r1 / 2 * thp + c * (r2 + 2 * r1) / 8
            if D < b3 - mp.mpf(10) ** -45: viol['B3'] += 1
            if b3 > 0:
                q = D / b3
                if ratio['B3'] is None or q < ratio['B3'][0]: ratio['B3'] = (q, w, x)
    print("  violations:", viol)
    for kk, v in ratio.items():
        if v is not None:
            print(f"  least ratio sum / bound for {kk}: {mp.nstr(v[0], 8)} (word {v[1]}, x = {mp.nstr(v[2], 3)})")

# x -> 0 sharpness of B1, B2: D ~ rho_2 x^4 and c ~ 8 x^4
print()
for x in [mp.mpf('0.01'), mp.mpf('0.001')]:
    c, _ = consts(x)
    print(f"x = {x}: c/(8 x^4) = {mp.nstr(c / (8 * x ** 4), 10)}")

# Markov (disordered) Barlow stackings: step d_i in {+1,-1} mod 3, P(d_{i+1} = d_i) = p.
print()
print("Disordered Barlow stackings (stationary Markov chain on steps, keep-probability p)")
def rho_markov(p, K):
    p = Fraction(p); q = 1 - p
    # state: (last step d in {+1,-1}, cumulative sum mod 3); start: d uniform, sum = d
    dist = {(d, d % 3): Fraction(1, 2) for d in (1, -1)}
    out = [Fraction(1)]
    for k in range(1, K + 1):
        out.append(sum(v for (d, s), v in dist.items() if s == 0))
        nd = {}
        for (d, s), v in dist.items():
            for d2, pr in ((d, p), (-d, q)):
                key = (d2, (s + d2) % 3)
                nd[key] = nd.get(key, 0) + v * pr
        dist = nd
    return out
for p in ['0', '1/4', '1/2', '3/4', '1']:
    for xv in ['0.3', '0.6', '0.9', '0.95']:
        x = mp.mpf(xv); K = kmax(x)
        r = rho_markov(Fraction(p), K)
        D = sum((mp.mpf(r[k].numerator) / r[k].denominator - (k % 3 == 0)) * x ** (k * k) for k in range(1, K + 1))
        U = sum((mp.mpf(r[k].numerator) / r[k].denominator - (k % 2 == 0)) * x ** (k * k) for k in range(1, K + 1))
        print(f"  p = {p:>4}, x = {xv}: rho_1 = {r[1]}, rho_2 = {r[2]}, D = {mp.nstr(D, 6)}, U = {mp.nstr(U, 6)}")
