#!/usr/bin/env python3
"""Write, or check, the Lean file that prints the axioms of every theorem and lemma of the two files of the
package `dualscale/lean-niemeier` written on 27 December 2026 for the thread from the tau function to the designs
of the Niemeier lattices (`docs/elenchus/autoresearch/thread_tau_designs/README.md`):
Niemeier/RootDesign.lean, Niemeier/RootDesignSpherical.lean.

    python3 dualscale/ci/root_design_audit.py            write Niemeier/RootDesignAudit.lean
    python3 dualscale/ci/root_design_audit.py --check    exit 1 if the file on disk is not the one this script writes

The names are read from the sources by the function of `round5_audit.py`: a line that starts with `theorem` or
`lemma` (after optional attributes and `private`/`protected`), inside the `namespace` blocks that are open at that
line. So a theorem added to one of these files without running this script makes `--check` fail. A `private`
declaration makes the script stop. Definitions are not listed: `#print axioms` is asked for the theorems, and each
definition is used by one of them.

The audit file of the package, `Niemeier/Audit.lean`, and its ledger `AXIOMS.txt` are not changed: these two
files have their own audit file and their own ledger, `ROOT_DESIGN_AXIOMS.txt`.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from round5_audit import names  # noqa: E402

FOLDER = Path(__file__).resolve().parents[1] / "lean-niemeier" / "Niemeier"
FILES = ["RootDesign", "RootDesignSpherical"]
TARGET = FOLDER / "RootDesignAudit.lean"


def text() -> str:
    per_file = {name: names(FOLDER / f"{name}.lean") for name in FILES}
    total = sum(len(v) for v in per_file.values())
    lines = [
        "/-",
        "Axioms of every theorem and lemma of the two files written for the thread from the tau function to the",
        "designs of the Niemeier lattices (docs/elenchus/autoresearch/thread_tau_designs/README.md):",
        f"{', '.join('Niemeier/' + n + '.lean' for n in FILES)}.",
        f"{total} names. Written by `dualscale/ci/root_design_audit.py`; do not edit by hand.",
        "",
        "`Niemeier/Audit.lean` does not import these files, nor this one. What Lean prints for this file is compared",
        "with `ROOT_DESIGN_AXIOMS.txt` by `check_axioms.py`.",
        "-/",
    ]
    lines += [f"import Niemeier.{name}" for name in FILES]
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
