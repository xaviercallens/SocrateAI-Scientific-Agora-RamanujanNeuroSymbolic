#!/usr/bin/env python3
"""Writes ../REGISTER.md and ../CORRECTIONS.md from the result files of the autoresearch loop.

  python3 docs/elenchus/autoresearch/register/make_register.py

Generated: ids, statuses, scores, rounds, titles (first line of hypotheses/HNN.md), counterexamples, counts, the
list of Lean files with their numbers of declarations. Typed below, by an AI agent on 2026-12-27: the theme of each
hypothesis, the level of evidence of each kept one, the Lean files attached to it, and the text of each correction.
The script stops if an id is missing from a typed table or if a named file does not exist.
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE: Path = Path(__file__).resolve().parent
AR: Path = HERE.parent
REPO: Path = AR.parents[2]
LEAN: str = "dualscale/lean/DualScale/Elenchus/Autoresearch/"
NIEM: str = "dualscale/lean-niemeier/Niemeier/"

THEMES: dict[str, str] = {
    "A": "Partitions and congruences",
    "B": "Rogers-Ramanujan functions and Schur's polynomials",
    "C": "Mock theta functions, rank and crank, asymptotic formulas",
    "D": "The tau function, Eisenstein series, eta powers",
    "E": "Lattices, theta series and their zeta functions",
    "F": "Sums of powers, series for 1/pi, continued fractions, others",
}
THEME_OF: dict[str, str] = {}
for theme, ids in {
    "A": [1, 6, 7, 10, 14, 31, 34, 35, 36, 39, 40, 41, 47],
    "B": [2, 3, 4, 5, 22, 23, 24, 25, 26, 27, 28, 29, 30, 61, 63, 75, 99, 144, 147, 149, 152, 154, 155, 158, 159, 161,
          164, 167, 168, 169, 170, 171, 172],
    "C": [8, 9, 11, 12, 13, 15, 42, 43, 44, 45, 46, 68, 86, 87, 88, 89, 90, 91, 92, 94, 145],
    "D": [16, 17, 21, 38, 48, 53, 54, 56, 62, 65, 66, 67, 72, 79, 82, 97, 98, 100, 128, 129],
    "E": [57, 58, 59, 60, 69, 70, 71, 73, 74, 77, 78, 80, 81, 83, 84, 85, 95, 96, 101, 102, 103, 104, 105, 106,
          110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143,
          165, 173, 174, 175, 176, 177, 178, 179, 180],
    "F": [18, 19, 20, 32, 33, 37, 49, 50, 51, 52, 55, 64, 76, 93, 107, 108, 109, 146, 148, 150, 151, 153, 156, 157, 160,
          162, 163, 166],
}.items():
    for i in ids:
        THEME_OF[f"H{i:02d}"] = theme

# level of evidence of the kept hypotheses
LEVELS: dict[str, str] = {
    "L": "a general statement is proved in Lean 4 (kernel-checked); what exactly is said in the note",
    "C": "certified computation (exact rational or interval arithmetic) about a continuum, about all n, or at finitely "
         "many points of an analytic quantity; sometimes given a classical formula taken as known",
    "F": "exact finite check only",
}
LEVEL_OF: dict[str, tuple[str, str]] = {
    "H11": ("F", "number of Rademacher terms, finite range"),
    "H180": ("F", "floating-point computation, not exact: the rule is right for 797 of 800 new random lattices; mostly the intermediate value theorem; the explicit family tried has no example"),
    "H179": ("F", "floating-point computation, not exact: no second balance point for 16 named pairs; 24 of 600 random lattices have one, confirmed at 50 digits; fixed seeds"),
    "H161": ("C", "the closed forms of the 3-dissections of the Rogers-Ramanujan continued fraction and its reciprocal for "
                  "every q by a written proof (hypothesis_h161/PROOF.md; check_proof.py; read by a model of another family on 2026-12-29, accept with notes, verification/h161_proof), after 3000 "
                  "coefficients per component by two methods (round 13); not in Lean, not read by a human; not found in "
                  "the sources searched (Andrews-Berndt and Hirschhorn's book not opened). Worded 'proved' and level "
                  "changed from F to C on 2026-12-29, on the owner's word"),
    "H12": ("F", "the part modulo 7, checked for n < 160000; the part modulo 5 is Waldherr's theorem and the part modulo 11 follows from an identity of Wang (review of 2026-12-28)"),
    "H14": ("F", "finite range (0 < D < 99996); a Lean file proves part (a) under stated hypotheses; not found in the literature "
                 "(review of 2026-12-28)"),
    "H27": ("L", "the family d = M is proved in Lean (H27Carlitz.lean); the full factor list is a finite check"),
    "H42": ("F", "finite range (m <= 260 near n = m^2); the case m = 0 follows from Chen-Ji-Zang (review of 2026-12-28); "
                 "the Lean file says what it does not prove"),
    "H45": ("L", "the order a0 <= a1 <= a2, the two equality sets and the zeros, for every m (H45Complete.lean, "
                 "h45_complete, 2026-12-28), with the sum for F1 started at n = 0 (term 1): at m >= 1 this is "
                 "Ramanujan's F1, at m = 0 the statement depends on that convention"),
    "H61": ("L", "the law D(u) D(-u/D(u)) = 1 for the formal zero (H61Full.lean), its equivalence with an involution "
                 "and the relations of degree 2, 4, 6, 8 between coefficients (H61Coefficients.lean); every even coefficient is "
                 "an integer polynomial in the odd ones, for every degree, when 2 is not a zero divisor "
                 "(OddDeterminationChecks.O2). Not proved: "
                 "the link with the Euler expansion"),
    "H62": ("L", "the level-2 trace identities for every k and n (LevelTwoTrace.lean). Not proved: the "
                 "identification with modular forms"),
    "H65": ("L", "the two identities of page 52 in every field of characteristic 0, and that the other reading is false"),
    "H71": ("L", "existence of a real zero in an explicit unit interval for the 21 lattices with h >= 4 "
                 "(RealZeroIntervals.lean); uniqueness is H81 (certified, not in Lean)"),
    "H75": ("F", "irreducibility of 38 cofactors, exact"),
    "H76": ("L", "the descent 16n -> n for at most seven squares and three infinite families (H76.lean); the converse "
                 "is reduced in Lean to one hypothesis on seven squares (ThreeTierChecks.lean), which the Rust "
                 "program checks up to 10^9 and nothing proves"),
    "H78": ("C", "no real zero in (0, 12) for h = 0, 2, 3"),
    "H80": ("C", "a zero-free rectangle for the lattice A2^12"),
    "H81": ("C", "exactly one real zero in (9, 12) for each of the 16 Coxeter numbers h >= 4"),
    "H82": ("F", "rank of a finite table"),
    "H83": ("C", "one zero in a disk of radius 1/100; the coefficient identity is checked for n <= 2000 and is "
                 "Jacobi's theorem beyond (stated as a Prop in IntuitionOpen.lean, not proved)"),
    "H87": ("C", "twelve points; one coefficient of the series of H88, same remark"),
    "H88": ("C", "eight points, two of them predicted in writing; the arithmetic of the coefficients is in Lean "
                 "(`H88Checks.lean`). After the run the series was recognised as the expansion of a Mordell "
                 "integral, probably of a classical transformation formula: see `programme/PROGRAMME.md`, P1"),
    # round 9
    "H89": ('C', 'five points; the sister of H88 for psi_0, integrand cosh(9y)/(2cosh(10y) - 1), predicted before any value was computed'),
    "H90": ('F', '601 coefficients; companion (phi_1) of the lost-notebook entry p025-05; very probably in Andrews-Berndt Part V, which could not be read'),
    "H94": ('F', '2 <= n <= 2000; coefficients of the lost-notebook series p025-05; a proof would need an effective asymptotic formula'),
    "H97": ('F', '400 <= n <= 2997; the eta quotient typed in the dual-scale paper; the period was predicted from the cusps before the run; it has negative coefficients from n = 1'),
    "H101": ('C', 'two certified inequalities for the majorant M; the zero-free half-plane Re s >= 3.48 follows by a five-line argument that is written, not machine-checked'),
    "H102": ('C', 'one certified zero at 3.3877 + 208.4800 i (Rouche on rational Taylor models); with H83 and H101 the supremum of the real parts is in (3.3777, 3.48)'),
    "H103": ('C', '19 points, words of length <= 12; for every x and every period by a written Jensen argument (not machine-checked). Nearest published theorem: Betermin-Petrache 2017, with a condition on the scale'),
    "H104": ('C', '19 points, words of length <= 12; for every x and every period by the chord bound (written, not machine-checked)'),
    "H105": ('F', 'two exact inequalities; the sign change of 9R against dhcp lies between x = 0.900 and 0.901'),
    "H107": ('F', 'n <= 10^7; squares of sums of two squares: six suffice, and only 15, 39, 60, 63, 78, 159, 240 need six'),
    "H109": ('F', 'n <= 10^7; squares of the norms of Q(sqrt -7): eight suffice and only 47 needs eight'),
    # round 10
    "H115": ('F', 'n <= 400, three sites of the ideal perovskite: the site sums are 6 col - 2 NaCl, 12 col + 4 NaCl, 2 col + 2 NaCl; elementary, by parity classes'),
    "H119": ('F', 'm <= 2000 (and E8 enumerated to norm 20): the root-character sum of E8 is 16 (1 - 2X)(1 - 16X) zeta(s) zeta(s-3)'),
    "H123": ('F', "eleven solvable sums, n <= 4096: the lab's two-layer rule is exact for eight and wrong for three (kagome q = 0, the sqrt5 order of Z^2, D4), with the reason"),
    "H125": ('C', 'two certified inequalities; no zero of the single-stripe sum of Z^4 for Re s >= 2.3, by a written majorant argument (not machine-checked); >= 2.2 with the exact factor at 2 (verification/round10_v13/sharper_factor_at_2.py, after the run)'),
    "H126": ('C', 'two certified inequalities; no zero of the Epstein zeta function of Z^6 for Re s >= 3.35, by a written majorant argument (not machine-checked); >= 3.3 with the exact factor at 2 (verification/round10_v13/sharper_factor_at_2.py, after the run)'),
    "H131": ('F', 'six words, e <= 60: honeycomb layers obey the same word problem as close-packed layers, with coupling b(q) = eta(q)^3/eta(q^3); ABC < AB < AA at 19 scales'),
    "H132": ('C', 'words of length <= 10 over three letters without the adjacency constraint, 19 scales: ABC is still the only minimiser; for every x and every period by a written Jensen argument (Proposition prop:stackfree of the journal, version 1.3; not machine-checked). Level changed from F to C on 2026-12-28, on the owner\'s word'),
    "H133": ('F', '99 scales: the five polytypes 3C, 6H, 15R, 4H, 2H are ordered by hexagonality for the Gaussian interlayer energy'),
    "H135": ('F', 'words of length <= 10 over four equivalent registries, 19 scales: the 4-cycle ABCD is the only minimiser; the Jensen proof of the three-registry case does not apply'),
    "H137": ('F', 'square layers with the four registries of the half lattice, words of length <= 8: the minimiser is the body-centred alternation at (1/2, 1/2) and a 4-cycle at (1/100, 1/2)'),
    "H138": ('F', '32 sublattices of Z^2 of index <= 6, 19 scales: removing one class always costs Gaussian energy at equal density (equality only for D2); the closest paper (Betermin 2021) was not read'),
    # round 14
    "H162": ('F', 'the three closed forms of round 13 for the 3-dissections of the Goellnitz-Gordon continued fraction and its reciprocal (two single products of period 24, one sum of two products), 3000 coefficients per component, 2000 new; corrects H156'),
    "H163": ('F', "the seventeen closed forms of round 13 for the 3-dissections of McLaughlin's R_(7,t) and their reciprocals (nine single products of period 21, eight sums of two products), 3000 coefficients per component, 2000 new; corrects H157"),
    "H164": ('F', 'the four closed forms of round 13 for the 6-dissections of u and 1/u (two single products of period 30, two sums of two products), 3000 coefficients per component, 2000 new, u = H/G; corrects H158'),
    "H166": ('F', 'n <= 4*10^7; squares of the norms of Z[sqrt(-2)]: five suffice, and the n needing five are 27 numbers up to 1559 and 4^a m (a >= 1, m in 59, 286, 466), the three above 10^7 predicted by value; corrects H108'),
    "H141": ('F', '39 scales: at equal density the kagome lattice has lower Gaussian energy than the honeycomb lattice for p <= 30/40 and higher for p >= 31/40'),
}
LEAN_FILES: dict[str, list[str]] = {
    "H04": [LEAN + "H04.lean"], "H06": [LEAN + "H06.lean"], "H07": [LEAN + "H07.lean"], "H14": [LEAN + "H14.lean"],
    "H21": [LEAN + "H21.lean"], "H26": [LEAN + "H26.lean"], "H27": [LEAN + "H27.lean", LEAN + "H27Carlitz.lean"],
    "H42": [LEAN + "H42.lean"], "H45": [LEAN + "H45.lean", LEAN + "H45Complete.lean"],
    "H61": [LEAN + "H61.lean", LEAN + "H61Full.lean", LEAN + "H61Coefficients.lean"],
    "H62": [NIEM + "LevelTwoTrace.lean"], "H65": [LEAN + "H65.lean"],
    "H71": [NIEM + "RealZeros.lean", NIEM + "RealZeroIntervals.lean"],
    "H76": [LEAN + "H76.lean", LEAN + "ThreeTierChecks.lean"],
    "H83": [LEAN + "IntuitionChecks.lean", LEAN + "IntuitionOpen.lean"],
    "H84": [LEAN + "IntuitionOpen.lean"], "H85": [LEAN + "IntuitionOpen.lean"],
    "H88": [LEAN + "H88Checks.lean"],
}

# the refuted statements and what replaced them: (what replaces it, where, standing of the replacement)
CORRECTIONS: dict[str, tuple[str, str, str]] = {
    "H04": ("Finite zero sets hold for the moduli 5 and 7 of the family; for 11 and 13 some pairs have zeros far "
            "out. The follow-up statements (S1...) are in the result file.", "results/H04.json", "observation, not re-tested under a new id"),
    "H15": ("The ledger label 'mock theta' covers 11 rows that are sides of identities with a pure product; the test "
            "separates the remaining 42 rows.", "results/H15.json", "observation"),
    "H18": ("Among n <= 10^7 that need at least 18 fourth powers, the only ones outside the classes 14, 15 modulo 16 "
            "are 1008 and 1248.", "results/H18.json", "exact finite check, same run"),
    "H20": ("Rational limits are not isolated accidents: the perturbed family also has one; a rank test explains 95 "
            "hits.", "results/H20.json", "observation"),
    "H21": ("Control, expected false: no congruence of that shape for the primes 11 to 61.", "results/H21.json (primes 11 to 61); H21.lean (primes 11 to 31)",
            "the negative statement is what holds"),
    "H30": ("None. The polynomials are not unimodal from M = 11 on (odd M); I have no replacement statement.",
            "none", "no correction"),
    "H35": ("None. The zero density of p(n) modulo l is not uniform; an excess in one residue class was seen in an "
            "exploratory script.", "results/H35.json", "no correction"),
    "H36": ("The exact tables of exponents for l <= 37 replace the guessed classification.", "results/H36.json",
            "exact finite check on two ranges"),
    "H38": ("(q; q)^k has no zero coefficient below 9000 for odd k in 7..31 except k = 15; k = 5 and k = 15 have zeros.",
            "results/H38.json", "exact finite check"),
    "H43": ("None. The crank is not equidistributed modulo 25, 35, 49, 55, 77, 121 on those progressions.", "none", "no correction"),
    "H53": ("tau(n) = sigma_11(n) modulo 2^11 only for n = 1 (mod 8); the other classes have the classical moduli.",
            "H72 (status known)", "known: the classical table of congruences modulo powers of 2"),
    "H54": ("Control, expected false: the next pole contributes a term that grows.", "results/H54.json", "the negative statement is what holds"),
    "H63": ("The cofactor is irreducible for 6 <= M <= 24; M = 5 is the degenerate case with cofactor 1.", "H75 (keep)", "exact finite check"),
    "H64": ("At most 8 squares except n = 137 (which needs 9); the numbers that need 8 are 16^j m with m = 8 (mod 16), "
            "m = 121 or m = 137.", "H76 (keep)", "Lean for the descent and the families; the converse is checked to 4*10^7 in Python "
            "and to 10^9 in Rust, not proved"),
    "H66": ("The rank for n = 46 depends on the window: 7 on 16 x 14, 8 on the doubled and on the tripled window.",
            "H79 (false), then H82 (keep)", "exact finite check; the rank of the infinite table is not known"),
    "H69": ("The mass formula holds in rank 24 with the corrected order of the group of A7^2 D5^2.", "H74 (known)", "known (Conway-Sloane)"),
    "H77": ("Sixteen distinct Coxeter numbers h >= 4 (not 19), one real zero in (9, 12) for each.", "H81 (keep)", "certified computation"),
    "H79": ("The rank of the table of eta^46 is 8 on the tripled window.", "H82 (keep)", "exact finite check"),
    "H86": ("Not false but too weak, and its reason (one real character, next coefficient -921/2) is contradicted. "
            "The coefficient is -873/2 (H87) and the whole tail is consistent with the generating function "
            "cosh(3y)/(2cosh(10y) - 1) (H88).", "H87 (keep), H88 (keep)", "certified computation at 12 and 8 points; not a proof of an expansion"),
    # round 9
    "H98": ('The growth rate of the prediction is right (cusp of denominator 3, as H97 confirms); its constant is too large by about 10^6. The exact values are in the result file.', 'results/H98.json', 'no corrected statement; the constant of the leading term was not re-derived'),
    "H108": ('Five elements suffice for n <= 10^7, and the numbers that need five and are divisible by 4 are 59 * 4^a, 286 * 4^a and 466 * 4^a (a >= 1), not 71 * 4^a.', 'H166 (keep), results/H108.json', 'exact finite check to 4*10^7 under a new id (round 14): the three new exceptions above 10^7 predicted by value'),
    # round 10
    "H134": ('Among the balanced words of length 12 with adjacent letters different, the word ABABACACBCBC maximises the stacking energy at the three scales x = 1/20, 1/2, 19/20.', 'H165 (discard), results/H134.json', 'exact rationals at eight more points under a new id (round 14), the maximiser certified at each; score 4, below the cut; other periods not tried'),
    "H143": ('Fourteen of the 24 series are infinite products with exponents of period at most 24: the twelve predicted ones, the kagome q = 0 order (theta_4(q) theta_4(q^3)) and the CuO2 plane seen from a copper.', 'results/H143.json, experiments/h143_after_run.py', 'candidates rebuilt on 160 coefficients; the two unpredicted products checked modulo q^2001; not re-tested under a new id'),
    # round 12
    "H150": ('With 400 compiled coefficients the product search finds the 13 predicted entries (8 near misses of the first version, 5 already its candidates) at the predicted periods, but also p031-06 and p031-07 (period 16), which the statement had wrongly listed as refused: they were already candidates of the first version on 40 coefficients.', 'results/H150.json, experiments/h150_h152_after_run.py', 'exact on 400 (1200 for p031) coefficients; not re-tested under a new id'),
    "H152": ('The dissection stage finds page 50 from u and 1/u, but also products of period 15 for four of the six components of the 3-dissection (to 2000 coefficients each), which part (b) said would not exist; the 2-dissection gives four products of period 10.', 'H161 (keep), results/H152.json, experiments/h150_h152_after_run.py', 'consequence of the proved H161: the four products of period 15 are its A1, A2, B0, B2 (written proof for all q, hypothesis_h161/PROOF.md; not in Lean, not read by a human)'),
    # round 13
    "H156": ('Two of the six components of the 3-dissections of GG(q) and 1/GG(q) are single products (period 24) and a third is a sum of two products; three are refused. The analogy with u does not carry over in this form.', 'H162 (keep), results/H156.json', 'the three closed forms exact on 3000 coefficients per component, 2000 new, under a new id (round 14); the refusals not re-tested'),
    "H157": ('For each t = 1, 2, 3, three of the six components of the 3-dissections of R_(7,t) and its reciprocal are single products of period 21; eight of the nine others are sums of two products (rebuilt exactly), one is refused.', 'H163 (keep), results/H157.json', 'the seventeen closed forms exact on 3000 coefficients per component, 2000 new, under a new id (round 14); the refusal not re-tested'),
    "H158": ('Two of the twelve components of the 6-dissections of u and 1/u are single products of period 30 and two are sums of two products; eight are refused.', 'H164 (keep), results/H158.json', 'the four closed forms exact on 3000 coefficients per component, 2000 new, u by a second method, under a new id (round 14); the refusals not re-tested'),
    # round 17
    "H174": ('Frustration (nearest-neighbour triangles) is not the defect of the theta mirror: perfect mirrors are frustrated (A2, D4, E8) and imperfect mirrors are not (duals of root lattices, generic lattices). The sign of the defect follows the packing density.', 'H176 (known), results/H174.json', 'floating-point theta series on 12 new lattices, four controls; holds for these two definitions only'),
    "H175": ('The same in dimensions 6 to 10: score 6/16. Root lattices are exchanged with unfrustrated duals, but generic lattices have an imperfect mirror and no triangle.', 'H176 (known), results/H175.json', 'floating-point theta series on 16 new lattices, four controls'),
    # round 11
    "H146": ('With max_period 20 and 200 computed coefficients RAMA finds the six period-20 series of page 54 and page 22 and none from the 40 coefficients of the ledger; the two of page 22 are series in q^2 of period 10, found with max_period 12 as soon as 200 coefficients are given. Decoys of class D must be rebuilt above any new period limit.', 'results/H146.json, experiments/h146_after_run.py', 'exact on 200 coefficients; not re-tested under a new id'),
    "H148": ('f(-x) times a series is ternary for the ten components of page 50 (each a sum of two theta functions over f(-x)) and also for the Rogers-Slater sums of page 54 (theta series over f(-x) as well); on the ledger the stage accepts 27 of the 224 sequences whose first non-zero coefficient is +-1.', 'results/H148.json', 'exact to x^200 and on the 40 coefficients of the ledger; not re-tested under a new id'),
}
CANDIDATES: list[tuple[str, str, str, str]] = [
    ("I08", "the factor 1/(3 eta^2) of the first reading", "the corrected matrix statements",
     "IntuitionChecks.lean (S^2 = 1 and the invariance of the corrected form); the review is REVIEW_2.md"),
    ("I10", "the tail is given by the values L(-2k, chi) of one real character", "H88",
     "see the row H86"),
]


def load() -> list[dict]:
    rows: list[dict] = []
    for p in sorted((AR / "results").glob("H*.json"), key=lambda q: int(q.stem[1:])):
        d = json.loads(p.read_text(encoding="utf-8"))
        title = (AR / "hypotheses" / f"{p.stem}.md").read_text(encoding="utf-8").splitlines()[0]
        title = re.sub(r"^#\s*H\d+[:.]?\s*", "", title).strip()
        title = re.sub(r"\s*--\s*PRE-REGISTERED.*$", "", title)
        rnd = str(d.get("round") or "2").split(" ")[0].replace("-deep", "")
        rows.append({"id": p.stem, "status": d["status"], "score": d.get("score"), "round": rnd, "title": title,
                     "counterexample": d.get("counterexample"), "review": d.get("review_2026_12_28"),
                     "before": d.get("status_before_review")})
    return rows


def lean_cell(hid: str) -> str:
    cells: list[str] = []
    for rel in LEAN_FILES.get(hid, []):
        path = REPO / rel
        if not path.exists():
            sys.exit(f"missing Lean file for {hid}: {rel}")
        n = len(re.findall(r"^(?:theorem|lemma)\s", path.read_text(encoding="utf-8"), re.M))
        cells.append(f"`{path.name}` ({n})")
    return ", ".join(cells)


def md(text: str) -> str:
    return text.replace("|", "∣").replace("\n", " ")


def main() -> None:
    rows = load()
    ids = [r["id"] for r in rows]
    missing = [i for i in ids if i not in THEME_OF]
    if missing:
        sys.exit(f"no theme for: {missing}")
    kept = [r for r in rows if r["status"] == "keep"]
    if sorted(r["id"] for r in kept) != sorted(LEVEL_OF):
        sys.exit(f"levels do not match the kept ids: {sorted(set(r['id'] for r in kept) ^ set(LEVEL_OF))}")
    false = [r for r in rows if r["status"] == "false"]
    if sorted([r["id"] for r in false] + ["H86"]) != sorted(CORRECTIONS):
        sys.exit("corrections do not match the false ids")
    counts = Counter(r["status"] for r in rows)
    out: list[str] = []
    out.append("# Register of the hypotheses H01 to " + ids[-1])
    out.append("")
    out.append("Generated by `register/make_register.py` from `results/*.json` and the first line of each "
               "`hypotheses/HNN.md`. Written by an AI agent; no human review; nothing here is a novelty claim. "
               "The themes, the levels of evidence and the notes are typed in the script.")
    out.append("")
    out.append(f"**{len(rows)} hypotheses**: " + ", ".join(f"{counts[s]} `{s}`" for s in ("keep", "known", "false", "discard", "inconclusive") if counts[s]) + ".")
    out.append("")
    out.append("## 1. The kept hypotheses, by level of evidence")
    out.append("")
    out.append("A kept hypothesis survived its test and was not found in the sources searched. It is not a theorem unless the level is L, "
               "and then only for the part named in the note.")
    out.append("")
    for lev in ("L", "C", "F"):
        sel = [r for r in kept if LEVEL_OF[r["id"]][0] == lev]
        out.append(f"### Level {lev}: {LEVELS[lev]} ({len(sel)})")
        out.append("")
        out.append("| id | score | round | statement in short | what is established | Lean files (theorems and lemmas) |")
        out.append("|---|---|---|---|---|---|")
        for r in sel:
            out.append(f"| {r['id']} | {r['score']} | {r['round']} | {md(r['title'])} | {md(LEVEL_OF[r['id']][1])} | {lean_cell(r['id'])} |")
        out.append("")
    out.append("The presence of a Lean file does not say what it proves: for H04 to H45 read the header of the file.")
    out.append("")
    out.append("## 2. All hypotheses, by theme")
    out.append("")
    for theme, name in THEMES.items():
        sel = [r for r in rows if THEME_OF[r["id"]] == theme]
        c = Counter(r["status"] for r in sel)
        out.append(f"### {theme}. {name} ({len(sel)}: " + ", ".join(f"{c[s]} {s}" for s in ("keep", "known", "false", "discard", "inconclusive") if c[s]) + ")")
        out.append("")
        out.append("| id | status | score | round | statement in short | Lean |")
        out.append("|---|---|---|---|---|---|")
        for r in sel:
            out.append(f"| {r['id']} | `{r['status']}` | {r['score']} | {r['round']} | {md(r['title'])} | {lean_cell(r['id'])} |")
        out.append("")
    out.append("## 3. Refuted and discarded")
    out.append("")
    out.append(f"The {counts['false']} refuted statements and what replaced them are in [CORRECTIONS.md](CORRECTIONS.md). "
               f"The {counts['discard']} discarded ones (true or plausible, below the cut): "
               + ", ".join(r["id"] for r in rows if r["status"] == "discard") + ".")
    out.append("")
    reviewed = [r for r in rows if r["review"]]
    out.append("## 4. Literature first, then proof: the review of 28 December 2026")
    out.append("")
    out.append(f"{len(reviewed)} kept hypotheses were looked up in the literature again, then pushed towards a proof or a "
               "counterexample (`open_hypotheses_review/`, `hypothesis_h45/`). None was refuted. The note is copied from "
               "the field `review_2026_12_28` of the result file; the status was changed on the owner's request.")
    out.append("")
    out.append("| id | status before | status now | what was found |")
    out.append("|---|---|---|---|")
    for r in reviewed:
        out.append(f"| {r['id']} | `{r['before'] or r['status']}` | `{r['status']}` | {md(r['review'])} |")
    out.append("")
    (AR / "REGISTER.md").write_text("\n".join(out), encoding="utf-8", newline="\n")

    cor: list[str] = []
    cor.append("# What replaced the refuted statements")
    cor.append("")
    cor.append("Generated by `register/make_register.py`. The counterexamples are copied from the result files; the "
               "column 'what replaces it' is typed in the script from the same files. Written by an AI agent; no human review.")
    cor.append("")
    n_new = sum(1 for v in CORRECTIONS.values() if v[1].startswith("H"))
    n_none = sum(1 for v in CORRECTIONS.values() if v[2] == "no correction")
    cor.append(f"{counts['false']} statements are `false` and one (`H86`) was discarded as too weak with a contradicted reason. "
               f"{n_new} of these {len(CORRECTIONS)} were replaced by a statement with a new id; {n_none} have no correction; "
               "for the others the result file records what does hold, without a new id and without a new test.")
    cor.append("")
    cor.append("| id | refuted statement | counterexample (from the result file) | what replaces it | where | standing of the replacement |")
    cor.append("|---|---|---|---|---|---|")
    by_id = {r["id"]: r for r in rows}
    for hid in sorted(CORRECTIONS, key=lambda h: int(h[1:])):
        r = by_id[hid]
        ce = r["counterexample"]
        ce_txt = ce if isinstance(ce, str) else ("see the result file" if ce is None else json.dumps(ce, ensure_ascii=False))
        what, where, standing = CORRECTIONS[hid]
        cor.append(f"| {hid} | {md(r['title'])} | {md(ce_txt)[:260]} | {md(what)} | {md(where)} | {md(standing)} |")
    cor.append("")
    cor.append("## Intuition candidates that were corrected")
    cor.append("")
    cor.append("| candidate | what was refuted | what replaces it | where |")
    cor.append("|---|---|---|---|")
    for c_id, bad, good, where in CANDIDATES:
        cor.append(f"| {c_id} | {md(bad)} | {md(good)} | {md(where)} |")
    cor.append("")
    cor.append("## Not corrected")
    cor.append("")
    cor.append("H30, H35 and H43 are plainly false and I have no better statement to offer. H21 and H54 were controls "
               "written to be false. Nothing in this table is a proof unless the last column says Lean.")
    cor.append("")
    (AR / "CORRECTIONS.md").write_text("\n".join(cor), encoding="utf-8", newline="\n")
    print(f"REGISTER.md: {len(rows)} hypotheses, {dict(counts)}; CORRECTIONS.md: {len(CORRECTIONS)} rows, {n_new} with a new id, {n_none} without correction")


if __name__ == "__main__":
    main()
