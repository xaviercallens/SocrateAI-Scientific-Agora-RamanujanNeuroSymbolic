"""T6: which single products are classical eta quotients prod_{d|21} (x^d;x^d)^{a_d}? (exponent of [r] must depend
only on gcd(r,21)). Otherwise they are generalized eta quotients prod eta_{21,r}^{e_r} (Robins). Also the weight-0
check: sum of J-exponents = 0. Run: python -I t6_eta.py"""
import os, sys, json
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
F = json.load(open(os.path.join(HERE, "t6_forms_J.json")))
F.update(json.load(open(os.path.join(HERE, "t6_sigma_forms.json"))))


def brackets(J):
    e = {}
    for r, v in J.items():
        r = int(r)
        for rr in ({r, 21 - r} if r != 7 else {7, 14}):
            e[rr] = e.get(rr, 0) + v
        e[21] = e.get(21, 0) + v
    return e


def is_eta(e):
    by = {}
    for r in range(1, 22):
        g = gcd(r, 21)
        by.setdefault(g, set()).add(e.get(r, 0))
    return all(len(s) == 1 for s in by.values())


n_eta = 0
for k, terms in sorted(F.items()):
    for t in terms:
        e = brackets(t["J"])
        deg = sum(t["J"].values())
        et = is_eta(e)
        n_eta += et
        print(f"{k:14s} c={t['c']:+d} x^{t['xshift']}  J-degree {deg}  classical eta quotient: {et}")
print("classical eta quotients among all terms:", n_eta)
