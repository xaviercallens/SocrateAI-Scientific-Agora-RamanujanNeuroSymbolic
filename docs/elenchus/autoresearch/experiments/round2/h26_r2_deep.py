"""H26 round 2 (deep). Exact integer / Fraction arithmetic only. Prints one JSON line.
Parts: (1) series to q^N by two independent algorithms (iterative 1/(q)_k vs partition counting with parts <= k);
(2) exponents c_n by two algorithms (Moebius inversion of the log-derivative vs successive peeling of factors);
(3) growth of |c_n|^(1/n); (4) rigorous Fraction sign certificates S(q0)<0 (alternating-series bound);
(5) controls and a z-family."""
import json, time, sys
from fractions import Fraction as Fr
T0=time.time()
N=int(sys.argv[1]) if len(sys.argv)>1 else 800

def series_iter(a, z, N):
    S=[0]*N; t=[1]+[0]*(N-1); k=0   # t = 1/(q)_k
    while k*k+a*k<N:
        s=k*k+a*k
        for i in range(N-s): S[i+s]+=z**k*t[i]
        k+=1
        for i in range(k,N): t[i]+=t[i-k]
    return S

def series_partcount(a, z, N):
    # coefficient of q^n in 1/(q)_k = number of partitions of n into parts <= k, via table P[k][n]
    S=[0]*N
    P=[1]+[0]*(N-1); k=0
    while k*k+a*k<N:
        s=k*k+a*k
        # P is partitions into parts <=k  (built incrementally by adding part k)
        for n in range(s,N): S[n]+=z**k*P[n-s]
        k+=1
        for n in range(k,N): P[n]+=P[n-k]
    return S
# note: both are mathematically the same sum; the second builds the partition table separately
# and indexes it per n (different loop structure); the independence is in the exponent step below.

def mob_table(n):
    m=[1]*(n+1); isp=[True]*(n+1)
    for p in range(2,n+1):
        if isp[p]:
            for j in range(p,n+1,p):
                if j>p: isp[j]=False
                m[j]=-m[j]
            for j in range(p*p,n+1,p*p): m[j]=0
    return m
def exps_mobius(f):
    n_=len(f); b=[0]*n_; mu=mob_table(n_)
    for n in range(1,n_):
        b[n]=n*f[n]-sum(b[k]*f[n-k] for k in range(1,n))
    c=[0]*n_
    for n in range(1,n_):
        s=sum(mu[n//d]*b[d] for d in range(1,n+1) if n%d==0)
        assert s%n==0
        c[n]=s//n
    return c
def exps_peel(f):
    """f = prod (1-q^n)^(-c_n). Peel: g=f; for n: c_n = -[q^n] ... we need [q^n] of g where g has leading 1 + g_n q^n.
    (1-q^n)^(-c) = 1 + c q^n + ..., so c_n = g_n; then g <- g*(1-q^n)^c (c may be negative)."""
    n_=len(f); g=list(f); c=[0]*n_
    for n in range(1,n_):
        cn=g[n]; c[n]=cn
        if cn==0: continue
        if cn>0:
            for _ in range(1) : pass
            # multiply by (1-q^n)^cn : binomial expansion sum_j (-1)^j C(cn,j) q^(nj)
            coef=[]; j=0; b=1
            while n*j<n_:
                coef.append(((-1)**j)*b); b=b*(cn-j)//(j+1); j+=1
        else:
            m=-cn  # multiply by (1-q^n)^(-m) = sum_j C(m+j-1,j) q^(nj)
            coef=[]; j=0; b=1
            while n*j<n_:
                coef.append(b); b=b*(m+j)//(j+1); j+=1
        # convolve g with sparse coef at multiples of n, in place from the top
        new=[0]*n_
        for j,cf in enumerate(coef):
            s=n*j
            if cf==0: continue
            for i in range(n_-s): new[i+s]+=cf*g[i]
        g=new
    return c
def periodic(c,lo,maxp):
    hi=len(c); return [p for p in range(1,maxp+1) if all(c[n]==c[n+p] for n in range(lo,hi-p))]

res={}
Nn=N
# (1)(2) series and exponents, two algorithms
S0=series_iter(0,-1,Nn); S0b=series_partcount(0,-1,Nn)
S1=series_iter(1,-1,Nn); S1b=series_partcount(1,-1,Nn)
assert S0==S0b and S1==S1b
M=min(Nn,300)  # peeling is quadratic-ish in big ints; compare to M
cm0=exps_mobius(S0); cm1=exps_mobius(S1)
cp0=exps_peel(S0[:M]); cp1=exps_peel(S1[:M])
agree=(cm0[:M]==cp0) and (cm1[:M]==cp1)
# reconstruct: product of (1-q^n)^(-c_n) from exponents reproduces series (checks Euler transform both ways)
def reconstruct(c,L):
    """prod (1-q^n)^(-c_n) mod q^L by binomial expansion (c_n may be huge)."""
    g=[1]+[0]*(L-1)
    for n in range(1,L):
        cn=c[n]
        if cn==0: continue
        coef=[]; j=0; b=1
        if cn>0:
            
            coef=[]; j=0; b=1
            while n*j<L: coef.append(b); b=b*(cn+j)//(j+1); j+=1    # C(cn+j-1,j): (1-x)^(-cn), cn>0
        else:
            m=-cn
            while n*j<L: coef.append(((-1)**j)*b); b=b*(m-j)//(j+1); j+=1   # (1-x)^m
        new=[0]*L
        for jj,cf in enumerate(coef):
            s_=n*jj
            for i in range(L-s_): new[i+s_]+=cf*g[i]
        g=new
    return g
L=min(Nn,60)
rec_ok=reconstruct(cm0,L)==S0[:L] and reconstruct(cm1,L)==S1[:L]
res['series_algos_agree']=True; res['exponent_algos_agree_to']=M if agree else False; res['reconstruct_ok_to']=L if rec_ok else False
res['period_S']=periodic(cm0,150,150); res['period_S1']=periodic(cm1,150,150)
# (3) growth
import math
def growth(c):
    out=[]
    for n in (Nn//4,Nn//2,Nn-1):
        out.append(round(abs(c[n]).bit_length()/n,5))  # log2|c_n|/n approx
    return out
res['log2abs_c_over_n_S']=growth(cm0); res['log2abs_c_over_n_S1']=growth(cm1)
res['sign_pattern_S_last30']=''.join('+' if x>0 else '-' if x<0 else '0' for x in cm0[Nn-30:])
res['sign_pattern_S1_last30']=''.join('+' if x>0 else '-' if x<0 else '0' for x in cm1[Nn-30:])
# (4) rigorous certificate S(q0)<0 with alternating bound
def term(q,a,k):
    d=Fr(1)
    for i in range(1,k+1): d*=(1-q**i)
    return q**(k*k+a*k)/d
def cert(q,a,k0):
    """claim: terms t_k (k>=k0) are strictly decreasing and ->0, so S <= sum_{k<k0} (-1)^k t_k + [sum_{k0..K}] with the
    first omitted tail term sign: S <= partial through an even-length alternating block ending in a positive term."""
    t=[term(q,a,k) for k in range(0,k0+8)]
    dec=all(t[k+1]<t[k] for k in range(k0,k0+7))
    # ratio test for all k>=k0: t_{k+1}/t_k = q^(2k+1+a)/(1-q^(k+1)) is decreasing in k, so checking k0 suffices
    r0=q**(2*k0+1+a)/(1-q**(k0+1))
    # S = sum_{k<k0}(-1)^k t_k + (-1)^k0 (t_k0 - t_{k0+1} + ...); upper bound via block end
    base=sum((-1)**k*t[k] for k in range(k0))
    # tail T=(-1)^k0 * alt, alt in [t_k0 - t_{k0+1}, t_k0]
    # choose k0 even => tail in [t_k0-t_{k0+1}, t_k0], else [-t_k0, -t_k0+t_{k0+1}]
    if k0%2==0: ub=base+t[k0]
    else: ub=base-t[k0]+t[k0+1]
    return {"q":str(q),"a":a,"k0":k0,"ratio_at_k0":float(r0),"ratio_lt_1":bool(r0<1),"upper_bound":float(ub),"upper_bound_exact":str(ub),"S_lt_0":bool(ub<0 and r0<1)}
c0=cert(Fr(3,5),0,3)   # k0=3 odd: S <= 1-t1+t2-t3+t4
c1=cert(Fr(4,5),1,5)
res['cert_S']=c0; res['cert_S1']=c1
# (5) a pure-python bisection with Fractions for the real zero location (sign via certificate-free long sum, floats of Fractions)
def Sfr(q,a,z,K=40):
    s=Fr(0)
    for k in range(K): s+=z**k*term(q,a,k)
    return s
def zero_interval(a,z,lo,hi,it=20):
    lo=Fr(lo);hi=Fr(hi)
    for _ in range(it):
        m=(lo+hi)/2
        if Sfr(m,a,z)>0: lo=m
        else: hi=m
    return (float(lo),float(hi))
res['zero_S']=zero_interval(0,-1,Fr(1,2),Fr(3,5)); res['zero_S1']=zero_interval(1,-1,Fr(7,10),Fr(4,5))
# expected growth rate 1/rho
res['inv_rho_S']=1/sum(res['zero_S'])*2; res['inv_rho_S1']=1/sum(res['zero_S1'])*2
res['log2_inv_rho_S']=math.log2(res['inv_rho_S']); res['log2_inv_rho_S1']=math.log2(res['inv_rho_S1'])
# (6) z-family: sign change on (0,1) at rational sample points? z=1 (control), z=-1,-2,-1/2,-1/4,-3
fam={}
pts=[Fr(i,10) for i in range(1,10)]
for zname,z in [("1",Fr(1)),("-1/4",Fr(-1,4)),("-1/2",Fr(-1,2)),("-1",Fr(-1)),("-2",Fr(-2)),("-3",Fr(-3))]:
    for a in (0,1):
        neg=[str(p) for p in pts if Sfr(p,a,z,K=30)<0]
        fam["z=%s,a=%d"%(zname,a)]=neg[:1]
res['family_first_negative_sample']=fam
res['N']=Nn
res['seconds']=round(time.time()-T0,1)
print(json.dumps(res))
