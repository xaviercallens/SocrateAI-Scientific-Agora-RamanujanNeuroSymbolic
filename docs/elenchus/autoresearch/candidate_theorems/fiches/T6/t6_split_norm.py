"""T6 step 1: splitting of theta_a mod 3, the three norms, and the 17 forms of r14_forms.py rewritten in the
J_r language. Run: python -I t6_split_norm.py  (writes nothing; print goes to t6_split_norm.txt)."""
import ast, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from t6lib import *

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
FORMS_PATH = os.path.join(ROOT, "experiments", "r14_forms.py")


def load_forms():
    src = open(FORMS_PATH, encoding="utf8").read()
    tree = ast.parse(src)
    for node in tree.body:
        if isinstance(node, ast.Assign) and node.targets[0].id == "FORMS":
            return ast.literal_eval(node.value)


N = 400          # coefficients in x
NQ = 3 * N       # coefficients in q


def theta_q(a, n):
    """(q^a, q^(7-a), q^7; q^7)_inf mod q^n."""
    return bracket({a: 1, 7 - a: 1, 7: 1}, n, p=7)


def from_parts(parts, n):
    """sum_i q^i F_i(q^3) from parts F_0,F_1,F_2 (lists in x)."""
    out = [0] * n
    for i, F in enumerate(parts):
        for k, v in enumerate(F):
            if 3 * k + i < n:
                out[3 * k + i] += v
    return out


Js = {r: J(r, N) for r in range(1, 11)}
x = [0, 1] + [0] * (N - 2)
X = lambda k: shift([1] + [0] * (N - 1), k, N)

# splitting: theta_a = J(a+7) - q^a J(7-a) - q^(7-a) J(a)
split = {
    1: [add(Js[8], scal(-1, shift(Js[1], 2, N))), scal(-1, Js[6]), [0] * N],
    2: [Js[9], [0] * N, scal(-1, add(Js[5], shift(Js[2], 1, N)))],
    3: [add(Js[10], scal(-1, shift(Js[4], 1, N))), scal(-1, shift(Js[3], 1, N)), [0] * N],
}
print("== Splitting of theta_a modulo 3 (to q^%d)" % NQ)
for a in (1, 2, 3):
    ok = theta_q(a, NQ) == from_parts(split[a], NQ)
    print(f"theta_{a}: {ok}")

# norms
print("== Norms N_a = prod_{w^3=1} theta_a(wq), as polynomials and as bracket products (to x^%d)" % N)


def norm_brackets(a):
    e = {}
    for n in range(1, 22):
        if n % 7 in (0, a % 7, (-a) % 7) and n % 3 != 0:
            e[n] = e.get(n, 0) + 1
        if (3 * n) % 7 in (0, a % 7, (-a) % 7):
            e[n] = e.get(n, 0) + 3
    return e


def cube(a):
    return mul(a, mul(a, a, N), N)


U1, V1 = split[1][0], scal(-1, split[1][1])  # theta1 = U1 - q V1
A2, B2 = split[2][0], scal(-1, split[2][2])  # theta2 = A2 - q^2 B2
U3, V3 = split[3][0], scal(-1, split[3][1])
polyN = {1: add(cube(U1), scal(-1, shift(cube(V1), 1, N))),
         2: add(cube(A2), scal(-1, shift(cube(B2), 2, N))),
         3: add(cube(U3), scal(-1, shift(cube(V3), 1, N)))}
NB = {}
for a in (1, 2, 3):
    e = norm_brackets(a)
    NB[a] = e
    ok = polyN[a] == bracket(e, N)
    print(f"N_{a} = {dict(sorted(e.items()))}  : {ok}   J-form: {bracket_to_J(e)}")

# direct components
print("== The 17 forms (r14_forms.py) against the direct 3-dissection, and in the J language")
F = load_forms()
th = {a: theta_q(a, NQ) for a in (1, 2, 3)}
quot = {"R71": (2, 1), "R72": (3, 2), "R73": (1, 3)}


def series_div(a, b, n):
    return mul(a, inv(b, n), n)


def form_series(f, n):
    cc, s, p, ex = f
    return shift(scal(cc, bracket(ex, n)), s, n)


def times_atoms(f, ta, tb):
    cc, s, p, exps = f
    e = dict(exps)
    def at(a):
        if a == 0:
            return {p: 1}
        if 2 * a == p:
            return {a: 1}
        return {a: 1, p - a: 1}
    for r, k in at(ta).items():
        e[r] = e.get(r, 0) + k
    for r, k in at(tb).items():
        e[r] = e.get(r, 0) - k
    return (cc, s, p, {r: k for r, k in e.items() if k})


def describe(f):
    cc, s, p, ex = f
    j = bracket_to_J(ex)
    if j is None:
        return None
    d, ff = j
    return {"c": cc, "xshift": s, "J": dict(sorted(d.items())), "[21]^": ff}


ALL = {}
for key, (num, den) in quot.items():
    R = series_div(th[num], th[den], NQ)
    Ri = series_div(th[den], th[num], NQ)
    comps = {f"s r={i}": dissect(R)[i][:N] for i in range(3)}
    comps.update({f"1/s r={i}": dissect(Ri)[i][:N] for i in range(3)})
    d = F[key]
    for k, f in d["products"].items():
        ok = form_series(f, N) == comps[k]
        print(f"{key} {k:8s} single  {ok}  {describe(f)}")
        ALL[(key, k)] = [describe(f)]
    for t in d["twos"]:
        k = f"{t['of']} r={t['r']}"
        first = times_atoms(d["products"][t["base"]], t["ta"], t["tb"])
        first = (first[0] * t["coef"], first[1] + t["shift"], first[2], first[3])
        ok = add(form_series(first, N), form_series(t["second"], N)) == comps[k]
        print(f"{key} {k:8s} sum     {ok}  {describe(first)}  +  {describe(t['second'])}")
        ALL[(key, k)] = [describe(first), describe(t["second"])]

if __name__ == "__main__":
    import json
    out = {f"{a}|{b}": v for (a, b), v in ALL.items()}
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "t6_forms_J.json"), "w"), indent=1)
