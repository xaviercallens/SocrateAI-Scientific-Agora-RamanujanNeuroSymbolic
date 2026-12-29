# Compare the building blocks of H161 (M = j4 + x j1, K = j7 - x j2, j6, j3) with the
# regime II hard-hexagon functions F_k(sigma) of Baxter/Andrews (as quoted by Campbell 2405.08425, eqs 2.1-2.6).
# j_r = (x^r, x^(15-r), x^15; x^15)_inf.  Everything is a power series in one variable y.
N = 120

def mul(a, b):
    c = [0]*N
    for i, ai in enumerate(a):
        if ai:
            for j in range(N - i):
                c[i+j] += ai*b[j]
    return c

def poch_factor(e):  # (1 - y^e)
    p = [0]*N; p[0] = 1
    if e < N: p[e] -= 1
    return p

def prod(exps):
    r = [0]*N; r[0] = 1
    for e in exps:
        r = mul(r, poch_factor(e))
    return r

def j(r):
    ex = []
    k = 0
    while 15*k + min(r, 15 - r) < N:
        for e in (15*k + r, 15*k + 15 - r, 15*k + 15):
            if e < N: ex.append(e)
        k += 1
    return prod(ex)

def inv(a):  # power series inverse, a[0] = 1
    b = [0]*N; b[0] = 1
    for n in range(1, N):
        b[n] = -sum(a[k]*b[n-k] for k in range(1, n+1))
    return b

def shift(a, s):
    return [0]*s + a[:N-s]

def add(a, b, sb=1):
    return [x + sb*y for x, y in zip(a, b)]

Qinv = inv(prod(range(1, N)))  # 1/(y;y)
j1, j2, j3, j4, j6, j7 = (j(r) for r in (1, 2, 3, 4, 6, 7))
M = add(j4, shift(j1, 1))
Kminus = add(j7, shift(j2, 1), -1)
Kplus = add(j7, shift(j2, 1), +1)
for name, s in [("F1(0)=M/(y)", mul(M, Qinv)), ("(j7 - y j2)/(y)", mul(Kminus, Qinv)),
                ("(j7 + y j2)/(y)", mul(Kplus, Qinv)), ("F2(0)=j6/(y)", mul(j6, Qinv)),
                ("F2(1)=y j3/(y)", shift(mul(j3, Qinv), 1))]:
    neg = [i for i, c in enumerate(s) if c < 0]
    print(f"{name:20s} first terms {s[:16]}  negative coeffs: {len(neg)} (first {neg[:5]})")
# Campbell prints F2(0) = 1 + q + 2q^2 + 3q^3 + 5q^4 + 7q^5 + 10q^6 + 14q^7 + 20q^8 + 26q^9 + 36q^10 ...
# and F2(1) = q + q^2 + 2q^3 + 2q^4 + 4q^5 + 5q^6 + 8q^7 + 10q^8 + 15q^9 + 19q^10 ...
