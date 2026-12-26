#!/usr/bin/env python3
"""Run the three exact filters of `src/evolution/intuition_filters.py` and write FILTERS_RUN.md.

1. Order the targets of the first engine run (`engine_run.json`) by product class.
2. Symmetry filter on the two normalisations of candidate I08.
3. Ratio test of candidate I10 on the three known coefficients of its tail,
   with and without the factor exp(-+ 11 t / 60).

Every variant tried is listed in the output, including those that fail.  Exit
code 0 only if every control behaved as declared.
"""

from __future__ import annotations

import json
import sys
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Tuple

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO))

from src.evolution.intuition_filters import (  # noqa: E402
    characters_matching_tail,
    is_odd,
    l_ratio,
    l_value,
    product_class,
    real_characters,
    shift_tail,
    symmetry_filter_2x2,
    tail_ratio,
    target_order_key,
)

OUT_DIR = REPO / "docs" / "elenchus" / "intuition"

# I08: (a(q), b(q)) = M (a(q^3), c(q^3)), read from identities (i) and (ii) of the candidate.
I08_MATRIX = ((1, 2), (1, -1))
I08_N = 3
# I10: tail 1 - 3t + 57 t^2 / 2 of the ledger entry p021-02 (status NOT_CHECKED), as sum c_k (-t)^k.
I10_TAIL = (Fraction(1), Fraction(3), Fraction(57, 2))
I10_DELTA = Fraction(11, 60)
I10_MODULUS = 120


def order_targets() -> List[Dict[str, object]]:
    run = json.loads((OUT_DIR / "engine_run.json").read_text(encoding="utf-8"))
    rows = []
    for t in run["results"]:
        if t["is_control"]:
            continue
        products = t.get("epstein", {}).get("l_products", [])
        held = t.get("held_out", {}).get("first_disagreement", 0) is None
        rows.append(
            {
                "key": t["key"],
                "description": t["description"],
                "candidate": t["candidate"],
                "class": product_class(products) if t["exact"] and held else "no exact fit",
                "products": products,
                "order": list(target_order_key(products, bool(t["exact"]), held)),
            }
        )
    rows.sort(key=lambda r: (r["order"], r["key"]))
    return rows


def i08() -> Dict[str, object]:
    cases = {
        "as written in I08: a/eta^2, c/(3 eta^2), form |.|^2 + 2|.|^2": ((1, 3), (1, 2)),
        "without the 3: a/eta^2, c/eta^2, form |.|^2 + 2|.|^2": ((1, 1), (1, 2)),
    }
    out: Dict[str, object] = {}
    for name, (scale, weights) in cases.items():
        v = symmetry_filter_2x2(I08_MATRIX, I08_N, scale, weights)
        out[name] = {
            "involution": v.involution,
            "form_preserved": v.form_preserved,
            "passes": v.passes,
            "form_that_is_preserved": None if v.preserved_form is None else [str(x) for x in v.preserved_form],
        }
    control = symmetry_filter_2x2(((1, 3), (1, -1)), I08_N, (1, 1), (1, 2))
    out["CONTROL identity (i) with 3 in place of 2"] = {
        "involution": control.involution,
        "form_preserved": control.form_preserved,
        "passes": control.passes,
        "form_that_is_preserved": None if control.preserved_form is None else [str(x) for x in control.preserved_form],
    }
    return out


def i10() -> Dict[str, object]:
    chars = real_characters(I10_MODULUS)
    odd = {name: table for name, table in chars.items() if is_odd(table)}
    variants: Dict[str, Tuple[Fraction, ...]] = {
        "tail as in the ledger": I10_TAIL,
        "tail times exp(-11t/60)": tuple(shift_tail(I10_TAIL, I10_DELTA)),
        "tail times exp(+11t/60)": tuple(shift_tail(I10_TAIL, -I10_DELTA)),
    }
    rows = {}
    for name, tail in variants.items():
        rows[name] = {
            "c": [str(x) for x in tail],
            "ratio": str(tail_ratio(tail)),
            "characters_with_that_ratio": characters_matching_tail(tail, chars),
        }
    ratios = sorted({(str(l_ratio(t)), name) for name, t in odd.items()}, key=lambda x: (Fraction(x[0]), x[1]))
    # Controls.
    chi4 = chars["(-4|.) mod 4"]
    lam, kappa = Fraction(5, 7), Fraction(-3, 2)
    planted = [kappa * lam**k * l_value(chi4, 2 * k) / f for k, f in enumerate((1, 1, 2))]
    planted_hits = characters_matching_tail(planted, chars)
    seven = real_characters(7)
    seven_hits = {name: characters_matching_tail(tail, seven) for name, tail in variants.items()}
    controls = {
        "L(0, chi_-4) = 1/2, L(-2, chi_-4) = -1/2, L(0, chi_-3) = 1/3, L(-2, chi_-3) = -2/9, zeta(-1) = -1/12": (
            l_value(chi4, 0) == Fraction(1, 2)
            and l_value(chi4, 2) == Fraction(-1, 2)
            and l_value(chars["(-3|.) mod 3"], 0) == Fraction(1, 3)
            and l_value(chars["(-3|.) mod 3"], 2) == Fraction(-2, 9)
            and l_value(chars["(1|.) mod 1"], 1) == Fraction(-1, 12)
        ),
        "a tail planted from chi_-4 (lambda 5/7, kappa -3/2) is matched by chi_-4 and by nothing else": planted_hits
        == ["(-4|.) mod 4"],
        "MUST FAIL, and does: some character of modulus 7 matches a variant": not any(seven_hits.values()),
        "every even character is rejected (L(-2, chi) = 0)": all(
            l_ratio(t) is None for t in chars.values() if not is_odd(t)
        ),
    }
    # What the only match of the unshifted tail predicts for the next coefficients (kappa and lambda from c_0, c_1).
    prediction: Dict[str, object] = {}
    hits = rows["tail as in the ledger"]["characters_with_that_ratio"]
    if len(hits) == 1:
        table = chars[hits[0]]
        kappa_fit = I10_TAIL[0] / l_value(table, 0)
        lam_fit = I10_TAIL[1] / (kappa_fit * l_value(table, 2))
        fact = 1
        terms = []
        for k in range(0, 6):
            fact = fact * k if k else 1
            c_k = kappa_fit * lam_fit**k * l_value(table, 2 * k) / fact
            terms.append({"k": k, "L(-2k)": str(l_value(table, 2 * k)), "coefficient_of_t^k_in_the_tail": str(c_k * (-1) ** k)})
        prediction = {"character": hits[0], "kappa": str(kappa_fit), "lambda": str(lam_fit), "terms": terms}
    return {
        "prediction": prediction,
        "characters": len(chars),
        "odd_characters": len(odd),
        "variants": rows,
        "ratios_of_the_odd_characters": [{"character": n, "ratio": r} for r, n in ratios],
        "controls": controls,
    }


def main() -> int:
    targets = order_targets()
    cubic = i08()
    tail = i10()
    controls_ok = (
        all(tail["controls"].values())
        and not cubic["CONTROL identity (i) with 3 in place of 2"]["passes"]
        and cubic["without the 3: a/eta^2, c/eta^2, form |.|^2 + 2|.|^2"]["passes"]
    )
    result = {"targets": targets, "I08": cubic, "I10": tail, "controls_ok": controls_ok}
    (OUT_DIR / "filters_run.json").write_text(json.dumps(result, indent=1, sort_keys=True) + "\n", encoding="utf-8")

    def yn(x: object) -> str:
        return "yes" if x else "no"

    def cell(text: object) -> str:
        """A vertical bar inside a table cell would end the cell."""
        return str(text).replace("|", "\\|")

    lines = [
        "# Filters around the intuition mode (generated)",
        "",
        "Generated by `tools/run_intuition_filters.py`; do not edit. Every value below is read from",
        "`filters_run.json`, written by the same run. Exact integer and rational arithmetic; no search, no seed.",
        "",
        f"- Every control behaved as declared: **{yn(controls_ok)}**.",
        "- A filter that passes proves nothing about a candidate. A filter that fails kills the form it was given.",
        "",
        "## 1. Targets of the first run, ordered by product class",
        "",
        "The order is for reading, not a score of the search: the fitness of `SupportSearch` is unchanged.",
        "",
        "| Order | Target | Candidate | Class | Products |",
        "|---|---|---|---|---|",
    ]
    for i, r in enumerate(targets, 1):
        products = "; ".join(f"`{p}`" for p in r["products"]) or "none"
        lines.append(f"| {i} | {cell(r['description'])} | {r['candidate']} | {r['class']} | {products} |")
    several = [r["key"] for r in targets if r["class"].startswith("sum of several")]
    lines += [
        "",
        f"Targets that are a sum of several products: {len(several)} of {len(targets)} ({', '.join(several) or 'none'}).",
        "",
        "## 2. Symmetry filter on candidate I08",
        "",
        "Identities (i) and (ii) of I08 give (a(q), b(q)) = M (a(q³), c(q³)) with M = [[1, 2], [1, −1]].",
        "The filter asks whether M/√3, written for the normalised functions, squares to 1 and preserves the",
        "stated diagonal form. That M/√3 is the modular S matrix of the three characters is the standard",
        "statement for the level-1 characters of type A₂; it is taken as known and not derived here.",
        "",
        "| Normalisation and form | S² = 1 | Form preserved | Passes | Diagonal form that is preserved |",
        "|---|---|---|---|---|",
    ]
    for name, v in cubic.items():
        form = "none" if v["form_that_is_preserved"] is None else "weights (" + ", ".join(v["form_that_is_preserved"]) + ")"
        lines.append(f"| {cell(name)} | {yn(v['involution'])} | {yn(v['form_preserved'])} | {yn(v['passes'])} | {form} |")
    lines += [
        "",
        "Weights (1, 18) on (a, c/3) are the form |a|² + 2|c|²: the same form as in the second line.",
        "",
        "## 3. Ratio test on candidate I10",
        "",
        "I10 says k!·c_k = κ·λ^k·L(−2k, χ) for the tail Σ c_k (−t)^k. Then c₀·2c₂/c₁² = L(0, χ)·L(−4, χ)/L(−2, χ)²,",
        "whatever κ and λ are. The tail 1 − 3t + 57t²/2 is copied from a ledger entry with status `NOT_CHECKED`.",
        f"Characters tried: all {tail['characters']} real characters of modulus dividing {I10_MODULUS}, primitive or not",
        f"({tail['odd_characters']} odd; the even ones have L(−2, χ) = 0).",
        "",
        "| Variant | c₀, c₁, c₂ | Ratio | Characters with that ratio |",
        "|---|---|---|---|",
    ]
    for name, v in tail["variants"].items():
        hits = ", ".join(cell(h) for h in v["characters_with_that_ratio"]) or "none"
        lines.append(f"| {name} | {', '.join(v['c'])} | {v['ratio']} | {hits} |")
    pred = tail["prediction"]
    if pred:
        lines += [
            "",
            f"The unshifted tail has one match, the character {cell(pred['character'])}, with κ = {pred['kappa']} and λ = {pred['lambda']} fixed by c₀ and c₁.",
            "Three coefficients give one equation, so this is one exact coincidence among the variants tried, not a proof.",
            "What it predicts, to be compared later with coefficients computed from the q-series itself:",
            "",
            "| k | L(−2k, χ) | predicted coefficient of t^k in the tail |",
            "|---|---|---|",
        ]
        for term in pred["terms"]:
            known = " (given)" if term["k"] <= 1 else (" (matches the ledger)" if term["k"] == 2 else " (prediction)")
            lines.append(f"| {term['k']} | {term['L(-2k)']} | {term['coefficient_of_t^k_in_the_tail']}{known} |")
    lines += ["", "Ratios of the odd characters:", "", "| Character | L(0)·L(−4)/L(−2)² |", "|---|---|"]
    for r in tail["ratios_of_the_odd_characters"]:
        lines.append(f"| {cell(r['character'])} | {r['ratio']} |")
    lines += ["", "Controls:", ""]
    for name, ok in tail["controls"].items():
        lines.append(f"- {name}: **{yn(ok)}**")
    lines.append("")
    (OUT_DIR / "FILTERS_RUN.md").write_text("\n".join(lines), encoding="utf-8")
    print(json.dumps({"controls_ok": controls_ok, "targets": len(targets), "several_products": several,
                      "I08": {k: v["passes"] for k, v in cubic.items()},
                      "I10": {k: [v["ratio"], v["characters_with_that_ratio"]] for k, v in tail["variants"].items()}},
                     ensure_ascii=False))
    return 0 if controls_ok else 1


if __name__ == "__main__":
    sys.exit(main())
