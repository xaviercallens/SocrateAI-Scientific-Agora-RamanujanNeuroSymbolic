#!/usr/bin/env python3
"""H12 round 2 falsification. Exact integers. c(n) from the Appell-Lerch form (cross-checked in h12_round2.py).
Perturbation family: for l in 5,7,11: all statements 'n = r (mod 8), ((a n + b)/l) = eps  =>  l | c(n)'
with a in 1..l-1, b in 0..l-1, eps = +-1, r in 0..7. Train n<8000, fresh [8000,N). Survivors must be exactly those equivalent to the claim.
Also mod l^2 test and class-density test."""
import json,sys,time
t0=time.time(); N=int(sys.argv[1]) if len(sys.argv)>1 else 60000
exec(open('h12_round2.py').read().split("N0=800")[0].replace("NBIG=int(sys.argv[1]) if len(sys.argv)>1 else 60000","NBIG=0"))
M=5*5*7*7*11*11
c=omega_appell(N,M)
def leg(a,p):
    a%=p
    if a==0: return 0
    return 1 if pow(a,(p-1)//2,p)==1 else -1
out={}
claims={5:(3,-1),7:(7,1),11:(3,1)}
for l in (5,7,11):
    surv=[];tot=0
    for a in range(1,l):
        for b in range(l):
            for eps in (1,-1):
                for r in range(8):
                    sel=[n for n in range(r,N,8) if leg(a*n+b,l)==eps]
                    if not sel: continue
                    tot+=1
                    if all(c[n]%l==0 for n in sel): surv.append((a,b,eps,r,len(sel)))
    # equivalence: claim is (3n+2 | eps0); (a n+b) = k^2... (a,b)=(3k,2k) with k in squares gives eps0, k nonresidue gives -eps0
    r0,e0=claims[l]
    exp=[]
    for a,b,eps,r,_ in surv:
        k=(a*pow(3,-1,l))%l
        ok = r==r0 and (b-2*k)%l==0 and eps*leg(k,l)==e0
        exp.append(ok)
    # also: is l|c(n) additionally when 3n+2 = 0 mod l inside class r0 ?
    zero=[n for n in range(r0,N,8) if (3*n+2)%l==0]
    out[l]={"statements_tried":tot,"survivors":len(surv),"survivors_equiv_to_claim":sum(exp),"nonequiv_survivors":[s for s,e in zip(surv,exp) if not e][:10],
            "zero_class_cases":len(zero),"zero_class_divisible":sum(1 for n in zero if c[n]%l==0)}
    # mod l^2 on the claimed class
    sel=[n for n in range(r0,N,8) if leg(3*n+2,l)==e0]
    out[l]["l2_divisible_fraction"]=[sum(1 for n in sel if c[n]%(l*l)==0),len(sel)]
    # complementary class (eps flipped): fraction divisible by l (expected ~1/l, i.e. not trivial)
    comp=[n for n in range(r0,N,8) if leg(3*n+2,l)==-e0]
    out[l]["complement_divisible_fraction"]=[sum(1 for n in comp if c[n]%l==0),len(comp)]
    # eps-shift via 3n+1 (the l=5 case: Waldherr says nothing)
print(json.dumps({"id":"H12r2f","N":N,"res":out,"seconds":round(time.time()-t0,1)}))
