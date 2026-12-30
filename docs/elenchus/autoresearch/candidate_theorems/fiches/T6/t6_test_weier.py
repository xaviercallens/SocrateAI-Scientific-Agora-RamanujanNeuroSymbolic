"""T6: sanity checks of the Weierstrass relations in the s-normalisation (as series to x^200), and a first
certificate (identity Q for a = 1). Run: python -I t6_test_weier.py"""
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from t6weier import *
from t6poly import P, pmul, padd, pscal, pseries, THETA

rels = all_relations()
print("distinct nonzero relations:", len(rels))
random.seed(1)
bad = 0
sample = random.sample(range(len(rels)), 60)
for i in sample:
    Jp = s_to_J(rels[i][0])
    if any(pseries(Jp, 200)):
        bad += 1
print("random sample of 60 relations, nonzero as series to x^200:", bad)

# identity Q (a=1): J6*(J9*J6^2 - (J5+x J2)(J8 - x^2 J1)^2) + x J1 J8 W12 = 0
U = P((1, 0, {8: 1}), (-1, 2, {1: 1}))
V = P((1, 0, {6: 1}))
A = P((1, 0, {9: 1}))
B = P((1, 0, {5: 1}), (1, 1, {2: 1}))
W = padd(pmul(A, U), pscal(-1, pmul(B, V), 1))
Q = padd(pmul(V, padd(pmul(A, pmul(V, V)), pscal(-1, pmul(B, pmul(U, U))))), pscal(1, pmul(P((1, 0, {1: 1, 8: 1})), W), 1))
print("Q as series zero to x^200:", not any(pseries(Q, 200)))
Fs, common = J_to_s(Q)
cert = certificate(Fs, rels, verbose=True)
print("certificate:", cert and len(cert), cert and check_certificate(Fs, cert, rels))
if cert:
    for v, m, i in cert:
        print("  ", v, m, rels[i][1])
