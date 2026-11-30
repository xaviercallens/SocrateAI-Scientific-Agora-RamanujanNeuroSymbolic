#!/usr/bin/env python3
"""Exact-integer checks for Appendix G (Rogers-Ramanujan and Ramanujan's congruence).

Every numerical claim of appendix_G_{fr,en}.md is recomputed here with Python integers
(no floating point, no external library). A finite agreement is evidence, not a proof:
the proofs are in the text. Run:  python3 appendix_G_checks.py
"""
import itertools, sys

N = 40          # q-order for single-variable checks ("checked to order 40")
FAILS = []

def report(name, ok):
    print(("PASS  " if ok else "FAIL  ") + name)
    if not ok:
        FAILS.append(name)

# ---------- univariate power series in q, truncated at degree M ----------
def mul(a, b, M):
    c = [0] * (M + 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                if i + j > M: break
                c[i + j] += x * y
    return c

def inv(a, M):
    assert a[0] == 1
    b = [0] * (M + 1); b[0] = 1
    for n in range(1, M + 1):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1) if k < len(a))
    return b

def poly_one_minus(e, M, sign=-1):      # 1 + sign*q^e
    a = [0] * (M + 1); a[0] = 1
    if e <= M: a[e] += sign
    return a

def poch(start, step, M, sign=-1):      # prod_{k>=0} (1 + sign q^{start+step k})
    r = [0] * (M + 1); r[0] = 1
    e = start
    while e <= M:
        r = mul(r, poly_one_minus(e, M, sign), M)
        e += step
    return r

def poch_fin(n, M):                      # (q;q)_n
    r = [0] * (M + 1); r[0] = 1
    for k in range(1, n + 1):
        r = mul(r, poly_one_minus(k, M), M)
    return r

def pad(a, M): return (a + [0] * (M + 1))[:M + 1]

def theta(f, M):                         # sum over j in Z of (-1)^j q^{f(j)}
    r = [0] * (M + 1)
    for j in range(-60, 61):
        e = f(j)
        if 0 <= e <= M: r[e] += (-1) ** j
    return r

def part_counts(M):                      # p(n), n <= M (Euler recurrence-free: via inverse)
    return inv(poch(1, 1, M), M)

# ---------- G.1 : definitions, the two identities ----------
qinf = poch(1, 1, N)
p = part_counts(N)
lhs1 = [0] * (N + 1); lhs2 = [0] * (N + 1)
n = 0
while n * n <= N:
    t = inv(poch_fin(n, N), N)
    for i, c in enumerate(t):
        if n * n + i <= N: lhs1[n * n + i] += c
        if n * n + n + i <= N: lhs2[n * n + n + i] += c
    n += 1
rhs1 = inv(mul(poch(1, 5, N), poch(4, 5, N), N), N)
rhs2 = inv(mul(poch(2, 5, N), poch(3, 5, N), N), N)
report("RR1: sum q^{n^2}/(q)_n = 1/((q;q^5)(q^4;q^5)) to order 40", lhs1 == rhs1)
report("RR2: sum q^{n^2+n}/(q)_n = 1/((q^2;q^5)(q^3;q^5)) to order 40", lhs2 == rhs2)

def partitions(n, maxpart=None):
    if maxpart is None: maxpart = n
    if n == 0:
        yield (); return
    for k in range(min(n, maxpart), 0, -1):
        for rest in partitions(n - k, k):
            yield (k,) + rest

def diff2(lam): return all(lam[i] - lam[i + 1] >= 2 for i in range(len(lam) - 1))
def res15(lam): return all(x % 5 in (1, 4) for x in lam)
def res25(lam): return all(x % 5 in (2, 3) for x in lam)
def diff2_min2(lam): return diff2(lam) and all(x >= 2 for x in lam)

A10 = sorted([l for l in partitions(10) if diff2(l)])
B10 = sorted([l for l in partitions(10) if res15(l)])
report("n=10: 6 partitions with differences>=2: " + str(A10), len(A10) == 6 and
       set(A10) == {(10,), (9, 1), (8, 2), (7, 3), (6, 4), (6, 3, 1)})
report("n=10: 6 partitions into parts = +-1 mod 5: " + str(B10), len(B10) == 6 and
       set(B10) == {(9, 1), (6, 4), (6, 1, 1, 1, 1), (4, 4, 1, 1), (4, 1, 1, 1, 1, 1, 1), (1,) * 10})
ok = True
for m in range(0, 31):
    a = sum(1 for l in partitions(m) if diff2(l)); b = sum(1 for l in partitions(m) if res15(l))
    c = sum(1 for l in partitions(m) if diff2_min2(l)); d = sum(1 for l in partitions(m) if res25(l))
    ok &= (a == b == rhs1[m] and c == d == rhs2[m])
report("brute-force partition counts agree with both identities for n<=30 (Schur/MacMahon form)", ok)
n15 = (sum(1 for l in partitions(15) if diff2(l)), sum(1 for l in partitions(15) if res15(l)))
report("n=15: both counts equal %s (Exercise G.1)" % (n15,), n15[0] == n15[1] == 14)

# differences>=2 with n parts <-> partitions in at most n parts shifted by n^2
ok = True
for n_ in range(0, 7):
    for m in range(0, 31):
        a = sum(1 for l in partitions(m) if diff2(l) and len(l) == n_)
        gf = [0] * (N + 1)
        t = inv(poch_fin(n_, N), N)
        ok &= (a == (t[m - n_ * n_] if m >= n_ * n_ else 0))
report("parts count n: #(diff>=2, n parts) = [q^{m-n^2}] 1/(q)_n, n<=6, m<=30", ok)

# ---------- G.2 : Euler identities, Durfee rectangles, Jacobi triple product ----------
# Durfee rectangle: sum_n Q^{n(n+k)}/((Q)_n (Q)_{n+k}) = 1/(Q)_oo, k=0..5
inf = inv(poch(1, 1, N), N)
ok = True
for k in range(0, 6):
    s = [0] * (N + 1)
    n_ = 0
    while n_ * (n_ + k) <= N:
        t = mul(inv(poch_fin(n_, N), N), inv(poch_fin(n_ + k, N), N), N)
        for i, c in enumerate(t):
            if n_ * (n_ + k) + i <= N: s[n_ * (n_ + k) + i] += c
        n_ += 1
    ok &= (s == inf)
report("Durfee rectangle identity, k=0..5, to order 40", ok)

# Jacobi triple product at (Q,w) = (q^5,q^3), (q^3,q), (q^5,q^2), (q^5,q^4)
def jtp(Q, w, M):
    th = theta(lambda j: Q * j * (j - 1) // 2 + w * j, M)
    pr = mul(mul(poch(w, Q, M), poch(Q - w, Q, M), M), poch(Q, Q, M), M)
    return th == pr
report("JTP (Q,w)=(q^5,q^3): sum (-1)^j q^{j(5j+1)/2} = (q^2;q^5)(q^3;q^5)(q^5;q^5)", jtp(5, 3, N))
report("JTP (Q,w)=(q^5,q^2): sum (-1)^j q^{j(5j-1)/2} = same product (j -> -j)", jtp(5, 2, N))
report("JTP (Q,w)=(q^5,q^4): sum (-1)^j q^{j(5j+3)/2} = (q;q^5)(q^4;q^5)(q^5;q^5)", jtp(5, 4, N))
report("JTP (Q,w)=(q^3,q): Euler pentagonal sum (-1)^j q^{j(3j-1)/2} = (q;q)_oo", jtp(3, 1, N))
penta = theta(lambda j: j * (3 * j - 1) // 2, N)
report("Euler pentagonal number theorem, direct comparison to order 40", penta == qinf)

# the series in the proof: sum_j (-1)^j q^{j(5j+1)/2} equals sum_{m>=0} (-1)^m q^{m(5m+1)/2}(1-q^{4m+2})
a = [0] * (N + 1)
for m in range(0, 20):
    for e, s in ((m * (5 * m + 1) // 2, 1), (m * (5 * m + 1) // 2 + 4 * m + 2, -1)):
        if e <= N: a[e] += (-1) ** m * s
report("reindexing j=-(m+1): sum_{m>=0}(-1)^m q^{m(5m+1)/2}(1-q^{4m+2}) = sum_{j in Z}(-1)^j q^{j(5j+1)/2}",
       a == theta(lambda j: j * (5 * j + 1) // 2, N))
b = [0] * (N + 1)
for m in range(0, 20):
    for e, s in ((m * (5 * m + 3) // 2, 1), (m * (5 * m + 3) // 2 + 2 * m + 1, -1)):
        if e <= N: b[e] += (-1) ** m * s
report("reindexing j=-(m+1): sum_{m>=0}(-1)^m q^{m(5m+3)/2}(1-q^{2m+1}) = sum_{j in Z}(-1)^j q^{j(5j+3)/2}",
       b == theta(lambda j: j * (5 * j + 3) // 2, N))
report("(q)_oo * sum q^{n^2}/(q)_n = sum_j (-1)^j q^{j(5j+1)/2}, order 40",
       mul(qinf, lhs1, N) == theta(lambda j: j * (5 * j + 1) // 2, N))
report("(q)_oo * sum q^{n^2+n}/(q)_n = sum_j (-1)^j q^{j(5j+3)/2}, order 40",
       mul(qinf, lhs2, N) == theta(lambda j: j * (5 * j + 3) // 2, N))

# ---------- bivariate checks (x, q): the functional-equation proof ----------
X, Q = 10, 40
def Z(): return [[0] * (Q + 1) for _ in range(X + 1)]
def bmul(A, B):
    C = Z()
    for i in range(X + 1):
        for j in range(Q + 1):
            a = A[i][j]
            if a:
                for k in range(X + 1 - i):
                    Bk = B[k]
                    for l in range(Q + 1 - j):
                        if Bk[l]: C[i + k][j + l] += a * Bk[l]
    return C
def badd(A, B, s=1): return [[A[i][j] + s * B[i][j] for j in range(Q + 1)] for i in range(X + 1)]
def mono(c, i, j):
    A = Z()
    if i <= X and 0 <= j <= Q: A[i][j] = c
    return A
def geom(i, j):                          # 1/(1 - x^i q^j)
    A = Z(); a = b = 0
    while a <= X and b <= Q:
        A[a][b] = 1; a += i; b += j
    return A
def bone(): return mono(1, 0, 0)
def inv_xpoch(n):                        # 1/(x q^n; q)_oo
    R = bone(); m = n
    while m <= Q:
        R = bmul(R, geom(1, m)); m += 1
    return R
def inv_qfin(n):                         # 1/(q;q)_n
    R = bone()
    for k in range(1, n + 1): R = bmul(R, geom(0, k))
    return R
def sub(A, s):                           # x -> x q^s
    C = Z()
    for i in range(X + 1):
        for j in range(Q + 1):
            if A[i][j] and j + s * i <= Q: C[i][j + s * i] += A[i][j]
    return C
def H(i):
    S = Z()
    for n in range(0, 10):
        if 2 * n > X: break
        c = bmul(inv_qfin(n), inv_xpoch(n)); e = n * (5 * n + 1) // 2
        t = badd(mono(1, 0, e - i * n), mono(1, i, e + i * n), -1)
        S = badd(S, bmul(c, bmul(t, mono((-1) ** n, 2 * n, 0))))
    return S
def P(m):
    return bmul(bmul(inv_qfin(m), inv_xpoch(m + 1)), mono((-1) ** m, 2 * m, m * (5 * m + 1) // 2))
Gx = Z()
for n in range(0, 7):
    if n * n <= Q: Gx = badd(Gx, bmul(mono(1, n, n * n), inv_qfin(n)))
H1, H2 = H(1), H(2)
A_ = Z(); B_ = Z()
for m in range(0, 6):
    if 2 * m > X: break
    A_ = badd(A_, bmul(P(m), badd(bone(), mono(1, 2, 4 * m + 2), -1)))
    B_ = badd(B_, bmul(P(m), badd(mono(1, 0, m), mono(1, 1, 3 * m + 1), -1)))
zero = Z()
report("G(x) = G(xq) + xq G(xq^2)  (x-degree<=10, q-degree<=40)",
       badd(badd(Gx, sub(Gx, 1), -1), bmul(mono(1, 1, 1), sub(Gx, 2)), -1) == zero)
report("H_1(x) = H_2(xq)", badd(H1, sub(H2, 1), -1) == zero)
report("H_2(x) - H_1(x) = x H_1(xq)", badd(badd(H2, H1, -1), bmul(mono(1, 1, 0), sub(H1, 1)), -1) == zero)
report("H_1 = A := sum P_m (1 - x^2 q^{4m+2})", badd(H1, A_, -1) == zero)
report("H_1(xq) = B := sum P_m (q^m - x q^{3m+1})", badd(sub(H1, 1), B_, -1) == zero)
report("A(x) = G(x) (the key identity), x<=10, q<=40", badd(A_, Gx, -1) == zero)
report("B(x) = G(xq)", badd(B_, sub(Gx, 1), -1) == zero)
# x = 1 evaluation: A(1) (q)_oo is the theta series (already checked above): check A(1) numerically
def ev1(M):   # evaluate sum_m P_m(1)(1-q^{4m+2}) as a q-series to order N
    s = [0] * (N + 1)
    for m in range(0, 8):
        f = mul(inv(poch_fin(m, N), N), inv(poch(m + 1, 1, N), N), N)
        f = mul(f, pad([1] + [0] * (4 * m + 1) + [-1], N), N) if 4 * m + 2 <= N else f
        sh = m * (5 * m + 1) // 2
        for i, c in enumerate(f):
            if i + sh <= N: s[i + sh] += (-1) ** m * c
    return s
report("A(1) = G(1) as q-series, order 40 (evaluation x=1)", ev1(N) == lhs1)

# Euler: prod (1 + t Q^k) = sum Q^{m(m-1)/2} t^m /(Q)_m  (t -> x, Q -> q), bivariate
Pr = bone()
for k in range(0, Q + 1): Pr = bmul(Pr, badd(bone(), mono(1, 1, k)))
Su = Z()
for m in range(0, X + 1):
    Su = badd(Su, bmul(mono(1, m, m * (m - 1) // 2), inv_qfin(m)))
report("Euler: prod_{k>=0}(1+xq^k) = sum x^m q^{m(m-1)/2}/(q)_m", badd(Pr, Su, -1) == zero)

# ---------- G.3 : Ramanujan's congruence ----------
M = 120
pp = part_counts(M)
report("p(4),p(9),p(14),p(19),p(24),p(29) = 5,30,135,490,1575,4565",
       [pp[k] for k in (4, 9, 14, 19, 24, 29)] == [5, 30, 135, 490, 1575, 4565])
report("p(5n+4) = 0 mod 5 for 5n+4 <= 119", all(pp[5 * n + 4] % 5 == 0 for n in range(0, 24)))
report("first values p(0..12) = 1,1,2,3,5,7,11,15,22,30,42,56,77",
       pp[:13] == [1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77])
# pentagonal recurrence p(n) = sum_{k>=1} (-1)^{k+1}(p(n-k(3k-1)/2) + p(n-k(3k+1)/2))
ok = True
for n_ in range(1, M + 1):
    s = 0; k = 1
    while k * (3 * k - 1) // 2 <= n_:
        for e in (k * (3 * k - 1) // 2, k * (3 * k + 1) // 2):
            if e <= n_: s += (-1) ** (k + 1) * pp[n_ - e]
        k += 1
    ok &= (s == pp[n_])
report("Euler recurrence for p(n), n<=120 (Exercise G.5.3)", ok)
hand = [1, 1]
for n_ in range(2, 15):
    s = 0
    for k in range(1, 6):
        for e in (k * (3 * k - 1) // 2, k * (3 * k + 1) // 2):
            if e <= n_: s += (-1) ** (k + 1) * hand[n_ - e]
    hand.append(s)
report("recurrence gives p(9)=30 and p(14)=135", hand[9] == 30 and hand[14] == 135)

# (q)_oo^5 = (q^5;q^5)_oo mod 5, and the cube / fourth power
M2 = 150
q5 = [1] + [0] * M2
for k in range(1, M2 + 1):
    q5 = mul(q5, poch_fin(1, M2) if False else poly_one_minus(k, M2), M2)
pw = [1] + [0] * M2
for _ in range(5): pw = mul(pw, q5, M2)
q5q5 = [1] + [0] * M2
for k in range(5, M2 + 1, 5): q5q5 = mul(q5q5, poly_one_minus(k, M2), M2)
report("(q)_oo^5 = (q^5;q^5)_oo mod 5, order 150", all((x - y) % 5 == 0 for x, y in zip(pw, q5q5)))
cube = [0] * (M2 + 1)
for k in range(0, 40):
    e = k * (k + 1) // 2
    if e <= M2: cube[e] += (-1) ** k * (2 * k + 1)
c3 = mul(mul(q5, q5, M2), q5, M2)
report("Jacobi: (q)_oo^3 = sum (-1)^k (2k+1) q^{k(k+1)/2}, order 150", c3 == cube)
q4 = mul(q5, c3, M2)
b = [0] + q4[:M2]                          # q (q)_oo^4
report("q (q)_oo^4: coefficients of q^{5m} divisible by 5 (m<=30)", all(b[5 * m] % 5 == 0 for m in range(0, 31)))
report("first coefficients of (q)_oo^4: 1,-4,2,8,-5,-4,-10,8,9,0,14",
       q4[:11] == [1, -4, 2, 8, -5, -4, -10, 8, 9, 0, 14])
# the residue argument: 24 N = 20 + u^2 + 3 v^2, u = 6j-1, v = 2k+1 ; 5 | N  =>  5 | v
ok = True
for j in range(-50, 51):
    for k in range(0, 60):
        Nn = 1 + j * (3 * j - 1) // 2 + k * (k + 1) // 2
        u, v = 6 * j - 1, 2 * k + 1
        ok &= (24 * Nn == 20 + u * u + 3 * v * v)
        if Nn % 5 == 0: ok &= (v % 5 == 0)
report("24N = 20 + (6j-1)^2 + 3(2k+1)^2 and 5 | N implies 5 | 2k+1 (|j|<=50, k<60)", ok)
report("squares mod 5 are {0,1,4}; u^2 = 2 v^2 mod 5 only for u=v=0 mod 5",
       {x * x % 5 for x in range(5)} == {0, 1, 4} and
       [(u, v) for u in range(5) for v in range(5) if (u * u - 2 * v * v) % 5 == 0] == [(0, 0)])
# exercise: mod 7
c6 = mul(c3, c3, M2)
c6s = [0, 0] + c6[:M2 - 1]                  # q^2 (q)_oo^6
report("q^2 (q)_oo^6: coefficients of q^{7m} divisible by 49 (m<=20)", all(c6s[7 * m] % 49 == 0 for m in range(0, 21)))
report("p(7n+5) = 0 mod 7 and p(11n+6) = 0 mod 11 (n up to the table)",
       all(pp[7 * n + 5] % 7 == 0 for n in range(0, 16)) and all(pp[11 * n + 6] % 11 == 0 for n in range(0, 10)))
report("p(5n+4)/5 for n=0..3 = 1,6,27,98", [pp[5 * n + 4] // 5 for n in range(4)] == [1, 6, 27, 98])


report("p(5)=7, p(12)=77, p(6)=11, p(17)=297 (mod 7 and mod 11 cells)", [pp[5],pp[12],pp[6],pp[17]]==[7,77,11,297])
report("p(5n+4)/5 for n=4,5 = 315, 913", [pp[24]//5, pp[29]//5] == [315, 913])
def crank(l):
    w = sum(1 for x in l if x == 1)
    if w == 0: return l[0]
    return sum(1 for x in l if x > w) - w
ok = True
for n_, mod in ((4, 5), (9, 5), (14, 5), (5, 7), (12, 7), (6, 11), (17, 11)):
    cnt = [0] * mod
    for l in partitions(n_): cnt[crank(l) % mod] += 1
    ok &= (len(set(cnt)) == 1 and cnt[0] == pp[n_] // mod)
report("Andrews-Garvan crank: equal residue classes for n=4,9,14 (mod 5), 5,12 (mod 7), 6,17 (mod 11)", ok)

# ---------- remark: Schur/Andrews finite identity (stated, not proved) ----------
def gauss(n, k, M):
    if k < 0 or k > n or n < 0: return [0] * (M + 1)
    num = [1] + [0] * M
    for i in range(1, n + 1): num = mul(num, poly_one_minus(i, M), M)
    den = [1] + [0] * M
    for i in range(1, k + 1): den = mul(den, poly_one_minus(i, M), M)
    for i in range(1, n - k + 1): den = mul(den, poly_one_minus(i, M), M)
    # exact polynomial division by series inverse (result is a polynomial)
    return mul(num, inv(den, M), M)
Mf = 90
ok = True
for N_ in range(0, 13):
    L = [0] * (Mf + 1)
    for n_ in range(0, N_ + 1):
        g = gauss(N_ - n_, n_, Mf)
        for i, c in enumerate(g):
            if n_ * n_ + i <= Mf: L[n_ * n_ + i] += c
    R = [0] * (Mf + 1)
    for j in range(-12, 13):
        top = (N_ - 5 * j)
        if top < 0: continue
        g = gauss(N_, top // 2, Mf)
        e = j * (5 * j + 1) // 2
        for i, c in enumerate(g):
            if 0 <= e + i <= Mf: R[e + i] += (-1) ** j * c
    ok &= (L == R)
report("Schur-Andrews finite identity sum q^{n^2}[N-n,n] = sum (-1)^j q^{j(5j+1)/2}[N, floor((N-5j)/2)], N<=12",
       ok)

print("\n%d failure(s)" % len(FAILS))
sys.exit(1 if FAILS else 0)
