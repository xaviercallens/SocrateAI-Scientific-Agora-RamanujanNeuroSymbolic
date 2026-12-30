"""T6: analogues of the H161 'determinant' D = A1 B0 - x A2 B2 (Baxter's order parameter in the hard-hexagon
reading of H161), for the three quotients R_(7,t): all combinations C_i B_j with i + j = 1 (mod 3), tested for being
a single product of period 21 (to x^N). Run: python -I t6_D.py"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t6lib import bracket, mul, inv, add, scal, shift, dissect
from t6poly import as_bracket

N = 240
NQ = 3 * N


def theta_q(a, n):
    return bracket({a: 1, 7 - a: 1, 7: 1}, n, p=7)


th = {a: theta_q(a, NQ) for a in (1, 2, 3)}
for name, (nu, de) in {"R71": (2, 1), "R72": (3, 2), "R73": (1, 3)}.items():
    R = mul(th[nu], inv(th[de], NQ), NQ)
    Ri = mul(th[de], inv(th[nu], NQ), NQ)
    C = [c[:N] for c in dissect(R)]
    B = [b[:N] for b in dissect(Ri)]
    # R * (1/R) = 1  =>  residue 1:  C0B1 + C1B0 + x C2B2 = 0 ; residue 2: C0B2 + C2B0 + C1B1 = 0
    for (i, j), (k, l) in [((1, 0), (2, 2)), ((0, 1), (2, 2)), ((2, 0), (1, 1)), ((0, 2), (1, 1)), ((1, 2), (0, 0)), ((2, 1), (0, 0))]:
        # D_{ij,kl} = C_i B_j - x^e C_k B_l with e making it homogeneous: e = (i+j - k-l)//3 sign chosen
        e = (k + l - (i + j)) // 3 if (k + l - (i + j)) % 3 == 0 else None
        if e is None:
            continue
        a1 = mul(C[i], B[j], N)
        a2 = shift(mul(C[k], B[l], N), e, N) if e >= 0 else None
        if a2 is None:
            continue
        for sg in (1, -1):
            d = add(a1, scal(sg, a2))
            pr = as_bracket(d, N)
            if pr:
                print(f"{name}: C{i}B{j} {'+' if sg > 0 else '-'} x^{e} C{k}B{l} = {pr}")
