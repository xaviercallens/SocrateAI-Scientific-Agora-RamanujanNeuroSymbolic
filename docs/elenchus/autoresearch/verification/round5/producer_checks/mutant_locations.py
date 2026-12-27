#!/usr/bin/env python3
"""For each mutant of the verifier: is the first error of Lean inside the declaration that was changed?

Mutants of H61, H65, H76 are copies of the file with one statement changed, and sometimes with declarations
that the changed one does not use taken out. The changed declaration is found by comparing the copy with the
file of the repository: lines replaced or added count as a change, lines taken out are only counted (the
header before the first declaration is ignored). Mutants of H62 and H71 are short files with one new theorem. For H65 the outputs used are the
producer's (imports of H65.lean put back, see run_lean_checks.sh): there the compiled copy has 2 import
lines where the verifier's file has 5, hence a shift of 3 lines. For the others the verifier's own outputs
are used, the second run when it exists and is not empty.
Exit code 1 if an output has no error or if a first error lies outside the changed declaration.
"""
from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE.parent / "v2_agy"
REPO = HERE.parents[5]
ORIGINAL = {
    "H61": "dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean",
    "H65": "dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean",
    "H76": "dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean",
}
DECL = re.compile(r"(?:private |protected )?(?:theorem|lemma|def|abbrev|instance)\s+(\S+)")


def enclosing(lines: list[str], index: int) -> str:
    """Name of the last declaration that starts at or before line `index` (0-based)."""
    for text in reversed(lines[: index + 1]):
        m = DECL.match(text)
        if m:
            return m.group(1)
    return "(header)"


def changed_declarations(mutant: list[str], original: list[str]) -> tuple[set[str], int]:
    """Declarations of the mutant that hold a replaced or added line, and the number of lines taken out."""
    def first_decl(lines: list[str]) -> int:
        return next(i for i, text in enumerate(lines) if DECL.match(text))

    names: set[str] = set()
    removed = 0
    m0, o0 = first_decl(mutant), first_decl(original)
    matcher = difflib.SequenceMatcher(a=original[o0:], b=mutant[m0:], autojunk=False)
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag == "delete":
            removed += i2 - i1
        elif tag in ("replace", "insert"):
            for j in range(j1, j2):
                if mutant[m0 + j].strip():
                    names.add(enclosing(mutant, m0 + j))
    return names, removed


def main() -> int:
    bad = 0
    in_place = 0
    names = sorted(p.name[: -len(".lean.txt")] for p in (V / "lean").glob("mut_*.lean.txt"))
    for name in names:
        hyp = name.split("_")[1]
        mutant = (V / "lean" / f"{name}.lean.txt").read_text(encoding="utf-8").splitlines()
        shift = 0
        if hyp == "H65":
            out_path, source, shift = HERE / "raw" / f"{name}_fullimport.txt", "producer, imports put back", 3
        else:
            second = V / "raw" / f"{name}_run2.txt"
            use_second = second.exists() and "error" in second.read_text(encoding="utf-8")
            out_path, source = (second, "verifier, run 2") if use_second else (V / "raw" / f"{name}.txt", "verifier, run 1")
        errors = re.findall(r":(\d+):\d+: (error[^\n]*)", out_path.read_text(encoding="utf-8"))
        if hyp in ORIGINAL:
            original = (REPO / ORIGINAL[hyp]).read_text(encoding="utf-8").splitlines()
            changed, removed = changed_declarations(mutant, original)
        else:
            changed, removed = {m.group(1) for text in mutant if (m := DECL.match(text))}, 0
        if not errors:
            print(f"{name}: NO ERROR in {out_path.name}")
            bad += 1
            continue
        line = int(errors[0][0])
        where = enclosing(mutant, line - 1 + shift)
        ok = where in changed
        in_place += ok
        bad += 0 if ok else 1
        note = f", {removed} lines of the original taken out" if removed else ""
        print(f"{name}: changed {sorted(changed)}{note}; first error at line {line} inside `{where}` ({source}): "
              f"{errors[0][1][:70]}" + ("" if ok else "   <-- outside the changed declaration"))
    print(f"mutants: {len(names)}; first error inside the changed declaration: {in_place}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
