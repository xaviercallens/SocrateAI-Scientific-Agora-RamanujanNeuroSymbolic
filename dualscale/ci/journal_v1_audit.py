#!/usr/bin/env python3
"""Write, or check, the Lean file that prints the axioms of every theorem and lemma of the two Lean files added for
version 1 of the research journal `docs/elenchus/autoresearch/paper_principles/`: GenocchiCoefficient.lean (open
item O3) and PrinciplesOpenItems.lean (the index of the open items O2, O3, O5, O6, O6b, O10). A copy of
`open_items_audit.py` with another list and another target, so that the ledger of the six files of O2, O5, O6, O10
(`OPEN_ITEMS_AXIOMS.txt`, 145 entries) and the record of its run stay as they are.

    python3 dualscale/ci/journal_v1_audit.py            write JournalV1Audit.lean
    python3 dualscale/ci/journal_v1_audit.py --check    exit 1 if the file on disk is not the one this script writes

The names are read from the sources by the function of `round5_audit.py`: a line that starts with `theorem` or
`lemma` (after optional attributes and `private`/`protected`), inside the `namespace` blocks that are open at that
line. So a theorem added to one of these files without running this script makes `--check` fail, and the workflow
`lean-autoresearch` with it. A `private` declaration makes the script stop.

The order of the files is an order in which they can be built: GenocchiCoefficient imports
OddDeterminationChecks; PrinciplesOpenItems imports it and OddDescent, A2Design, CatalanInvolution.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from round5_audit import FOLDER, names  # noqa: E402

FILES = ["GenocchiCoefficient", "PrinciplesOpenItems"]
TARGET = FOLDER / "JournalV1Audit.lean"


def text() -> str:
    per_file = {name: names(FOLDER / f"{name}.lean") for name in FILES}
    total = sum(len(v) for v in per_file.values())
    lines = [
        "/-",
        "Axioms of every theorem and lemma of the two Lean files added for version 1 of the research journal",
        "(open item O3, and the index of the open items O2, O3, O5, O6, O6b, O10):",
        f"{', '.join(n + '.lean' for n in FILES)}.",
        f"{total} names. Written by `dualscale/ci/journal_v1_audit.py`; do not edit by hand.",
        "",
        "`DualScale.lean` does not import these files, nor this one. The workflow `lean-autoresearch` builds the",
        "modules, elaborates this file and compares what Lean prints with `JOURNAL_V1_AXIOMS.txt`.",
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
