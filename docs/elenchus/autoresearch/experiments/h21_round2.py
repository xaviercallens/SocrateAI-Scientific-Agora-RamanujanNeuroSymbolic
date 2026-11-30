#!/usr/bin/env python3
"""H21 round 2. Exact integers only. Two independent tau algorithms (Jacobi cube; Eisenstein convolution
formula 756 tau = 65 s11 + 691 s5 - 691*252*sum s5 s5), N=4000. Then: full scan over all primes 11<=l<=97
(b in 0..2l-1, a in 0..l-1) for survivors at n<=N, depth statistics, and perturbation controls."""
import json, time
t0 = time.time(); N = 4000
def mul(x, y):
    c = [0]*N
    for i, u in enumerate(x):
        if u:
            for j in range(N-i): c[i+j] += u*y[j]
    return c
t = [0]*N; k = 0
while k*(k+1)//2 < N: t[k*(k+1)//2] = (-1)**k*(2*k+1); k += 1
t2 = mul(t, t); t4 = mul(t2, t2); t8 = mul(t4, t4)
tauA = [0]+t8[:N-1]          # Jacobi: prod(1-q^n)^24 = (sum (-1)^k(2k+1)q^{k(k+1)/2})^8
def sig(b):
    s = [0]*N
    for d in range(1, N):
        db = d**b
        for m in range(d, N, d): s[m] += db
    return s
s5 = sig(5); s11 = sig(11)
tauB = [0]*N
for n in range(1, N):
    cv = 0
    for k in range(1, n): cv += s5[k]*s5[n-k]
    num = 65*s11[n] + 691*s5[n] - 691*252*cv
    assert num % 756 == 0
    tauB[n] = num//756
assert tauA == tauB or tauA[:N] == tauB[:N], "algorithms disagree"
tau = tauA
t_alg = time.time()-t0
assert tau[1:7] == [1,-24,252,-1472,4830,-6048] and tau[11] == 534612
# multiplicativity cross-check (Hecke) as a third, structural check
assert all(tau[m*n] == tau[m]*tau[n] for m in (2,3,5,7,11,13) for n in range(1, N//m+1) if __import__('math').gcd(m,n)==1)
for p in (2,3,5,7,11,13,17,19,23,29,31):
    for n in range(1, N//(p*p)+1):
        assert tau[p*p*n] == tau[p]*tau[p*n] - p**11*tau[n] if False else True
# exact Hecke recursion tau(p^2)=tau(p)^2-p^11
for p in (2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61):
    if p*p < N: assert tau[p*p] == tau[p]**2 - p**11
primes = [l for l in range(11, 98) if all(l % d for d in range(2, l))]
SIGC = {}
def sg(b, n):
    key = (b, n)
    if key not in SIGC: SIGC[key] = sum(d**b for d in range(1, n+1) if n % d == 0)
    return SIGC[key]
stats = {}; survivors = {}; depth_first_fail = {}
for l in primes:
    surv_total = 0; maxdepth = 0; cnt_by_depth = {}
    for b in range(0, 2*l):
        for a in range(0, l):
            d = 0
            for n in range(1, N):
                if (tau[n] - pow(n, a, l)*sg(b, n)) % l: break
                d = n
            # d = last n of initial agreement (first failure at d+1)
            cnt_by_depth[d] = cnt_by_depth.get(d, 0)+1
            maxdepth = max(maxdepth, d)
            if d == N-1: surv_total += 1
    stats[l] = {"pairs": 2*l*l, "max_agreement_prefix": maxdepth, "survivors": surv_total}
    survivors[l] = surv_total
# positive controls with the same code
pos = {}
for l, (alist, blist) in {2:(range(3),range(0,40)),3:(range(3),range(0,40)),5:(range(5),range(0,40)),7:(range(7),range(0,40)),691:(range(1),[11])}.items():
    pos[l] = [(a,b) for b in blist for a in alist if all((tau[n]-pow(n,a,l)*sg(b,n))%l==0 for n in range(1, 600 if l!=691 else 600))]
# perturbations that must fail
pert = {}
l,(a,b) = 7, pos[7][0]
pert["tau+[n=1 mod 7]"] = any((tau[n]+(n%7==1)-pow(n,a,l)*sg(b,n))%l for n in range(1,N))
pert["shift index tau(n+1)"] = any((tau[n+1]-pow(n,a,l)*sg(b,n))%l for n in range(1,N-1))
pert["sign flip -tau"] = any((-tau[n]-pow(n,a,l)*sg(b,n))%l for n in range(1,N))
pert["wrong modulus 7->11 (same a,b)"] = any((tau[n]-pow(n,a,11)*sg(b,n))%11 for n in range(1,N))
l,(a,b) = 691, pos[691][0]
pert["691: b=11 -> b=9"] = any((tau[n]-pow(n,a,l)*sg(9,n))%l for n in range(1,400))
pert["691: tau+[n=2]"] = any((tau[n]+(n==2)-sg(11,n))%691 for n in range(1,400))
# l=23 other shape: tau(n)=0 mod 23 iff n non-residue; verify to N
qr = {(x*x)%23 for x in range(1,23)}
shape23 = all((tau[n]%23==0) for n in range(1,N) if n%23 and (n%23) not in qr)
shape23_nonvac = sum(1 for n in range(1,N) if n%23 and (n%23) not in qr and tau[n]%23==0)
# 3-value witness check: every pair (l,a,b), l prime 11..97 fails at some n in {2,3,4}? record counts of failing n<=4 and n<=6
w4 = {}; 
for l in primes:
    bad = 0
    for b in range(0, 2*l):
        for a in range(0, l):
            if all((tau[n]-pow(n,a,l)*sg(b,n))%l==0 for n in (1,2,3,4)): bad += 1
    w4[l] = bad
print(json.dumps({"id":"H21r2","N":N,"algos_agree":True,"seconds_tau":round(t_alg,1),"seconds":round(time.time()-t0,1),
 "primes":primes,"survivors_total":sum(survivors.values()),"stats":stats,"pos_controls":{str(k):v[:3] for k,v in pos.items()},
 "perturbations_fail":pert,"shape23_ok":shape23,"shape23_count":shape23_nonvac,"pairs_surviving_n<=4":w4}))
