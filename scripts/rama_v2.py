#!/usr/bin/env python3
"""RAMA v2: three stages added to `rama_search.py` after round 11 of the autoresearch loop.

The proposals are in docs/elenchus/rama/ROUND11_PROPOSALS.md (P1, P2, P3 and the canary of P6), as revised after
the reading of round 11 by a model of another family. What each stage does:

* P1, the compiler (`compile_spec`): the ledger stores 40 coefficients per sequence, and the product search needs
  3P + 4 of them for a period P. Most entries come with a written left side. A spec is that left side as a
  structured list of terms (a sum over n of q^(quadratic in n) times finite q-Pochhammer symbols, or a residue
  class of a product), read once from the ledger's transcription of the page. `compiler_gate` checks every spec
  against the 40 coefficients of the ledger, so that a spec that copied a wrong reading is caught, and refuses
  a canary (a spec with one exponent changed by 1): if the canary passes, the gate is void.
* P2, the theta-sum stage (`theta_stage`): many entries are N / D with D a theta function from a short list and
  N a sum of at most two terms +-x^e f(s_a x^a, s_b x^b), where f is Ramanujan's theta function and the signs
  s_a, s_b are free (the Rogers-Slater numerators of page 54 have positive arguments). N is identified on the
  first two thirds of the coefficients only, from its first non-zero terms, and checked on the rest.
* P3, the dissection stage (`dissection_stage`): the series and its reciprocal are split into residue classes
  modulo m = 2, 3, 5, 7, and each component goes to the product search and the theta-sum stage.

The product search itself is `rama_search.search`, called with a larger `max_period`; its decoys of class D are
now built with periods above that limit (`rama_search.decoys(..., d_periods=...)`).

What a result is NOT: a proof, or a discovery. A stage that accepts says that finitely many coefficients agree
with a closed form; the status written is OPEN. Every closed form found on the ledger is, so far, one that
Ramanujan wrote on the page.

    python3 scripts/rama_v2.py --selftest     # calibrations, decoys, canaries; exit 1 if any fails
    python3 scripts/rama_v2.py --gate         # every spec against the 40 ledger coefficients
"""
from __future__ import annotations

import argparse
import json
import random
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rama_search as rs  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SPECS = ROOT / "docs" / "elenchus" / "rama" / "compiled_specs.json"
MAX_PERIOD_V2 = 24
MAX_TERMS = 2          # at most two theta functions in a numerator
FIRST_DEGREES = 24     # fast pass: the parameters of the first theta function are among the first 24 non-zero degrees
SLOW_BOUND = 80        # slow pass (only if the fast one finds nothing): every a <= b <= 80


# --------------------------------------------------------------------------------------------------------------
# exact integer series
# --------------------------------------------------------------------------------------------------------------
def mul(a: list[int], b: list[int], n: int) -> list[int]:
    out = [0] * n
    for i, x in enumerate(a[:n]):
        if x:
            for j, y in enumerate(b[:n - i]):
                if y:
                    out[i + j] += x * y
    return out


def inverse(a: list[int], n: int) -> list[int]:
    """1/a modulo x^n; needs a_0 = +-1, so that the inverse has integer coefficients."""
    if a[0] not in (1, -1):
        raise ValueError("inverse needs a leading coefficient +-1")
    out = [0] * n
    out[0] = a[0]
    for k in range(1, n):
        out[k] = -a[0] * sum(a[j] * out[k - j] for j in range(1, min(k, len(a) - 1) + 1))
    return out


def times_factor(s: list[int], sigma: int, start: int, n: int, invert: bool) -> list[int]:
    """s * (1 - sigma x^start) or s / (1 - sigma x^start), modulo x^n, in place on a copy."""
    s = list(s)
    if start <= 0:
        raise ValueError("a factor (1 - sigma x^k) needs k >= 1")
    if invert:
        for i in range(start, n):
            s[i] += sigma * s[i - start]
    else:
        for i in range(n - 1, start - 1, -1):
            s[i] -= sigma * s[i - start]
    return s


def theta(a: int, b: int, sa: int, sb: int, n: int) -> list[int]:
    """Ramanujan's f(sa x^a, sb x^b) = sum over k in Z of (sa x^a)^(k(k+1)/2) (sb x^b)^(k(k-1)/2), modulo x^n."""
    out = [0] * n
    k = 0
    while True:
        e_pos = (a * k * (k + 1) + b * k * (k - 1)) // 2              # the term of index k >= 0
        e_neg = (a * k * (k + 1) + b * (k + 1) * (k + 2)) // 2        # the term of index -k-1
        if e_pos >= n and e_neg >= n:
            break
        if e_pos < n:
            out[e_pos] += sa ** (k * (k + 1) // 2) * sb ** (k * (k - 1) // 2)
        if e_neg < n:
            out[e_neg] += sa ** (k * (k + 1) // 2) * sb ** ((k + 1) * (k + 2) // 2)
        k += 1
    return out


def denominators(n: int) -> dict[str, list[int]]:
    """The theta functions tried as denominators by the theta-sum stage. Each is itself a theta function, so a
    numerator over one of them is a quotient of theta functions."""
    return {"f(-x)": theta(1, 2, -1, -1, n), "f(-x^2)": theta(2, 4, -1, -1, n),
            "phi(-x)": theta(1, 1, -1, -1, n), "phi(-x^2)": theta(2, 2, -1, -1, n),
            "psi(-x)": theta(1, 3, -1, -1, n)}


# --------------------------------------------------------------------------------------------------------------
# P1: the compiler
# --------------------------------------------------------------------------------------------------------------
def _exponent(exp: list[int], k: int) -> int:
    a, b, c, d = exp
    num = a * k * k + b * k + c
    if num % d:
        raise ValueError(f"exponent ({a} n^2 + {b} n + {c})/{d} is not an integer at n = {k}")
    return num // d


def _poch_into(s: list[int], fac: list[int], k: int, n: int, invert: bool) -> list[int] | None:
    """Multiply (or divide) s by (sigma x^(s0 + s1 k); x^step)_(u k + v). A factor at x^0 is the constant 1 - sigma:
    if sigma = 1 the symbol is zero (None is returned), if sigma = -1 the factor is 2 (reading of round 12,
    finding 2: the first version returned None for both)."""
    sigma, s0, s1, step, u, v = fac
    length = u * k + v
    if length < 0:
        raise ValueError("negative length of a q-Pochhammer symbol")
    start = s0 + s1 * k
    for j in range(length):
        e = start + j * step
        if e >= n:
            break
        if e == 0:
            if sigma == 1:
                return None
            if invert:
                if any(x % 2 for x in s):
                    raise ValueError("division by 2 leaves a non-integer coefficient")
                s = [x // 2 for x in s]
            else:
                s = [2 * x for x in s]
            continue
        s = times_factor(s, sigma, e, n, invert)
    return s


def compile_spec(spec: dict, n: int) -> list[int]:
    """The coefficients 0 .. n-1 of the series that a spec describes (see compiled_specs.json for the format)."""
    if spec["kind"] == "component":
        m, r = spec["m"], spec["r"]
        big = m * n + r + 1
        period = spec["period"]
        prod = [Fraction(v) for v in rs.product_series(period if not spec.get("reciprocal") else [-e for e in period],
                                                       big)]
        return [int(prod[m * k + r]) for k in range(n)]
    if spec["kind"] != "sum":
        raise ValueError(f"unknown kind {spec['kind']}")
    out = [0] * n
    out[0] += spec.get("constant", 0)
    for part in spec["parts"]:
        k = part.get("from", 0)
        while True:
            e = _exponent(part["exp"], k)
            if e >= n:
                if part["exp"][0] > 0 or (part["exp"][0] == 0 and part["exp"][1] > 0):
                    break
                raise ValueError("exponent does not grow")
            term = [0] * n
            term[e] = part.get("coef", 1) * ((-1) ** k if part.get("alternating") else 1)
            ok = True
            for fac in part.get("num", []):
                term = _poch_into(term, fac, k, n, invert=False)
                if term is None:
                    ok = False
                    break
            if ok:
                for fac in part.get("den", []):
                    t = _poch_into(term, fac, k, n, invert=True)
                    if t is None:
                        raise ValueError("division by a symbol with a zero factor")
                    term = t
                out = [x + y for x, y in zip(out, term)]
            k += 1
    return out


def load_specs(path: Path = SPECS) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))["specs"]


def ledger_coeffs() -> dict[str, list[int]]:
    data = json.loads(rs.LEDGER.read_text(encoding="utf-8"))
    return {i: [int(v) for v in e["coeffs"]] for e in data.values() for i in e["ids"]}


def _canary(spec: dict) -> dict:
    """The same spec with one exponent changed by 1: the constant term of the first exponent of a sum, or the
    first exponent of the period of a component."""
    fake = json.loads(json.dumps(spec))
    if fake["kind"] == "sum":
        fake["parts"][0]["exp"][2] += fake["parts"][0]["exp"][3]
    else:
        fake["period"][0] += 1
    return fake


def compiler_gate(specs: list[dict], terms: int = 40) -> dict:
    """Every spec compiled to `terms` coefficients and compared with the ledger; a canary per spec must differ."""
    led = ledger_coeffs()
    rows, canaries_refused = [], 0
    for sp in specs:
        want = led[sp["id"]][:terms]
        got = compile_spec(sp, terms)
        try:
            fake = compile_spec(_canary(sp), terms)
        except ValueError:
            fake = None
        refused = fake != want
        canaries_refused += refused
        first = next((i for i in range(terms) if got[i] != want[i]), None)
        rows.append({"id": sp["id"], "agrees": first is None, "first_difference": first, "canary_refused": refused})
    ok = all(r["agrees"] for r in rows) and canaries_refused == len(specs)
    return {"specs": len(specs), "agree": sum(r["agrees"] for r in rows), "canaries_refused": canaries_refused,
            "rows": rows, "ok": ok}


# --------------------------------------------------------------------------------------------------------------
# P2: the theta-sum stage
# --------------------------------------------------------------------------------------------------------------
def _sparse(s: list[int], upto: int) -> dict[int, int]:
    return {i: v for i, v in enumerate(s[:upto]) if v}


_EXPS: dict[tuple[int, int, int], list[tuple[int, int, int]]] = {}


def _theta_exps(a: int, b: int, upto: int) -> list[tuple[int, int, int]]:
    """The terms of f(x^a, x^b) below x^upto as (exponent, p, q): the term is sa^p sb^q x^exponent. Cached."""
    key = (a, b, upto)
    if key not in _EXPS:
        out, k = [], 0
        while True:
            e_pos = (a * k * (k + 1) + b * k * (k - 1)) // 2
            e_neg = (a * k * (k + 1) + b * (k + 1) * (k + 2)) // 2
            if e_pos >= upto and e_neg >= upto:
                break
            if e_pos < upto:
                out.append((e_pos, k * (k + 1) // 2, k * (k - 1) // 2))
            if e_neg < upto:
                out.append((e_neg, k * (k + 1) // 2, (k + 1) * (k + 2) // 2))
            k += 1
        _EXPS[key] = out
    return _EXPS[key]


def _theta_sparse(e: int, eps: int, a: int, b: int, sa: int, sb: int, upto: int) -> dict[int, int]:
    out: dict[int, int] = {}
    if upto <= e:
        return out
    for x, p, q in _theta_exps(a, b, upto - e):
        v = eps * (sa ** (p & 1)) * (sb ** (q & 1))
        w = out.get(e + x, 0) + v
        if w:
            out[e + x] = w
        else:
            out.pop(e + x, None)
    return out


def _sub(x: dict[int, int], y: dict[int, int]) -> dict[int, int]:
    out = dict(x)
    for k, v in y.items():
        w = out.get(k, 0) - v
        if w:
            out[k] = w
        else:
            out.pop(k, None)
    return out


def _one_theta(r: dict[int, int], upto: int) -> tuple | None:
    """The unique +-x^e f(sa x^a, sb x^b) (1 <= a <= b) whose first three terms are the first non-zero terms of r,
    if it equals r below `upto`. The terms of f(x^a, x^b) in increasing order are 0, a, b, 3a + b, ... (a < b) or
    0, a (coefficient 2), 4a, ... (a = b)."""
    if not r:
        return None
    d = sorted(r)
    e, eps = d[0], r[d[0]]
    if eps not in (1, -1) or len(d) < 2:
        return None
    c1 = r[d[1]] * eps
    options = []
    if c1 in (1, -1) and len(d) >= 3:
        options.append((d[1] - e, d[2] - e, c1, r[d[2]] * eps))
    if c1 in (2, -2):
        options.append((d[1] - e, d[1] - e, c1 // 2, c1 // 2))
    for a, b, sa, sb in options:
        if sb not in (1, -1) or a < 1 or b < a:
            continue
        if _theta_sparse(e, eps, a, b, sa, sb, upto) == r:
            return (e, eps, a, b, sa, sb)
    return None


def identify(num: list[int], upto: int) -> list[list[tuple]]:
    """All numerators of at most two theta terms that equal `num` below `upto`, in a fixed order."""
    r = _sparse(num, upto)
    if not r:
        return []
    one = _one_theta(r, upto)
    sols = [[one]] if one else []
    d = sorted(r)
    e1, eps1 = d[0], r[d[0]]
    if eps1 not in (1, -1):
        return sols
    first = [x - e1 for x in d[1:FIRST_DEGREES + 1]]
    seen: set = set()

    def attempt(pairs) -> None:
        for a, b in pairs:
            for sa in (1, -1):
                for sb in (1, -1):
                    t1 = _theta_sparse(e1, eps1, a, b, sa, sb, upto)
                    rest = _sub(r, t1)
                    if not rest:
                        continue
                    t2 = _one_theta(rest, upto)
                    if t2 is None:
                        continue
                    key = tuple(sorted([(e1, eps1, a, b, sa, sb), t2]))
                    if key not in seen:
                        seen.add(key)
                        sols.append([(e1, eps1, a, b, sa, sb), t2])

    fast = [(a, b) for i, a in enumerate(first) for b in [a] + first[i + 1:]]
    attempt(fast)
    if not sols:
        # slow pass: a term of the first theta function may be cancelled by one of the second, so its parameters
        # need not be among the degrees seen; all a <= b <= SLOW_BOUND are tried, and b among the degrees seen
        done = set(fast)
        attempt([(a, b) for a in range(1, SLOW_BOUND + 1)
                 for b in sorted(set(range(a, SLOW_BOUND + 1)) | {x for x in first if x >= a})
                 if (a, b) not in done])
    return sols


def describe_terms(terms: list[tuple]) -> str:
    def sgn(s: int) -> str:
        return "" if s == 1 else "-"
    parts = []
    for e, eps, a, b, sa, sb in terms:
        body = f"f({sgn(sa)}x^{a}, {sgn(sb)}x^{b})"
        head = ("-" if eps < 0 else "+") + (f" x^{e} " if e else " ")
        parts.append(head + body)
    s = " ".join(parts).strip()
    return s[2:] if s.startswith("+ ") else s


def _overdetermined(t: tuple, window: int) -> bool:
    """A theta term is read from its first three exponents (e, e + a, e + b); it is checked only if a fourth one,
    e + 3a + b (or e + 4a when a = b), lies in the identification window (reading of round 12, finding 5: without
    this, 1 + x^90 + x^140 over f(-x) was accepted as f(x^90, x^140) / f(-x) on 400 coefficients)."""
    e, _, a, b, _, _ = t
    return e + (4 * a if a == b else 3 * a + b) < window


def theta_stage(series: list[int], denoms: dict[str, list[int]] | None = None) -> dict | None:
    """Accept if, for one denominator D of the list, D * series has a numerator of at most two theta terms that is
    identified on the first two thirds of the coefficients and agrees with every coefficient after them."""
    n = len(series)
    window = n - max(rs.MIN_HELD_OUT, n // 3)
    denoms = denoms or denominators(n)
    for name, d in denoms.items():
        num = mul(series, d, n)
        if any(abs(v) > 2 * MAX_TERMS for v in num[:window]):
            continue
        for sol in identify(num, window):
            if not all(_overdetermined(t, window) for t in sol):
                continue
            full = {}
            for t in sol:
                for k, v in _theta_sparse(*t, n).items():
                    full[k] = full.get(k, 0) + v
            full = {k: v for k, v in full.items() if v}
            if full == _sparse(num, n):
                return {"denominator": name, "numerator": [list(t) for t in sol],
                        "expression": f"[{describe_terms(sol)}] / {name}", "identified_below": window,
                        "checked_below": n}
    return None


# --------------------------------------------------------------------------------------------------------------
# P3: the dissection stage
# --------------------------------------------------------------------------------------------------------------
def _normalise(comp: list[int]) -> tuple[int, int, list[int]] | None:
    nz = [i for i, v in enumerate(comp) if v]
    if not nz or comp[nz[0]] not in (1, -1):
        return None
    sgn = comp[nz[0]]
    return nz[0], sgn, [sgn * v for v in comp[nz[0]:]]


def classify(series: list[int], max_period: int = MAX_PERIOD_V2) -> dict:
    """The product search, then the theta-sum stage, on one series (after its leading zeros and sign are taken
    out)."""
    if any(series):
        cand, _ = rs.search(series, max_period)
        if cand is not None:
            return {"stage": "product", "expression": cand.expression, "period": len(cand.period),
                    "dilation": cand.dilation, "twist": cand.twist, "shift": cand.shift}
    norm = _normalise(series)
    if norm is None:
        return {"stage": None, "why": "no product; no leading coefficient +-1 for the theta-sum stage"}
    shift, sgn, body = norm
    th = theta_stage(body)
    if th is not None:
        return {"stage": "theta", "shift": shift, "sign": sgn, **th}
    return {"stage": None, "why": "refused by both stages"}


def dissection_stage(series: list[int], ms: tuple[int, ...] = (2, 3, 5, 7),
                     max_period: int = MAX_PERIOD_V2) -> list[dict]:
    """The components s_(mk + r) of the series and of its reciprocal, each classified."""
    n = len(series)
    norm = _normalise(series)
    sources = {"s": series}
    if norm is not None and norm[0] == 0:
        sources["1/s"] = inverse(series, n)
    out = []
    for name, s in sources.items():
        for m in ms:
            for r in range(m):
                comp = s[r::m]
                out.append({"of": name, "m": m, "r": r, "length": len(comp), **classify(comp, max_period)})
    return out


# --------------------------------------------------------------------------------------------------------------
# self-test
# --------------------------------------------------------------------------------------------------------------
def _random_theta_term(rng: random.Random, n: int) -> tuple:
    """A random term +-x^e f(sa x^a, sb x^b), 1 <= a <= 30, a <= b <= 45. f(x^a, -x^a) is redrawn: it is
    phi(-x^4a), whose fourth exponent 16a may lie beyond the range, so that it cannot be told from a polynomial
    there (added after the reading of round 12, when the overdetermination rule refused one such case)."""
    while True:
        a = rng.randint(1, 30)
        t = (rng.randint(0, 20), rng.choice((1, -1)), a, rng.randint(a, 45), rng.choice((1, -1)), rng.choice((1, -1)))
        if not (t[2] == t[3] and t[4] != t[5]):
            return t


def _series_from_terms(terms: list[tuple], dname: str, n: int) -> list[int]:
    num = [0] * n
    for t in terms:
        for k, v in _theta_sparse(*t, n).items():
            num[k] += v
    return mul(num, inverse(denominators(n)[dname], n), n)


def selftest(seed: int = 1729, count: int = 50, n: int = 400) -> dict:
    rng = random.Random(seed)
    rep: dict = {"seed": seed, "terms": n}
    # P1: a sum that is a known product (Rogers-Ramanujan G), compiled and compared with the product.
    g_spec = {"kind": "sum", "parts": [{"exp": [1, 0, 0, 1], "den": [[1, 1, 0, 1, 1, 0]]}]}
    g = compile_spec(g_spec, n)
    g_prod = rs.product_series([1, 0, 0, 1, 0], n)
    rep["compiler_rogers_ramanujan_G"] = g == g_prod
    # P2 calibrations: G * f(-x) = f(-x^2, -x^3) by the triple product; the page-54 numerator read by the reader.
    th = theta_stage(g_prod)
    rep["theta_G"] = th is not None and th["denominator"] == "f(-x)" and th["numerator"] == [[0, 1, 2, 3, -1, -1]]
    # random true two-theta quotients must be accepted with the right numerator; changed ones and three-theta
    # numerators must be refused
    acc_true = acc_changed = acc_three = 0
    for _ in range(count):
        dname = rng.choice(list(denominators(8)))
        t1 = _random_theta_term(rng, n)
        t1 = (0, 1) + t1[2:]
        t2 = _random_theta_term(rng, n)
        if t2[0] == 0:
            t2 = (1,) + t2[1:]
        s = _series_from_terms([t1, t2], dname, n)
        r = theta_stage(s)
        if r is not None:
            want = mul(s, denominators(n)[dname], n)
            got = [0] * n
            for t in r["numerator"]:
                for k, x in _theta_sparse(*t, n).items():
                    got[k] += x
            # the numerator found must give the series back over the denominator found (the terms may be a
            # different but equal form, e.g. f(x^a, -x^a) = f(-x^4a, -x^4a))
            acc_true += mul(got, inverse(denominators(n)[r["denominator"]], n), n) == s \
                and (r["denominator"] != dname or got == want)
        s2 = list(s)
        s2[rng.randint(n - n // 3, n - 1)] += 1
        acc_changed += theta_stage(s2) is not None
        t3 = _random_theta_term(rng, n)
        if t3[0] in (t1[0], t2[0]):
            t3 = (t3[0] + 21,) + t3[1:]
        acc_three += theta_stage(_series_from_terms([t1, t2, t3], dname, n)) is not None
    rep["theta_true_two_term_accepted_with_a_right_numerator"] = f"{acc_true}/{count}"
    sparse_fakes = 0
    for _ in range(count):
        # three monomials whose "theta" reading has its fourth exponent beyond the range: must be refused
        a = rng.randint(n // 5, n // 3)
        b = rng.randint(a + 1, n // 2)
        num = [0] * n
        for e in (0, a, b):
            num[e] = 1
        sparse_fakes += theta_stage(mul(num, inverse(denominators(n)["f(-x)"], n), n)) is not None
    rep["theta_sparse_three_monomials_accepted"] = f"{sparse_fakes}/{count}"
    rep["theta_changed_held_out_accepted"] = f"{acc_changed}/{count}"
    rep["theta_three_term_accepted"] = f"{acc_three}/{count}"
    # product search at the new limit: decoys of class D with periods above it must be refused
    d = rs.decoys(count, seed, n, d_periods=(MAX_PERIOD_V2 + 1, MAX_PERIOD_V2 + 6), max_period=MAX_PERIOD_V2)
    dname = [k for k in d if k.startswith("D")][0]
    rep["product_class_D_above_limit_accepted"] = \
        f"{sum(rs.search(s, MAX_PERIOD_V2)[0] is not None for s in d[dname])}/{count}"
    # and a product of period 20 must be found
    p20 = rs.product_series([1 if m % 20 in {1, 3, 4, 5, 7, 9, 11, 13, 15, 16, 17, 19} else 0
                             for m in range(1, 21)], n)
    c20, _ = rs.search(p20, MAX_PERIOD_V2)
    rep["product_period_20_found"] = c20 is not None and len(c20.period) == 20
    # P3: s(q) = A(q^2) + q B(q^2) with A, B products of period <= 6 must give both components; random series none
    pa = rs.product_series([1, -1, 2], n // 2 + 1)
    pb = rs.product_series([0, 1, 1, -1], n // 2 + 1)
    s = [0] * n
    for k in range(n):
        s[k] = pa[k // 2] if k % 2 == 0 else pb[k // 2]
    comps = [c for c in dissection_stage(s, (2,)) if c["of"] == "s"]
    rep["dissection_two_products"] = all(c["stage"] == "product" for c in comps) and len(comps) == 2
    rand_acc = 0
    for _ in range(10):
        x = [1] + [rng.randint(-2, 2) for _ in range(n - 1)]
        rand_acc += sum(c["stage"] is not None for c in dissection_stage(x))
    rep["dissection_random_components_accepted"] = f"{rand_acc}/{10 * 2 * (2 + 3 + 5 + 7)}"
    # P1/P6: the compiler gate on the specs, at 40 coefficients, with its canaries
    gate = compiler_gate(load_specs())
    rep["compiler_gate"] = {k: gate[k] for k in ("specs", "agree", "canaries_refused", "ok")}
    rep["ok"] = (rep["compiler_rogers_ramanujan_G"] and rep["theta_G"]
                 and acc_true == count and acc_changed == 0 and acc_three == 0 and sparse_fakes == 0
                 and rep["product_class_D_above_limit_accepted"] == f"0/{count}" and rep["product_period_20_found"]
                 and rep["dissection_two_products"] and rand_acc == 0 and gate["ok"])
    return rep


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--gate", action="store_true")
    ap.add_argument("--seed", type=int, default=1729)
    args = ap.parse_args(argv)
    if args.gate:
        g = compiler_gate(load_specs())
        print(json.dumps(g))
        return 0 if g["ok"] else 1
    if args.selftest:
        r = selftest(args.seed)
        print(json.dumps(r))
        return 0 if r["ok"] else 1
    ap.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
