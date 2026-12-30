"""T6: the symmetry sigma: s(r) -> s(5r) (r -> 2r on the residues mod 7 up to sign). It sends
theta^_1 -> theta^_2 -> -theta^_3 -> -theta^_1 (normalised thetas), preserves the Weierstrass relations, hence sends
R^_71 -> -R^_72 -> R^_73 -> R^_71. This script (i) checks the action on the thetas, (ii) checks that every term of
the six R71 forms has weight beta = 0 (it is a constant-coefficient monomial in the s(r)), (iii) transports the six
R71 forms to R72 and R73 and compares with the actual components (cheap exact check: residue numerator against
G * N_den, both bracket products, to x^LIM), (iv) writes the transported form of the component R72 1/s r=2, for
which round 13 found no closed form, to t6_sigma_forms.json. Run: python -I t6_sigma.py"""
import os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from t6lib import red, c as cexp, bracket, add, scal, shift
from t6poly import THETA, numerators, pseries

HERE = os.path.dirname(os.path.abspath(__file__))
LIM = int(sys.argv[1]) if len(sys.argv) > 1 else 3000
KAPPA = {1: Fr(104, 42), 2: Fr(108, 42), 3: Fr(110, 42)}
NAMES = {"R71": (2, 1), "R72": (3, 2), "R73": (1, 3)}
EPS = {"R71": -1, "R72": -1, "R73": 1}   # sigma(R^_src) = EPS * R^_next
NEXT = {"R71": "R72", "R72": "R73", "R73": "R71"}

# (i) theta^_a in s-language: theta_a = x^kappa_a * (sum of +-s(r))
def theta_hat(a):
    out = {}
    for i, T in enumerate(THETA[a]):
        for (k, e), cf in T.items():
            r = e.index(1) + 1
            ex = Fr(k) + Fr(i, 3) - KAPPA[a] - cexp(r)   # must be 0
            assert ex == 0, (a, r, ex)
            out[r] = out.get(r, 0) + cf
    return out


def sigma_lin(th):
    out = {}
    for r, cf in th.items():
        sg, r0 = red(5 * r)
        out[r0] = out.get(r0, 0) + sg * cf
    return out


th = {a: theta_hat(a) for a in (1, 2, 3)}
print("theta^_a as combinations of s(r):", th)
for a, (b, sgn) in {1: (2, 1), 2: (3, -1), 3: (1, 1)}.items():
    print(f"sigma(theta^_{a}) = {sigma_lin(th[a])} ;  {'+' if sgn > 0 else '-'}theta^_{b} = { {r: sgn * v for r, v in th[b].items()} }")

FORMS = json.load(open(os.path.join(HERE, "t6_forms_J.json")))


def comp_key(name, lab, i):
    return f"{name}|{lab} r={i}"


def transport(name, lab, i, terms):
    num, den = NAMES[name] if lab == "s" else NAMES[name][::-1]
    dst = NEXT[name]
    num2, den2 = NAMES[dst] if lab == "s" else NAMES[dst][::-1]
    out = []
    iprime = None
    for t in terms:
        e = {int(r): v for r, v in t["J"].items()}
        beta = Fr(t["xshift"]) + Fr(i, 3) - (KAPPA[num] - KAPPA[den]) - sum(v * cexp(r) for r, v in e.items())
        assert beta == 0, ("beta", name, lab, i, beta)
        sign = 1
        e2 = {}
        for r, v in e.items():
            sg, r0 = red(5 * r)
            sign *= sg ** (v % 2)
            e2[r0] = e2.get(r0, 0) + v
        gamma = (KAPPA[num2] - KAPPA[den2]) + sum(v * cexp(r) for r, v in e2.items())
        ip = int((gamma * 3) % 3)
        k2 = gamma - Fr(ip, 3)
        assert k2.denominator == 1, gamma
        if iprime is None:
            iprime = ip
        assert ip == iprime
        out.append({"c": EPS[name] * sign * t["c"], "xshift": int(k2), "J": {r: v for r, v in e2.items() if v}, "[21]^": 0})
    return dst, iprime, out


def check_form(name, lab, i, terms, lim):
    """residue_i(theta_num conj(theta_den)) == G * N_den, as series to x^lim (all bracket products)."""
    num, den = NAMES[name] if lab == "s" else NAMES[name][::-1]
    res = numerators(num, den)[i]
    off = max(0, -min(t["xshift"] for t in terms))
    lhs = shift(pseries(res, lim), off, lim)
    # N_den as brackets
    nb = {}
    for n in range(1, 22):
        if n % 7 in (0, den % 7, (-den) % 7) and n % 3 != 0:
            nb[n] = nb.get(n, 0) + 1
        if (3 * n) % 7 in (0, den % 7, (-den) % 7):
            nb[n] = nb.get(n, 0) + 3
    rhs = [0] * lim
    for t in terms:
        ex = dict(nb)
        for r, v in t["J"].items():
            r = int(r)
            for rr in ({r, 21 - r} if r != 7 else {7, 14}):
                ex[rr] = ex.get(rr, 0) + v
            ex[21] = ex.get(21, 0) + v
        rhs = add(rhs, scal(t["c"], shift(bracket(ex, lim), t["xshift"] + off, lim)))
    return lhs == rhs


new = {}
print(f"\nTransport of the six R71 forms by sigma and sigma^2 (exact check to x^{LIM}):")
for lab in ("s", "1/s"):
    for i in range(3):
        k = comp_key("R71", lab, i)
        terms = FORMS[k]
        name, ii = "R71", i
        print(f"{k}: {len(terms)} term(s), own check {check_form('R71', lab, i, terms, LIM)}")
        for step in (1, 2):
            dst, ip, terms2 = transport(name, lab, ii, terms)
            k2 = comp_key(dst, lab, ip)
            ok = check_form(dst, lab, ip, terms2, LIM)
            norm_ = lambda L: sorted((u['c'], u['xshift'], tuple(sorted((int(a), b) for a, b in u['J'].items()))) for u in L)
            same = (k2 in FORMS) and norm_(FORMS[k2]) == norm_(terms2)
            print(f"   sigma^{step} -> {k2}: transported form correct {ok}; identical to round-13 form: {same}"
                  + ("" if k2 in FORMS else "   [NO round-13 form: new candidate]"))
            if k2 not in FORMS:
                new[k2] = terms2
                print("      ", terms2)
            name, ii, terms = dst, ip, terms2
json.dump(new, open(os.path.join(HERE, "t6_sigma_forms.json"), "w"), indent=1)


# all 17 round-13 forms transported by sigma and sigma^2: every candidate obtained for the missing component
print(f"\nAll round-13 forms transported (sigma, sigma^2); candidates for the missing component R72|1/s r=2:")
cands = []
for k, terms in FORMS.items():
    name, rest = k.split("|")
    lab, rr = rest.split(" r=")
    ii = int(rr)
    nm, tt = name, terms
    for step in (1, 2):
        nm2, ip, tt2 = transport(nm, lab, ii, tt)
        if f"{nm2}|{lab} r={ip}" == "R72|1/s r=2":
            ok = check_form(nm2, lab, ip, tt2, LIM)
            print(f"   from {k} by sigma^{step}: correct {ok}; shifts {[u['xshift'] for u in tt2]}; {tt2}")
            cands.append(tt2)
        nm, ii, tt = nm2, ip, tt2
