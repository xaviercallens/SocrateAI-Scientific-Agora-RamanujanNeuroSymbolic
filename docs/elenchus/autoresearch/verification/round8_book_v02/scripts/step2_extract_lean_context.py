#!/usr/bin/env python3
"""Step 2: Locate every Lean name cited in paper_round8, book/parcours, and deep/H45.md, and extract its full declaration + enclosing section/variable context + key definitions."""
from __future__ import annotations

import json
import re
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-review-r8-book")
OUT = Path("/mnt/data/xdev-cache/agora-wt/agy-review-r8-book-out")

LEAN_DIRS = [
    REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch",
    REPO / "dualscale/lean-niemeier/Niemeier",
]

DECL_RE = re.compile(
    r"^(?:@\[[^\]]*\]\s*)*(?:private |protected |noncomputable )*"
    r"(theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+([^\s:({\[]+)",
    re.M,
)


def index_lean_files() -> dict[str, list[dict]]:
    idx: dict[str, list[dict]] = {}
    for d in LEAN_DIRS:
        for p in sorted(d.glob("*.lean")):
            if p.name.startswith("verify_"):
                continue
            lines = p.read_text(encoding="utf-8").splitlines()
            # Track active variables / sections roughly by line
            active_vars: list[str] = []
            var_stack: list[list[str]] = []
            for lineno, line in enumerate(lines, 1):
                s = line.strip()
                if re.match(r"^(?:noncomputable )?section(?:\s|$)", s) or re.match(r"^namespace\s+", s):
                    var_stack.append(list(active_vars))
                elif re.match(r"^end(?:\s|$)", s):
                    if var_stack:
                        active_vars = var_stack.pop()
                elif s.startswith("variable ") or s.startswith("variable(") or s.startswith("variable {") or s.startswith("variable ["):
                    active_vars.append(f"L{lineno}: {s}")
                m = re.match(
                    r"^(?:@\[[^\]]*\]\s*)*(?:private |protected |noncomputable )*"
                    r"(theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+([^\s:({\[]+)",
                    line,
                )
                if m:
                    kind, name = m.group(1), m.group(2)
                    # Grab block until blank line or := by
                    block = []
                    for k in range(lineno - 1, min(len(lines), lineno + 35)):
                        block.append(lines[k])
                        if k > lineno - 1 and lines[k].strip() == "":
                            break
                        if kind in ("theorem", "lemma") and (lines[k].rstrip().endswith(":= by") or " := by " in lines[k]):
                            break
                    idx.setdefault(name, []).append({
                        "file": str(p.relative_to(REPO)),
                        "line": lineno,
                        "kind": kind,
                        "active_vars": list(active_vars),
                        "snippet": "\n".join(block),
                    })
    return idx


def main() -> None:
    idx = index_lean_files()

    # Collect all cited names:
    # A. From paper_round8/build_paper.py SELECTION + prose \lean{...}
    paper_tex = (REPO / "docs/elenchus/autoresearch/paper_round8/main.tex").read_text(encoding="utf-8")
    paper_inline = [m.replace(r"\_", "_") for m in re.findall(r"\\lean\{([^{}]+)\}", paper_tex)]

    # B. From book/parcours/build_book.py STATEMENTS + chapters \lean{...} and \code{...}
    book_inline = []
    book_code = []
    for p in sorted((REPO / "docs/book/parcours/chapitres").glob("*.tex")):
        t = re.sub(r"(?<!\\)%.*", "", p.read_text(encoding="utf-8"))
        for m in re.findall(r"\\lean\{([^{}]+)\}", t):
            book_inline.append((p.name, m.replace(r"\_", "_")))
        for m in re.findall(r"\\code\{([^{}]+)\}", t):
            book_code.append((p.name, m.replace(r"\_", "_")))

    # C. From deep/H45.md backticked identifiers
    h45_md = (REPO / "docs/elenchus/autoresearch/deep/H45.md").read_text(encoding="utf-8")
    h45_ticks = re.findall(r"`([^`]+)`", h45_md)

    # Check specific list of all Lean declaration names expected
    must_exist = [
        # paper_round8 SELECTION + inline
        "H61_rogersRamanujan", "Gsum", "qpochInv",
        "law_involution", "involution_law", "affine_branch",
        "rel4", "rel6", "rel8", "coeff_tower",
        "cosh_fifteen", "gList", "g", "gLeft", "g_recurrence", "c", "c_values",
        "small_norms", "seventy_nine", "eight_suffice_of_seven_eventually", "IsSumOfLoeschSq",
        # book STATEMENTS (41) + inline \lean{...}
        "tauSeries", "tau", "tauSeries_eq_tprod", "ramanujan_tau_691",
        "qExpansion_discriminant", "deltaIdentity", "e12Identity", "tau_sigma_691", "tau_sigma_691_two",
        "int_representationNumber", "int_sub_dvd", "leech_dvd", "leech_four", "thetaZ",
        "niemeier_eq_leech_add", "niemeier_representationNumber", "rootCount_eq", "niemeier_four",
        "components_iff", "not_row_a23_a1",
        "card_mul_rootForm", "diagramConnected_A", "diagramConnected_D", "diagramConnected_E",
        "rank_mul_rootSum_rootLattice", "rootSum", "rootSum_sumRootLattice_iff", "rootSum_sumRootLattice_iff_row",
        "rootSum_lattice", "tau_mul_rootSum_lattice",
        "polyFun", "prodForm", "sphereMean", "IsSphericalDesign", "mem_polyFun_iff_mvPolynomial",
        "isSphericalDesign_three_of_moments",
        "unitRoots", "isSphericalDesign_three_unitRoots", "not_isSphericalDesign_four_unitRoots",
        "niemeier_isSphericalDesign_iff", "niemeier_exists_design", "tau_to_root_design",
        "isSphericalDesign_hexagon_iff", "isSphericalDesign_unitRoots_iff",
        "isSphericalDesign_seven_iff_of_symmetric",
        "InE8", "rootsDoubled", "simpleRoots", "card_unitRoots", "sum_unitRoots_sq", "sum_unitRoots_pow_four",
        "sum_unitRoots_pow_six", "mem_rootsDoubled_iff", "mem_rootsDoubled_iff_minimal", "gram_simpleRoots",
        "T0", "T1", "T2", "a0", "a1", "a2", "D1", "D2", "ordering", "a0_le_a1", "a1_le_a2", "a1_pos", "a2_pos",
        "T0_coeff_eq_zero", "T1_coeff_eq_zero", "T2_coeff_eq_zero",
        "a1_sub_a0", "a2_sub_a1", "a0_eq_zero_iff", "a0_eq_a1_iff", "a1_eq_a2_iff", "h45_complete",
        "a1_eq_sum_succ", "a1_zero",
        # c11_ouvert AtMost 24
        "AtMost",
    ]

    missing = [n for n in must_exist if n not in idx]
    found_report = {n: idx[n] for n in must_exist if n in idx}
    out = {
        "missing_from_local_lean_dirs": missing,
        "paper_inline": paper_inline,
        "book_inline": book_inline,
        "book_code": book_code,
        "h45_ticks": h45_ticks,
        "declarations": found_report,
    }
    (OUT / "step2_lean_declarations.json").write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Missing from local Lean dirs:", missing)
    print("Total declarations extracted:", len(found_report))


if __name__ == "__main__":
    main()
