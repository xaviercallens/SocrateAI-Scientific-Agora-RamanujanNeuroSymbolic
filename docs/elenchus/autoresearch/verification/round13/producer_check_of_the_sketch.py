# Independent check (plain integers) of the identities the round-13 reader's proof sketch rests on.
N = 1200
def mul(a, b):
    out = [0]*N
    for i, x in enumerate(a):
        if x:
            for j in range(N - i):
                if b[j]: out[i+j] += x*b[j]
    return out
def inv(a):
    assert a[0] in (1, -1)
    out = [0]*N; out[0] = a[0]
    for n in range(1, N):
        s = sum(a[k]*out[n-k] for k in range(1, n+1) if a[k])
        out[n] = -s*a[0]
    return out
def poch(r, P):  # (x^r; x^P)_inf
    s = [0]*N; s[0] = 1
    k = r
    while k < N:
        new = s[:]
        for i in range(N-k): new[i+k] -= s[i]
        s = new; k += P
    return s
def sh(a, e, c=1): return [0]*e + [c*x for x in a[:N-e]]
def add(*xs): return [sum(t) for t in zip(*xs)]
B = {r: poch(r, 15) for r in range(1, 16)}
def prod(*rs):
    out = [1] + [0]*(N-1)
    for r in rs: out = mul(out, B[r])
    return out
j = {r: prod(r, 15 - r, 15) for r in range(1, 8)}
E1 = poch(1, 1)
res = {}
# u from q-series, 3-dissection of numerator and denominator thetas
M = 3*N
def pochq(r, P):
    s = [0]*M; s[0] = 1; k = r
    while k < M:
        new = s[:]
        for i in range(M-k): new[i+k] -= s[i]
        s = new; k += P
    return s
def mulq(a, b):
    out = [0]*M
    for i, x in enumerate(a):
        if x:
            for jj in range(M - i):
                if b[jj]: out[i+jj] += x*b[jj]
    return out
Nq = mulq(mulq(pochq(1, 5), pochq(4, 5)), pochq(5, 5))
Dq = mulq(mulq(pochq(2, 5), pochq(3, 5)), pochq(5, 5))
N0, N1 = j[6], [-(a+b) for a, b in zip(j[4], sh(j[1], 1))]
D0, D2 = [a-b for a, b in zip(j[7], sh(j[2], 1))], [-a for a in j[3]]
res["N = N0 + q N1, no q^2 part"] = Nq[0::3] == N0 and Nq[1::3] == N1 and not any(Nq[2::3])
res["D = D0 + q^2 D2, no q part"] = Dq[0::3] == D0 and Dq[2::3] == D2 and not any(Dq[1::3])
res["N0 D0 - x N1 D2 = (x;x)^2"] = add(mul(N0, D0), sh(mul(N1, D2), 1, -1)) == mul(E1, E1)
Da = prod(1, 4, 5, 5, 6, 9, 10, 10, 11, 14); Db = prod(2, 3, 5, 5, 7, 8, 10, 10, 12, 13)
lhs = add(mul(mul(D0, D0), D0), sh(mul(mul(D2, D2), D2), 2))
res["D0^3 + x^2 D2^3 = (x;x)^2 Da [15] / ([2][3]^2[7][8][12]^2[13])"] = mul(lhs, prod(2, 3, 3, 7, 8, 12, 12, 13)) == mul(mul(E1, E1), mul(Da, B[15]))
lhs = add(mul(mul(N0, N0), N0), sh(mul(mul(N1, N1), N1), 1))
res["N0^3 + x N1^3 = (x;x)^2 Db [15] / ([1][4][6]^2[9]^2[11][14])"] = mul(lhs, prod(1, 4, 6, 6, 9, 9, 11, 14)) == mul(mul(E1, E1), mul(Db, B[15]))
J = lambda *rs: (lambda o: o)(__import__('functools').reduce(mul, [j[r] for r in rs]))
res["W1 j2 j4 j6 - j1 j6 j7 = x j1 j3 j4"] = add(J(2, 4, 6), [-a for a in J(1, 6, 7)]) == sh(J(1, 3, 4), 1)
res["W2 j3^2 j6 - j1 j7^2 = x j2^2 j4"] = add(J(3, 3, 6), [-a for a in J(1, 7, 7)]) == sh(J(2, 2, 4), 1)
res["W3 j2 j6 j7 - j3 j4 j7 = -x^2 j1 j2 j3"] = add(J(2, 6, 7), [-a for a in J(3, 4, 7)]) == sh(J(1, 2, 3), 2, -1)
res["j3 j4^2 j6 - j1 j6^2 j7 = x j2 j3^2 j5"] = add(J(3, 4, 4, 6), [-a for a in J(1, 6, 6, 7)]) == sh(J(2, 3, 3, 5), 1)
res["j2 j7 j6^2 + x^2 j1 j4 j3^2 = j3 j6 j5^2"] = add(J(2, 7, 6, 6), sh(J(1, 4, 3, 3), 2)) == J(3, 6, 5, 5)
# B1 symmetric form vs the iu component
for k, v in res.items(): print(v, "|", k)
