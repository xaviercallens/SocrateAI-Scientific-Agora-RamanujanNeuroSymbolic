"""H07 round 2b: structural identities, exact integer arithmetic.
(1) 1/theta4 == theta3(-q)^63 mod 128  i.e. pbar(n) == (-1)^n r_63(n) mod 128 (n<=60000 via r_k exact recurrence, Python ints).
(2) Jacobi/Glaisher r_6 formula exact n<=3000.  (3) For n=7 mod 8 (n<=N): S2 <=> r5(n) == r6(n) mod 128 (exact derivation checked numerically),
    and values r5,r6 mod 128 directly. (4) r_4=8 sigma for n odd."""
import time, json, numpy as np
t0=time.time()
# (1) r_k(n) exact via n*F_n = k * sum_e e*c_e F_{n-e} ... use  theta F' = k theta' F  with theta=1+2 sum q^{e}
L=60001
sqs=[]; k=1
while k*k<L: sqs.append(k*k); k+=1
def rk(kk, L):
    F=[0]*L; F[0]=1
    for n in range(1,L):
        s=0
        for e in sqs:
            if e>n: break
            # n F_n = sum_e 2 e (k) F_{n-e} - sum_{e} 2 (n-e) F_{n-e} ... derive: theta*(nF_n)... use standard: n F_n = 2 sum_e (k e - (n-e)) F_{n-e}
            s+=(kk*e-(n-e))*F[n-e]
        F[n]=2*s//n
    return F
# check correctness r2: r_2(5)=8, r_4(1)=8
F4=rk(4,50); assert F4[1]==8 and F4[2]==24 and F4[3]==32
t=time.time()
F63=rk(63,6001)  # exact bigints, n<=6000
# pbar exact
P=[1]+[0]*6000
for n in range(1,6001):
    s=0;k=1
    while k*k<=n: s+=(1 if k%2 else -1)*P[n-k*k]; k+=1
    P[n]=2*s
ok1=all((P[n]-(-1)**n*F63[n])%128==0 for n in range(6001))
# (2) r6 formula
F6=rk(6,3001)
chi=lambda m: 0 if m%2==0 else (1 if m%4==1 else -1)
def r6f(n): return 16*sum(chi(n//d)*d*d for d in range(1,n+1) if n%d==0)-4*sum(chi(d)*d*d for d in range(1,n+1) if n%d==0)
ok2=all(F6[n]==r6f(n) for n in range(1,3001))
# (3),(4) with numpy mod 128 up to N
N=1_000_000
K=int(N**.5)+2
def multh(y):
    o=y.copy()   # theta = 1 + 2 sum q^{k^2}
    for k in range(1,K):
        e=k*k
        if e>=N: break
        o[e:]+=2*y[:N-e]
    return o%128
y=np.zeros(N,dtype=np.int32); y[0]=1
pw={}
for j in range(1,7):
    y=multh(y); pw[j]=y
idx=np.arange(7,N,8)
r5=pw[5][idx].astype(np.int64); r6=pw[6][idx].astype(np.int64)
sig=np.zeros(N,dtype=np.int64)
for d in range(1,N): sig[d::d]+=d
sv=sig[idx]
# pbar mod 128 from formula pbar = -r4/... : use pbar= -8sigma+32a5+64a6 equivalently; here test S2<=>r5==r6
r4=pw[4][idx].astype(np.int64)
ok4=bool(np.all((r4-8*sv)%128==0))
eq56=bool(np.all((r5-r6)%128==0))
dist56={int(v):int(c) for v,c in zip(*np.unique((r6-r5)%256,return_counts=True))}
dist5={int(v):int(c) for v,c in zip(*np.unique(r5,return_counts=True))}
# S2 independent re-derivation: pbar = -8 sigma + 32 a5 + 64 a6 needs a_j; here check combined identity r6-r5 = 2 sum_{m>=1} r5(n-m^2) mod 256 distribution above
# a5 mod 4 and a6 mod 2 via r5,r6,r4: a4=sigma/2 ; r5=40 sigma+32 a5 ; r6=120 sigma+192 a5+64 a6 (exact for n=7 mod 8; used mod 128/256 here)
print(json.dumps(dict(pbar_eq_pm_r63_mod128_n_le_6000=ok1, r6_glaisher_exact_n_le_3000=ok2, r4_eq_8sigma_n7mod8_mod128=ok4,
 r5_eq_r6_mod128_all_n7mod8=eq56, cases=int(len(idx)), N=N, r6_minus_r5_mod256_distribution=dist56, r5_mod128_distribution=dist5, seconds=round(time.time()-t0,1))))
