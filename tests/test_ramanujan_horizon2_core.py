"""
tests/test_ramanujan_horizon2_core.py
=====================================
Cross-domain exact Python verification and Mathesis-Gate hygiene audit for
`dualscale/lean/DualScale/Discovery/RamanujanHorizon2Core.lean` (Horizon 2
Exact Kernel Core covering Existing Knowledge & Ramanujan's Lost Notebook).
"""

from __future__ import annotations

from fractions import Fraction
import json
import math
from pathlib import Path
import re
import subprocess
import sys

import pytest

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.math_engine.exact_qseries import (
    CLASSICAL_CATALOG,
    eta_quotient_coeffs,
    poly_add_int,
    poly_inv_int,
    poly_mul_int,
    q_pochhammer,
)

LEAN_H2_PATH = (
    ROOT / "dualscale" / "lean" / "DualScale" / "Discovery" / "RamanujanHorizon2Core.lean"
)
MATHESIS_GATE_PATH = ROOT / "tools" / "mathesis-gate" / "mathesis_gate.py"
AUDIT_LEAN_PATH = ROOT / "dualscale" / "ci" / "audit_lean.py"
MANIFEST_PATH = ROOT / "docs" / "literature" / "corpus_manifest.json"
CORPUS_BIB_PATH = ROOT / "docs" / "literature" / "corpus_44.bib"


def _partitions_of(n: int, max_part: int | None = None) -> list[list[int]]:
    if max_part is None:
        max_part = n
    if n == 0:
        return [[]]
    res: list[list[int]] = []
    for k in range(min(n, max_part), 0, -1):
        for rest in _partitions_of(n - k, k):
            res.append([k] + rest)
    return res


def _dyson_rank(lam: list[int]) -> int:
    return 0 if not lam else lam[0] - len(lam)


def _andrews_garvan_crank(lam: list[int]) -> int:
    if not lam:
        return 0
    ones = sum(1 for x in lam if x == 1)
    if ones == 0:
        return lam[0]
    mu = sum(1 for x in lam if x > ones)
    return mu - ones


def _residue_dist(parts: list[list[int]], stat, m: int) -> list[int]:
    counts = [0] * m
    for p in parts:
        counts[stat(p) % m] += 1
    return counts


def _series_neg(a: list[int]) -> list[int]:
    return [v if i % 2 == 0 else -v for i, v in enumerate(a)]


def test_pillar1_dyson_rank_and_andrews_garvan_crank():
    p_table = CLASSICAL_CATALOG["partition_p"]["coeffs"][:15]
    assert [len(_partitions_of(n)) for n in range(15)] == p_table

    # Dyson rank succeeds mod 5 (p(4)=5, p(9)=30, p(14)=135) and mod 7 (p(5)=7, p(12)=77)
    assert _residue_dist(_partitions_of(4), _dyson_rank, 5) == [1] * 5
    assert _residue_dist(_partitions_of(9), _dyson_rank, 5) == [6] * 5
    assert _residue_dist(_partitions_of(14), _dyson_rank, 5) == [27] * 5
    assert _residue_dist(_partitions_of(5), _dyson_rank, 7) == [1] * 7
    assert _residue_dist(_partitions_of(12), _dyson_rank, 7) == [11] * 7

    # Andrews-Garvan crank succeeds mod 5, 7, AND mod 11 (p(6)=11)
    assert _residue_dist(_partitions_of(4), _andrews_garvan_crank, 5) == [1] * 5
    assert _residue_dist(_partitions_of(9), _andrews_garvan_crank, 5) == [6] * 5
    assert _residue_dist(_partitions_of(14), _andrews_garvan_crank, 5) == [27] * 5
    assert _residue_dist(_partitions_of(5), _andrews_garvan_crank, 7) == [1] * 7
    assert _residue_dist(_partitions_of(12), _andrews_garvan_crank, 7) == [11] * 7
    assert _residue_dist(_partitions_of(6), _andrews_garvan_crank, 11) == [1] * 11

    # Negative controls: Dyson rank FAILS mod 11 on p(6)=11; non-congruence n=3 fails mod 5
    rank_p6_mod11 = _residue_dist(_partitions_of(6), _dyson_rank, 11)
    assert rank_p6_mod11 == [1, 2, 1, 1, 0, 1, 1, 0, 1, 1, 2]
    assert rank_p6_mod11 != [1] * 11
    assert _residue_dist(_partitions_of(3), _andrews_garvan_crank, 5) == [1, 0, 1, 1, 0]


def test_pillar2_glaisher_partition_theorem():
    N = 16
    for d in (2, 3, 4, 5):
        # Product of geometric factors: parts repeat < d times
        geom_prod = [1] + [0] * (N - 1)
        for m in range(1, N):
            fac = [1 if (i % m == 0 and i // m < d) else 0 for i in range(N)]
            geom_prod = poly_mul_int(geom_prod, fac, N)

        # Product of 1/(1 - q^k) for d ∤ k
        not_div_den = [1] + [0] * (N - 1)
        for k in range(1, N):
            if k % d != 0:
                fac = [1 if i == 0 else (-1 if i == k else 0) for i in range(N)]
                not_div_den = poly_mul_int(not_div_den, fac, N)
        not_div_prod = poly_inv_int(not_div_den, N)

        # Eta-quotient η(dτ)/η(τ)
        eta_ref = eta_quotient_coeffs({1: -1, d: 1}, N)
        assert geom_prod == not_div_prod == eta_ref

    # Negative control: d=2 vs d=3 differ at q^2 (1 vs 2)
    assert eta_quotient_coeffs({1: -1, 2: 1}, 6)[2] == 1
    assert eta_quotient_coeffs({1: -1, 3: 1}, 6)[2] == 2


def test_pillar3_lost_notebook_mock_thetas_and_cubic_cf():
    N = 16

    # 5th-order mock theta functions & χ_0(q) = 2 F_0(q) - φ_0(-q)
    f0 = CLASSICAL_CATALOG["mock5_f0"]["coeffs"][:N]
    phi0 = CLASSICAL_CATALOG["mock5_phi0"]["coeffs"][:N]
    F0 = CLASSICAL_CATALOG["mock5_F0"]["coeffs"][:N]
    psi0 = CLASSICAL_CATALOG["mock5_psi0"]["coeffs"][:N]
    f1 = CLASSICAL_CATALOG["mock5_f1"]["coeffs"][:N]

    chi0 = [0] * N
    for n in range(N):
        inv_d = poly_inv_int(q_pochhammer(1, 1, n + 1, n, N), N)
        for k in range(N - n):
            chi0[n + k] += inv_d[k]
    assert chi0 == [2 * F0[i] - _series_neg(phi0)[i] for i in range(N)]
    # Negative control: omitting q -> -q fails at q^1
    assert chi0[1] == 1 and (2 * F0[1] - phi0[1]) == -1
    # Negative control: refutes legacy MockTheta.lean stub at q^3
    legacy_stub = [1, 1, -1, 0, 0, 1, -1, 0, 1, -1]
    assert f0[3] == 1 and legacy_stub[3] == 0 and f0[:10] != legacy_stub

    # 5th-order Group 2 identity: q χ_1(q) = 2 q F_1(q) + φ_1(-q)
    F1 = [0] * N
    phi1 = [0] * N
    chi1 = [0] * N
    for n in range(N):
        p = 2 * n * n + 2 * n
        if p < N:
            inv_d = poly_inv_int(q_pochhammer(1, 2, 1, n + 1, N), N)
            for k in range(N - p):
                F1[p + k] += inv_d[k]
        p2 = (n + 1) * (n + 1)
        if p2 < N:
            t = q_pochhammer(-1, 2, 1, n, N)
            for k in range(N - p2):
                phi1[p2 + k] += t[k]
        inv_c = poly_inv_int(q_pochhammer(1, 1, n + 1, n + 1, N), N)
        for k in range(N - n):
            chi1[n + k] += inv_c[k]
    lhs_g2 = [0] + chi1[: N - 1]
    rhs_g2 = [(2 * F1[i - 1] if i >= 1 else 0) + _series_neg(phi1)[i] for i in range(N)]
    assert lhs_g2 == rhs_g2

    # 6th-order Lost Notebook functions & identity: q (ρ_6(q) - λ_6(-q)) = ψ_6(q^2)
    phi6 = CLASSICAL_CATALOG["mock6_phi"]["coeffs"][:N]
    psi6 = CLASSICAL_CATALOG["mock6_psi"]["coeffs"][:N]
    rho6 = CLASSICAL_CATALOG["mock6_rho"]["coeffs"][:N]
    sigma6 = CLASSICAL_CATALOG["mock6_sigma"]["coeffs"][:N]
    assert phi6 == [1, -1, 2, -1, 1, -3, 3, -3, 4, -4, 6, -6, 5, -9, 11, -10]
    assert psi6 == [0, 1, -1, 1, -2, 3, -2, 2, -4, 5, -5, 5, -7, 9, -8, 9]
    assert rho6 == [1, 2, 3, 4, 6, 8, 11, 14, 18, 24, 30, 38, 47, 58, 72, 88]
    assert sigma6 == [0, 1, 1, 2, 3, 3, 5, 7, 8, 11, 14, 17, 22, 28, 33, 41]
    lam6 = [0] * N
    for n in range(N):
        term = poly_mul_int(
            q_pochhammer(1, 2, 1, n, N),
            poly_inv_int(q_pochhammer(-1, 1, 1, n, N), N),
            N,
        )
        sgn = -1 if (n & 1) else 1
        for k in range(N - n):
            lam6[n + k] += sgn * term[k]
    lhs_6 = [0] + [rho6[i] - _series_neg(lam6)[i] for i in range(N - 1)]
    rhs_6 = [psi6[i // 2] if i % 2 == 0 else 0 for i in range(N)]
    assert lhs_6 == rhs_6
    # Negative control: dropping negation fails at q^2
    assert ([0] + [rho6[i] - lam6[i] for i in range(N - 1)])[2] == 3 != rhs_6[2]

    # 7th-order mock theta functions
    assert CLASSICAL_CATALOG["mock7_F0"]["coeffs"][:N] == [1, 1, 0, 1, 1, 1, 0, 2, 1, 2, 1, 2, 1, 3, 2, 3]
    assert CLASSICAL_CATALOG["mock7_F1"]["coeffs"][:N] == [0, 1, 1, 1, 2, 1, 2, 2, 2, 3, 3, 2, 4, 4, 4, 4]
    assert CLASSICAL_CATALOG["mock7_F2"]["coeffs"][:N] == [1, 1, 2, 1, 2, 2, 3, 2, 3, 3, 4, 4, 5, 4, 6, 5]

    # Lost Notebook Part I Ch. 3 Cubic Continued Fraction C(q)/q^{1/3} = η(τ)η(6τ)^3/(η(2τ)η(3τ)^3)
    cur = [1] + [0] * (N - 1)
    for k in range(7, 0, -1):
        ak = [0] * N
        if k < N:
            ak[k] += 1
        if 2 * k < N:
            ak[2 * k] += 1
        cur = poly_add_int([1] + [0] * (N - 1), poly_mul_int(ak, poly_inv_int(cur, N), N), N)
    cubic_cf = poly_inv_int(cur, N)
    cubic_eta = eta_quotient_coeffs({1: 1, 2: -1, 3: -3, 6: 3}, N)
    assert cubic_cf == cubic_eta == [1, -1, 0, 2, -2, -1, 4, -4, -1, 8, -8, -2, 14, -14, -4, 24]
    assert cubic_cf != eta_quotient_coeffs({1: -1, 2: 1, 3: 3, 6: -3}, N)
    assert psi0[0] == 0 and f1[0] == 1


def test_pillar4_ono165_cusp_orders_and_negative_controls():
    def cusp_order(factors: list[tuple[int, int]], N: int, c: int) -> Fraction:
        num = sum((N // d) * (math.gcd(d, c) ** 2) * r for d, r in factors)
        den = 24 * math.gcd(c * c, N)
        return Fraction(num, den)

    # Delta (N=1)
    assert cusp_order([(1, 24)], 1, 1) == Fraction(1, 1)
    # eta(2t)^16 / eta(t)^8 (N=2)
    assert cusp_order([(1, -8), (2, 16)], 2, 1) == 0
    assert cusp_order([(1, -8), (2, 16)], 2, 2) == 1
    # theta_3^4 (N=4): valence sum over cusps {1,2,4} = 1 = (2/12)*6
    th4 = [(1, -8), (2, 20), (4, -8)]
    assert [cusp_order(th4, 4, c) for c in (1, 2, 4)] == [0, 1, 0]
    # eq_0722eebfe8^2 (N=12): valence sum over cusps {1,2,3,4,6,12} = 4 = (2/12)*24
    eq12_sq = [(1, 2), (2, -2), (3, 2), (4, 2), (6, -2), (12, 2)]
    assert [cusp_order(eq12_sq, 12, c) for c in (1, 2, 3, 4, 6, 12)] == [1, 0, 1, 1, 0, 1]
    # Cubic CF eta (N=6, k=0): cusp orders (0, 0, -1/3, 1/3), valence sum = 0
    cubic_f = [(1, 1), (2, -1), (3, -3), (6, 3)]
    assert [cusp_order(cubic_f, 6, c) for c in (1, 2, 3, 6)] == [0, 0, Fraction(-1, 3), Fraction(1, 3)]

    # Planned negative controls
    even_dil = eta_quotient_coeffs({2: -1}, 24)
    assert all(even_dil[2 * m + 1] == 0 for m in range(12))
    # NB1, NB3, DeepBurn cusp-0 c_eff < 0
    def ceff0(facs):
        return -sum(Fraction(r, d) for d, r in facs)

    assert ceff0([(3, 1), (8, 1), (9, -1)]) == Fraction(-25, 72)
    assert ceff0([(8, 6), (10, 3), (11, -3), (12, -5)]) == Fraction(-119, 330)
    deep_burn = [
        (1, 24), (2, 23), (3, -14), (4, -24), (5, -24), (6, -24),
        (7, -24), (8, -24), (9, -24), (10, -24), (11, -24), (12, -24),
    ]
    assert ceff0(deep_burn) == Fraction(-823, 2310)


def test_pillar5_chudnovsky_and_ramanujan_level2_pi():
    A, B, C3 = 13591409, 545140134, 640320**3
    S0 = Fraction(A, 1)
    S1 = S0 - Fraction(120 * (A + B), C3)
    pi_lo14, pi_hi14 = Fraction(31415926535897, 10**13), Fraction(31415926535898, 10**13)
    pi_lo28, pi_hi28 = Fraction(3141592653589793238462643383, 10**27), Fraction(3141592653589793238462643384, 10**27)

    assert 1 / (pi_hi14**2) < (12 * S0) ** 2 / C3 < 1 / (pi_lo14**2)
    assert not (1 / (pi_hi28**2) < (12 * S0) ** 2 / C3 < 1 / (pi_lo28**2))
    assert 1 / (pi_hi28**2) < (12 * S1) ** 2 / C3 < 1 / (pi_lo28**2)

    # Perturbation & wrong-sign negative controls
    S0_bad = Fraction(13591408, 1)
    assert not (1 / (pi_hi14**2) < (12 * S0_bad) ** 2 / C3 < 1 / (pi_lo14**2))
    S1_wrong_sign = S0 + Fraction(120 * (A + B), C3)
    assert not (1 / (pi_hi28**2) < (12 * S1_wrong_sign) ** 2 / C3 < 1 / (pi_lo28**2))

    # Ratio bounds
    for k in range(25):
        ratio = Fraction(
            8 * (6 * k + 5) * (6 * k + 3) * (6 * k + 1) * (A + B * (k + 1)),
            ((k + 1) ** 3) * C3 * (A + B * k),
        )
        assert ratio < Fraction(2, 10**14)
        if k >= 1:
            assert ratio < Fraction(1, 10**14)

    # Ramanujan Level-2 (882) 4/pi series
    R0 = Fraction(1123, 882)
    R1 = R0 - Fraction(3 * 22583, 32 * 882**3)
    R2 = R1 + Fraction(315 * 44043, 8192 * 882**5)
    assert Fraction(4, Fraction(31416, 10**4)) < R0 < Fraction(4, Fraction(31415, 10**4))
    assert Fraction(4, Fraction(31415926536, 10**10)) < R1 < Fraction(4, Fraction(31415926535, 10**10))
    assert Fraction(4, Fraction(31415926535897933, 10**16)) < R2 < Fraction(4, Fraction(31415926535897932, 10**16))
    for k in range(25):
        r2 = Fraction(
            (4 * k + 3) * (2 * k + 1) * (4 * k + 1) * (1123 + 21460 * (k + 1)),
            ((k + 1) ** 3) * 32 * (882**2) * (1123 + 21460 * k),
        )
        assert r2 < Fraction(1, 10**5)


def test_horizon2_lean_hygiene_mathesis_gate_and_corpus_bib():
    assert LEAN_H2_PATH.is_file()
    src = LEAN_H2_PATH.read_text(encoding="utf-8")

    # Contract & zero-import / zero-axiom / zero-sorry / zero-native_decide hygiene
    assert "-- MATHESIS-GATE: env=none" in src
    assert "-- MATHESIS-GATE: allow=propext" in src
    assert not re.search(r"^\s*import\s+Mathlib", src, re.MULTILINE)
    assert "native_decide" not in src
    stripped = re.sub(r"/-.*?-/", "", src, flags=re.DOTALL)
    stripped = re.sub(r"--.*", "", stripped)
    assert not re.search(r"^\s*axiom\s+", stripped, re.MULTILINE)
    assert not re.search(r"\bsorry\b", stripped)

    # >= 14 negative control theorems, each audited with #print axioms
    neg_ctrls = re.findall(r"^\s*theorem\s+(neg_ctrl_\w+)\b", src, re.MULTILINE)
    printed = set(re.findall(r"^\s*#print\s+axioms\s+(\w+)", src, re.MULTILINE))
    assert len(neg_ctrls) >= 14, f"Expected >= 14 neg_ctrl_ theorems, got {len(neg_ctrls)}"
    for nc in neg_ctrls:
        assert nc in printed, f"Negative control {nc} missing #print axioms"

    # Mathesis-Gate static check + audit_lean pass
    p_gate = subprocess.run(
        [sys.executable, str(MATHESIS_GATE_PATH), str(LEAN_H2_PATH), "--skip-footprints"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert p_gate.returncode == 0, p_gate.stdout + p_gate.stderr

    p_audit = subprocess.run(
        [sys.executable, str(AUDIT_LEAN_PATH), "--root", str(LEAN_H2_PATH.parent)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert p_audit.returncode == 0, p_audit.stdout + p_audit.stderr

    # 44-paper BibTeX corpus coverage check (Rule R4)
    assert CORPUS_BIB_PATH.is_file()
    bib_text = CORPUS_BIB_PATH.read_text(encoding="utf-8")
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    for paper in manifest["papers"]:
        assert paper["arxiv_id"] in bib_text, f"Missing arXiv ID {paper['arxiv_id']} in corpus_44.bib"
