#!/usr/bin/env python3
"""Write, or check, the Lean file that prints the axioms of every theorem of Round9Kernels.lean (the elementary
steps of the two hand proofs of round 9: stackings of triangular layers, and the charged sum of Z^6). A copy of
`journal_v1_audit.py` with another list and another target, so that the older ledgers stay as they are.

    python3 dualscale/ci/round9_kernels_audit.py            write Round9KernelsAudit.lean
    python3 dualscale/ci/round9_kernels_audit.py --check    exit 1 if the file on disk is not the one this script writes

The names are read from the source by the function of `round5_audit.py`: a line that starts with `theorem` or
`lemma`, inside the `namespace` blocks that are open at that line. The three definitions of the file
(`partialProduct`, `f2Coeff`, `gCoeff`) are not listed.

On 27 December 2026 no workflow runs this script or builds Round9Kernels.lean: adding it to `lean-autoresearch`
is left to the owner (the same workflow file is being edited for another open item).
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from round5_audit import FOLDER, names  # noqa: E402

FILES = ["Round9Kernels"]
TARGET = FOLDER / "Round9KernelsAudit.lean"


def text() -> str:
    per_file = {name: names(FOLDER / f"{name}.lean") for name in FILES}
    total = sum(len(v) for v in per_file.values())
    lines = [
        "/-",
        "Axioms of every theorem of the Lean file that holds the elementary steps of the two hand proofs of round 9:",
        f"{', '.join(n + '.lean' for n in FILES)}.",
        f"{total} names. Written by `dualscale/ci/round9_kernels_audit.py`; do not edit by hand.",
        "",
        "`DualScale.lean` does not import this module, nor this file, and on 27 December 2026 no workflow builds",
        "them. What Lean prints for this file is recorded in `ROUND9_KERNELS_AXIOMS.txt`.",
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
