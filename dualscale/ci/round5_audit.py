#!/usr/bin/env python3
"""Write, or check, the Lean file that prints the axioms of every theorem and lemma of the three files of
autoresearch round 5 that are in the package `dualscale/lean`: H61.lean, H65.lean, H76.lean.

    python3 dualscale/ci/round5_audit.py            write Round5Audit.lean
    python3 dualscale/ci/round5_audit.py --check    exit 1 if the file on disk is not the one this script writes

The names are read from the sources: a line that starts with `theorem` or `lemma` (after optional attributes and
`private`/`protected`), inside the `namespace` blocks that are open at that line. So a theorem added to one of the
three files without running this script makes `--check` fail, and the workflow with it. A `private` declaration
makes the script stop: `#print axioms` cannot name it from another file.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "lean"
FOLDER = ROOT / "DualScale" / "Elenchus" / "Autoresearch"
FILES = ["H61", "H65", "H76"]
TARGET = FOLDER / "Round5Audit.lean"
DECLARATION = re.compile(r"^(?:@\[[^\]]*\]\s*)*(private\s+|protected\s+)?(?:noncomputable\s+)?(theorem|lemma)\s+(\S+)")


def names(path: Path) -> list[str]:
    """Full names of the theorems and lemmas of one file, in the order of the file."""
    open_namespaces: list[str] = []
    found: list[str] = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        opened = re.match(r"^namespace\s+(\S+)", line)
        closed = re.match(r"^end\s+(\S+)", line)
        if opened:
            open_namespaces.append(opened.group(1))
        elif closed and open_namespaces and open_namespaces[-1] == closed.group(1):
            open_namespaces.pop()
        declared = DECLARATION.match(line)
        if declared:
            if declared.group(1) and declared.group(1).strip() == "private":
                sys.exit(f"{path.name}:{number}: a private declaration cannot be audited from another file")
            if not open_namespaces:
                sys.exit(f"{path.name}:{number}: a declaration outside any namespace")
            found.append(".".join(open_namespaces + [declared.group(3)]))
    if open_namespaces:
        sys.exit(f"{path.name}: namespace {open_namespaces[-1]} is not closed")
    if len(found) != len(set(found)):
        sys.exit(f"{path.name}: a name is declared twice")
    return found


def text() -> str:
    per_file = {name: names(FOLDER / f"{name}.lean") for name in FILES}
    total = sum(len(v) for v in per_file.values())
    lines = [
        "/-",
        f"Axioms of every theorem and lemma of {', '.join(n + '.lean' for n in FILES)} (autoresearch round 5):",
        f"{total} names. Written by `dualscale/ci/round5_audit.py`; do not edit by hand.",
        "",
        "`DualScale.lean` does not import these files, nor this one. The workflow `lean-autoresearch` builds the",
        "three modules, elaborates this file and compares what Lean prints with `ROUND5_AXIOMS.txt`.",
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
