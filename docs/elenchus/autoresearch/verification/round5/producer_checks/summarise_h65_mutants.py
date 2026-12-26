#!/usr/bin/env python3
"""Where does Lean reject each H65 mutant once the imports of H65.lean are put back?

Reads producer_checks/raw/mut_H65_<i>_fullimport.txt (outputs of run_lean_checks.sh) and the verifier's
mutant files. The compiled copy has 2 import lines where the verifier's file has 5, so line L of the
output is line L + 3 of `v2_agy/lean/mut_H65_<i>.lean.txt`.
Exit code 1 unless every output has an error and its first error lies in the changed declaration.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
V = HERE.parent / "v2_agy"
CHANGED = {1: "alpha_identity", 2: "alpha_identity", 3: "beta_identity"}
SHIFT = 3


def main() -> int:
    bad = 0
    for i, expected in CHANGED.items():
        out = (HERE / "raw" / f"mut_H65_{i}_fullimport.txt").read_text(encoding="utf-8")
        source = (V / "lean" / f"mut_H65_{i}.lean.txt").read_text(encoding="utf-8").splitlines()
        errors = re.findall(r":(\d+):\d+: (error[^\n]*)", out)
        if not errors:
            print(f"mut_H65_{i}: NO ERROR, the mutant compiles"); bad += 1
            continue
        line = int(errors[0][0])
        enclosing = "?"
        for text in reversed(source[: line + SHIFT]):
            m = re.match(r"(?:theorem|lemma)\s+(\S+)", text)
            if m:
                enclosing = m.group(1)
                break
        ok = enclosing == expected
        bad += 0 if ok else 1
        print(f"mut_H65_{i}: {len(errors)} error(s); first at line {line} of the compiled copy, inside `{enclosing}` "
              f"(changed declaration: `{expected}`): {errors[0][1][:110]}" + ("" if ok else "   <-- not in the changed declaration"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
