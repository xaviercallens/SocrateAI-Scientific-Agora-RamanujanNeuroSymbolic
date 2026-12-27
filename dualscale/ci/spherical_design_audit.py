#!/usr/bin/env python3
"""Write, or check, the Lean file that prints the axioms of every theorem and lemma of the two Lean files written
on 27 December 2026 for the open item O6b of `docs/elenchus/autoresearch/programme/PRINCIPLES.md`:
SphericalDesign.lean, A2SphericalDesign.lean.

    python3 dualscale/ci/spherical_design_audit.py            write SphericalDesignAudit.lean
    python3 dualscale/ci/spherical_design_audit.py --check    exit 1 if the file on disk is not the one this script writes

The names are read from the sources by the function of `round5_audit.py`: a line that starts with `theorem` or
`lemma` (after optional attributes and `private`/`protected`), inside the `namespace` blocks that are open at that
line. So a theorem added to one of these files without running this script makes `--check` fail. A `private`
declaration makes the script stop. Definitions and instances are not listed: `#print axioms` is asked for the
theorems, and each definition is used by one of them.

The order of the files is an order in which they can be built: SphericalDesign imports Mathlib only;
A2SphericalDesign imports SphericalDesign and A2Design.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from round5_audit import FOLDER, names  # noqa: E402

FILES = ["SphericalDesign", "A2SphericalDesign"]
TARGET = FOLDER / "SphericalDesignAudit.lean"


def text() -> str:
    per_file = {name: names(FOLDER / f"{name}.lean") for name in FILES}
    total = sum(len(v) for v in per_file.values())
    lines = [
        "/-",
        "Axioms of every theorem and lemma of the two Lean files written for the open item O6b of the principles",
        "(docs/elenchus/autoresearch/programme/PRINCIPLES.md):",
        f"{', '.join(n + '.lean' for n in FILES)}.",
        f"{total} names. Written by `dualscale/ci/spherical_design_audit.py`; do not edit by hand.",
        "",
        "`DualScale.lean` does not import these files, nor this one. What Lean prints for this file is compared",
        "with `SPHERICAL_DESIGN_AXIOMS.txt` by `dualscale/lean-niemeier/check_axioms.py`.",
        "-/",
    ]
    lines += [f"import DualScale.Elenchus.Autoresearch.{name}" for name in FILES]
    for name in FILES:
        lines += ["", f"-- {name}.lean: {len(per_file[name])} names"]
        lines += [f"#print axioms {full}" for full in per_file[name]]
    return "\n".join(lines) + "\n"


def main() -> int:
    wanted = text()
    if sys.argv[1:] == ["--check"]:
        if not TARGET.is_file() or TARGET.read_text(encoding="utf-8") != wanted:
            print(f"FAIL: {TARGET.name} is not the file this script writes: run it without --check")
            return 1
        print(f"ok: {TARGET.name} lists {wanted.count('#print axioms ')} names, those of the sources")
        return 0
    if sys.argv[1:]:
        print(__doc__)
        return 2
    TARGET.write_text(wanted, encoding="utf-8")
    print(f"wrote {TARGET.name}: {wanted.count('#print axioms ')} names")
    return 0


if __name__ == "__main__":
    sys.exit(main())
