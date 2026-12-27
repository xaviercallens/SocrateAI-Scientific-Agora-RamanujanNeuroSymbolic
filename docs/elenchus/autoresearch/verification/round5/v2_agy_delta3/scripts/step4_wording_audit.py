#!/usr/bin/env python3
"""Step 4: Empirical wording & workflow audit for `check_axioms.py`, `after/docs/`, and `lean_niemeier.yml`.

Tests concrete edge-case inputs corresponding directly to claims in:
  - `check_axioms.py` docstring (lines 2-43)
  - `after/docs/README_lean_niemeier_paragraph.md`
  - `after/docs/DISCOVERIES_ix2_first_item.md`
  - `after/lean_niemeier.yml` (`lake lean Niemeier/Audit.lean > "$RUNNER_TEMP/audit.out"`)

Exits non-zero (1) because several documented claims are empirically refuted (`claim_holds == False`).
"""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path
from typing import NamedTuple

ROOT = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3")
CHECKER = ROOT / "after/dualscale/lean-niemeier/check_axioms.py"
LEDGER = ROOT / "after/dualscale/lean-niemeier/AXIOMS.txt"
REAL_DIRECT = ROOT / "real_outputs/audit_direct_compile.out"
REAL_LAKE = ROOT / "real_outputs/audit_lake.out"
INPUT_DIR = ROOT / "out/raw/step4_inputs"

STD = "[propext, Classical.choice, Quot.sound]"
NO_AX_LINE = "'DualScale.Niemeier.RootSystems.row_components' does not depend on any axioms"


class WordingProbe(NamedTuple):
    probe_id: str
    claim_location: str
    claim_quote: str
    test_description: str
    filename: str
    output_text: str
    ledger_text: str | None
    expected_if_claim_true_rc: int  # What rc the script SHOULD return if the prose claim were literally true


def as_build_log(text: str) -> str:
    return "\n".join(
        f"info: ././Niemeier/Audit.lean:{idx}:0: {line}" if line.startswith("'") else line
        for idx, line in enumerate(text.splitlines(), start=1)
    ) + "\n"


def build_probes() -> list[WordingProbe]:
    clean = REAL_LAKE.read_text(encoding="utf-8")
    ledger_raw = LEDGER.read_text(encoding="utf-8")

    return [
        # W01: Docstring 7-11 & README 10-11 & DISCOVERIES 5:
        # "An entry is what Lean prints for `#print axioms`, and nothing else ...
        #  'Name' does not depend on any axioms"
        WordingProbe(
            "W01",
            "check_axioms.py:7-12, README:10-11, DISCOVERIES:5",
            "An entry is what Lean prints for `#print axioms`, and nothing else ... `'Name' does not depend on any axioms`",
            "Blank lines inserted between `'Name'` and `does not depend on any axioms`",
            "w01_blank_lines_before_does_not_depend.out",
            clean.replace(
                NO_AX_LINE,
                "'DualScale.Niemeier.RootSystems.row_components'\n\n   does not depend on any axioms",
                1,
            ),
            None,
            1,  # Claim says ONLY what Lean prints (line breaks only around brackets & after commas) -> should reject (1)
        ),
        # W02: Docstring 13:
        # "Lake's prefix `info: <file>:<line>:<col>: ` is accepted" -- test double `info:` and zero `info:`
        WordingProbe(
            "W02",
            "check_axioms.py:7,13 & README:10-11",
            "An entry is what Lean prints for `#print axioms`, and nothing else ... Lake's prefix `info: <file>:<line>:<col>: ` is accepted",
            "Non-Lean double `info:` prefix `info: Niemeier/Audit.lean:1:0: info: '...'` and zero-`info:` prefix `Niemeier/Audit.lean:2:0: '...'`",
            "w02_double_and_zero_info_prefix.log",
            "\n".join(
                (
                    f"info: Niemeier/Audit.lean:{idx}:0: info: {line}"
                    if idx % 2 == 1
                    else f"Niemeier/Audit.lean:{idx}:0: {line}"
                )
                if line.startswith("'")
                else line
                for idx, line in enumerate(clean.splitlines(), start=1)
            ) + "\n",
            None,
            1,  # Neither Lean nor Lake prints double `info:` or zero-`info:` diagnostic headers
        ),
        # W03: Docstring 19:
        # "the output contains no entry at all" -- what if build.log contains entries from OTHER files, none from Audit.lean?
        WordingProbe(
            "W03",
            "check_axioms.py:19",
            "The check fails (exit code 1) if * the output contains no entry at all",
            "`build.log` containing 1 valid entry from `LevelTwoTrace.lean` and 0 entries from `Niemeier/Audit.lean`",
            "w03_only_other_file_entries.log",
            f"info: ././Niemeier/LevelTwoTrace.lean:10:0: 'Other.thm' depends on axioms: {STD}\n",
            None,
            1,  # Fails with `no '#print axioms' entry found` even though output had 1 entry (from another file)
        ),
        # W04: Docstring 22-23, README 14, DISCOVERIES 5:
        # "Lean's warning `declaration uses 'sorry'` (with any quoting of the last word), occurs anywhere in the output"
        WordingProbe(
            "W04",
            "check_axioms.py:22-23, README:14, DISCOVERIES:5",
            "Lean's warning `declaration uses 'sorry'` (with any quoting of the last word), occurs anywhere in the output",
            "Warning wrapped between `declaration` and `uses` (`declaration\\n  uses 'sorry'`), or ANSI-colored `'\\x1b[33msorry\\x1b[0m'`",
            "w04_wrapped_declaration_uses_sorry.log",
            "warning: ././Niemeier/LevelTwoTrace.lean:12:8: declaration\n  uses 'sorry'\n" + as_build_log(clean),
            None,
            1,  # Claim says fails -> observed PASS (0)!
        ),
        # W05: ANSI color codes around `'sorry'` in Lean warning
        WordingProbe(
            "W05",
            "check_axioms.py:22-23, README:14, DISCOVERIES:5",
            "Lean's warning `declaration uses 'sorry'` (with any quoting of the last word), occurs anywhere in the output",
            "ANSI-colored warning `declaration uses '\\x1b[33msorry\\x1b[0m'`",
            "w05_ansi_colored_sorry_warning.log",
            "warning: ././Niemeier/LevelTwoTrace.lean:12:8: declaration uses '\x1b[33msorry\x1b[0m'\n" + as_build_log(clean),
            None,
            1,  # Claim says fails -> observed PASS (0)!
        ),
        # W06: Docstring 25-28 & 34-35, README 12, DISCOVERIES 5:
        # "a line that starts with a quote (after Lake's prefix, if any) and is not the start of an entry ... an entry cut in the middle"
        WordingProbe(
            "W06",
            "check_axioms.py:25-28,34-35, README:12, DISCOVERIES:5",
            "fails on a line that starts with a quote and is not an entry ... What the rule on unread places does not see: a cut that leaves neither a quote at the start of a line nor one of the two phrases",
            "Two cut fragments on consecutive lines in `build.log`: `info: ...: 'Other.cut_thm'\\n` + `depends on axioms: [propext]\\n`",
            "w06_two_cut_lines_fused_across_newline.log",
            "info: ././Niemeier/LevelTwoTrace.lean:680:0: 'DualScale.Niemeier.LevelTwo.cut_thm'\n"
            "depends on axioms: [propext]\n"
            + as_build_log(clean),
            None,
            1,  # Both lines violate Lean's single-line `'Name' depends...` rule; line 1 starts with quote and is cut!
        ),
        # W07: Cut entry with Lake prefix whose file path has a space
        WordingProbe(
            "W07",
            "check_axioms.py:25-28,34-35",
            "a line that starts with a quote (after Lake's prefix, if any) and is not the start of an entry",
            "Cut entry in `build.log` whose path has a space: `info: /tmp/my dir/Other.lean:1:0: 'Other.cut' dep`",
            "w07_cut_entry_filepath_with_space.log",
            "info: /tmp/my dir/Other.lean:1:0: 'Other.cut' dep\n" + as_build_log(clean),
            None,
            1,  # Claim says fails -> observed PASS (0)!
        ),
        # W08: Docstring 31:
        # "Lines of the ledger that start with `#` or `===` are comments."
        WordingProbe(
            "W08",
            "check_axioms.py:31",
            "Lines of the ledger that start with `#` or `===` are comments.",
            "Uncommented non-entry line `DualScale.Niemeier.unquoted_bad: [sorryAx]` added to `AXIOMS.txt`",
            "w08_uncommented_sorryax_in_ledger.out",
            clean,
            ledger_raw + "\nDualScale.Niemeier.unquoted_bad: [sorryAx]\n",
            1,  # A ledger line with `sorryAx` that is NOT a `#`/`===` comment!
        ),
        # W09: Workflow question: normal `lake lean Niemeier/Audit.lean` output with standard Lean warnings from other files on stdout
        WordingProbe(
            "W09",
            "lean_niemeier.yml:103-104",
            "`lake lean Niemeier/Audit.lean > \"$RUNNER_TEMP/audit.out\"` with ordinary Lean warnings from other files on stdout",
            "`audit_lake.out` preceded by typical Lean warnings (`unused variable`, `deprecated`) on stdout",
            "w09_lake_lean_with_normal_warnings.out",
            "Niemeier/LevelTwoTrace.lean:42:8: warning: unused variable `x` [linter.unusedVariables]\n"
            "Niemeier/RootSystems.lean:15:4: warning: `foo` has been deprecated: use `bar` instead\n"
            + clean,
            None,
            0,  # Normal warnings without `'...` at col 0 and without `"does not depend"` / `"sorry"` -> should PASS (0)
        ),
        # W10: Workflow question: `lake lean Niemeier/Audit.lean` output when a multi-line Lean warning wraps a single-quoted identifier `'foo'` to column 0!
        WordingProbe(
            "W10",
            "lean_niemeier.yml:103-104",
            "`lake lean Niemeier/Audit.lean > \"$RUNNER_TEMP/audit.out\"` when a wrapped warning line on stdout starts at column 0 with `'foo'`",
            "`audit_lake.out` with a 2-line compiler warning whose wrapped second line begins `'DualScale.Niemeier.old_fn' is deprecated`",
            "w10_lake_lean_wrapped_warning_leading_quote.out",
            "Niemeier/RootSystems.lean:15:4: warning: declaration\n"
            "'DualScale.Niemeier.old_fn' is deprecated\n"
            + clean,
            None,
            0,  # Clean audit with harmless warning -> sound checker should PASS (0), check_axioms.py FAILS (1)!
        ),
    ]


def main() -> int:
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    # Check byte equality of the two real outputs
    b_direct = REAL_DIRECT.read_bytes()
    b_lake = REAL_LAKE.read_bytes()
    print(f"Real output comparison: audit_direct_compile.out ({len(b_direct)} B) == audit_lake.out ({len(b_lake)} B): {b_direct == b_lake}")
    print("=" * 105)

    probes = build_probes()
    refuted = 0
    for p in probes:
        out_path = INPUT_DIR / p.filename
        out_path.write_bytes(p.output_text.encode("utf-8"))
        if p.ledger_text is not None:
            ledger_path = INPUT_DIR / (p.filename + ".ledger")
            ledger_path.write_bytes(p.ledger_text.encode("utf-8"))
        else:
            ledger_path = LEDGER

        t0 = time.monotonic()
        proc = subprocess.run(["python3", str(CHECKER), str(out_path), str(ledger_path)], capture_output=True, text=True, check=False)
        dt = time.monotonic() - t0

        matches_claim = proc.returncode == p.expected_if_claim_true_rc
        if not matches_claim:
            refuted += 1
        lines = proc.stdout.strip().splitlines()
        first_line = lines[0] if lines else ""
        detail = lines[1].strip() if len(lines) > 1 else ""
        print(f"[{p.probe_id}] [{'CLAIM HOLDS' if matches_claim else 'CLAIM REFUTED / FALSE REJECTION'}] ({dt:.3f}s)")
        print(f"  Location:  {p.claim_location}")
        print(f"  Claim:     {p.claim_quote}")
        print(f"  Input:     {p.test_description}")
        print(f"  Expected:  rc={p.expected_if_claim_true_rc} | Observed: rc={proc.returncode}")
        print(f"  Stdout:    {first_line}" + (f" | {detail}" if detail else ""))
        print("-" * 105)

    print(f"Summary: {refuted}/{len(probes)} wording/workflow probes exposed false claims or false rejections.")
    return 1 if refuted > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
