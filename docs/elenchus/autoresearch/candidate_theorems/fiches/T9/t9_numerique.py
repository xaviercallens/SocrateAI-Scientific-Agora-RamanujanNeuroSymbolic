#!/usr/bin/env python3
"""T9 (H42) -- verification exacte (entiers Python) et confrontation au developpement a deux termes.

Usage : python -I t9_numerique.py [NMAX=5000] [MWIN=150]
 1. Controle des formules de D(m,n) par enumeration brute des partages, n <= 30 (rang de Dyson,
    crank d'Andrews--Garvan).
 2. Pour 0 <= m <= 72 et 1 <= n <= NMAX : D(m,n) = M(m,n) - N(m,n) exact ; verifie
      (A) D(0,n) <= 0 pour 1 <= n <= NMAX,
      (B) D(m,n) <= 0 pour 7 <= m, m^2 <= n <= NMAX ;
    calcule T(m) = dernier n <= NMAX avec D(m,n) > 0 et le nombre de changements de signe de
    n -> D(m,n) sur [m, NMAX].
 3. Compare D/(p(n) beta^2) a S(x) et a S(x) + beta S1(x) (beta = pi/sqrt(6n), x = beta m).
 4. Compare T(m) a la prediction au second ordre n*(m) (racine de S + beta S1 = 0) et a L m^2 + c1 m.
 5. Fenetre etendue (optionnelle) : 73 <= m <= MWIN, n dans [0.85 m^2, 1.10 m^2] seulement
    (n <= 1.1*MWIN^2), pour T(m) au-dela de 5000.
"""
import sys, math, time
from fractions import Fraction
t0 = time.time()
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5000
MWIN = int(sys.argv[2]) if len(sys.argv) > 2 else 150
NBIG = max(NMAX, int(1.10 * MWIN * MWIN) + 2)

def partitions_p(N):
    p = [0] * (N + 1); p[0] = 1
    for n in range(1, N + 1):
        s = 0; j = 1
        while True:
            g1 = j * (3 * j - 1) // 2
            if g1 > n: break
            sg = 1 if j % 2 else -1
            s += sg * p[n - g1]
            g2 = j * (3 * j + 1) // 2
            if g2 <= n: s += sg * p[n - g2]
            j += 1
        p[n] = s
    return p
p = partitions_p(NBIG)

def dnum(m, N):
    """coefficients creux du numerateur de sum_n D(m,n) q^n * (q)_inf, m >= 0."""
    d = {}
    j = 1
    while True:
        a1 = j * m + j * (j - 1) // 2
        if a1 > N: break
        s = 1 if j % 2 else -1
        a3 = j * m + j * (3 * j - 1) // 2
        for e, c in ((a1, s), (a1 + j, -s), (a3, -s), (a3 + j, s)):
            if e <= N: d[e] = d.get(e, 0) + c
        j += 1
    return [(e, c) for e, c in d.items() if c]

def D(m, n, num):
    return sum(c * p[n - e] for e, c in num if e <= n)

# ---- 1. enumeration brute
def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for f in range(min(n, mx), 0, -1):
        for r in parts(n - f, f): yield (f,) + r
def crank(l):
    w = l.count(1)
    if w == 0: return l[0]
    return sum(1 for y in l if y > w) - w
bf_ok = True
for n in range(2, 31):
    R = {}; C = {}
    for l in parts(n):
        R[l[0] - len(l)] = R.get(l[0] - len(l), 0) + 1
        c = crank(l); C[c] = C.get(c, 0) + 1
    for m in range(0, n + 1):
        if C.get(m, 0) - R.get(m, 0) != D(m, n, dnum(m, n)): bf_ok = False
print("1. formules de D controlees par enumeration brute, 2 <= n <= 30, 0 <= m <= n :", bf_ok)

# ---- 2. verification exacte
viol_A = []; viol_B = []; T = {}; signchanges = {}; cases = 0
for m in range(0, 73):
    num = dnum(m, NMAX); last = 0; prev = None; sc = 0
    for n in range(max(1, m), NMAX + 1):
        d = D(m, n, num)
        if m == 0 and n >= 1:
            cases += 1
            if d > 0: viol_A.append(n)
        if m >= 7 and n >= m * m:
            cases += 1
            if d > 0: viol_B.append((m, n))
        if d > 0: last = n
        sg = (d > 0) - (d < 0)
        if sg != 0:
            if prev is not None and sg != prev: sc += 1
            prev = sg
    T[m] = last; signchanges[m] = sc
print(f"2. cas (m,n) testes : {cases} ; violations (A) : {viol_A} ; violations (B) : {viol_B}")
print("   T(m), m = 0..20 :", [T[m] for m in range(21)])
print("   T(m) >= m^2 pour m in 1..72 :", [m for m in range(1, 73) if T[m] >= m * m])
print("   nombre de changements de signe de n -> D(m,n) sur [m, NMAX] (m = 1..72) :",
      sorted(set(signchanges[m] for m in range(1, 73))))
print("   m avec plus d'un changement de signe :", [m for m in range(1, 73) if signchanges[m] > 1][:30])

# ---- 3. comparaison au developpement
def S(x):
    u = math.exp(-x); return u * (u * u - 4 * u + 1) / (1 + u) ** 4
def S1(x):
    u = math.exp(-x); pi2 = math.pi ** 2
    P = (3*u**4*x**2 + 24*u**4*x + 2*pi2*u**4 + 30*u**4 - 78*u**3*x**2 - 240*u**3*x - 52*pi2*u**3
         - 60*u**3 + 198*u**2*x**2 - 180*u**2 + 132*pi2*u**2 - 78*u*x**2 + 240*u*x - 52*pi2*u
         - 60*u + 3*x**2 - 24*x + 2*pi2 + 30)
    return -u * P / (2 * pi2 * (1 + u) ** 6)
def ratio(m, n):
    num = dnum(m, n)
    return float(Fraction(D(m, n, num), p[n]))
print("3. D/(p beta^2) contre S et S + beta S1 (x = beta m fixe ~ 1.0 et ~ x0) :")
print("   n      m     x       exact        S         S+bS1     err0*1/b^1   err1/b^2")
for n in (500, 1000, 2000, 4000, 5000, 8000, 16000):
    if n > NBIG: continue
    beta = math.pi / math.sqrt(6 * n)
    for xt in (1.0, 1.3169578969):
        m = round(xt / beta); x = beta * m
        e = ratio(m, n) / beta ** 2
        s0 = S(x); s1 = s0 + beta * S1(x)
        print(f"   {n:5d} {m:5d} {x:7.4f} {e: .6e} {s0: .6e} {s1: .6e} {(e-s0)/beta: .4f} {(e-s1)/beta**2: .4f}")

# ---- 4. seuil : prediction au second ordre
x0 = math.log(2 + math.sqrt(3)); L = math.pi ** 2 / (6 * x0 ** 2)
c1 = (3 * x0 ** 2 - 12 * math.sqrt(3) * x0 + 2 * math.pi ** 2) / (3 * math.sqrt(3) * x0 ** 2)
def nstar(m):
    """racine reelle n de S(x) + beta S1(x) = 0, beta = pi/sqrt(6n), x = beta m (bissection)."""
    f = lambda n: S(math.pi * m / math.sqrt(6 * n)) + math.pi / math.sqrt(6 * n) * S1(math.pi * m / math.sqrt(6 * n))
    lo, hi = 0.5 * m * m, 1.5 * m * m
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(mid) > 0: lo = mid
        else: hi = mid
    return lo
print(f"4. L = {L:.9f}, c1 = {c1:.9f}")
print("   m   T(m)  T/m^2    n*_2(m)  L m^2+c1 m   T - n*_2   T - (L m^2 + c1 m)")
# fenetre etendue
for m in range(73, MWIN + 1):
    num = dnum(m, NBIG); last = 0
    lo = int(0.85 * m * m); hi = min(NBIG, int(1.10 * m * m))
    for n in range(lo, hi + 1):
        if D(m, n, num) > 0: last = n
    assert last < hi, m
    T[m] = last
for m in list(range(7, 73, 5)) + [72] + list(range(80, MWIN + 1, 10)):
    ns = nstar(m); lin = L * m * m + c1 * m
    print(f"   {m:3d} {T[m]:6d} {T[m]/m/m:.5f} {ns:9.2f} {lin:10.2f} {T[m]-ns:9.2f} {T[m]-lin:9.2f}")
res = [T[m] - (L * m * m + c1 * m) for m in range(20, MWIN + 1)]
print(f"   residu T - (L m^2 + c1 m), 20 <= m <= {MWIN} : min {min(res):.2f}, max {max(res):.2f}")
res2 = [T[m] - nstar(m) for m in range(20, MWIN + 1)]
print(f"   residu T - n*_2(m),        20 <= m <= {MWIN} : min {min(res2):.2f}, max {max(res2):.2f}")
print(f"   (fenetre etendue 73 <= m <= {MWIN} : n dans [0.85 m^2, 1.10 m^2] seulement ; le dernier n > 0 y est T(m)"
      " sous l'hypothese qu'il n'y a pas de retour de signe hors fenetre)")
print(f"duree {time.time()-t0:.1f} s")
