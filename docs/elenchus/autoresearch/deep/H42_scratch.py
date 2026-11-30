#!/usr/bin/env python3
"""H42 round-2 deep test. Exact integers; CPU only. Usage: python3 H42_scratch.py {indep|scan|asym}
indep: second algorithm (no q-series formulas): crank from the product (q)inf/((zq)inf(q/z)inf) by DP,
       rank from a DP on (number of parts, largest part); compare with the sparse formulas and with D<=0 claim.
scan : window scan of the last violation T(m) for m up to MMAX, plus tail sampling.
asym : leading-order law  D(m,n) ~ p(n) beta^2 S(x), x = beta*m, S(x)=sum (-1)^(k-1) k^3 e^{-kx}."""
import sys, json, time, math
sys.setrecursionlimit(10000)

def pent(N):
    p = [0]*(N+1); p[0] = 1
    for n in range(1, N+1):
        s = 0; k = 1
        while True:
            g = k*(3*k-1)//2
            if g > n: break
            sg = 1 if k % 2 else -1
            s += sg*p[n-g]
            g2 = k*(3*k+1)//2
            if g2 <= n: s += sg*p[n-g2]
            k += 1
        p[n] = s
    return p

def D(p, m, n):
    """M(m,n)-N(m,n) = [q^n] (1/(q)_inf) sum_k (-1)^(k-1) q^(k(k-1)/2+km)(1-q^k)(1-q^(k^2))."""
    s = 0; k = 1
    while True:
        a = n - k*(k-1)//2 - k*m
        if a < 0: break
        t = p[a]
        if a >= k: t -= p[a-k]
        if a >= k*k: t -= p[a-k*k]
        if a >= k+k*k: t += p[a-k-k*k]
        s += t if k % 2 else -t
        k += 1
    return s

def indep(NN):
    # crank: A = 1/((zq)_inf (q/z)_inf), A[n][m+off]
    off = NN; W = 2*NN+1
    A = [[0]*W for _ in range(NN+1)]; A[0][off] = 1
    for j in range(1, NN+1):
        for sh in (1, -1):          # factor 1/(1 - z^sh q^j): A[n][m] += A[n-j][m-sh]
            for n in range(j, NN+1):
                src = A[n-j]; dst = A[n]
                for mi in range(max(0, sh), min(W, W+sh)):
                    v = src[mi-sh]
                    if v: dst[mi] += v
    p = pent(NN)
    # multiply by (q)_inf: coefficients of Euler: e[g]=(-1)^k at pentagonals
    eul = {0: 1}
    k = 1
    while k*(3*k-1)//2 <= NN:
        sg = -1 if k % 2 else 1
        eul[k*(3*k-1)//2] = sg
        if k*(3*k+1)//2 <= NN: eul[k*(3*k+1)//2] = sg
        k += 1
    M = [[0]*W for _ in range(NN+1)]
    for n in range(NN+1):
        for g, c in eul.items():
            if g <= n:
                row = A[n-g]; dst = M[n]
                for mi in range(W):
                    if row[mi]: dst[mi] += c*row[mi]
    # rank: f[l][k][n] partitions of n into exactly k parts each <= l; N(m,n)=sum_{l-k=m} (largest exactly l)
    # largest exactly l, k parts = partitions of n-l into k-1 parts each <= l  (k-1 may be 0)
    # g[l][c][n'] = partitions of n' into exactly c parts each <= l
    R = [[0]*W for _ in range(NN+1)]
    g_prev = [[0]*(NN+1) for _ in range(NN+2)]   # l=0: only empty, c=0
    g_prev[0][0] = 1
    for l in range(1, NN+1):
        g = [row[:] for row in g_prev]           # parts <= l-1 baseline, then add parts equal to l
        for c in range(1, NN+1):
            gc = g[c]; gp = g[c-1]
            for n in range(l, NN+1):
                gc[n] += gp[n-l]                 # include at least one part l (uses already-updated g[c-1]: ok, unbounded multiplicity)
        # NOTE order: g[c] += g[c-1] shifted, with g[c-1] already updated -> multiplicity unbounded
        g_prev = g
        # partitions with largest exactly l and k parts: remove one l: k-1 parts each <= l -> g[k-1][n-l]
        for k_ in range(1, NN+1):
            mm = l-k_
            for n in range(l, NN+1):
                v = g[k_-1][n-l]
                if v: R[n][mm+off] += v
    bad = 0; viol = []
    for n in range(2, NN+1):
        for m in range(0, n+1):
            d = M[n][m+off]-R[n][m+off]
            if d != D(p, m, n): bad += 1
            if M[n][-m+off] != M[n][m+off] or R[n][-m+off] != R[n][m+off]: bad += 1
        assert sum(R[n]) == p[n] and sum(M[n]) == p[n], n
    for m in range(7, NN):
        for n in range(max(m*m, 2), NN+1):
            if M[n][m+off] > R[n][m+off]: viol.append((m, n))
    return {"indep_N": NN, "mismatches_vs_sparse": bad, "violations_B_in_range": viol[:5], "sum_check": True}

def scan(MMAX, lo=0.80, hi=1.25, tail_to=None):
    NMAX = int(hi*MMAX*MMAX)+10
    p = pent(NMAX)
    T = {}
    for m in range(1, MMAX+1):
        last = 0
        top = min(NMAX, int(hi*m*m)+5)
        for n in range(max(m, 2, int(lo*m*m)), top+1):
            if D(p, m, n) > 0: last = n
        T[m] = last
    return T, p

if __name__ == "__main__":
    t0 = time.time(); mode = sys.argv[1]
    if mode == "indep":
        print(json.dumps(indep(int(sys.argv[2])))); 
    elif mode == "scan":
        MMAX = int(sys.argv[2])
        T, p = scan(MMAX)
        # tail sampling: for several m, check D<=0 on a geometric grid of n up to tail_to
        tail_to = len(p)-1
        viol = []
        cnt = 0
        for m in list(range(7, 40)) + list(range(40, MMAX+1, 13)):
            n = max(m*m, 2)
            while n <= tail_to:
                cnt += 1
                if D(p, m, n) > 0: viol.append((m, n))
                n = n+1 if n < 3*m*m else int(n*1.07)+1
        r = {m: round(T[m]/m**2, 5) for m in T if m % 10 == 0 or m == MMAX}
        # Richardson-type fit T/m^2 = L - c/m + d/m^2 on last three decade points
        pts = [m for m in (MMAX//4, MMAX//2, MMAX)]
        print(json.dumps({"MMAX": MMAX, "T_first": [T[m] for m in range(1, 31)], "ratios": r, "last_T": {m: T[m] for m in pts},
                          "T(m)<=m^2-1 for m>=7": all(T[m] < m*m for m in range(7, MMAX+1)), "max_T/m^2_m>=7": max(T[m]/m**2 for m in range(7, MMAX+1)),
                          "tail_samples": cnt, "tail_violations": viol[:5], "seconds": round(time.time()-t0, 1)}))
    elif mode == "asym":
        from mpmath import mp, mpf, pi, sqrt, log, exp, nsum, inf
        mp.dps = 40
        L = pi**2/(6*log(2+sqrt(3))**2)
        print("L = pi^2/(6 ln^2(2+sqrt3)) =", L)
        S = lambda x: exp(-x)*(1-4*exp(-x)+exp(-2*x))/(1+exp(-x))**4
        for n in (2000, 8000, 20000):
            p = pent(n)
            beta = pi/sqrt(6*mpf(n))
            for m in (0.5, 1.0, 1.3, 1.5, 2.0):
                mm = int(round(m/float(beta)))
                x = beta*mm
                d = D(p, mm, n)
                print(n, mm, float(x), float(mpf(d)/(mpf(p[n])*beta**2)), float(S(x)))
