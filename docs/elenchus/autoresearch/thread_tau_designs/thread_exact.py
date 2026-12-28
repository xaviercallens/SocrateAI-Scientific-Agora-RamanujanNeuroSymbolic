#!/usr/bin/env python3
"""Exact recomputation of the numbers of the thread "from tau to the designs of the Niemeier lattices".

Plain Python integers and fractions; nothing is shared with the Lean files. One JSON object per line on the
standard output; the exit code is 1 if a row is not as expected.

What is computed:
  * the Cartan matrices of the types A_n, D_n, E_6, E_7, E_8 from the classical rules, and the roots of each
    type as integer vectors in the coordinates of the simple roots, by closing the simple roots under the simple
    reflections;
  * for each type that occurs in the table of the 23 root systems: the number of roots against rank * h, and the
    matrix identity  G M G = 2 h G,  M = sum of c c^T over the roots c,  G the Cartan matrix. This is the
    identity  sum_v (v, x)(v, y) = 2 h (x, y);
  * for each of the 23 rows: total rank 24, one Coxeter number for all components, 24 h roots;
  * controls that must fail: root systems of rank 24 that are not rows, a root system with one pair of
    opposite roots removed, a wrong constant;
  * degree 4: for every row, two vectors x of the root lattice for which  sum_v (v, x)^4 / (x, x)^2  differ, so
    the roots are not a 4-design;
  * the numbers on the side of tau: tau(m) from the product, the numbers r(2m) given by the formula of the
    theta series, and two counts of vectors of norm 4 made without that formula;
  * degree 4 as a polynomial identity: for each type, whether  sum_v (v, x)^4 = c (x, x)^2  holds for all x
    (compared coefficient by coefficient), and the number of roots that the identity forces in dimension n;
    the same count in dimension 9, against the largest root system of rank 9, and the sign of
    sum (k^4 - k^2)  in dimension 10 and more;
  * the numbers quoted by the rows of mutants.py: small sets and small types on which a changed statement is
    false, the Cartan matrices of Mathlib's definitions at the small ranks, three arithmetic facts.

The table of the 23 root systems is typed here from the classical list (Niemeier 1973; Conway and Sloane,
chapter 16); it is not read from the Lean files.
"""
import json
import sys
from fractions import Fraction
from itertools import combinations

ROWS = [
    ("D24", 46), ("D16 E8", 30), ("E8 E8 E8", 30), ("A24", 25), ("D12 D12", 22), ("A17 E7", 18),
    ("D10 E7 E7", 18), ("A15 D9", 16), ("D8 D8 D8", 14), ("A12 A12", 13), ("A11 D7 E6", 12),
    ("E6 E6 E6 E6", 12), ("A9 A9 D6", 10), ("D6 D6 D6 D6", 10), ("A8 A8 A8", 9), ("A7 A7 D5 D5", 8),
    ("A6 A6 A6 A6", 7), ("A5 A5 A5 A5 D4", 6), ("D4 D4 D4 D4 D4 D4", 6), ("A4 A4 A4 A4 A4 A4", 5),
    ("A3 " * 8, 4), ("A2 " * 12, 3), ("A1 " * 24, 2),
]


def cartan(name: str) -> list[list[int]]:
    """Cartan matrix of a simply laced type, simple roots numbered as in Bourbaki's plates."""
    kind, n = name[0], int(name[1:])
    edges: list[tuple[int, int]] = []
    if kind == "A":
        edges = [(i, i + 1) for i in range(n - 1)]
    elif kind == "D":
        assert n >= 4
        edges = [(i, i + 1) for i in range(n - 2)] + [(n - 3, n - 1)]
    elif kind == "E":
        assert n in (6, 7, 8)
        edges = [(0, 2), (1, 3)] + [(i, i + 1) for i in range(2, n - 1)]
    else:
        raise ValueError(name)
    g = [[2 if i == j else 0 for j in range(n)] for i in range(n)]
    for i, j in edges:
        g[i][j] = g[j][i] = -1
    return g


def roots(g: list[list[int]]) -> list[tuple[int, ...]]:
    """Closure of the simple roots under the simple reflections, in simple-root coordinates."""
    n = len(g)
    simple = [tuple(1 if k == i else 0 for k in range(n)) for i in range(n)]
    seen = set(simple)
    todo = list(simple)
    while todo:
        c = todo.pop()
        for i in range(n):
            pairing = sum(c[k] * g[k][i] for k in range(n))      # (c, alpha_i)
            d = tuple(c[k] - (pairing if k == i else 0) for k in range(n))
            if d not in seen:
                seen.add(d)
                todo.append(d)
    return sorted(seen)


def form(g: list[list[int]], x: tuple[int, ...], y: tuple[int, ...]) -> int:
    n = len(g)
    return sum(x[i] * g[i][j] * y[j] for i in range(n) for j in range(n))


def gmg(g: list[list[int]], rts: list[tuple[int, ...]]) -> list[list[int]]:
    """The matrix of (x, y) -> sum over the roots v of (v, x)(v, y) in simple-root coordinates."""
    n = len(g)
    gv = [[sum(g[i][k] * v[k] for k in range(n)) for i in range(n)] for v in rts]
    return [[sum(w[i] * w[j] for w in gv) for j in range(n)] for i in range(n)]


def coxeter(name: str) -> int:
    kind, n = name[0], int(name[1:])
    return {"A": n + 1, "D": 2 * n - 2}.get(kind, {6: 12, 7: 18, 8: 30}.get(n, 0))


COUNT = {"rows": 0, "controls": 0, "not_as_expected": 0}


def emit(row: dict) -> bool:
    """Print one row. A row whose name starts with `control_` or `mutant_` is counted as a control: it shows that a
    wrong statement is seen as wrong, or gives the numbers of a counter-example."""
    print(json.dumps(row, ensure_ascii=False), flush=True)
    COUNT["rows"] += 1
    COUNT["controls"] += 1 if row["check"].startswith(("control_", "mutant_")) else 0
    COUNT["not_as_expected"] += 0 if row["as_expected"] else 1
    return bool(row["as_expected"])


def fourth_ratio(g: list[list[int]], rts: list[tuple[int, ...]], x: tuple[int, ...]) -> Fraction:
    return Fraction(sum(form(g, v, x) ** 4 for v in rts), form(g, x, x) ** 2)


def tau_list(nmax: int) -> list[int]:
    """Coefficients of q prod (1 - q^n)^24 up to q^nmax; index m holds tau(m)."""
    poly = [0] * (nmax + 1)
    poly[0] = 1
    for n in range(1, nmax + 1):
        for _ in range(24):
            for k in range(nmax, n - 1, -1):
                poly[k] -= poly[k - n]
    return [0] + poly[:nmax]


def sigma(k: int, m: int) -> int:
    return sum(d ** k for d in range(1, m + 1) if m % d == 0)


def quartic_is_multiple(g: list[list[int]], rts: list[tuple[int, ...]]) -> tuple[bool, Fraction | None]:
    """Whether  sum_v (v, x)^4 = c (x, x)^2  for all x, as polynomials in the coordinates of x.

    Both sides are symmetric 4-linear forms; they are compared on every 4-tuple of basis vectors, where the right
    side is  c (G_ij G_kl + G_ik G_jl + G_il G_jk) / 3. Returns (holds, c).
    """
    n = len(g)
    gv = [[sum(g[i][k] * v[k] for k in range(n)) for i in range(n)] for v in rts]
    c = Fraction(sum(w[0] ** 4 for w in gv), g[0][0] ** 2)
    for i in range(n):
        for j in range(i, n):
            for k in range(j, n):
                for l in range(k, n):
                    left = sum(w[i] * w[j] * w[k] * w[l] for w in gv)
                    right = c * (g[i][j] * g[k][l] + g[i][k] * g[j][l] + g[i][l] * g[j][k]) / 3
                    if left != right:
                        return False, c
    return True, c


def mathlib_d(n: int) -> list[list[int]]:
    """`CartanMatrix.D n` as Mathlib defines it (read in Mathlib/LinearAlgebra/Matrix/Cartan/Basic.lean at the
    commit used by the package lean-niemeier), typed again here."""
    def entry(i: int, j: int) -> int:
        if i == j:
            return 2
        if n <= 2:
            return 0
        if i + 1 == j and j + 2 < n:
            return -1
        if j + 1 == i and i + 2 < n:
            return -1
        if i + 3 == n and (j + 2 == n or j + 1 == n):
            return -1
        if j + 3 == n and (i + 2 == n or i + 1 == n):
            return -1
        return 0
    return [[entry(i, j) for j in range(n)] for i in range(n)]


def mathlib_e(n: int) -> list[list[int]]:
    """`CartanMatrix.E n` as Mathlib defines it (same file), typed again here."""
    def entry(i: int, j: int) -> int:
        if i == j:
            return 2
        if ((i == 0 and j == 2) or (j == 0 and i == 2) or (i == 1 and j == 3) or (j == 1 and i == 3)
                or (2 <= i and i + 1 == j) or (2 <= j and j + 1 == i)):
            return -1
        return 0
    return [[entry(i, j) for j in range(n)] for i in range(n)]


def components(g: list[list[int]]) -> int:
    """Number of connected components of the graph of the pairs at -1."""
    n = len(g)
    seen: set[int] = set()
    count = 0
    for start in range(n):
        if start in seen:
            continue
        count += 1
        todo = [start]
        while todo:
            i = todo.pop()
            if i in seen:
                continue
            seen.add(i)
            todo += [j for j in range(n) if g[i][j] == -1 and j not in seen]
    return count


def closed_under_reflections(vectors: list[tuple[Fraction, ...]], gram: list[list[Fraction]]) -> bool:
    """Whether the set is closed under x -> x - B(x, a) a for every a of the set."""
    n = len(gram)

    def b(x, y):
        return sum(x[i] * gram[i][j] * y[j] for i in range(n) for j in range(n))
    have = set(vectors)
    return all(tuple(x[k] - b(x, a) * a[k] for k in range(n)) in have for a in vectors for x in vectors)


def main() -> int:
    ok = True
    types = sorted({t for names, _ in ROWS for t in names.split()}, key=lambda s: (s[0], int(s[1:])))
    data: dict[str, tuple[list[list[int]], list[tuple[int, ...]]]] = {}
    # 1. each type
    for t in types:
        g = cartan(t)
        rts = roots(g)
        data[t] = (g, rts)
        n, h = len(g), coxeter(t)
        m = gmg(g, rts)
        identity = all(m[i][j] == 2 * h * g[i][j] for i in range(n) for j in range(n))
        norms = all(form(g, v, v) == 2 for v in rts)
        sym = all(tuple(-a for a in v) in set(rts) for v in rts)
        ok &= emit({"check": "type", "type": t, "rank": n, "coxeter": h, "roots": len(rts),
                    "roots_eq_rank_times_h": len(rts) == n * h, "all_of_norm_2": norms,
                    "closed_under_opposite": sym, "root_form_eq_2h_form": identity,
                    "as_expected": identity and norms and sym and len(rts) == n * h})
    # 2. each row
    for names, h in ROWS:
        comps = names.split()
        rank = sum(len(data[t][0]) for t in comps)
        nroots = sum(len(data[t][1]) for t in comps)
        same_h = all(coxeter(t) == h for t in comps)
        ok &= emit({"check": "row", "row": " ".join(comps), "h": h, "rank": rank, "roots": nroots,
                    "one_coxeter_number": same_h, "roots_eq_24h": nroots == 24 * h,
                    "design_constant": 2 * h, "twelve_times_constant_eq_roots": 12 * 2 * h == nroots,
                    "as_expected": rank == 24 and same_h and nroots == 24 * h})
    ok &= emit({"check": "rows_count", "rows": len(ROWS), "distinct": len({" ".join(n.split()) for n, _ in ROWS}),
                "distinct_coxeter_numbers": len({h for _, h in ROWS}),
                "as_expected": len(ROWS) == 23 and len({" ".join(n.split()) for n, _ in ROWS}) == 23})
    # 3. controls that must fail
    for names in ("A23 A1", "E8 D8 D8", "A12 D12", "E6 E6 E6 D6"):
        comps = names.split()
        for t in comps:
            if t not in data:
                data[t] = (cartan(t), roots(cartan(t)))
        rank = sum(len(data[t][0]) for t in comps)
        constants = sorted({Fraction(2 * len(data[t][1]), len(data[t][0])) for t in comps})
        ok &= emit({"check": "control_not_a_row", "root_system": names, "rank": rank,
                    "constants_of_the_components": [str(c) for c in constants],
                    "one_constant": len(constants) == 1,
                    "as_expected": rank == 24 and len(constants) > 1})
    g, rts = data["A2"]
    cut = [v for v in rts if v not in ((1, 0), (-1, 0))]
    m = gmg(g, cut)
    proportional = any(all(m[i][j] * 1 == c * g[i][j] for i in range(2) for j in range(2)) for c in range(0, 13))
    ok &= emit({"check": "control_one_pair_removed", "type": "A2", "roots_left": len(cut), "matrix": m,
                "proportional_to_the_form": proportional, "as_expected": not proportional})
    g, rts = data["D4"]
    m = gmg(g, rts)
    wrong = all(m[i][j] == 2 * 5 * g[i][j] for i in range(4) for j in range(4))
    ok &= emit({"check": "control_wrong_constant", "type": "D4", "constant_tried": 10,
                "identity_holds": wrong, "as_expected": not wrong})
    # 4. degree 4: no row is a 4-design
    for names, h in ROWS:
        comps = names.split()
        g0, r0 = data[comps[0]]
        n0 = len(g0)
        e1 = tuple(1 if k == 0 else 0 for k in range(n0))
        first = fourth_ratio(g0, r0, e1)                      # x = a simple root of the first component
        if len(comps) >= 2:
            # x = a simple root of the first component + a simple root of the second: (x, x) = 4
            g1, r1 = data[comps[1]]
            e2 = tuple(1 if k == 0 else 0 for k in range(len(g1)))
            num = sum(form(g0, v, e1) ** 4 for v in r0) + sum(form(g1, v, e2) ** 4 for v in r1)
            second = Fraction(num, 16)
            how = "sum of a simple root of the first component and one of the second"
        else:
            # two orthogonal simple roots of the same component
            j = next(k for k in range(1, n0) if g0[0][k] == 0)
            x = tuple(1 if k in (0, j) else 0 for k in range(n0))
            second = fourth_ratio(g0, r0, x)
            how = "sum of two orthogonal simple roots"
        ok &= emit({"check": "degree_four", "row": " ".join(comps), "ratio_at_a_simple_root": str(first),
                    "second_vector": how, "ratio_at_the_second_vector": str(second),
                    "equal": first == second, "as_expected": first != second})
    # 5. the side of tau
    nmax = 40
    tau = tau_list(nmax)
    known = {1: 1, 2: -24, 3: 252, 4: -1472, 5: 4830, 6: -6048, 7: -16744, 8: 84480, 9: -113643, 10: -115920}
    ok &= emit({"check": "tau_values", "first_ten": tau[1:11],
                "as_expected": all(tau[m] == v for m, v in known.items())})
    cong = all((tau[m] - sigma(11, m)) % 691 == 0 for m in range(1, nmax + 1))
    ok &= emit({"check": "tau_mod_691", "range": [1, nmax], "as_expected": cong})

    def shell(h: int, m: int) -> Fraction:
        return Fraction(65520 * sigma(11, m) + (691 * 24 * h - 65520) * tau[m], 691)

    integral = all(shell(h, m).denominator == 1 for h in {0} | {h for _, h in ROWS} for m in range(1, nmax + 1))
    ok &= emit({"check": "shell_formula_integral", "range": [1, nmax], "as_expected": integral})
    joint = all(12 * tau[m] * 2 * h == shell(h, m) - shell(0, m) for _, h in ROWS for m in range(1, nmax + 1))
    ok &= emit({"check": "joint_identity_from_the_formula", "note": "follows from the formula; a check of the algebra only",
                "as_expected": joint})
    # two counts of vectors of norm 4 that do not use the formula
    # E8^3: 3 * 2160 vectors of norm 4 in one copy, and 3 * 240^2 sums of two roots of different copies
    e8 = 3 * 2160 + 3 * 240 * 240
    ok &= emit({"check": "count_norm_four_E8_cubed", "count": e8, "formula": str(shell(30, 2)),
                "as_expected": Fraction(e8) == shell(30, 2)})
    # D24+: in D24 the vectors (+-1^4, 0^20) and (+-2, 0^23); the glue vectors (+-1/2)^24 have norm 6
    d24 = 16 * (24 * 23 * 22 * 21 // 24) + 48
    ok &= emit({"check": "count_norm_four_D24_plus", "count": d24, "formula": str(shell(46, 2)),
                "as_expected": Fraction(d24) == shell(46, 2)})
    ok &= emit({"check": "leech_norm_four", "formula": str(shell(0, 2)), "as_expected": shell(0, 2) == 196560})

    # 6. degree 4 as a polynomial identity, type by type
    four_designs = []
    for t in sorted(data, key=lambda s: (s[0], int(s[1:]))):
        g, rts = data[t]
        n = len(g)
        holds, c = quartic_is_multiple(g, rts)
        # a 4-design of N unit vectors in dimension n: sum (v, x)^4 = 12 N / (n (n + 2)) (x, x)^2 for roots v
        wanted = Fraction(12 * len(rts), n * (n + 2))
        forced = Fraction(6 * n * (n + 2), 10 - n) if n < 10 else None
        if holds:
            four_designs.append(t)
        ok &= emit({"check": "degree_four_identity", "type": t, "rank": n, "roots": len(rts),
                    "identity_holds_for_all_x": holds, "constant_at_a_simple_root": str(c),
                    "constant_of_a_4_design": str(wanted),
                    "roots_forced_by_the_two_identities": None if forced is None else str(forced),
                    "as_expected": holds == (t in ("A1", "A2", "D4", "E6", "E7", "E8"))
                    and (not holds or (c == wanted and forced == len(rts)))})
    ok &= emit({"check": "degree_four_types", "types_of_the_table_with_the_identity": four_designs,
                "largest_rank_among_them": max(len(data[t][0]) for t in four_designs),
                "as_expected": four_designs == ["A1", "A2", "D4", "E6", "E7", "E8"]})
    # dimensions 9, 10 and more. With k = (a, v) for a root a: a 4-design of N unit vectors in dimension n gives
    # sum k^2 = 4 N / n and sum k^4 = 48 N / (n (n + 2)), so sum (k^4 - k^2) = N * 4 (10 - n) / (n (n + 2));
    # the root a itself has k = 2 and k^4 - k^2 = 12, and no term is negative.
    def most_roots(rank: int) -> int:
        """The largest number of roots of a sum of types A_n, D_n (n >= 4), E_6, E_7, E_8 of that total rank."""
        best = [0] * (rank + 1)
        for r in range(1, rank + 1):
            options = []
            for n in range(1, r + 1):
                options.append(n * (n + 1) + best[r - n])
                if n >= 4:
                    options.append(2 * n * (n - 1) + best[r - n])
            for n, count in ((6, 72), (7, 126), (8, 240)):
                if n <= r:
                    options.append(count + best[r - n])
            best[r] = max(options)
        return best[rank]
    per_root = {n: Fraction(4 * (10 - n), n * (n + 2)) for n in (8, 9, 10, 11, 24)}
    forced9 = Fraction(6 * 9 * 11, 10 - 9)
    ok &= emit({"check": "dimensions_nine_ten_and_more",
                "sum_of_k4_minus_k2_divided_by_the_number_of_roots": {n: str(v) for n, v in per_root.items()},
                "least_value_of_the_sum": 12,
                "roots_forced_in_dimension_9": str(forced9),
                "most_roots_of_a_root_system_of_rank_9": most_roots(9),
                "most_roots_of_a_root_system_of_rank_8": most_roots(8),
                "as_expected": per_root[10] == 0 and per_root[11] < 0 and per_root[24] < 0 and per_root[9] > 0
                and forced9 == 594 and most_roots(9) == 242 and most_roots(8) == 240})

    # 7. the numbers quoted by the rows of mutants.py
    F = Fraction
    # A1: the constant of card_mul_rootForm and of rank_mul_rootSum_rootLattice
    g, rts = data["A1"]
    s_a1 = sum(form(g, v, (1,)) ** 2 for v in rts)
    ok &= emit({"check": "mutant_A1_constants", "roots": len(rts), "sum_at_the_root": s_a1, "form_at_the_root": 2,
                "n_times_sum": 1 * s_a1, "two_card_form": 2 * len(rts) * 2, "card_form": len(rts) * 2,
                "coxeter": 2, "two_h_form": 2 * 2 * 2, "h_form": 2 * 2,
                "as_expected": s_a1 == 8 and 2 * len(rts) * 2 == 8 and len(rts) * 2 != 8 and 2 * 2 * 2 == 8})
    # A1 + A2: a basis pairwise at 0 or -1, closed under the reflections, the graph not connected
    gram = [[F(2), F(0), F(0)], [F(0), F(2), F(-1)], [F(0), F(-1), F(2)]]
    a2 = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)]
    union = [(F(1), F(0), F(0)), (F(-1), F(0), F(0))] + [(F(0), F(a), F(b)) for a, b in a2]

    def bil(gm, x, y):
        return sum(x[i] * gm[i][j] * y[j] for i in range(len(gm)) for j in range(len(gm)))
    e = [(F(1), F(0), F(0)), (F(0), F(1), F(0)), (F(0), F(0), F(1))]
    sums = [sum(bil(gram, v, x) ** 2 for v in union) for x in e]
    ok &= emit({"check": "mutant_not_connected_A1_A2", "vectors": len(union),
                "all_of_norm_2": all(bil(gram, v, v) == 2 for v in union),
                "closed_under_reflections": closed_under_reflections(union, gram),
                "components_of_the_graph": components([[int(x) for x in row] for row in gram]),
                "n_times_sum_at_each_basis_vector": [str(3 * x) for x in sums],
                "two_card_form_at_each_basis_vector": [str(2 * len(union) * bil(gram, x, x)) for x in e],
                "as_expected": closed_under_reflections(union, gram)
                and components([[int(x) for x in row] for row in gram]) == 2
                and [3 * x for x in sums] == [24, 36, 36] and 2 * len(union) * 2 == 32})
    # the two simple roots of A2 and their opposites: not closed under the reflections
    g2 = [[F(2), F(-1)], [F(-1), F(2)]]
    four = [(F(1), F(0)), (F(-1), F(0)), (F(0), F(1)), (F(0), F(-1))]
    s_four = sum(bil(g2, v, (F(1), F(0))) ** 2 for v in four)
    ok &= emit({"check": "mutant_not_closed_under_reflections", "vectors": len(four),
                "closed_under_reflections": closed_under_reflections(four, g2),
                "n_times_sum_at_a_simple_root": str(2 * s_four), "two_card_form": 2 * len(four) * 2,
                "as_expected": not closed_under_reflections(four, g2) and 2 * s_four == 20
                and 2 * len(four) * 2 == 16})
    # vectors of norm 1 and 0: {0, v, -v} with B(v, v) = 1, closed under x -> x - B(x, a) a
    g1 = [[F(1)]]
    three = [(F(0),), (F(1),), (F(-1),)]
    s_three = sum(bil(g1, u, (F(1),)) ** 2 for u in three)
    ok &= emit({"check": "mutant_norm_not_2", "vectors": len(three),
                "closed_under_the_maps": closed_under_reflections(three, g1),
                "n_times_sum_at_v": str(s_three), "two_card_form": 2 * len(three) * 1,
                "as_expected": closed_under_reflections(three, g1) and s_three == 2 and 2 * len(three) == 6})
    # Mathlib's Cartan matrices at the small ranks
    agree = all(mathlib_d(n) == cartan(f"D{n}") for n in range(4, 25)) and all(
        mathlib_e(n) == cartan(f"E{n}") for n in (6, 7, 8))
    comp_d = {n: components(mathlib_d(n)) for n in range(1, 9)}
    comp_e = {n: components(mathlib_e(n)) for n in range(1, 9)}
    ok &= emit({"check": "mutant_small_diagrams", "mathlib_rules_agree_with_the_classical_ones": agree,
                "components_of_D_n": comp_d, "components_of_E_n": comp_e,
                "as_expected": agree and comp_d[2] == 2 and all(comp_d[n] == 1 for n in range(3, 9))
                and comp_e[3] == 2 and all(comp_e[n] == 1 for n in range(4, 9))})
    # D 1: the matrix (2), two roots, and the count 2 n (n - 1) = 0
    d1 = mathlib_d(1)
    r_d1 = roots(d1)
    s_d1 = sum(form(d1, v, (1,)) ** 2 for v in r_d1)
    ok &= emit({"check": "mutant_D_one", "matrix": d1, "roots_by_closure": len(r_d1),
                "count_by_the_formula_2n(n-1)": 2 * 1 * 0, "rank_times_sum_at_the_basis_vector": 1 * s_d1,
                "two_count_form": 2 * (2 * 1 * 0) * 2,
                "as_expected": d1 == [[2]] and len(r_d1) == 2 and s_d1 == 8})
    # three arithmetic facts
    diff = tau[2] - sigma(11, 2)
    ok &= emit({"check": "mutant_arithmetic", "tau_2_minus_sigma11_2": diff, "mod_691": diff % 691,
                "mod_692": diff % 692, "leech_norm_4": int(shell(0, 2)), "mod_65520": int(shell(0, 2)) % 65520,
                "mod_65521": int(shell(0, 2)) % 65521,
                "half_squared_minus_half_to_the_fourth": str(F(1, 2) ** 2 - F(1, 2) ** 4),
                "as_expected": diff % 691 == 0 and diff % 692 != 0 and shell(0, 2) % 65520 == 0
                and shell(0, 2) % 65521 != 0 and F(1, 2) ** 2 > F(1, 2) ** 4})
    # the constants of the last statement at m = 1 and of the root count
    ok &= emit({"check": "mutant_constants_at_m_1", "tau_1": tau[1],
                "r_N_2_minus_r_leech_2_for_each_h": sorted({int(shell(h, 1) - shell(0, 1)) for _, h in ROWS}),
                "twenty_four_h": sorted({24 * h for _, h in ROWS}),
                "as_expected": tau[1] == 1 and all(shell(h, 1) - shell(0, 1) == 24 * h for _, h in ROWS)
                and shell(0, 1) == 0})
    print(json.dumps({"summary": True, "rows": COUNT["rows"], "checks": COUNT["rows"] - COUNT["controls"],
                      "controls": COUNT["controls"], "not_as_expected": COUNT["not_as_expected"],
                      "all_as_expected": bool(ok)}), flush=True)
    return 0 if ok and COUNT["not_as_expected"] == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
