#!/usr/bin/env python3
"""Copy Lean statements out of the source files, verbatim, for inclusion in the article.

A statement is the text of a declaration from its keyword to the `:=` that ends it (theorems) or to the
blank line that ends it (definitions). Nothing is retyped: the article shows what the kernel checked.
"""
from __future__ import annotations

import re
from pathlib import Path

REPO: Path = Path(__file__).resolve().parents[4]
LEAN_MAIN: str = "dualscale/lean/DualScale/Elenchus/Autoresearch/"
LEAN_NIEM: str = "dualscale/lean-niemeier/Niemeier/"

# (output name, file, [declaration names])
SELECTION: list[tuple[str, str, list[str]]] = [
    ("h62_defs", LEAN_NIEM + "LevelTwoTrace.lean", ["V", "U", "phi", "invPhi", "invE6", "Tr", "G"]),
    ("h62_thms", LEAN_NIEM + "LevelTwoTrace.lean",
     ["level_two_relations", "trace_identity", "trace_coeff", "h62_i", "h62_ii"]),
    ("h65_thms", LEAN_MAIN + "H65.lean", ["alpha_identity", "beta_identity", "ink_reading_ne"]),
    ("h71_defs", LEAN_NIEM + "RealZeros.lean", ["zExt"]),
    ("h71_thms", LEAN_NIEM + "RealZeroIntervals.lean",
     ["zExt_ten_neg_iff", "zExt_eleven_neg_iff", "zExt_neg_of_le_three", "niemeier_real_zero_interval"]),
    ("h76_defs", LEAN_MAIN + "H76.lean", ["IsLoeschian", "IsSumOfLoeschSq"]),
    ("h76_thms", LEAN_MAIN + "H76.lean",
     ["sixteen_mul_iff", "family_mod_sixteen", "family_121", "family_137"]),
    ("h61_defs", LEAN_MAIN + "H61.lean", ["e", "c", "Gam", "G"]),
    ("h61_thms", LEAN_MAIN + "H61.lean", ["e_symm", "c_symm", "G_symm"]),
]

KEYWORDS: str = r"(?:noncomputable\s+)?(?:theorem|lemma|def|abbrev)"


def declaration(text: str, name: str) -> str:
    """The statement of the first top-level declaration called `name`."""
    m = re.search(r"^" + KEYWORDS + r"\s+" + re.escape(name) + r"(?=[\s:({\[])", text, re.M)
    if m is None:
        raise KeyError(name)
    rest = text[m.start():]
    is_def = re.match(r"(?:noncomputable\s+)?(?:def|abbrev)\b", rest) is not None
    if is_def:
        end = rest.find("\n\n")
        return (rest if end < 0 else rest[:end]).rstrip()
    end = re.search(r":=|\n\s*\| ", rest)
    if end is None:
        raise ValueError(f"{name}: no := found")
    return rest[:end.start()].rstrip()


def extract_all() -> dict[str, str]:
    out: dict[str, str] = {}
    for tag, rel, names in SELECTION:
        text = (REPO / rel).read_text(encoding="utf-8")
        out[tag] = "\n\n".join(declaration(text, n) for n in names) + "\n"
    return out


if __name__ == "__main__":
    for tag, body in extract_all().items():
        print(f"===== {tag}\n{body}")
