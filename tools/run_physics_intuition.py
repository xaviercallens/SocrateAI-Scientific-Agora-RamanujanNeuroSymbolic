#!/usr/bin/env python3
"""Run the physics intuition mode of the RAMA engine on a fixed list of lattice targets.

For each target: exact counts of lattice points, an exact rational fit on the
first N_FIT coefficients in a dictionary of divisor sums, the number of
held-out coefficients that agree, the seeded genetic choice of a cheapest
sub-dictionary with its exhaustive control, and the reading of the Epstein
zeta function.  Three controls must fail; the script exits with code 1 if one
of them passes or if a target behaves differently from what is declared here.

Outputs (generated, never edited by hand):
  docs/elenchus/intuition/engine_run.json
  docs/elenchus/intuition/ENGINE_RUN.md

Usage:  python3 tools/run_physics_intuition.py
"""

from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from src.evolution.intuition import IntuitionCard, SupportSearch, exhaustive_minimal_support  # noqa: E402
from src.math_engine.exact_qseries import poly_pow_int  # noqa: E402
from src.physics.lattice_theta import (  # noqa: E402
    Atom,
    ConstantAtom,
    DivisorSumAtom,
    SeriesAtom,
    cubic_lattice_theta,
    dilate,
    eisenstein_dictionary,
    first_disagreement,
    read_epstein,
    solve_prefix,
    triangular_hole_theta,
    triangular_theta,
)

N_TOTAL = 160
N_FIT = 40
SEED = 20261226
OUT_DIR = REPO / "docs" / "elenchus" / "intuition"


@dataclass(frozen=True)
class Target:
    key: str
    description: str
    rank: int
    series: Sequence[int]
    atoms: Sequence[Atom]
    expect_exact: bool
    candidate: str
    source: str
    hook: str
    control: bool = False


def half_integer_cube_theta(dim: int, n_terms: int) -> List[int]:
    """Coefficient of x^n: number of points v of (Z + 1/2)^dim with |v|^2 / 2 = n (dim divisible by 8)."""
    psi = [0] * n_terms
    k = 0
    while k * (k + 1) // 2 < n_terms:
        psi[k * (k + 1) // 2] = 1
        k += 1
    powered = poly_pow_int(psi, dim, n_terms)
    return dilate([2**dim * c for c in powered], 1, dim // 8, n_terms)


def build_targets() -> List[Target]:
    n = N_TOTAL
    a = triangular_theta(n)
    b = triangular_theta(n, "z3")
    hole = triangular_hole_theta(n)
    z8_alt = cubic_lattice_theta(8, n, True)
    mutated = list(z8_alt)
    mutated[7] += 1
    mixed: List[Atom] = [ConstantAtom()]
    for dil in (1, 2, 4):
        mixed += [DivisorSumAtom(0, "1", "chi4", dil), DivisorSumAtom(1, "1", "1", dil)]
    cubic_atoms: List[Atom] = [
        ConstantAtom(),
        DivisorSumAtom(0, "1", "chi3", 1),
        DivisorSumAtom(0, "1", "chi3", 3),
        DivisorSumAtom(0, "1", "chi3", 9),
        SeriesAtom("a(q)", tuple(a)),
        SeriesAtom("a(q^3)", tuple(dilate(a, 3, 0, n))),
        SeriesAtom("q*hole(q^3)", tuple(dilate(hole, 3, 1, n))),
    ]
    a_identity_atoms: List[Atom] = [
        SeriesAtom("a(q^3)", tuple(dilate(a, 3, 0, n))),
        SeriesAtom("q*hole(q^3)", tuple(dilate(hole, 3, 1, n))),
    ]
    fo = "FrustratedOptimality (charged lattice sums, frustration index)"
    return [
        Target("Z2_alt", "Z^2, alternating charges", 2, cubic_lattice_theta(2, n, True),
               eisenstein_dictionary(2, 4, (1, 2, 4)), True, "I01", "classical (Jacobi); pattern of p117-01", fo),
        Target("Z4_alt", "Z^4, alternating charges", 4, cubic_lattice_theta(4, n, True),
               eisenstein_dictionary(4, 1, (1, 2, 4)), True, "I01", "classical (Jacobi); pattern of p117-01", fo),
        Target("Z8_alt", "Z^8, alternating charges (also E8 charged by D8)", 8, z8_alt,
               eisenstein_dictionary(8, 1, (1, 2, 4)), True, "I01", "lost notebook p117-01", fo),
        Target("Z8", "Z^8, no charge", 8, cubic_lattice_theta(8, n),
               eisenstein_dictionary(8, 1, (1, 2, 4)), True, "I01 (companion)", "classical", fo),
        Target("Z8_half", "(Z + 1/2)^8, the other half of E8 by |v|^2/2", 8, half_integer_cube_theta(8, n),
               eisenstein_dictionary(8, 1, (1, 2, 4)), True, "I01 (companion)", "lost notebook p117-02", fo),
        Target("Z6_alt", "Z^6, alternating charges", 6, cubic_lattice_theta(6, n, True),
               eisenstein_dictionary(6, 4, (1, 2, 4)), True, "I03", "classical (Jacobi)", fo),
        Target("A2", "triangular lattice, no charge", 2, a,
               eisenstein_dictionary(2, 3, (1, 3, 9)), True, "I02 (companion)", "classical; lost notebook p054-13", fo),
        Target("A2_z3", "triangular lattice, three charges 1, w, w^2", 2, b,
               eisenstein_dictionary(2, 3, (1, 3, 9)), True, "I02", "lost notebook p054-13, p047-01", fo),
        Target("A2xA2", "two copies of the triangular lattice", 4, poly_pow_int(a, 2, n),
               eisenstein_dictionary(4, 1, (1, 3, 9)), True, "I02 (companion)", "classical", fo),
        Target("A2_cosets", "a(q) from its sublattice of index 3 and the hole translate", 2, a,
               a_identity_atoms, True, "I08 (i)", "lost notebook p054-13, p047-01",
               "StringTheoryFormalization (characters of the A2 torus)"),
        Target("A2_z3_redundant", "b(q) in a dictionary with several exact answers", 2, b,
               cubic_atoms, True, "I02, I08 (ii)", "lost notebook p054-13, p047-01", fo),
        Target("NaCl", "Z^3, alternating charges (rock salt)", 3, cubic_lattice_theta(3, n, True),
               mixed, False, "none", "none",
               "FrustratedOptimality (NaCl); expected negative: no atom of weight 3/2 in the dictionary"),
        Target("CONTROL_mutated", "Z^8 alternating with one coefficient changed by 1", 8, mutated,
               eisenstein_dictionary(8, 1, (1, 2, 4)), False, "control", "control", "must fail", True),
        Target("CONTROL_wrong_character", "triangular lattice in the dictionary of the character mod 4", 2, a,
               eisenstein_dictionary(2, 4, (1, 2, 4)), False, "control", "control", "must fail", True),
        Target("CONTROL_shuffled", "Z^4 alternating with coefficients 3 and 5 exchanged", 4,
               _swap(cubic_lattice_theta(4, n, True), 3, 5),
               eisenstein_dictionary(4, 1, (1, 2, 4)), False, "control", "control", "must fail", True),
    ]


def _swap(series: List[int], i: int, j: int) -> List[int]:
    out = list(series)
    out[i], out[j] = out[j], out[i]
    return out


def run_target(target: Target) -> Dict[str, object]:
    columns = [atom.coeffs(N_TOTAL) for atom in target.atoms]
    costs = [atom.cost for atom in target.atoms]
    names = [atom.name for atom in target.atoms]
    full = solve_prefix(columns, target.series, N_FIT)
    search = SupportSearch(columns, costs, target.series, N_FIT, seed=SEED).run()
    control_mask, control_score = exhaustive_minimal_support(columns, costs, target.series, N_FIT)
    chosen = [i for i, keep in enumerate(search.mask) if keep]
    result: Dict[str, object] = {
        "key": target.key,
        "description": target.description,
        "rank": target.rank,
        "candidate": target.candidate,
        "source": target.source,
        "hook": target.hook,
        "is_control": target.control,
        "expect_exact": target.expect_exact,
        "atoms": names,
        "full_dictionary": {
            "matched_prefix": full.matched_prefix,
            "n_fit": N_FIT,
            "unique": full.unique,
        },
        "genetic": {
            "seed": SEED,
            "support": [names[i] for i in chosen],
            "unmatched": search.score[0],
            "cost": search.score[1],
            "subsets_evaluated": search.evaluations,
        },
        "exhaustive_control": {
            "support": [names[i] for i, keep in enumerate(control_mask) if keep],
            "unmatched": control_score[0],
            "cost": control_score[1],
        },
        "genetic_equals_control": search.score == control_score,
        "exact": search.exact,
    }
    if search.exact:
        sub_atoms = [target.atoms[i] for i in chosen]
        sub_columns = [columns[i] for i in chosen]
        fit = solve_prefix(sub_columns, target.series, N_FIT)
        miss: Optional[int] = first_disagreement(sub_columns, target.series, fit.coefficients, N_FIT, N_TOTAL)
        reading = read_epstein(sub_atoms, fit.coefficients, target.rank)
        result["combination"] = {names[i]: str(c) for i, c in zip(chosen, fit.coefficients)}
        result["unique_on_support"] = fit.unique
        result["held_out"] = {"from": N_FIT, "to": N_TOTAL, "first_disagreement": miss}
        result["epstein"] = {
            "factorised": reading.factorised,
            "l_products": list(reading.l_products),
            "elementary_factor": reading.elementary_factor,
            "zero_lines": [str(x) for x in reading.zero_lines],
            "critical_abscissa": str(reading.critical_abscissa),
            "reading": reading.reading,
        }
    return result


def behaves_as_declared(target: Target, result: Dict[str, object]) -> bool:
    if not result["genetic_equals_control"]:
        return False
    if target.expect_exact:
        held = result.get("held_out")
        return bool(result["exact"]) and isinstance(held, dict) and held["first_disagreement"] is None
    return not result["exact"]


def card_for(index: int, result: Dict[str, object]) -> IntuitionCard:
    combo = result["combination"]
    assert isinstance(combo, dict)
    epstein = result["epstein"]
    assert isinstance(epstein, dict)
    # Formulas go in code spans: in Markdown `S[..](q^k)` would be read as a link and `*` as emphasis.
    formula = "`" + " + ".join(f"({c})*{name}" for name, c in combo.items()) + "`"
    if epstein["factorised"] and epstein["elementary_factor"]:
        zeta = f" Epstein zeta function: `[{epstein['elementary_factor']}] * {epstein['l_products'][0]}`."
    elif epstein["l_products"]:
        zeta = " Epstein zeta function: a sum over the products " + "; ".join(f"`{x}`" for x in epstein["l_products"]) + "."
    else:
        zeta = ""
    return IntuitionCard(
        card_id=f"E{index:02d}",
        title=str(result["description"]),
        domain=str(result["hook"]),
        source=f"{result['source']}; candidate {result['candidate']} of CANDIDATES.md",
        statement=f"The series of the target equals {formula}.{zeta} Reading: {epstein['reading']}.",
        evidence=(
            f"exact on the first {N_FIT} coefficients; the next {N_TOTAL - N_FIT} agree; "
            f"genetic choice (seed {SEED}) equal to the exhaustive control. Finitely many coefficients: not a proof."
        ),
        test_later=(
            "prove the identity of series (both sides are modular forms of the same weight and level: a finite "
            "check up to the Sturm bound, with the modularity of each side taken from the literature), then "
            "locate the zeros numerically with interval arithmetic"
        ),
        must_fail_control="the three controls of this run (one coefficient changed, wrong character, two coefficients exchanged)",
        kill="one coefficient that differs, or a certified zero to the right of the stated line",
    )


def write_markdown(results: List[Dict[str, object]], cards: List[IntuitionCard], ok: bool) -> None:
    lines = [
        "# First run of the physics intuition mode (generated)",
        "",
        "Generated by `tools/run_physics_intuition.py`; do not edit. Every number below is read from",
        "`engine_run.json`, written by the same run.",
        "",
        f"- Coefficients computed per target: {N_TOTAL}; used for the fit: {N_FIT}; held out: {N_TOTAL - N_FIT}.",
        f"- Seed of the genetic search: {SEED}.",
        f"- Every target and every control behaved as declared in the script: **{'yes' if ok else 'NO'}**.",
        "",
        "What a line of this table is: an exact rational combination that reproduces the first coefficients and",
        "agrees on the held-out ones. It is **not a proof** of an identity, and the column on zeros is a reading",
        "of the combination, not a computation of zeros.",
        "",
        "| Target | Candidate | Exact on the fit | Held-out agree | Combination found | Reading for the Epstein zeta function |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        if r["exact"]:
            combo = r["combination"]
            held = r["held_out"]
            epstein = r["epstein"]
            assert isinstance(combo, dict) and isinstance(held, dict) and isinstance(epstein, dict)
            formula = " + ".join(f"({c})·`{name}`" for name, c in combo.items())
            agree = "yes" if held["first_disagreement"] is None else f"no, at {held['first_disagreement']}"
            reading = str(epstein["reading"])
            if epstein["elementary_factor"]:
                reading = f"`[{epstein['elementary_factor']}] * {epstein['l_products'][0]}`: {reading}"
            lines.append(f"| {r['description']} | {r['candidate']} | yes | {agree} | {formula} | {reading} |")
        else:
            full = r["full_dictionary"]
            assert isinstance(full, dict)
            what = "control, failed as it must" if r["is_control"] else "no combination in this dictionary"
            lines.append(
                f"| {r['description']} | {r['candidate']} | no (first {full['matched_prefix']} of {N_FIT} only) | n/a | {what} | n/a |"
            )
    lines += [
        "",
        "Notation of the atoms: `S[χ1,χ2;m](q^k)` is the series Σ (Σ over d dividing n of χ1(n/d) χ2(d) d^m) q^(kn);",
        "`hole` is the count of points of the triangular lattice translated to a hole.",
        "",
        "## Cards written by the engine",
        "",
        "One card per exact target. The status of a card is always `INTUITION_OPEN`.",
        "",
    ]
    for card in cards:
        lines.append(card.to_markdown())
    (OUT_DIR / "ENGINE_RUN.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    targets = build_targets()
    results: List[Dict[str, object]] = []
    cards: List[IntuitionCard] = []
    ok = True
    for target in targets:
        result = run_target(target)
        declared = behaves_as_declared(target, result)
        result["behaves_as_declared"] = declared
        ok = ok and declared
        results.append(result)
        if result["exact"] and not target.control:
            cards.append(card_for(len(cards) + 1, result))
        print(f"{target.key:26s} exact={result['exact']!s:5s} declared={declared}")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    payload = {"n_total": N_TOTAL, "n_fit": N_FIT, "seed": SEED, "all_as_declared": ok, "results": results}
    (OUT_DIR / "engine_run.json").write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    write_markdown(results, cards, ok)
    print("ALL AS DECLARED" if ok else "MISMATCH WITH THE DECLARATIONS")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
