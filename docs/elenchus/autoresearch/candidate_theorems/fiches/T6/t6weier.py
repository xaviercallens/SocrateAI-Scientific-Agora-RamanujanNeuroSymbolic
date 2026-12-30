"""T6: Weierstrass three-term relations for s(r) = x^((r^2-21r)/42) J(x^r), and an exact certificate finder.
An s-polynomial is a dict {e (tuple of 10 exponents for s_1..s_10): Fraction}."""
import os, sys, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as Fr
from t6lib import red, c as cexp
from t6poly import pseries, pstr

PR = 2**61 - 1


def smono(rs):
    """product of s(r) for r in rs -> (sign, exponent tuple) or (0, None)."""
    sign = 1
    e = [0] * 10
    for r in rs:
        sg, r0 = red(r)
        if sg == 0:
            return 0, None
        sign *= sg
        e[r0 - 1] += 1
    return sign, tuple(e)


def weierstrass(a, b, c, d):
    """the relation as an s-polynomial (a,b,c,d may be half-integers given doubled: pass integers A=2a...)."""
    terms = [((a + b), (a - b), (c + d), (c - d), 1), ((a + c), (a - c), (b + d), (b - d), -1),
             ((a + d), (a - d), (b + c), (b - c), 1)]
    out = {}
    for t1, t2, t3, t4, sg in terms:
        s, e = smono([t1 // 2, t2 // 2, t3 // 2, t4 // 2])
        if s:
            out[e] = out.get(e, 0) + sg * s
    return {k: v for k, v in out.items() if v}


def all_relations(maxdoubled=42):
    rels = {}
    rng = range(0, maxdoubled + 1)
    for A in rng:
        for B in range(0, A + 1):
            if (A - B) % 2:
                continue
            for C in range(0, B + 1):
                if (B - C) % 2:
                    continue
                for D in range(0, C + 1):
                    if (C - D) % 2:
                        continue
                    w = weierstrass(A, B, C, D)
                    if not w:
                        continue
                    # normalise: first key coefficient positive
                    k0 = min(w)
                    if w[k0] < 0:
                        w = {k: -v for k, v in w.items()}
                    key = tuple(sorted(w.items()))
                    rels.setdefault(key, (A, B, C, D))
    return [(dict(k), v) for k, v in rels.items()]


def wt(e):
    return sum(v * (((i + 1) ** 2 - 21 * (i + 1)) % 42) for i, v in enumerate(e)) % 42


def J_to_s(p):
    """J-polynomial -> (s-polynomial, common x exponent). Raises if not homogeneous."""
    out = {}
    common = None
    for (k, e), cf in p.items():
        ex = Fr(k) - sum(v * cexp(i + 1) for i, v in enumerate(e))
        if common is None:
            common = ex
        if ex != common:
            raise ValueError(f"not homogeneous: {ex} vs {common}")
        out[e] = out.get(e, 0) + Fr(cf)
    return {a: b for a, b in out.items() if b}, common


def s_to_J(sp_):
    """s-polynomial -> J-polynomial, divided by the smallest x power (x exponents must differ by integers)."""
    exps = {e: sum(v * cexp(i + 1) for i, v in enumerate(e)) for e in sp_}
    m = min(exps.values())
    out = {}
    for e, cf in sp_.items():
        k = exps[e] - m
        assert k.denominator == 1
        assert cf.denominator == 1 if isinstance(cf, Fr) else True
        out[(int(k), e)] = int(cf)
    return out


def monomials(deg, n=10):
    for comb in itertools.combinations_with_replacement(range(n), deg):
        e = [0] * n
        for i in comb:
            e[i] += 1
        yield tuple(e)


def certificate(F, rels, extra_vars_ok=True, verbose=False):
    """Find lambda with F = sum lambda_{i,m} m * rel_i (all homogeneous of F's degree and weight class).
    Exact elimination over Q (Fractions) with sparse rows. Returns list of (coef, m, rel_index) or None."""
    deg = sum(next(iter(F)))
    w0 = wt(next(iter(F)))
    gens = []
    rdeg = 4
    mons = list(monomials(deg - rdeg)) if deg >= rdeg else []
    for i, (r, _) in enumerate(rels):
        er = next(iter(r))
        for m in mons:
            if (wt(er) + wt(m)) % 42 != w0:
                continue
            row = {tuple(a + b for a, b in zip(m, e)): Fr(v) for e, v in r.items()}
            gens.append((row, (m, i)))
    if verbose:
        print(f"   degree {deg}, weight {w0}, {len(gens)} generators")
    # sparse exact elimination with combination tracking
    pivots = {}  # col -> (row, combo)
    for row, tag in gens:
        row = dict(row)
        combo = {tag: Fr(1)}
        while row:
            col = max(row)
            if col not in pivots:
                break
            prow, pcombo = pivots[col]
            f = row[col] / prow[col]
            for k, v in prow.items():
                nv = row.get(k, 0) - f * v
                if nv:
                    row[k] = nv
                else:
                    row.pop(k, None)
            for k, v in pcombo.items():
                nv = combo.get(k, 0) - f * v
                if nv:
                    combo[k] = nv
                else:
                    combo.pop(k, None)
        if row:
            pivots[max(row)] = (row, combo)
    # reduce F
    row = {k: Fr(v) for k, v in F.items()}
    combo = {}
    while row:
        col = max(row)
        if col not in pivots:
            return None
        prow, pcombo = pivots[col]
        f = row[col] / prow[col]
        for k, v in prow.items():
            nv = row.get(k, 0) - f * v
            if nv:
                row[k] = nv
            else:
                row.pop(k, None)
        for k, v in pcombo.items():
            nv = combo.get(k, 0) + f * v
            if nv:
                combo[k] = nv
            else:
                combo.pop(k, None)
    return [(v, m, i) for (m, i), v in combo.items()]


def check_certificate(F, cert, rels):
    tot = {}
    for v, m, i in cert:
        for e, cf in rels[i][0].items():
            k = tuple(a + b for a, b in zip(m, e))
            tot[k] = tot.get(k, 0) + v * cf
    tot = {k: v for k, v in tot.items() if v}
    Fc = {k: Fr(v) for k, v in F.items() if v}
    return tot == Fc
