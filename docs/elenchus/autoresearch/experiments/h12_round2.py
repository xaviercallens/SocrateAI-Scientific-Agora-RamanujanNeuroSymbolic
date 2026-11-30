#!/usr/bin/env python3
"""H12 round 2: independent algorithm for omega(q) via the Appell-Lerch / Hecke-type form
   (q^2;q^2)_inf * omega(q) = sum_{m>=0} (-1)^m q^{3m(m+1)} (1+q^{2m+1})/(1-q^{2m+1}),
cross-checked EXACTLY against the defining sum (first N0 terms), then run modulo M (integers, exact)
to a large N. Single process, integer arithmetic only. Prints one JSON line."""
import json, sys, time
t0=time.time()
NBIG=int(sys.argv[1]) if len(sys.argv)>1 else 60000
MOD=5*7*11*3*13   # 15015: residues mod 3,5,7,11,13 at once (CRT)

def omega_def(N):  # defining sum, exact
    def shift(a,k): return [0]*k+a[:N-k] if k<N else [0]*N
    def div1(a,m,s):
        b=list(a)
        for i in range(m,N): b[i]-=s*b[i-m]
        return b
    tot=[0]*N; n=0
    while 2*n*(n+1)<N:
        a=shift([1]+[0]*(N-1),2*n*(n+1))
        for k in range(n+1):
            a=div1(div1(a,2*k+1,-1),2*k+1,-1)
        tot=[x+y for x,y in zip(tot,a)]; n+=1
    return tot

def omega_appell(N,mod=None):
    A=[0]*N
    m=0
    while 3*m*(m+1)<N:
        e=3*m*(m+1); s=-1 if m&1 else 1; d=2*m+1
        # (1+q^d)/(1-q^d) = 1 + 2 sum_{k>=1} q^{dk}
        A[e]+=s
        for j in range(e+d,N,d): A[j]+=2*s
        m+=1
    if mod: A=[a%mod for a in A]
    # solve (q^2;q^2)_inf * w = A : (q^2;q^2) = sum (-1)^k q^{k(3k-1)} over k in Z (pentagonal in q^2)
    pent=[]
    k=1
    while k*(3*k-1)<N:
        for kk,sg in ((k,-1 if k&1 else 1),(-k,-1 if k&1 else 1)):
            g=kk*(3*kk-1)
            if 0<g<N: pent.append((g,sg))
        k+=1
    pent.sort()
    w=[0]*N
    for n in range(N):
        v=A[n]
        for g,sg in pent:
            if g>n: break
            v-=sg*w[n-g]
        w[n]=v%mod if mod else v
    return w

N0=800
d=omega_def(N0); a=omega_appell(N0)
crosscheck_exact = (d==a)
c=omega_appell(NBIG,MOD)
claims={5:(3,-1),7:(7,1),11:(3,1)}
def leg(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
res={}
for l,(r8,eps) in claims.items():
    sel=[n for n in range(NBIG) if n%8==r8 and leg(3*n+2,l)==eps]
    bad=[n for n in sel if c[n]%l]
    res[l]={"cases":len(sel),"violations":bad[:5],"n_violations":len(bad)}
# unbiased rescan: classes mod 8l with l|c(n) for all n<20000, test on [20000,NBIG)
scan={}
for l in (3,5,7,11,13):
    M=8*l; surv=[]
    for r in range(M):
        ns=[n for n in range(r,20000,M)]
        if all(c[n]%l==0 for n in ns):
            fr=[n for n in range(max(r,20000)+(r-max(r,20000))%M if False else r+((20000-r+M-1)//M)*M,NBIG,M)]
            surv.append({"r":r,"mod":M,"fresh_cases":len(fr),"fresh_fail":sum(1 for n in fr if c[n]%l)})
    scan[l]=surv
print(json.dumps({"id":"H12r2","N":NBIG,"crosscheck_exact_N0":N0,"crosscheck_ok":crosscheck_exact,"claims":res,"scan":scan,"seconds":round(time.time()-t0,1)}))
