#!/usr/bin/env python3
"""Adversarial test of dualscale/lean-niemeier/check_axioms.py on altered outputs/ledgers in OUT/raw/."""
from __future__ import annotations

import os
import subprocess
import sys

W = "/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-h61-h76"
OUT = "/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out"
RAW = os.path.join(OUT, "raw")
CHECK = os.path.join(W, "dualscale/lean-niemeier/check_axioms.py")
LEDGER = os.path.join(W, "dualscale/lean-niemeier/AXIOMS.txt")


def run_check(audit_path: str, ledger_path: str) -> tuple[int, str]:
    res = subprocess.run(
        [sys.executable, CHECK, audit_path, ledger_path],
        capture_output=True,
        text=True,
        check=False,
    )
    return res.returncode, (res.stdout + res.stderr).strip()


def main() -> None:
    with open(LEDGER, encoding="utf-8") as f:
        clean_ledger = f.read()

    # Clean audit output (strip comment lines so it looks like raw `lake lean Niemeier/Audit.lean` stdout)
    clean_audit = "\n".join(
        ln for ln in clean_ledger.splitlines() if not ln.startswith("#") and not ln.startswith("===")
    ) + "\n"

    # Test 1 (expected reject): inject sorryAx into an existing entry
    p1 = os.path.join(RAW, "ci_mut1_sorry_existing.txt")
    with open(p1, "w", encoding="utf-8") as f:
        f.write(clean_audit.replace("[propext, Classical.choice, Quot.sound]", "[propext, sorryAx]", 1))
    rc1, out1 = run_check(p1, LEDGER)
    print(f"Test 1 (sorryAx on existing unprimed decl): rc={rc1} -> {out1.splitlines()[0]}")

    # Test 2 (BYPASS TEST A): append a primed theorem name containing `'` with `[sorryAx]`!
    # In Lean 4, `'DualScale.Niemeier.LevelTwo.coeff_zero_mul'' depends on axioms: [sorryAx]` is the real
    # format printed by `#print axioms` for a declaration ending in `'`.
    p2_aud = os.path.join(RAW, "ci_mut2_primed_sorry_audit.txt")
    with open(p2_aud, "w", encoding="utf-8") as f:
        f.write(clean_audit + "'DualScale.Niemeier.LevelTwo.coeff_zero_mul'' depends on axioms: [sorryAx]\n")
    rc2, out2 = run_check(p2_aud, LEDGER)
    print(f"Test 2 (BYPASS A: primed declaration with sorryAx in audit.out): rc={rc2} -> {out2}")

    # Test 3 (BYPASS TEST B): build.log mode where another module prints sorryAx!
    p3_log = os.path.join(RAW, "ci_mut3_buildlog_other_file_sorry.txt")
    prefixed_clean = "\n".join(
        f"info: Niemeier/Audit.lean:{i+1}:0: {ln}" if ln.startswith("'") else ln
        for i, ln in enumerate(clean_audit.splitlines())
    )
    with open(p3_log, "w", encoding="utf-8") as f:
        f.write(
            "info: Niemeier/LevelTwoTrace.lean:680:0: 'DualScale.Niemeier.LevelTwo.bad_thm' depends on axioms: [sorryAx]\n"
            + prefixed_clean
            + "\n"
        )
    rc3, out3 = run_check(p3_log, LEDGER)
    print(f"Test 3 (BYPASS B: build.log with sorryAx printed by non-Audit module): rc={rc3} -> {out3}")


if __name__ == "__main__":
    main()
