#!/usr/bin/env python3
"""H14: divisibility of the Fourier coefficients c(D), D = 4n - l^2, of the K3 elliptic genus Z = 2*phi_{0,1}(tau,z) = sum c(4n-l^2) q^n y^l
(2y + 20 + 2/y + q(20y^2 - 128y + 216 - ...) + ...; c(-1)=2, c(0)=20, c(3)=-128, c(4)=216, c(7)=-1026, ...), i.e. the coefficients that count
BPS states in the K3 sigma model / (via the Igusa cusp form) microstates of D1-D5-type black holes.

Claim (D > 0):
  (a) 5 | c(D) whenever 5 | D;
  (b) 3 | c(D) whenever D = 1 (mod 3);
  (c) for 3 | D:  3 | c(D)  iff  D is NOT of the form 3 m^2;
  (d) 8 | c(D) whenever D = 0, 3 or 4 (mod 8).
Exploration (counted as the statements tried): primes 3,5,7,11,13,17,19,23 x every residue class of D mod p, and divisibility by 2,4,8,16 on D mod 8;
read off D < 6000 (n < 1500). Fresh test: 6000 <= D < 4N.
Exact integers. c(D) from the three theta quotients  8 sum_{i=2,3,4} theta_i(z)^2/theta_i(0)^2, coefficients y^0, y^1 only (D = 4n, 4n-1).
Controls (must FAIL): p | c(D) for p | D with p = 7, 11, 13; 5 | c(D) for D = 1,2,3,4 (mod 5); 3 | c(D) for D = 2 (mod 3);
8 | c(D) for D = 7 (mod 8); 16 | c(D) for D = 0,3,4 (mod 8); (c) without the exclusion of 3m^2.
Prints one JSON line.
"""
import json, sys, time
from math import isqrt

N = int(sys.argv[1]) if len(sys.argv) > 1 else 2500

def sinv(a, N):  # a[0] = 1
    b = [0] * N
    b[0] = 1
    for n in range(1, N):
        s = 0
        for k in range(1, min(n, len(a) - 1) + 1):
            if a[k]:
                s += a[k] * b[n - k]
        b[n] = -s
    return b

def smul(a,b,N):
    out=[0]*N
    for i,x in enumerate(a):
        if x:
            for j in range(min(N-i,len(b))): out[i+j]+=x*b[j]
    return out
def cD(N):
    """c(D) of Z=2*phi_{0,1}: D=4n-l^2, returns dict D->c, for n<N, l in {0,1}"""
    M=2*N
    out={}
    def th(sign):
        a=[0]*M;n=-1
        # p-series coefficient lists for y^l pieces
        return a
    # theta3(z)=sum p^{n^2} y^n ; [y^l]theta3^2 = sum_{a+b=l} p^{a^2+b^2}
    def ycoef(sign,l):
        a=[0]*M
        r=int((M)**0.5)+3
        for x in range(-r,r+1):
            e=x*x+(l-x)**2
            if e<M: a[e]+=sign**((x+(l-x))%2) if sign==-1 else 1
        return a
    def th0sq(sign):
        a=[0]*M;r=int(M**0.5)+3
        for x in range(-r,r+1):
            for y in range(-r,r+1):
                e=x*x+y*y
                if e<M: a[e]+=(sign**((x+y)%2)) if sign==-1 else 1
        return a
    tot={0:[0]*M,1:[0]*M}
    for sign in (1,-1):
        inv=sinv(th0sq(sign),M)
        for l in (0,1):
            c=smul(ycoef(sign,l),inv,M)
            tot[l]=[x+y for x,y in zip(tot[l],c)]
    # theta2: y*(S(z))^2/S0^2, S=sum q^{n(n+1)/2}y^n ; in p: exponent n(n+1)
    def S2(l): # [y^l] S(z)^2
        a=[0]*M;r=int(M**0.5)+3
        for x in range(-r,r+1):
            e=x*(x+1)+(l-x)*(l-x+1)
            if 0<=e<M: a[e]+=1
        return a
    s0=S2(0); # not right: S0^2 = (sum_n q^{n(n+1)/2})^2 = sum over all y exponents -> need y=1
    s0sq=[0]*M;r=int(M**0.5)+3
    for x in range(-r,r+1):
        for y in range(-r,r+1):
            e=x*(x+1)+y*(y+1)
            if 0<=e<M: s0sq[e]+=1
    assert s0sq[0]==4
    s=[v//4 if v%4==0 else None for v in s0sq]
    assert None not in s
    inv=sinv(s,M)
    # theta2 term: y * S^2 / s0sq = (1/4) y*S^2/s ; [y^l] -> [y^{l-1}]S^2
    tot2={}
    for l in (0,1):
        c=smul(S2(l-1),inv,M)
        tot2[l]=c
    res={}
    for l in (0,1):
        for n in range(N):
            v=8*tot[l][2*n]+2*tot2[l][2*n]; assert tot[l][2*n+1]*4+tot2[l][2*n+1]==0
            D=4*n-l*l
            res[D]=v
    return res


def is3sq(D):
    if D % 3:
        return False
    m2 = D // 3
    return isqrt(m2) ** 2 == m2


def main():
    t0 = time.time()
    r = cD(N)
    Ds = sorted(D for D in r if D > 0)
    def viol(cond, mod):
        return [D for D in Ds if cond(D) and r[D] % mod]
    tests = {
        "a_5|D=>5|c": viol(lambda D: D % 5 == 0, 5),
        "b_D=1(3)=>3|c": viol(lambda D: D % 3 == 1, 3),
        "c_3|D,D!=3m^2=>3|c": viol(lambda D: D % 3 == 0 and not is3sq(D), 3),
        "c'_D=3m^2=>3 does not divide c": [D for D in Ds if is3sq(D) and r[D] % 3 == 0],
        "d_D=0,3,4(8)=>8|c": viol(lambda D: D % 8 in (0, 3, 4), 8),
    }
    fresh = {k: [D for D in v if D >= 6000][:5] for k, v in tests.items()}
    ok = all(not v for v in tests.values())
    ctrl = {}
    for p in (7, 11, 13):
        ctrl[f"p{p}|D=>p|c"] = bool(viol(lambda D, p=p: D % p == 0, p))
    for res in (1, 2, 3, 4):
        ctrl[f"5|c_for_D={res}(5)"] = bool(viol(lambda D, res=res: D % 5 == res, 5))
    ctrl["3|c_for_D=2(3)"] = bool(viol(lambda D: D % 3 == 2, 3))
    ctrl["8|c_for_D=7(8)"] = bool(viol(lambda D: D % 8 == 7, 8))
    ctrl["16|c_for_D=0,3,4(8)"] = bool(viol(lambda D: D % 8 in (0, 3, 4), 16))
    ctrl["c_without_3m^2_exclusion"] = bool(viol(lambda D: D % 3 == 0, 3))
    extra = {"max_D": Ds[-1], "cases_per_claim": {
        "a": sum(1 for D in Ds if D % 5 == 0), "b": sum(1 for D in Ds if D % 3 == 1),
        "c": sum(1 for D in Ds if D % 3 == 0), "d": sum(1 for D in Ds if D % 8 in (0, 3, 4))},
        "first_values": [(D, r[D]) for D in sorted(r) if D <= 15]}
    print(json.dumps({
        "id": "H14", "ok": bool(ok), "range": f"D<{4*N} (read off D<6000; fresh D in [6000,{4*N}))", "cases": sum(extra["cases_per_claim"].values()),
        "controls_failed": sum(ctrl.values()), "controls_total": len(ctrl), "seconds": round(time.time() - t0, 1),
        "detail": {"violations": {k: v[:5] for k, v in tests.items()}, "fresh_violations": fresh, "controls_refuted": ctrl, "extra": extra,
                   "note": "controls_failed = perturbed statements correctly refuted (want = controls_total). Verified to D<4N is evidence, not proof."}}))


if __name__ == "__main__":
    main()
