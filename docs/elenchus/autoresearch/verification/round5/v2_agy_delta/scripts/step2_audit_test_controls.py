#!/usr/bin/env python3
"""Step 2 verification of test_check_axioms.py (14 controls).

1. Copies new check_axioms.py + test_check_axioms.py + AXIOMS.txt into out/raw/step2_new/
   and runs `python3 test_check_axioms.py -v` (asserts rc == 0 and 14 tests run).
2. Copies old check_axioms.py (from 3a4377e worktree) + test_check_axioms.py + AXIOMS.txt
   into out/raw/step2_old/ and runs `python3 test_check_axioms.py -v` (asserts rc != 0 and
   that both earlier cross-family findings fail there).
3. Tests control adequacy against targeted mutants of the new check_axioms.py in scratch dirs:
   - Mutant M1 (`step2_mut1_allow_custom_axioms`): weakens `a not in STANDARD` to `a == "sorryAx"`
     so EVERY custom `axiom` (other than `sorryAx`) is accepted. Checks whether the 14 controls
     catch this (spoiler: if all 14 controls still pass, `test_custom_axiom_*` fails to test
     `STANDARD` enforcement!).
   - Mutant M2 (`step2_mut2_broken_prime_regex`): reverts `'(?P<name>[^\n]+?)'` back to
     `'(?P<name>[^'\n]+)'` with `unread_markers` disabled, checking whether
     `test_primed_name_with_sorry` still passes due to the raw `"sorryAx" in output` fallback.
   - Real Lean sorry warning check: feeds Lean 4's actual warning string
     `warning: ././Niemeier/LevelTwoTrace.lean:10:0: declaration uses 'sorry'` (vs Control 14's
     synthetic `declaration uses sorryAx`) to new `check_axioms.py`.

Exits non-zero (1) if new script fails its own controls, if old script fails to fail the two
earlier findings, or if any control-adequacy defect is detected (M1 survives all 14 controls!).
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import time
from pathlib import Path

DELTA_ROOT = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta")
WORKTREE = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-h61-h76")

NEW_CHECKER = DELTA_ROOT / "after/dualscale/lean-niemeier/check_axioms.py"
OLD_CHECKER = WORKTREE / "dualscale/lean-niemeier/check_axioms.py"
TESTS = DELTA_ROOT / "after/dualscale/lean-niemeier/test_check_axioms.py"
LEDGER = DELTA_ROOT / "after/dualscale/lean-niemeier/AXIOMS.txt"

RAW_DIR = DELTA_ROOT / "out/raw"


def setup_dir(name: str, checker_text: str) -> Path:
    d = RAW_DIR / name
    d.mkdir(parents=True, exist_ok=True)
    (d / "check_axioms.py").write_text(checker_text, encoding="utf-8")
    shutil.copyfile(TESTS, d / "test_check_axioms.py")
    shutil.copyfile(LEDGER, d / "AXIOMS.txt")
    return d


def run_unittest(folder: Path) -> tuple[int, float, str]:
    cmd = ["python3", str(folder / "test_check_axioms.py"), "-v"]
    t0 = time.monotonic()
    proc = subprocess.run(cmd, cwd=str(folder), capture_output=True, text=True, check=False)
    dt = time.monotonic() - t0
    combined = (proc.stdout + "\n" + proc.stderr).strip()
    return proc.returncode, dt, combined


def main() -> int:
    issues: list[str] = []
    new_src = NEW_CHECKER.read_text(encoding="utf-8")
    old_src = OLD_CHECKER.read_text(encoding="utf-8")

    # 1. Run 14 controls against NEW check_axioms.py
    d_new = setup_dir("step2_new", new_src)
    rc_new, dt_new, out_new = run_unittest(d_new)
    print("=== 1. Controls against NEW check_axioms.py ===")
    print(f"Command: python3 {d_new / 'test_check_axioms.py'} -v")
    print(f"Exit code: {rc_new} ({dt_new:.3f}s)")
    print(out_new)
    print()
    if rc_new != 0 or "Ran 14 tests" not in out_new:
        issues.append(f"New check_axioms.py did not pass all 14 controls (rc={rc_new})")

    # 2. Run SAME 14 controls against OLD check_axioms.py (3a4377e)
    d_old = setup_dir("step2_old", old_src)
    rc_old, dt_old, out_old = run_unittest(d_old)
    print("=== 2. SAME 14 controls against OLD check_axioms.py (3a4377e) ===")
    print(f"Command: python3 {d_old / 'test_check_axioms.py'} -v")
    print(f"Exit code: {rc_old} ({dt_old:.3f}s)")
    print(out_old)
    print()
    if rc_old == 0:
        issues.append("Old check_axioms.py (3a4377e) unexpectedly passed all 14 controls!")
    for required_fail in (
        "FAIL: test_primed_name_with_sorry",
        "FAIL: test_build_log_where_another_file_prints_sorry",
    ):
        if required_fail not in out_old:
            issues.append(f"Old check_axioms.py did not fail expected earlier-finding control: {required_fail}")

    # 3. Mutant M1: disable STANDARD check for all custom axioms except sorryAx
    target_m1 = "extra = [a for a in entry.axioms if a not in STANDARD]"
    assert target_m1 in new_src
    mut1_src = new_src.replace(target_m1, 'extra = [a for a in entry.axioms if a == "sorryAx"]', 1)
    d_m1 = setup_dir("step2_mut1_allow_custom_axioms", mut1_src)
    rc_m1, dt_m1, out_m1 = run_unittest(d_m1)
    print("=== 3. Control-Adequacy Probe M1: Mutant allowing ALL custom axioms (only blocking sorryAx) ===")
    print(f"Command: python3 {d_m1 / 'test_check_axioms.py'} -v")
    print(f"Exit code: {rc_m1} ({dt_m1:.3f}s)")
    print(out_m1)
    print()
    if rc_m1 == 0:
        issues.append(
            "CONTROL DEFECT (M1 SURVIVED ALL 14 CONTROLS): Mutating `a not in STANDARD` to `a == 'sorryAx'` "
            "(accepting EVERY custom non-standard axiom!) passes 14/14 controls in test_check_axioms.py, because "
            "`test_custom_axiom_in_an_entry_printed_on_several_lines` leaves `myAxiom` out of the ledger and only "
            "asserts `'myAxiom' in text` (satisfied by the ledger-mismatch diff `audit says [propext, myAxiom, Quot.sound]`)."
        )

    # 4. Mutant M2: break primed-name regex back to `[^'\n]+` (with unread_markers disabled)
    target_m2a = r"'(?P<name>[^\n]+?)'\s+"
    target_m2b = "return len(MARKER.findall(text)) - len(entries)"
    assert target_m2a in new_src and target_m2b in new_src
    mut2_src = new_src.replace(target_m2a, r"'(?P<name>[^'\n]+)'\s+", 1).replace(target_m2b, "return 0", 1)
    d_m2 = setup_dir("step2_mut2_broken_prime_regex", mut2_src)
    rc_m2, dt_m2, out_m2 = run_unittest(d_m2)
    print("=== 4. Control-Adequacy Probe M2: Mutant reverting primed-name regex to `[^'\\n]+` ===")
    print(f"Command: python3 {d_m2 / 'test_check_axioms.py'} -v")
    print(f"Exit code: {rc_m2} ({dt_m2:.3f}s)")
    print(out_m2)
    print()
    for line in out_m2.splitlines():
        if line.startswith("test_primed_name_with_sorry ") and line.endswith(" ... ok"):
            issues.append(
                "CONTROL WEAKNESS (M2): `test_primed_name_with_sorry` passes (`ok`) even when `ENTRY` cannot parse "
                "primed names at all, because line 105 (`if 'sorryAx' in output`) rejects the raw substring `'sorryAx'` "
                "and `test_primed_name_with_sorry` only asserts `'sorryAx'` (not `'Some.Name.with_prime\\''`)."
            )

    # 5. Real Lean 4 compiler warning (`declaration uses 'sorry'`) vs Control 14 (`declaration uses sorryAx`)
    clean_lines = [
        l for l in LEDGER.read_text(encoding="utf-8").splitlines()
        if not l.startswith("#") and not l.startswith("===")
    ]
    real_sorry_warn_file = RAW_DIR / "step2_real_lean_sorry_warning.out"
    real_sorry_warn_file.write_text(
        "\n".join(clean_lines) + "\nwarning: ././Niemeier/LevelTwoTrace.lean:10:4: declaration uses 'sorry'\n",
        encoding="utf-8",
    )
    cmd_w = ["python3", str(NEW_CHECKER), str(real_sorry_warn_file), str(LEDGER)]
    t0 = time.monotonic()
    proc_w = subprocess.run(cmd_w, capture_output=True, text=True, check=False)
    dt_w = time.monotonic() - t0
    print("=== 5. Real Lean 4 `declaration uses 'sorry'` warning vs Control 14's `declaration uses sorryAx` ===")
    print(f"Command: {' '.join(cmd_w)}")
    print(f"Exit code: {proc_w.returncode} ({dt_w:.3f}s)")
    print(f"Stdout: {proc_w.stdout.strip()}")
    print()

    print("=== Summary of Step 2 Issues ===")
    if issues:
        for idx, msg in enumerate(issues, 1):
            print(f"  [{idx}] {msg}")
        return 1
    print("  No issues found.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
