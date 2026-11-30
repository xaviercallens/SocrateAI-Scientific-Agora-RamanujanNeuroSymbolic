#!/usr/bin/env python3
"""H10: K3 / Mathieu-moonshine mock modular form H(tau) = q^{-1/8} sum_n h_n q^n (h_0=-2, h_1=90, h_2=462, ...):
for p in {3,5,7,11,23} and every n >= 1 with Legendre symbol ((1-8n)/p) = -1,  p divides h_n.

Exact computation, two independent ways:
  (A) full two-variable (q,y) Laurent series: Z_K3 = 2*phi_{0,1} from the three theta quotients, subtract 24*mu*theta1^2/eta^3
      (Appell-Lerch sum), divide by theta1^2/eta^3; y-independence of the quotient is checked exactly (n <= NA);
  (B) specialisation y = -1 (one-variable series, O(N^2)), used for n <= N and cross-checked against (A) on n <= NA.
Controls (must FAIL): mu coefficient 23 instead of 24 (y-dependence), Legendre = +1, primes 13,17,19 (not dividing |M24|),
and the small-range pattern 'h_n mod 23 in {0,2,21,22}' (true for n <= 120, false later).
Pattern first noticed on n < 1500; fresh test n in [1500, N). Exact integers only; one process; prints one JSON line.
"""
import json, sys, time

# ---- bivariate (q,y) engine ----
from collections import defaultdict
def bmul(A,B,P):  # dict (p,y)->int
    out=defaultdict(int)
    Bi=list(B.items())
    for (p1,y1),a in A.items():
        for (p2,y2),b in Bi:
            if p1+p2<=P: out[(p1+p2,y1+y2)]+=a*b
    return {k:v for k,v in out.items() if v}
def badd(A,B,s=1):
    out=defaultdict(int,A)
    for k,v in B.items(): out[k]+=s*v
    return {k:v for k,v in out.items() if v}
def sinv(a,P): # scalar series list in p
    b=[0]*(P+1); b[0]=1  # a[0]=1
    for n in range(1,P+1): b[n]=-sum(a[k]*b[n-k] for k in range(1,n+1))
    return b
def smul_b(A,s,P): # bivariate times scalar series
    out=defaultdict(int)
    for (p,y),a in A.items():
        for k,c in enumerate(s):
            if c and p+k<=P: out[(p+k,y)]+=a*c
    return {k:v for k,v in out.items() if v}
def Z_K3(N, c_mix=(1,1,1)):
    P=2*N  # p=q^{1/2}
    def th(sign):
        d=defaultdict(int); n=-int((P)**0.5)-2
        for n in range(-int(P**0.5)-2,int(P**0.5)+3):
            e=n*n
            if e<=P: d[(e,n)]+=(sign**(n%2))
        return dict(d)
    def th0(A): 
        s=[0]*(P+1)
        for (p,y),v in A.items():
            if y*0==0: pass
        return s
    tot={}
    # theta3,theta4 in p: exponent n^2 (since q^{n^2/2}=p^{n^2})
    for sign in (1,-1):
        T=th(sign)
        T2=bmul(T,T,P)
        s0=[0]*(P+1)
        for (p,y),v in T.items():
            if True: s0[p]+=v  # theta(0)=sum over n with y=1
        s0sq=[0]*(P+1)
        for i,a in enumerate(s0):
            for j,b in enumerate(s0):
                if i+j<=P: s0sq[i+j]+=a*b
        tot=badd(tot,smul_b(T2,sinv(s0sq,P),P))
    # theta2: y*(sum q^{n(n+1)/2} y^n)^2/(sum q^{n(n+1)/2})^2 ; q^{k}=p^{2k}
    T={}
    for n in range(-int(P**0.5)-3,int(P**0.5)+3):
        e=n*(n+1)  # p exponent
        if 0<=e<=P: T[(e,n)]=T.get((e,n),0)+1
    T2=bmul(T,T,P)
    T2={(p,y+1):v for (p,y),v in T2.items()}
    s0=[0]*(P+1)
    for (p,y),v in T.items(): s0[p]+=v
    s0sq=[0]*(P+1)
    for i,a in enumerate(s0):
        for j,b in enumerate(s0):
            if i+j<=P: s0sq[i+j]+=a*b
    # s0sq[0]=? theta2(0)'/q^{1/8}: sum q^{n(n+1)/2} = 2+..., normalise
    c0=s0sq[0]
    from fractions import Fraction
    # divide by c0
    assert c0==4
    s=[Fraction(x,c0) for x in s0sq]
    b=[Fraction(0)]*(P+1); b[0]=Fraction(1)/s[0]
    for n in range(1,P+1): b[n]=-sum(s[k]*b[n-k] for k in range(1,n+1))/s[0]
    out=defaultdict(Fraction)
    for (p,y),a in T2.items():
        for k,cc in enumerate(b):
            if cc and p+k<=P: out[(p+k,y)]+=a*cc/c0
    # T2 has coefficient scale: theta2(z)^2/theta2(0)^2 = y*T^2/(s0^2) ; s0^2 leading 4 => handled by (1/c0)*... b is inverse of s0sq/c0 so ok
    T2n={k:v for k,v in out.items() if v}
    tot=badd(tot,{k:v*1 for k,v in T2n.items()})
    # now tot = sum of three; Z=8*tot ; keep only even p
    Z={}
    for (p,y),v in tot.items():
        v=8*v
        assert v.denominator==1 if hasattr(v,'denominator') else True
        v=int(v)
        if v:
            assert p%2==0,(p,y,v)
            Z[(p//2,y)]=v
    return Z

def H_coeffs(N,c=24):
    Z=Z_K3(N)
    P=N
    one={(0,0):1}
    # A' non-zero n part times (y-1)
    A={}
    for n in range(1,N+1):
        e0=n*(n+1)//2
        if e0>P: break
        k=0
        while e0+n*k<=P:
            A[(e0+n*k,n+k)]=A.get((e0+n*k,n+k),0)+(-1)**n; k+=1
    for m in range(1,N+1):
        e0=m*(m+1)//2
        if e0>P: break
        k=0
        while e0+m*k<=P:
            A[(e0+m*k,-(m+k+1))]=A.get((e0+m*k,-(m+k+1)),0)-(-1)**m; k+=1
    yA=bmul(A,{(0,1):1,(0,0):-1},P)
    B=badd(yA,{(0,0):1},-1)   # (y-1)A' - 1
    # Q: prod (1-q^n y)(1-q^n/y)/(1-q^n)^2
    Qn={(0,0):1}
    for n in range(1,N+1):
        Qn=bmul(Qn,{(0,0):1,(n,1):-1},P); Qn=bmul(Qn,{(0,0):1,(n,-1):-1},P)
    inv=[0]*(P+1)
    # 1/(1-q^n)^2 for all n: scalar series prod
    s=[1]+[0]*P
    for n in range(1,N+1):
        for _ in range(2):
            for i in range(n,P+1): s[i]+=s[i-n]
    Qfull=smul_b(Qn,s,P)
    U=bmul(Qfull,B,P); U={k:-v for k,v in U.items()}
    # Theta' = -(y-2+1/y) prod (1-q^n y)^2(1-q^n/y)^2/prod(1-q^n)
    T={(0,0):1}
    for n in range(1,N+1):
        for _ in range(2):
            T=bmul(T,{(0,0):1,(n,1):-1},P); T=bmul(T,{(0,0):1,(n,-1):-1},P)
    s1=[1]+[0]*P
    for n in range(1,N+1):
        for i in range(n,P+1): s1[i]+=s1[i-n]
    T=smul_b(T,s1,P)
    Th=bmul(T,{(0,1):-1,(0,0):2,(0,-1):-1},P)
    V=badd(Z,{k:c*v for k,v in U.items()},-1)
    def layer(D,n): return {y:v for (p,y),v in D.items() if p==n}
    h=[];ok=True;bad=[]
    for n in range(N+1):
        R=layer(V,n)
        for j in range(n):
            for y,v in layer(Th,n-j).items(): R[y]=R.get(y,0)-h[j]*v
        hn=-R.get(1,0)
        # check R == hn*Theta_0 = hn*(-y+2-1/y)
        exp={1:-hn,0:2*hn,-1:-hn}
        Rn={y:v for y,v in R.items() if v}
        en={y:v for y,v in exp.items() if v}
        if Rn!=en: ok=False; bad.append(n)
        h.append(hn)
    return h,ok,bad

# ---- y=-1 specialisation ----
def smul1(a,b,N):
    out=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(min(N-i,len(b))): out[i+j]+=x*b[j]
    return out
def sinv1(a,N):  # a[0]=1
    b=[0]*N;b[0]=1
    for n in range(1,N):
        s=0
        for k in range(1,min(n,len(a)-1)+1):
            if a[k]: s+=a[k]*b[n-k]
        b[n]=-s
    return b
def prod_pow(N,sign,e): # prod (1+sign q^n)^e  (e may be negative)
    s=[1]+[0]*(N-1)
    for n in range(1,N):
        for _ in range(abs(e)):
            if e>0:
                for i in range(N-1,n-1,-1): s[i]+=sign*s[i-n]
            else:
                for i in range(n,N): s[i]-=sign*s[i-n]
    return s
def theta(N,sign):
    a=[0]*N;n=0
    while n*n<N:
        a[n*n]+=(sign**n)*(1 if n==0 else 2);n+=1
    return a
def h_fast(N, c=24):
    M=2*N
    t3=theta(M,1);t4=theta(M,-1)
    t3sq=smul1(t3,t3,M);t4sq=smul1(t4,t4,M)
    Zp=[8*(x+y) for x,y in zip(smul1(t4sq,sinv1(t3sq,M),M),smul1(t3sq,sinv1(t4sq,M),M))]
    assert all(Zp[i]==0 for i in range(1,M,2))
    Z=Zp[0::2]
    # Q = prod (1+q^n)^2/(1-q^n)^2
    Q=smul1(prod_pow(N,1,2),prod_pow(N,-1,-2),N)
    A=[0]*N
    for m in range(1,N):
        e=m*(m+1)//2
        if e>=N: break
        # q^e/(1+q^m)
        k=0
        while e+m*k<N:
            A[e+m*k]+=2*(-1)**k;k+=1
    B=[-2*x for x in A]; B[0]-=1
    U=[-x for x in smul1(Q,B,N)]
    V=[z-c*u for z,u in zip(Z,U)]
    assert all(v%4==0 for v in V)
    V=[v//4 for v in V]
    Psi=smul1(prod_pow(N,1,4),prod_pow(N,-1,-1),N)
    h=smul1(V,sinv1(Psi,N),N)
    return h

NA = 50
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3200


def legendre(a, p):
    a %= p
    if a == 0:
        return 0
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1


def main():
    t0 = time.time()
    hA, okA, badA = H_coeffs(NA, 24)
    _, okA23, badA23 = H_coeffs(12, 23)
    h = h_fast(N)
    agree = h[: NA + 1] == hA
    res = {"y_independent_n<=%d" % NA: okA, "two_methods_agree_n<=%d" % NA: agree,
           "first_values": h[:8]}
    laws = {}
    for p in (3, 5, 7, 11, 23):
        sel = [n for n in range(1, N) if legendre(1 - 8 * n, p) == -1]
        laws[p] = {"cases": len(sel), "violations": [n for n in sel if h[n] % p][:5],
                   "fresh_violations": [n for n in sel if n >= 1500 and h[n] % p][:5]}
    ok = okA and agree and all(not v["violations"] for v in laws.values())
    ctrl = {"mu_coeff_23_not_y_independent": (not okA23)}
    for p in (3, 5, 7, 11, 23):
        sel = [n for n in range(1, N) if legendre(1 - 8 * n, p) == 1]
        ctrl["legendre_plus1_p%d" % p] = any(h[n] % p for n in sel)
    for p in (13, 17, 19):
        sel = [n for n in range(1, N) if legendre(1 - 8 * n, p) == -1]
        ctrl["other_prime_p%d" % p] = any(h[n] % p for n in sel)
    pat = [n for n in range(N) if h[n] % 23 not in (0, 2, 21, 22)]
    ctrl["small_range_mod23_pattern_{0,2,21,22}"] = bool(pat)
    # extra descriptive facts (not part of the claim): proportion of zero residues
    zero_frac = {p: round(sum(1 for n in range(1, N) if h[n] % p == 0) / (N - 1), 3) for p in (3, 5, 7, 11, 13, 23)}
    print(json.dumps({
        "id": "H10", "ok": bool(ok), "range": "n<%d (full (q,y) check n<=%d); pattern read off n<1500, fresh [1500,%d)" % (N, NA, N),
        "cases": sum(v["cases"] for v in laws.values()), "controls_failed": sum(ctrl.values()), "controls_total": len(ctrl),
        "seconds": round(time.time() - t0, 1),
        "detail": {"checks": res, "laws": {str(k): v for k, v in laws.items()}, "controls_refuted": ctrl,
                   "first_n_violating_mod23_small_pattern": pat[:4], "zero_fraction_by_prime": zero_frac,
                   "note": "controls_failed = perturbed statements correctly refuted (want = controls_total). Verified to n<N is evidence, not proof."}}))


if __name__ == "__main__":
    main()
