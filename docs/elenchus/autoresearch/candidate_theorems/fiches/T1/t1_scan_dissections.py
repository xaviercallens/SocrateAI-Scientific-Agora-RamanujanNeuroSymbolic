# T1 (H161), fiche: which dissection components of u^k are single infinite products?
# u = H/G = q^{-1/5} R(q).  For each (k, m) we m-dissect u^k = sum_i q^i C_i(q^m), remove the leading
# monomial of each C_i, and test whether C_i = +-x^a prod_{n>=1} (1-x^n)^{c_n} with c_n periodic in n.
# Exact integer arithmetic only.  Run: python -I t1_scan_dissections.py > t1_scan_dissections.txt
import sys

NQ = 1800          # number of q-coefficients

def mul(a, b, n):
    c = [0]*n
    for i in range(min(len(a), n)):
        ai = a[i]
        if ai:
            for k in range(min(len(b), n - i)):
                c[i+k] += ai*b[k]
    return c

def inv(a, n):     # a[0] = +-1
    b = [0]*n; b[0] = a[0]
    for m in range(1, n):
        s = 0
        for k in range(1, min(m, len(a)-1)+1):
            s += a[k]*b[m-k]
        b[m] = -s*a[0]
    return b

def prod_exps(cond, n):  # prod over e < n with cond(e) of (1 - q^e)
    r = [0]*n; r[0] = 1
    for e in range(1, n):
        if cond(e):
            for i in range(n-1, e-1, -1):
                r[i] -= r[i-e]
    return r

def exponents(f, n):
    """f[0] = +-1. Return c_1..c_{n-1} with f = f[0] prod (1-x^j)^{c_j} (mod x^n)."""
    s = f[0]
    g = [s*v for v in f[:n]]
    # L = x g'/g ; L_m = -sum_{d|m} d c_d
    dg = [i*g[i] for i in range(n)]
    L = mul(dg, inv(g, n), n)
    c = [0]*n
    for m in range(1, n):
        t = -L[m] - sum(d*c[d] for d in range(1, m) if m % d == 0)
        assert t % m == 0
        c[m] = t // m
    return c[1:]

def min_period(c, maxL):
    n = len(c)
    for L in range(1, maxL+1):
        if all(c[i] == c[i+L] for i in range(n-L)):
            return L
    return None

Ginv = prod_exps(lambda e: e % 5 in (1, 4), NQ)   # 1/G = N/(q;q) up to (q;q) ... here 1/G = (q,q^4;q^5)
Hinv = prod_exps(lambda e: e % 5 in (2, 3), NQ)
u = mul(Ginv, inv(Hinv, NQ), NQ)                    # u = H/G
ui = inv(u, NQ)
assert u[:12] == [1, -1, 1, 0, -1, 1, -1, 1, 0, -1, 2, -3], u[:12]

def power(a, k):
    if k < 0: a, k = ui, -k
    r = [1] + [0]*(NQ-1)
    for _ in range(k): r = mul(r, a, NQ)
    return r

def analyse(series, m, label):
    out = []
    for i in range(m):
        comp = series[i::m]
        lead = next((j for j, v in enumerate(comp) if v), None)
        if lead is None:
            out.append(f"  C{i}: identically 0 (to q^{NQ})"); continue
        f = comp[lead:]
        n = len(f)
        if abs(f[0]) != 1:
            out.append(f"  C{i}: leading coefficient {f[0]} (not +-1): not a unit product; first terms {f[:8]}")
            continue
        c = exponents(f, n)
        L = min_period(c, n//3)
        big = max(abs(v) for v in c)
        if L is None:
            out.append(f"  C{i}: x^{lead}*({f[0]})*prod: exponents NOT periodic (max |c_n| = {big} for n<{n}); "
                       f"c_1..c_12 = {c[:12]}")
        else:
            out.append(f"  C{i}: x^{lead}*({f[0]})*prod, exponents periodic, minimal period {L} "
                       f"(checked for n<{n}); one period: {c[:L]}")
    print(f"{label}")
    for line in out: print(line)

print("Part 1. m-dissections of u = H/G and of 1/u, m = 2..9")
for m in range(2, 10):
    analyse(u, m, f"u, m = {m}")
    analyse(ui, m, f"1/u, m = {m}")
print()
print("Part 2. 3-dissections of u^k, k = -5..5")
for k in [2, 3, 4, 5, -2, -3, -4, -5]:
    analyse(power(u, k), 3, f"u^{k}, m = 3")
print()
print("Part 3. u(q^2): 3-dissection is that of u with x -> x^2 and the classes 1, 2 swapped (shown by")
u2 = [0]*NQ
for i in range(NQ//2): u2[2*i] = u[i]
A = [u[i::3] for i in range(3)]
ok0 = u2[0::3][:NQ//6] == [A[0][j//2] if j % 2 == 0 else 0 for j in range(NQ//6)]
ok1 = u2[1::3][:NQ//6-1] == ([0] + [A[2][(j-1)//2] if j % 2 == 1 else 0 for j in range(1, NQ//6)])[:NQ//6-1]
ok2 = u2[2::3][:NQ//6-1] == [A[1][j//2] if j % 2 == 0 else 0 for j in range(NQ//6-1)]
print(f"  u(q^2) = A0(x^2) + q*(x A2(x^2)) + q^2*A1(x^2):  {ok0 and ok1 and ok2}")
