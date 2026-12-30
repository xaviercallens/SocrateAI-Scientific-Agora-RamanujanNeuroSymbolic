"""T6 (H163): the proof pipeline, for the 18 components of the 3-dissections of R_(7,t) and 1/R_(7,t).

  1. theta_a = T0 + q T1 + q^2 T2 (Jacobi triple product split mod 3) -- checked as series in t6_split_norm.py;
  2. the norm N_a = theta_a(q) theta_a(wq) theta_a(w^2 q) = T0^3 + x T1^3 + x^2 T2^3 - 3x T0T1T2 equals the bracket
     product given by the product formula (roots of unity) -- exponents recomputed here;
  3. Lemma W: W_ab := (x;x)_inf (x^b,x^(7-b),x^7;x^7)_inf equals an explicit quadratic polynomial in the J_r; proved
     from N_a by a polynomial identity  m * (W_poly * Dw - N_a * Nw) = 0  certified by Weierstrass relations;
  4. each component: residue_i(theta_num * conj(theta_den)) = G * N_den, rewritten with N_den = W_ab * R, reduced
     (common monomials and the factor W removed with sympy) to a polynomial identity F = 0, and m * F certified as an
     explicit Q-linear combination of monomial multiples of Weierstrass three-term relations.
Every certificate is re-checked by exact expansion, and every identity is also checked as a power series.
Run: python -I t6_proof.py   (writes t6_proof.txt via redirection, t6_certificates.json)"""
import os, sys, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sympy as sp
from fractions import Fraction as Fr
from t6lib import bracket, bracket_to_J, add, scal, shift, mul, inv, dissect
from t6poly import THETA, numerators, norm, pseries, pstr, P, padd, pmul, pscal
from t6weier import all_relations, J_to_s, s_to_J, certificate, check_certificate, monomials, smono, red

HERE = os.path.dirname(os.path.abspath(__file__))
NS = 300  # series sanity checks to x^NS
x = sp.Symbol("x")
Js = sp.symbols("J1:11")
rels = all_relations()

# ---- Weierstrass relations: sanity as series
bad = sum(1 for r, _ in rels if any(pseries(s_to_J(r), NS)))
print(f"[W] {len(rels)} distinct three-term relations (a,b,c,d in (1/2)Z, 0..21); nonzero as series to x^{NS}: {bad}")


def tosym(p):
    return sp.Add(*[cf * x**k * sp.Mul(*[Js[i]**v for i, v in enumerate(e)]) for (k, e), cf in p.items()])


def fromsym(expr):
    expr = sp.expand(expr)
    out = {}
    for term in sp.Add.make_args(expr):
        if term == 0:
            continue
        cf, rest = term.as_coeff_Mul()
        pw = rest.as_powers_dict()
        k = int(pw.get(x, 0))
        e = tuple(int(pw.get(Js[i], 0)) for i in range(10))
        out[(k, e)] = out.get((k, e), 0) + int(cf)
    return {a: b for a, b in out.items() if b}


def jmono_sym(d):
    return sp.Mul(*[Js[r - 1]**v for r, v in d.items()])


def theta_brackets(b):
    """(x^b, x^(7-b), x^7; x^7)_inf as brackets mod 21."""
    return {n: 1 for n in range(1, 22) if n % 7 in (0, b % 7, (-b) % 7)}


def norm_brackets(a):
    e = {}
    for n in range(1, 22):
        if n % 7 in (0, a % 7, (-a) % 7) and n % 3 != 0:
            e[n] = e.get(n, 0) + 1
        if (3 * n) % 7 in (0, a % 7, (-a) % 7):
            e[n] = e.get(n, 0) + 3
    return e


def jform(br):
    d, f = bracket_to_J(br)
    return d, f


MULTS = [tuple(0 for _ in range(10))]
_e7 = [0] * 10; _e7[6] = 1
MULTS.append(tuple(_e7))
for i in range(10):
    m = [0] * 10; m[i] += 1
    if tuple(m) not in MULTS:
        MULTS.append(tuple(m))
for i in range(10):
    m = list(_e7); m[i] += 1
    MULTS.append(tuple(m))


def prove_poly(Fp, label, maxtries=None):
    """certificate for m*F, F a J-polynomial (homogeneous). Returns dict."""
    if not Fp:
        return {"label": label, "trivial": True}
    assert not any(pseries(Fp, NS)), f"{label}: identity false as series!"
    Fs, _ = J_to_s(Fp)
    deg = sum(next(iter(Fs)))
    t = time.time()
    for m in MULTS[:maxtries]:
        F = {tuple(a + b for a, b in zip(m, e)): v for e, v in Fs.items()}
        if deg + sum(m) < 4:
            continue
        cert = certificate(F, rels)
        if cert:
            ok = check_certificate(F, cert, rels)
            return {"label": label, "degree": deg, "multiplier": m, "terms": len(cert), "checked": ok,
                    "seconds": round(time.time() - t, 1),
                    "cert": [[str(v), list(mm), list(rels[i][1])] for v, mm, i in cert],
                    "F_s": [[list(k), str(v)] for k, v in Fs.items()]}
    return {"label": label, "degree": deg, "failed": True}


def reduce_identity(lhs_poly, rhs_sym, W_sym):
    """lhs (J-poly) - rhs (sympy, Laurent in J) = 0  ->  polynomial factor F after removing monomials and W."""
    expr = sp.together(tosym(lhs_poly) - rhs_sym)
    num, den = sp.fraction(expr)
    num = sp.expand(num)
    if num == 0:
        return {}, []
    c, facs = sp.factor_list(num)
    keep = []
    removed = []
    for f, mlt in facs:
        if f.is_Symbol or (f.is_Pow and f.base.is_Symbol):
            removed.append(str(f))
            continue
        if sp.expand(f - W_sym) == 0 or sp.expand(f + W_sym) == 0:
            removed.append("W")
            continue
        keep.append(f**mlt)
    F = sp.expand(sp.Mul(*keep))
    return fromsym(F), removed


report = {"lemmaW": [], "components": []}
PAIRS = {1: 2, 2: 3, 3: 1}  # theta_a -> theta_(2a mod 7, folded)
Wpoly = {}
Rmono = {}
print("\n== Norms (product side recomputed; polynomial side from the splitting)")
for a in (1, 2, 3):
    nb = norm_brackets(a)
    ok = pseries(norm(a), NS) == bracket(nb, NS)
    print(f"N_{a} = {pstr(norm(a))}\n     = brackets {nb}   series check to x^{NS}: {ok}")

print("\n== Lemma W:  W_ab := (x;x)_inf (x^b, x^(7-b), x^7; x^7)_inf as a quadratic polynomial in the J_r")
# the quadratic: residue-0 cross term, read off from the factorisation of theta_b * conj(theta_a) residues
for a, b in PAIRS.items():
    Wq = {1: Js[7]*Js[8] - x*Js[4]*Js[5] - x**2*Js[1]*Js[5] - x**2*Js[0]*Js[8],
          2: Js[8]*Js[9] - x*Js[3]*Js[8] - x**2*Js[2]*Js[4] - x**3*Js[1]*Js[2],
          3: Js[5]*Js[9] - x*Js[2]*Js[7] - x*Js[3]*Js[5] + x**3*Js[0]*Js[2]}[a]
    Wp = fromsym(Wq)
    ser = pseries(Wp, NS)
    E_br = {n: 1 for n in range(1, 22)}
    tb = theta_brackets(b)
    wb = {n: E_br.get(n, 0) + tb.get(n, 0) for n in range(1, 22)}
    ok = ser == bracket(wb, NS)
    Wpoly[(a, b)] = (Wq, Wp)
    dW, fW = jform(wb)
    # ratio N_a / W and N_b / W as J-monomials
    for den in (a, b):
        dN, fN = jform(norm_brackets(den))
        assert fN == fW, "[21] exponents differ"
        R = {r: dN.get(r, 0) - dW.get(r, 0) for r in set(dN) | set(dW)}
        Rmono[(a, b, den)] = {r: v for r, v in R.items() if v}
    print(f"W_{a}{b} = {pstr(Wp)} = (x;x)(x^{b},x^{7-b},x^7;x^7)   [series to x^{NS}: {ok}]")
    print(f"     N_{a} = W_{a}{b} * {Rmono[(a, b, a)]},  N_{b} = W_{a}{b} * {Rmono[(a, b, b)]}")
    # polynomial identity: W * den(R) = N_a * ...  i.e. N_a - W*R = 0
    R = Rmono[(a, b, a)]
    Fp, removed = reduce_identity(norm(a), Wq * jmono_sym(R), Wq)
    res = prove_poly(Fp, f"lemma W_{a}{b}: N_{a} = W_{a}{b} * R")
    res["identity"] = pstr(Fp)
    report["lemmaW"].append(res)
    print(f"     certificate: degree {res.get('degree')}, multiplier {res.get('multiplier')}, terms {res.get('terms')}, "
          f"checked {res.get('checked')}, failed {res.get('failed', False)}")

# ---- components
FORMS = json.load(open(os.path.join(HERE, "t6_forms_J.json")))
extra = os.path.join(HERE, "t6_sigma_forms.json")
if os.path.exists(extra):
    FORMS.update(json.load(open(extra)))
names = {"R71": (2, 1), "R72": (3, 2), "R73": (1, 3)}
print("\n== Components:  residue_i(theta_num conj(theta_den)) = G * N_den, N_den = W * R")
for key, (bb, aa) in names.items():
    a = aa
    b = PAIRS[a]
    assert b == bb
    Wq, Wp = Wpoly[(a, b)]
    for lab, (nn, dd) in (("s", (b, a)), ("1/s", (a, b))):
        num = numerators(nn, dd)
        for i in range(3):
            k = f"{key}|{lab} r={i}"
            if k not in FORMS:
                print(f"{k}: no closed form available")
                continue
            G = sp.Add(*[t["c"] * x**t["xshift"] * jmono_sym({int(r): v for r, v in t["J"].items()}) for t in FORMS[k]])
            R = Rmono[(a, b, dd)]
            rhs = G * Wq * jmono_sym(R)
            Fp, removed = reduce_identity(num[i], rhs, Wq)
            res = prove_poly(Fp, k)
            res["removed_factors"] = removed
            res["identity"] = pstr(Fp)
            report["components"].append(res)
            print(f"{k:12s} {len(FORMS[k])} term(s); reduced identity degree {res.get('degree', 0)} "
                  f"(removed {removed}); multiplier {res.get('multiplier')}; certificate terms {res.get('terms')}; "
                  f"checked {res.get('checked', res.get('trivial'))}; failed {res.get('failed', False)}")

json.dump(report, open(os.path.join(HERE, "t6_certificates.json"), "w"), indent=0)
nfail = sum(1 for r in report["lemmaW"] + report["components"] if r.get("failed"))
print(f"\nfailures: {nfail}")

