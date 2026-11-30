#!/usr/bin/env python3
"""H21 round 2b: pair-free refutation. If tau(n)=n^a sigma_b(n) mod l for all n (l odd prime), then for every
prime p != l: tau(p)=p^a+p^(a+b) and Hecke tau(p^2)=tau(p)^2-p^11 = p^(2a)(1+p^b+p^(2b)) give p^(2a+b)=p^11, hence
D_p := tau(p)^2-4p^11 = (p^a-p^(a+b))^2 is a square mod l. So one prime p with Legendre(D_p/l) = -1 refutes ALL (a,b) at once.
tau from Eisenstein convolution (exact ints), N=4000. For each odd prime l<=3000 report the least such p (witness) or none."""
import json, time
t0=time.time(); N=4000
def sig(b):
    s=[0]*N
    for d in range(1,N):
        db=d**b
        for m in range(d,N,d): s[m]+=db
    return s
s5=sig(5); s11=sig(11); tau=[0]*N
for n in range(1,N):
    cv=sum(s5[k]*s5[n-k] for k in range(1,n)); num=65*s11[n]+691*s5[n]-691*252*cv; assert num%756==0; tau[n]=num//756
P=[p for p in range(2,N) if all(p%d for d in range(2,int(p**.5)+1))]
def leg(x,l):
    x%=l
    if x==0: return 0
    return 1 if pow(x,(l-1)//2,l)==1 else -1
D={p:tau[p]**2-4*p**11 for p in P}
Ls=[l for l in P if 5<=l<=3000]
wit={}; none=[]
for l in Ls:
    w=next((p for p in P if p!=l and leg(D[p],l)==-1),None)
    if w is None: none.append(l)
    else: wit[l]=w
print(json.dumps({"N":N,"l_range":"5..3000 odd primes","count":len(Ls),"no_witness":none,"max_witness_p":max(wit.values()),
 "witness_for_23":wit.get(23),"witness_11_to_31":{str(l):wit[l] for l in Ls if 11<=l<=31},"seconds":round(time.time()-t0,1)}))
