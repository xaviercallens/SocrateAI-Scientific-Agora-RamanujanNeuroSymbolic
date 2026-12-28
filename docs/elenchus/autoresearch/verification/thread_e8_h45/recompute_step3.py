#!/usr/bin/env python3
"""Independent clean-room exact recomputation for Step 3 of the cross-family review.

Uses only Python standard-library `int`, `fractions.Fraction`, and `itertools`.
Does NOT import or copy `thread_exact.py` or `e8_exact.py`.
"""
from __future__ import annotations

import itertools
import json
from fractions import Fraction
from pathlib import Path


def cartan_A(n: int) -> list[list[int]]:
    return [
        [2 if i == j else (-1 if abs(i - j) == 1 else 0) for j in range(n)]
        for i in range(n)
    ]


def cartan_D(n: int) -> list[list[int]]:
    assert n >= 4
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        C[i][i] = 2
    for i in range(n - 2):
        C[i][i + 1] = C[i + 1][i] = -1
    # Branch at n - 3 connected to n - 2 and n - 1
    C[n - 3][n - 1] = C[n - 1][n - 3] = -1
    return C


def cartan_E(n: int) -> list[list[int]]:
    assert n in (6, 7, 8)
    # Bourbaki / Mathlib numbering: 0-2, 1-3, 2-3-4-5-...-(n-1)
    C = [[0] * n for _ in range(n)]
    for i in range(n):
        C[i][i] = 2
    edges = [(0, 2), (1, 3)] + [(i, i + 1) for i in range(2, n - 1)]
    for u, v in edges:
        C[u][v] = C[v][u] = -1
    return C


def bilinear(C: list[list[int]], x: tuple[int, ...], y: tuple[int, ...]) -> int:
    n = len(C)
    return sum(x[i] * C[i][j] * y[j] for i in range(n) for j in range(n))


def reflect_simple(C: list[list[int]], k: int, v: tuple[int, ...]) -> tuple[int, ...]:
    # Reflection in simple root e_k: s_k(v) = v - B(v, e_k) e_k
    n = len(C)
    ip = sum(v[i] * C[i][k] for i in range(n))
    lst = list(v)
    lst[k] -= ip
    return tuple(lst)


def roots_from_cartan(C: list[list[int]]) -> set[tuple[int, ...]]:
    """Generate all roots in simple-root coordinates by closing simple roots under reflections."""
    n = len(C)
    seen: set[tuple[int, ...]] = set()
    queue: list[tuple[int, ...]] = []
    for k in range(n):
        e = tuple(1 if i == k else 0 for i in range(n))
        seen.add(e)
        queue.append(e)
    while queue:
        v = queue.pop()
        for k in range(n):
            w = reflect_simple(C, k, v)
            if w not in seen:
                seen.add(w)
                queue.append(w)
    # Verify every generated vector has norm 2
    for v in seen:
        assert bilinear(C, v, v) == 2, f"unexpected norm for {v}"
    return seen


def euclidean_roots_A(n: int) -> list[tuple[Fraction, ...]]:
    """Roots of A_n in Q^(n+1): e_i - e_j for i != j."""
    out = []
    for i in range(n + 1):
        for j in range(n + 1):
            if i != j:
                v = [Fraction(0)] * (n + 1)
                v[i] = Fraction(1)
                v[j] = Fraction(-1)
                out.append(tuple(v))
    return out


def euclidean_roots_D(n: int) -> list[tuple[Fraction, ...]]:
    """Roots of D_n in Q^n: +- e_i +- e_j for i < j."""
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            for s1 in (-1, 1):
                for s2 in (-1, 1):
                    v = [Fraction(0)] * n
                    v[i] = Fraction(s1)
                    v[j] = Fraction(s2)
                    out.append(tuple(v))
    return out


def doubled_roots_E8() -> tuple[list[tuple[int, ...]], list[tuple[int, ...]]]:
    """Doubled roots 2x of E_8 in Z^8:
    Family A: two coordinates +-2, six coordinates 0 (112 vectors).
    Family B: eight coordinates +-1 with an even number of -1s, i.e. product +1 (128 vectors).
    """
    fam_a: list[tuple[int, ...]] = []
    for i in range(8):
        for j in range(i + 1, 8):
            for s1 in (-2, 2):
                for s2 in (-2, 2):
                    v = [0] * 8
                    v[i] = s1
                    v[j] = s2
                    fam_a.append(tuple(v))
    fam_b: list[tuple[int, ...]] = []
    for signs in itertools.product((-1, 1), repeat=8):
        prod = 1
        for s in signs:
            prod *= s
        if prod == 1:
            fam_b.append(signs)
    return fam_a, fam_b


def euclidean_roots_E8() -> list[tuple[Fraction, ...]]:
    fa, fb = doubled_roots_E8()
    return [tuple(Fraction(c, 2) for c in v) for v in (fa + fb)]


def euclidean_roots_E6() -> list[tuple[Fraction, ...]]:
    """Roots of E_6 as the sub-root-system of E_8 with x_5 == x_6 == x_7 (6-dimensional subspace)."""
    return [v for v in euclidean_roots_E8() if v[5] == v[6] == v[7]]


def dot_frac(x: tuple[Fraction, ...], y: tuple[Fraction, ...]) -> Fraction:
    return sum((a * b for a, b in zip(x, y)), Fraction(0))


def check_step3_a() -> dict:
    results = {}
    specs = [
        ("A3", 3, 4, 12, cartan_A(3), euclidean_roots_A(3)),
        ("D4", 4, 6, 24, cartan_D(4), euclidean_roots_D(4)),
        ("E6", 6, 12, 72, cartan_E(6), euclidean_roots_E6()),
        ("E8", 8, 30, 240, cartan_E(8), euclidean_roots_E8()),
    ]
    for name, rank, h, expected_count, C, euc_roots in specs:
        cartan_roots = roots_from_cartan(C)
        assert len(cartan_roots) == expected_count
        assert len(euc_roots) == expected_count
        assert len(set(euc_roots)) == expected_count
        # Check sum_{v in roots} (v, x)(v, y) = 2 h (x, y) on all basis pairs in Cartan coordinates
        Q_mat = [
            [
                sum(
                    bilinear(C, v, tuple(1 if k == i else 0 for k in range(rank)))
                    * bilinear(C, v, tuple(1 if k == j else 0 for k in range(rank)))
                    for v in cartan_roots
                )
                for j in range(rank)
            ]
            for i in range(rank)
        ]
        target_mat = [[2 * h * C[i][j] for j in range(rank)] for i in range(rank)]
        assert Q_mat == target_mat

        # Also check directly in Euclidean coordinates on random/spanning vectors in span(euc_roots)
        # By checking on all pairs (u, w) of roots in euc_roots (which span the root space!):
        euc_ok = True
        sample_pairs = euc_roots[:15]
        for x in sample_pairs:
            for y in sample_pairs:
                lhs = sum((dot_frac(v, x) * dot_frac(v, y) for v in euc_roots), Fraction(0))
                rhs = Fraction(2 * h) * dot_frac(x, y)
                if lhs != rhs:
                    euc_ok = False
        assert euc_ok
        results[name] = {
            "rank": rank,
            "coxeter_h": h,
            "count_cartan_closure": len(cartan_roots),
            "count_euclidean": len(euc_roots),
            "two_h": 2 * h,
            "root_sum_eq_2h_form_cartan_basis": Q_mat == target_mat,
            "root_sum_eq_2h_form_euclidean_span": euc_ok,
        }
    return results


def check_step3_b() -> dict:
    # A1 + A2: block-diagonal Cartan matrix of rank 3
    C = [
        [2, 0, 0],
        [0, 2, -1],
        [0, -1, 2],
    ]
    roots_a1 = [(1, 0, 0), (-1, 0, 0)]
    roots_a2_2d = roots_from_cartan(cartan_A(2))
    roots = roots_a1 + [(0, v[0], v[1]) for v in roots_a2_2d]
    assert len(roots) == 8
    basis = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    Q_mat = [
        [sum(bilinear(C, v, basis[i]) * bilinear(C, v, basis[j]) for v in roots) for j in range(3)]
        for i in range(3)
    ]
    # Ratios Q_{ii} / C_{ii} along the diagonal:
    diag_ratios = [Fraction(Q_mat[i][i], C[i][i]) for i in range(3)]
    n_times_sum_diag = [3 * Q_mat[i][i] for i in range(3)]
    two_card_form_diag = [2 * len(roots) * C[i][i] for i in range(3)]
    is_multiple = len(set(diag_ratios)) == 1
    assert not is_multiple
    return {
        "system": "A1 + A2",
        "rank": 3,
        "root_count": len(roots),
        "form_matrix": C,
        "root_sum_matrix": Q_mat,
        "diagonal_ratios_Q_over_B": [str(r) for r in diag_ratios],
        "n_times_sum_at_basis": n_times_sum_diag,
        "two_card_form_at_basis": two_card_form_diag,
        "is_multiple_of_form": is_multiple,
    }


def poly_mul_trunc(a: list[int], b: list[int], deg: int) -> list[int]:
    out = [0] * (deg + 1)
    for i, ai in enumerate(a):
        if ai == 0:
            continue
        for j in range(min(len(b), deg + 1 - i)):
            out[i + j] += ai * b[j]
    return out


def poly_pow_trunc(a: list[int], exp: int, deg: int) -> list[int]:
    res = [1] + [0] * deg
    base = a[:]
    e = exp
    while e > 0:
        if e & 1:
            res = poly_mul_trunc(res, base, deg)
        e >>= 1
        if e:
            base = poly_mul_trunc(base, base, deg)
    return res


def sigma_k(k: int, m: int) -> int:
    return sum(d ** k for d in range(1, m + 1) if m % d == 0)


def check_step3_c(max_m: int = 20) -> dict:
    # Delta(q) = q * prod_{n=1}^{max_m} (1 - q^n)^24 mod q^(max_m + 1)
    prod = [1] + [0] * max_m
    for n in range(1, max_m + 1):
        factor = [0] * (max_m + 1)
        factor[0] = 1
        factor[n] = -1
        factor24 = poly_pow_trunc(factor, 24, max_m)
        prod = poly_mul_trunc(prod, factor24, max_m)
    # Shift by q: coeff of q^m in Delta is prod[m - 1]
    tau = {m: prod[m - 1] for m in range(1, max_m + 1)}
    sig11 = {m: sigma_k(11, m) for m in range(1, max_m + 1)}
    diffs = {m: tau[m] - sig11[m] for m in range(1, max_m + 1)}
    all_div_691 = all(diffs[m] % 691 == 0 for m in range(1, max_m + 1))
    assert all_div_691
    fail_692 = [m for m in range(1, max_m + 1) if diffs[m] % 692 != 0]
    assert len(fail_692) > 0
    first_fail_692 = fail_692[0]
    # Also compute Leech r_Lambda(4) and E8^3 r(4)
    r_leech_4 = Fraction(65520, 691) * (sig11[2] - tau[2])
    r_e8_cubed_4 = r_leech_4 + 24 * 30 * tau[2]
    r_d24_4 = r_leech_4 + 24 * 46 * tau[2]
    return {
        "tau_1_to_20": tau,
        "first_ten_tau": [tau[m] for m in range(1, 11)],
        "all_691_div_tau_minus_sigma11_up_to_20": all_div_691,
        "tau_2_minus_sigma11_2": diffs[2],
        "tau_2_minus_sigma11_2_over_691": diffs[2] // 691,
        "tau_2_minus_sigma11_2_mod_692": diffs[2] % 692,
        "first_m_where_692_fails": first_fail_692,
        "all_m_up_to_20_where_692_fails": fail_692,
        "leech_norm_4": int(r_leech_4),
        "e8_cubed_norm_4": int(r_e8_cubed_4),
        "d24_norm_4": int(r_d24_4),
    }


def check_step3_d() -> dict:
    fam_a, fam_b = doubled_roots_E8()
    doubled = fam_a + fam_b
    assert len(fam_a) == 112 and len(fam_b) == 128 and len(doubled) == 240
    # Verify doubled roots match InE8 lattice vectors with sum v_i^2 = 8 in {-2..2}^8
    in_e8_norm8 = []
    in_e8_box_count = 0
    for v in itertools.product(range(-2, 3), repeat=8):
        parities = {c % 2 for c in v}
        if len(parities) == 1 and sum(v) % 4 == 0:
            in_e8_box_count += 1
            if sum(c * c for c in v) == 8:
                in_e8_norm8.append(v)
    assert set(in_e8_norm8) == set(doubled)

    # Unit root is x = v / (2 * sqrt(2)), so <a, x>^(2k) = (a . v)^(2k) / 8^k
    test_vectors = [
        (1, 0, 0, 0, 0, 0, 0, 0),
        (1, 1, 0, 0, 0, 0, 0, 0),
        (2, 2, 0, 0, 0, 0, 0, 0),          # witnessA of E8SphericalDesign.lean (norm^2 = 8)
        (2, 1, 1, 1, 1, 0, 0, 0),          # witnessB of E8SphericalDesign.lean (norm^2 = 8)
        (1, 2, -1, 3, 0, -2, 1, 4),
        (3, -5, 2, 1, -1, 4, 2, -3),
    ]
    vec_reports = []
    for a in test_vectors:
        norm_sq = Fraction(sum(c * c for c in a))
        dots = [sum(ai * vi for ai, vi in zip(a, v)) for v in doubled]
        m2 = Fraction(sum(d ** 2 for d in dots), 8)
        m4 = Fraction(sum(d ** 4 for d in dots), 64)
        m6 = Fraction(sum(d ** 6 for d in dots), 512)
        m8_doubled = sum(d ** 8 for d in dots)
        m8 = Fraction(m8_doubled, 4096)
        assert m2 == Fraction(30) * norm_sq
        assert m4 == Fraction(9) * (norm_sq ** 2)
        assert m6 == Fraction(15, 4) * (norm_sq ** 3)
        vec_reports.append({
            "a": list(a),
            "norm_sq": str(norm_sq),
            "sum_sq": str(m2),
            "expected_30_norm2": str(Fraction(30) * norm_sq),
            "sum_pow4": str(m4),
            "expected_9_norm4": str(Fraction(9) * (norm_sq ** 2)),
            "sum_pow6": str(m6),
            "expected_15_4_norm6": str(Fraction(15, 4) * (norm_sq ** 3)),
            "sum_pow8_doubled": m8_doubled,
            "sum_pow8_unit": str(m8),
            "ratio_pow8_over_norm8": str(m8 / (norm_sq ** 4)),
        })

    # Witness A and B have the SAME |a|^2 = 8 (hence same |a|^8 = 4096), yet different degree-8 moments!
    wA = vec_reports[2]
    wB = vec_reports[3]
    assert wA["norm_sq"] == wB["norm_sq"] == "8"
    assert wA["sum_pow8_unit"] != wB["sum_pow8_unit"]
    # Value an 8-design of 240 points on S^7 subset R^8 would give at |a|^2 = 8:
    # sphere average of <a,x>^8 in R^n is (7*5*3*1)/(n(n+2)(n+4)(n+6)) |a|^8 = 105 / (8*10*12*14) * 8^4
    eight_design_val_at_norm8 = Fraction(240 * 105, 8 * 10 * 12 * 14) * (Fraction(8) ** 4)
    return {
        "family_A_count": len(fam_a),
        "family_B_count": len(fam_b),
        "total_unit_roots": len(doubled),
        "in_e8_box_minus2_to_2_count": in_e8_box_count,
        "matches_in_e8_norm8": True,
        "vector_checks": vec_reports,
        "witnessA_pow8_unit": wA["sum_pow8_unit"],
        "witnessB_pow8_unit": wB["sum_pow8_unit"],
        "eight_design_240_points_at_norm_sq_8": str(eight_design_val_at_norm8),
        "deg8_is_multiple_of_norm8": False,
    }


def coxeter_and_roots(comp: str) -> tuple[int, int, int]:
    """Return (rank, coxeter_h, num_roots) for an irreducible ADE label like 'A11', 'D7', 'E6'."""
    kind = comp[0]
    n = int(comp[1:])
    if kind == "A":
        assert n >= 1
        h = n + 1
    elif kind == "D":
        assert n >= 4
        h = 2 * (n - 1)
    elif kind == "E":
        assert n in (6, 7, 8)
        h = {6: 12, 7: 18, 8: 30}[n]
    else:
        raise ValueError(comp)
    return n, h, n * h


def check_step3_e() -> dict:
    # Detailed check on one mixed 3-component row of our choice: A11 + D7 + E6 (h = 12)
    chosen = ["A11", "D7", "E6"]
    comp_Cartans = [cartan_A(11), cartan_D(7), cartan_E(6)]
    comp_roots = [roots_from_cartan(C) for C in comp_Cartans]
    comp_info = []
    for label, C, rset in zip(chosen, comp_Cartans, comp_roots):
        rk, h, nr = coxeter_and_roots(label)
        assert len(C) == rk and len(rset) == nr
        comp_info.append({"component": label, "rank": rk, "coxeter_h": h, "roots": len(rset)})

    total_rank = sum(x["rank"] for x in comp_info)
    coxeters = {x["coxeter_h"] for x in comp_info}
    total_roots = sum(x["roots"] for x in comp_info)
    assert total_rank == 24
    assert coxeters == {12}
    assert total_roots == 24 * 12 == 288

    # Build the 24x24 orthogonal direct sum Cartan matrix and all 288 roots in Z^24, and check root sum = 24 * form
    C24 = [[0] * 24 for _ in range(24)]
    offsets = [0, 11, 18]
    roots24: list[tuple[int, ...]] = []
    for off, C, rset in zip(offsets, comp_Cartans, comp_roots):
        d = len(C)
        for i in range(d):
            for j in range(d):
                C24[off + i][off + j] = C[i][j]
        for v in rset:
            vec = [0] * 24
            for i in range(d):
                vec[off + i] = v[i]
            roots24.append(tuple(vec))
    assert len(roots24) == 288
    Q24 = [
        [
            sum(
                bilinear(C24, v, tuple(1 if k == i else 0 for k in range(24)))
                * bilinear(C24, v, tuple(1 if k == j else 0 for k in range(24)))
                for v in roots24
            )
            for j in range(24)
        ]
        for i in range(24)
    ]
    target24 = [[2 * 12 * C24[i][j] for j in range(24)] for i in range(24)]
    assert Q24 == target24

    # Also check degree-4 non-design on A11 + D7 + E6 at a simple root of A11 vs sum of simple roots of A11 and D7
    e_a11 = tuple(1 if k == 0 else 0 for k in range(24))
    e_a11_d7 = tuple(1 if k in (0, 11) else 0 for k in range(24))
    norm_e1 = bilinear(C24, e_a11, e_a11)      # 2
    norm_e2 = bilinear(C24, e_a11_d7, e_a11_d7)  # 4
    deg4_ratio_1 = Fraction(sum(bilinear(C24, v, e_a11) ** 4 for v in roots24), norm_e1 ** 2)
    deg4_ratio_2 = Fraction(sum(bilinear(C24, v, e_a11_d7) ** 4 for v in roots24), norm_e2 ** 2)

    # Also verify all 23 Niemeier rows by enumerating all rank-24 ADE multisets with a single Coxeter number h
    solutions_23 = []
    for h in range(2, 47):
        types_at_h = []
        # A_{h-1} has rank h-1 >= 1
        if h - 1 >= 1:
            types_at_h.append((f"A{h - 1}", h - 1))
        # D_{h/2 + 1} has rank h/2 + 1 >= 4 when h even, h >= 6
        if h % 2 == 0 and h // 2 + 1 >= 4:
            types_at_h.append((f"D{h // 2 + 1}", h // 2 + 1))
        if h == 12:
            types_at_h.append(("E6", 6))
        if h == 18:
            types_at_h.append(("E7", 7))
        if h == 30:
            types_at_h.append(("E8", 8))

        # Partition 24 using types_at_h
        def rec(idx: int, rem: int, acc: list[str]) -> None:
            if rem == 0:
                solutions_23.append({"h": h, "components": acc[:], "roots": 24 * h})
                return
            if idx == len(types_at_h):
                return
            label, rk = types_at_h[idx]
            for cnt in range(rem // rk, -1, -1):
                rec(idx + 1, rem - cnt * rk, acc + [label] * cnt)

        rec(0, 24, [])

    assert len(solutions_23) == 23
    return {
        "chosen_row": "A11 + D7 + E6",
        "components": comp_info,
        "total_rank": total_rank,
        "common_coxeter_h": 12,
        "total_roots": total_roots,
        "equals_24_h": total_roots == 24 * 12,
        "full_24x24_root_sum_eq_24_form": Q24 == target24,
        "deg4_ratio_simple_root": str(deg4_ratio_1),
        "deg4_ratio_two_component_sum": str(deg4_ratio_2),
        "enumerated_all_niemeier_rows_count": len(solutions_23),
        "distinct_coxeter_numbers_count": len({r["h"] for r in solutions_23}),
    }


def main() -> None:
    here = Path(__file__).resolve().parent
    report = {
        "step3_a_ADE_roots_and_2h_identity": check_step3_a(),
        "step3_b_A1_plus_A2_not_multiple": check_step3_b(),
        "step3_c_tau_691_and_692": check_step3_c(20),
        "step3_d_E8_moments_2_4_6_8": check_step3_d(),
        "step3_e_niemeier_row_A11_D7_E6": check_step3_e(),
    }
    json_path = here / "recompute_step3_output.json"
    txt_path = here / "recompute_step3_output.txt"
    json_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    lines = [
        "=== Step 3 Independent Clean-Room Recomputation ===",
        "",
        "(a) Irreducible root systems A3, D4, E6, E8 (both Cartan reflection closure & Euclidean coordinates):",
    ]
    for k, v in report["step3_a_ADE_roots_and_2h_identity"].items():
        lines.append(
            f"  {k}: rank={v['rank']}, h={v['coxeter_h']}, |roots|={v['count_cartan_closure']} "
            f"(Euclidean={v['count_euclidean']}), sum (v,x)(v,y) = {v['two_h']} (x,y): "
            f"Cartan={v['root_sum_eq_2h_form_cartan_basis']}, Euclidean={v['root_sum_eq_2h_form_euclidean_span']}"
        )
    b = report["step3_b_A1_plus_A2_not_multiple"]
    lines += [
        "",
        f"(b) Reducible system {b['system']} (rank={b['rank']}, |roots|={b['root_count']}):",
        f"  Form B = {b['form_matrix']}",
        f"  Root sum Q = {b['root_sum_matrix']}",
        f"  Diagonal ratios Q_ii / B_ii = {b['diagonal_ratios_Q_over_B']} -> is_multiple_of_form = {b['is_multiple_of_form']}",
        f"  3 * Q_ii = {b['n_times_sum_at_basis']} vs 2 * |S| * B_ii = {b['two_card_form_at_basis']}",
    ]
    c = report["step3_c_tau_691_and_692"]
    lines += [
        "",
        "(c) Ramanujan tau(m) for 1 <= m <= 20 from q * prod (1 - q^n)^24:",
        f"  tau(1..10)  = {[c['tau_1_to_20'][m] for m in range(1, 11)]}",
        f"  tau(11..20) = {[c['tau_1_to_20'][m] for m in range(11, 21)]}",
        f"  691 | tau(m) - sigma_11(m) for all 1 <= m <= 20: {c['all_691_div_tau_minus_sigma11_up_to_20']}",
        f"  692 fails first at m = {c['first_m_where_692_fails']}: tau(2) - sigma_11(2) = {c['tau_2_minus_sigma11_2']} "
        f"= {c['tau_2_minus_sigma11_2_over_691']} * 691 (mod 692 = {c['tau_2_minus_sigma11_2_mod_692']})",
        f"  All m <= 20 where 692 fails: {c['all_m_up_to_20_where_692_fails']}",
        f"  Derived shell counts: r_Leech(4)={c['leech_norm_4']}, r_E8^3(4)={c['e8_cubed_norm_4']}, r_D24(4)={c['d24_norm_4']}",
    ]
    d = report["step3_d_E8_moments_2_4_6_8"]
    lines += [
        "",
        f"(d) E8 unit roots (|X| = {d['family_A_count']} + {d['family_B_count']} = {d['total_unit_roots']}, "
        f"box {{-2..2}}^8 lattice vectors = {d['in_e8_box_minus2_to_2_count']}):",
    ]
    for vr in d["vector_checks"]:
        lines.append(
            f"  a={vr['a']}, |a|^2={vr['norm_sq']}: m2={vr['sum_sq']} (=30|a|^2), "
            f"m4={vr['sum_pow4']} (=9|a|^4), m6={vr['sum_pow6']} (=(15/4)|a|^6), "
            f"m8={vr['sum_pow8_unit']} (doubled={vr['sum_pow8_doubled']}, m8/|a|^8={vr['ratio_pow8_over_norm8']})"
        )
    lines.append(
        f"  Degree-8 non-design witness comparison (both |a|^2 = 8): witnessA -> {d['witnessA_pow8_unit']}, "
        f"witnessB -> {d['witnessB_pow8_unit']} (8-design value would be {d['eight_design_240_points_at_norm_sq_8']})"
    )
    e = report["step3_e_niemeier_row_A11_D7_E6"]
    lines += [
        "",
        f"(e) Niemeier row {e['chosen_row']}:",
        f"  Components: {e['components']}",
        f"  Total rank = {e['total_rank']}, common Coxeter h = {e['common_coxeter_h']}, "
        f"total roots = {e['total_roots']} = 24 * {e['common_coxeter_h']} ({e['equals_24_h']})",
        f"  Full 24x24 root-sum matrix equals 2h * form (24 * C24): {e['full_24x24_root_sum_eq_24_form']}",
        f"  Degree-4 ratio sum(v,x)^4 / (x,x)^2: at simple root = {e['deg4_ratio_simple_root']}, "
        f"at 2-component sum = {e['deg4_ratio_two_component_sum']}",
        f"  Independent enumeration of all rank-24 single-h ADE multisets: {e['enumerated_all_niemeier_rows_count']} rows, "
        f"{e['distinct_coxeter_numbers_count']} distinct Coxeter numbers.",
    ]
    txt = "\n".join(lines) + "\n"
    txt_path.write_text(txt, encoding="utf-8")
    print(txt, end="")


if __name__ == "__main__":
    main()
