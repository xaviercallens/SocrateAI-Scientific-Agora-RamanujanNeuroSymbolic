"""Shared by H162 to H164 (round 14): closed forms of dissection components, built factor by factor.

A closed form is (c, s, P, {r: e}): c x^s prod_r (x^r; x^P)_inf^e (e < 0 divides). Each (x^r; x^P)_inf and its inverse
is built once per length by r13_common.poch (one factor at a time, independent of rama_search), and products are
taken with the Kronecker multiplication of round5_lib. A sum of two products is two such forms. The series to
dissect are built here too, never by rama_search.product_series (the round-13 runs used that one)."""
from round5_lib import kmul
from r13_common import poch

_ATOMS: dict[tuple[int, int, int, int], list[int]] = {}


def atom(r: int, p: int, pw: int, n: int) -> list[int]:
    """(x^r; x^p)_inf^pw modulo x^n for pw = 1 or -1 (cached)."""
    key = (r, p, pw, n)
    if key not in _ATOMS:
        _ATOMS[key] = poch([(1, r, p, pw)], n)
    return _ATOMS[key]


def power_series(p: int, exps: dict[int, int], n: int) -> list[int]:
    """prod_r (x^r; x^p)_inf^exps[r] modulo x^n."""
    out = [1] + [0] * (n - 1)
    for r, e in sorted(exps.items()):
        a = atom(r, p, 1 if e > 0 else -1, n)
        for _ in range(abs(e)):
            out = kmul(out, a, n)
    return out


def form(f: tuple, n: int) -> list[int]:
    """c x^s prod_r (x^r; x^P)^e modulo x^n."""
    c, s, p, exps = f
    body = power_series(p, exps, n)
    return [0] * s + [c * x for x in body[:n - s]] if s < n else [0] * n


def atom_t(a: int, p: int) -> dict[int, int]:
    """The atom t_a[p] of rama_v3.atoms: (x^p; x^p) for a = 0, (x^a; x^p) when 2a = p, else (x^a, x^(p-a); x^p)."""
    if a == 0:
        return {p: 1}
    if 2 * a == p:
        return {a: 1}
    return {a: 1, p - a: 1}


def times_atoms(f: tuple, ta: int, tb: int) -> tuple:
    """f * t_ta / t_tb, as one closed form."""
    c, s, p, exps = f
    e = dict(exps)
    for r, k in atom_t(ta, p).items():
        e[r] = e.get(r, 0) + k
    for r, k in atom_t(tb, p).items():
        e[r] = e.get(r, 0) - k
    return (c, s, p, {r: k for r, k in e.items() if k})


def two(first: tuple, coef: int, shift: int, second: tuple, n: int) -> list[int]:
    """coef x^shift first + second (first already multiplied by its atoms)."""
    a = form((first[0] * coef, first[1] + shift, first[2], first[3]), n)
    b = form(second, n)
    return [x + y for x, y in zip(a, b)]


def inverse(a: list[int], n: int) -> list[int]:
    """1/a modulo x^n for a[0] = +-1, by Newton's iteration with kmul (exact)."""
    assert a[0] in (1, -1)
    b = [a[0]]
    m = 1
    while m < n:
        m = min(2 * m, n)
        ab = kmul(a[:m], b + [0] * (m - len(b)), m)
        corr = [-x for x in ab]
        corr[0] += 2
        b = kmul(b + [0] * (m - len(b)), corr, m)
    return b[:n]


def check_family(d: dict, s: list[int], si: list[int], n: int, old: int) -> dict:
    """Each closed form of d (an entry of r14_forms.FORMS) against the component of s or si = 1/s modulo d["m"]:
    equality over the first n coefficients, and over the new ones (index old to n - 1) separately."""
    m = d["m"]
    comp = {f"s r={r}": s[r::m][:n] for r in range(m)}
    comp.update({f"1/s r={r}": si[r::m][:n] for r in range(m)})
    out = {}
    for k, f in d["products"].items():
        got = form(f, n)
        out[k + " (single product)"] = {"all": got == comp[k], "new": got[old:] == comp[k][old:]}
    for x in d["twos"]:
        k = f"{x['of']} r={x['r']}"
        got = two(times_atoms(d["products"][x["base"]], x["ta"], x["tb"]), x["coef"], x["shift"], x["second"], n)
        out[k + " (sum of two products)"] = {"all": got == comp[k], "new": got[old:] == comp[k][old:]}
    return out


def perturbed(d: dict, s: list[int], si: list[int], n: int) -> dict:
    """The three controls of round 14, on the first single product and the first sum of two products of d:
    K1 the product with one more factor (x^1; x^P); K2 the sum with its first coefficient negated; K3 the sum with
    its second term one power of x later. Each value True when the perturbed form still agrees (must be False)."""
    m = d["m"]
    comp = {f"s r={r}": s[r::m][:n] for r in range(m)}
    comp.update({f"1/s r={r}": si[r::m][:n] for r in range(m)})
    k, f = next(iter(d["products"].items()))
    e = dict(f[3])
    e[1] = e.get(1, 0) + 1
    k1 = form((f[0], f[1], f[2], {r: v for r, v in e.items() if v}), n) == comp[k]
    x = d["twos"][0]
    kx = f"{x['of']} r={x['r']}"
    first = times_atoms(d["products"][x["base"]], x["ta"], x["tb"])
    k2 = two(first, -x["coef"], x["shift"], x["second"], n) == comp[kx]
    sec = x["second"]
    k3 = two(first, x["coef"], x["shift"], (sec[0], sec[1] + 1, sec[2], sec[3]), n) == comp[kx]
    return {f"K1 {k} with one more factor (x^1;x^{f[2]}) agrees": k1,
            f"K2 {kx} with its first coefficient negated agrees": k2,
            f"K3 {kx} with its second product one power of x later agrees": k3}


def quotient_series(p: int, num: list[int], den: list[int], n: int) -> list[int]:
    """prod_(r in num) (q^r; q^p) / prod_(r in den) (q^r; q^p) modulo q^n, from cached atoms."""
    e: dict[int, int] = {}
    for r in num:
        e[r] = e.get(r, 0) + 1
    for r in den:
        e[r] = e.get(r, 0) - 1
    return power_series(p, e, n)
