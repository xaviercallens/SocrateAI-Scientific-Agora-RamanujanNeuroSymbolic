#!/usr/bin/env python3
"""H10 round 2 falsification battery on h_n mod m (independent implementation h10_round2.h_modm), n < N.
Perturbations that should FAIL: other primes, class 0 and +1, shifted discriminant (1-8n+k), p^2, wrong sign class."""
import json, sys, time
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from h10_round2 import h_modm, legendre
N = int(sys.argv[1]) if len(sys.argv) > 1 else 20000
t0 = time.time()
base = (3, 5, 7, 11, 23)
others = (13, 17, 19, 29, 31, 37)
m = 4
for p in base: m *= p * p
for p in others: m *= p
h, mm = h_modm(N, m)
r = {"N": N}
def viol(p, cls, mod=None, shift=0):
    mod = mod or p
    sel = [n for n in range(1, N) if legendre(1 - 8 * n + shift, p) == cls]
    bad = [n for n in sel if h[n] % mod]
    return {"cases": len(sel), "violations": len(bad), "first": bad[:3]}
r["claim_class_-1"] = {p: viol(p, -1) for p in base}
r["claim_p2_class_-1"] = {p: viol(p, -1, p * p) for p in base}      # divisibility by p^2: expect fails (except maybe p=3?)
r["class_0"] = {p: viol(p, 0) for p in base}
r["class_+1"] = {p: viol(p, 1) for p in base}
r["other_primes_class_-1"] = {p: viol(p, -1) for p in others}
r["shifted_disc"] = {p: {k: viol(p, -1, shift=k)["violations"] for k in (8, 16, -8, 1, 2)} for p in base}
r["seconds"] = round(time.time() - t0, 1)
print(json.dumps(r))
