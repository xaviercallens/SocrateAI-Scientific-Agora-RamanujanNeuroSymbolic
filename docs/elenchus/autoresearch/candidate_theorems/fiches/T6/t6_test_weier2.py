"""T6: try certificates for m*Q, m a monomial of degree 1 or 2. Run: python -I t6_test_weier2.py"""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t6weier import *
from t6poly import P, pmul, padd, pscal, pseries

rels = all_relations()
U = P((1, 0, {8: 1}), (-1, 2, {1: 1}))
V = P((1, 0, {6: 1}))
A = P((1, 0, {9: 1}))
B = P((1, 0, {5: 1}), (1, 1, {2: 1}))
W = padd(pmul(A, U), pscal(-1, pmul(B, V), 1))
Q = padd(pmul(V, padd(pmul(A, pmul(V, V)), pscal(-1, pmul(B, pmul(U, U))))), pscal(1, pmul(P((1, 0, {1: 1, 8: 1})), W), 1))
Fs, _ = J_to_s(Q)
for deg in (1, 2):
    for m in monomials(deg):
        F = {tuple(a + b for a, b in zip(m, e)): v for e, v in Fs.items()}
        t = time.time()
        cert = certificate(F, rels)
        if cert:
            print("multiplier", m, "certificate with", len(cert), "terms, check", check_certificate(F, cert, rels), round(time.time() - t, 1), "s")
            break
    else:
        print("degree", deg, "no certificate")
        continue
    break
