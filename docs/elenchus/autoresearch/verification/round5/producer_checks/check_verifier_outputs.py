#!/usr/bin/env python3
"""Producer's check of the raw outputs of the cross-family verifier (not of its prose).

1. Every `theorem` and `lemma` of the five Lean files at the reviewed commit has an entry in the
   verifier's `#print axioms` outputs, and no entry uses an axiom other than the three standard ones.
   The entries are read with the parser of `dualscale/lean-niemeier/check_axioms.py` (after its
   correction), which fails on anything it cannot read.
2. Each mutant output contains at least one Lean error, and the line of the first error is reported,
   so that "killed" can be compared with the place of the change.

Usage, from the root of the repository:
  python3 docs/elenchus/autoresearch/verification/round5/producer_checks/check_verifier_outputs.py
Exit code 1 if a declaration has no entry, an axiom is not standard, or a mutant output has no error.
"""
from __future__ import annotations

import importlib.util
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[5]
V = HERE.parent / "v2_agy"
COMMIT = "3a4377e"
FILES = {
    "H61": ("dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean", ["raw/axioms_H61.txt"]),
    "H65": ("dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean", ["raw/axioms_H65.txt"]),
    "H76": ("dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean", ["raw/axioms_H76.txt"]),
    "H62": ("dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean", ["raw/axioms_ToolchainB_all.txt"]),
    "H71": ("dualscale/lean-niemeier/Niemeier/RealZeroIntervals.lean", ["raw/axioms_ToolchainB_all.txt"]),
}
DECL = re.compile(r"^(?:private |protected )?(theorem|lemma)\s+([^\s:({\[]+)", re.M)


def load_checker():
    spec = importlib.util.spec_from_file_location("check_axioms", ROOT / "dualscale/lean-niemeier/check_axioms.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["check_axioms"] = module
    spec.loader.exec_module(module)
    return module


def main() -> int:
    checker = load_checker()
    bad = 0
    total = 0
    for hid, (path, outputs) in FILES.items():
        source = subprocess.run(["git", "-C", str(ROOT), "show", f"{COMMIT}:{path}"], capture_output=True, text=True, check=True).stdout
        declared = [m.group(2) for m in DECL.finditer(source)]
        kinds = [m.group(1) for m in DECL.finditer(source)]
        entries = []
        for rel in outputs:
            text = (V / rel).read_text(encoding="utf-8")
            read = checker.parse(text)
            if checker.unread_markers(text, read) != 0:
                print(f"{hid}: {rel} has entries that could not be read"); bad += 1
            entries += read
        missing = [d for d in declared if not any(e.name.endswith("." + d) for e in entries)]
        mine = [e for e in entries if any(e.name.endswith("." + d) for d in declared)]
        nonstandard = [e.name for e in mine if any(a not in checker.STANDARD for a in e.axioms)]
        total += len(declared)
        bad += len(missing) + len(nonstandard)
        print(f"{hid}: {len(declared)} declarations at {COMMIT} ({kinds.count('theorem')} theorem, {kinds.count('lemma')} lemma), "
              f"{len(declared) - len(missing)} with an entry, "
              f"{len(nonstandard)} with a non-standard axiom" + (f"; missing: {missing}" if missing else ""))
    print(f"declarations in the five files: {total}")

    print()
    names = sorted({p.name.split(".")[0].removesuffix("_run2") for p in (V / "raw").glob("mut_*.txt")})
    for name in names:
        for suffix in ("", "_run2"):
            out = V / "raw" / f"{name}{suffix}.txt"
            if not out.exists():
                continue
            text = out.read_text(encoding="utf-8")
            errors = re.findall(r":(\d+):\d+: error[^\n]*", text)
            first = re.search(r":(\d+):\d+: (error[^\n]{0,90})", text)
            label = f"{name}{suffix}"
            if not text.strip():
                print(f"{label}: empty output (not evidence)")
            elif first is None:
                print(f"{label}: NO ERROR in the output"); bad += 1
            else:
                print(f"{label}: {len(errors)} error(s); first at line {first.group(1)}: {first.group(2)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
