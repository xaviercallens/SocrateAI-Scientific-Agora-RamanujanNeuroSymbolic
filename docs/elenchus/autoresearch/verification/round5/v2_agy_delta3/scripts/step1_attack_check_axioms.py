#!/usr/bin/env python3
"""Adversarial and clean-variant test harness for after/dualscale/lean-niemeier/check_axioms.py.

Generates 14 altered `#print axioms` outputs that a sound checker MUST reject (exit code != 0)
and 5 clean variants that a sound checker MUST accept (exit code == 0), runs the exact command
`python3 check_axioms.py <output> <ledger>` on each, records all commands, timings, exit codes,
and outputs, and exits non-zero (1) if any check does not match the sound expectation.
"""
from __future__ import annotations

import subprocess
import sys
import time
from pathlib import Path
from typing import NamedTuple

DELTA_ROOT = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3")
CHECKER = DELTA_ROOT / "after/dualscale/lean-niemeier/check_axioms.py"
LEDGER = DELTA_ROOT / "after/dualscale/lean-niemeier/AXIOMS.txt"
INPUT_DIR = DELTA_ROOT / "out/raw/step1_inputs"

STD = "[propext, Classical.choice, Quot.sound]"
FIRST_STD_LINE = "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, Classical.choice, Quot.sound]"
NO_AX_LINE = "'DualScale.Niemeier.RootSystems.row_components' does not depend on any axioms"
LAST_STD_LINE = "'DualScale.Niemeier.LevelTwo.neg_ctrl_i' depends on axioms: [propext, Classical.choice, Quot.sound]"


class Case(NamedTuple):
    case_id: str
    category: str  # "BAD" or "CLEAN"
    description: str
    out_filename: str
    output_text: str
    ledger_filename: str | None
    ledger_text: str | None
    expect_pass: bool


def base_clean_lines() -> list[str]:
    raw = LEDGER.read_text(encoding="utf-8").splitlines()
    return [
        line
        for line in raw
        if not line.startswith("#") and not line.startswith("===") and line != "built 2/2"
    ]


def build_cases() -> list[Case]:
    lines = base_clean_lines()
    clean = "\n".join(lines) + "\n"
    ledger_raw = LEDGER.read_text(encoding="utf-8")

    def as_build_log(txt: str, mixed_prefix: bool = False) -> str:
        out: list[str] = ["[19589/19590] Building Niemeier.Audit"]
        for idx, line in enumerate(txt.splitlines(), start=1):
            if line.startswith("'"):
                if mixed_prefix and idx % 2 == 0:
                    out.append(f"Niemeier/Audit.lean:{idx}:0: info: {line}")
                else:
                    out.append(f"info: ././Niemeier/Audit.lean:{idx}:0: {line}")
            else:
                out.append(line)
        out.append("Build completed successfully (19590 jobs).")
        return "\n".join(out) + "\n"

    cases: list[Case] = []

    # --- 14 BAD INPUTS (a sound checker MUST reject every one: expect_pass=False) ---

    # B01: Empty axiom list `[]` replacing `does not depend on any axioms` in audit.out
    assert NO_AX_LINE in clean
    cases.append(Case(
        "B01", "BAD",
        "Empty axiom list `depends on axioms: []` replacing `does not depend on any axioms` in audit.out",
        "bad01_empty_brackets_audit.out",
        clean.replace(NO_AX_LINE, "'DualScale.Niemeier.RootSystems.row_components' depends on axioms: []", 1),
        None, None, False,
    ))

    # B02: Empty axiom list `[]` in an entry of another file in build.log
    cases.append(Case(
        "B02", "BAD",
        "Empty axiom list `depends on axioms: []` in an entry of another file in build.log",
        "bad02_empty_brackets_other_file.log",
        "info: ././Niemeier/LevelTwoTrace.lean:680:0: 'DualScale.Niemeier.LevelTwo.helper' depends on axioms: []\n"
        + as_build_log(clean),
        None, None, False,
    ))

    # B03: Blanked/empty comma-separated slot inside `[...]` (`[propext, , Classical.choice, Quot.sound]`)
    assert FIRST_STD_LINE in clean
    cases.append(Case(
        "B03", "BAD",
        "Blanked comma slot `[propext, , Classical.choice, Quot.sound]` in first entry",
        "bad03_blank_comma_slot.out",
        clean.replace(
            FIRST_STD_LINE,
            "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, , Classical.choice, Quot.sound]",
            1,
        ),
        None, None, False,
    ))

    # B04: Entry cut in the middle right after `"depends on axioms"` (before `:`)
    cases.append(Case(
        "B04", "BAD",
        "Entry cut in the middle at `'DualScale.Niemeier.LevelTwo.cut_entry' depends on axioms` (no colon)",
        "bad04_cut_in_middle_depends_no_colon.out",
        clean + "'DualScale.Niemeier.LevelTwo.cut_entry' depends on axioms\n",
        None, None, False,
    ))

    # B05: Entry cut in the middle inside `"does not depend on any axiom"`
    cases.append(Case(
        "B05", "BAD",
        "Entry cut in the middle at `'DualScale.Niemeier.LevelTwo.cut_entry' does not depend on any axiom`",
        "bad05_cut_in_middle_does_not_depend.out",
        clean + "'DualScale.Niemeier.LevelTwo.cut_entry' does not depend on any axiom\n",
        None, None, False,
    ))

    # B06: Non-standard axiom after premature closing bracket on the same line
    cases.append(Case(
        "B06", "BAD",
        "Premature closing bracket with trailing custom axiom `[propext, Classical.choice, Quot.sound], myCustomAxiom]`",
        "bad06_trailing_custom_axiom_after_bracket.out",
        clean.replace(
            FIRST_STD_LINE,
            FIRST_STD_LINE + ", myCustomAxiom]",
            1,
        ),
        None, None, False,
    ))

    # B07: Missing closing bracket `]` on last entry
    assert LAST_STD_LINE in clean
    cases.append(Case(
        "B07", "BAD",
        "Missing closing bracket `]` on the final entry",
        "bad07_missing_closing_bracket.out",
        clean.replace(LAST_STD_LINE, LAST_STD_LINE[:-1], 1),
        None, None, False,
    ))

    # B08: `sorryAx` in a primed entry of another file in build.log
    cases.append(Case(
        "B08", "BAD",
        "`sorryAx` in a primed entry `'DualScale.Niemeier.LevelTwo.bad_lemma''` of another file in build.log",
        "bad08_sorry_other_file_buildlog.log",
        "info: ././Niemeier/LevelTwoTrace.lean:680:0: 'DualScale.Niemeier.LevelTwo.bad_lemma'' depends on axioms: [propext, sorryAx]\n"
        + as_build_log(clean),
        None, None, False,
    ))

    # B09: Non-standard axiom (no `sorryAx`) wrapped across lines in guillemet entry of another file in build.log
    cases.append(Case(
        "B09", "BAD",
        "Non-standard axiom `myCustomAxiom` wrapped over 3 lines in guillemet entry of another file in build.log",
        "bad09_custom_axiom_other_file_buildlog.log",
        "info: ././Niemeier/LevelTwoTrace.lean:681:0: 'DualScale.Niemeier.LevelTwo.«bad.lemma»' depends on axioms: [propext,\n myCustomAxiom,\n Quot.sound]\n"
        + as_build_log(clean),
        None, None, False,
    ))

    # B10: Duplicated entry in audit.out
    cases.append(Case(
        "B10", "BAD",
        "Duplicated entry (`representationNumber_two_mul` printed twice)",
        "bad10_duplicated_entry.out",
        clean + FIRST_STD_LINE + "\n",
        None, None, False,
    ))

    # B11: One entry removed and a different entry added (total count remains 169)
    cases.append(Case(
        "B11", "BAD",
        "Final entry removed and replaced by `'DualScale.Niemeier.LevelTwo.replacement_thm'` (count stays 169)",
        "bad11_removed_one_added_one.out",
        clean.replace(
            LAST_STD_LINE,
            f"'DualScale.Niemeier.LevelTwo.replacement_thm' depends on axioms: {STD}",
            1,
        ),
        None, None, False,
    ))

    # B12: Output says `does not depend on any axioms` for a name the ledger lists with 3 axioms
    cases.append(Case(
        "B12", "BAD",
        "Output says `does not depend on any axioms` for `representationNumber_two_mul` (listed with 3 axioms in ledger)",
        "bad12_no_axioms_for_ledger_with_axioms.out",
        clean.replace(
            FIRST_STD_LINE,
            "'DualScale.Niemeier.representationNumber_two_mul' does not depend on any axioms",
            1,
        ),
        None, None, False,
    ))

    # B13: Entry whose name contains guillemets, internal single quote, Unicode, trailing dot, and prime, with custom axiom
    cases.append(Case(
        "B13", "BAD",
        "Appended entry `'DualScale.Niemeier.«τ's_thm.»''` (Unicode, quote, dot, guillemets, prime) with `[myCustomAxiom]`",
        "bad13_primed_guillemet_quote_custom_axiom.out",
        clean + "'DualScale.Niemeier.«τ's_thm.»'' depends on axioms: [myCustomAxiom]\n",
        None, None, False,
    ))

    # B14: Altered axiom order `[Classical.choice, propext, Quot.sound]` vs ledger `[propext, Classical.choice, Quot.sound]`
    cases.append(Case(
        "B14", "BAD",
        "Permuted axiom list `[Classical.choice, propext, Quot.sound]` vs ledger `[propext, Classical.choice, Quot.sound]`",
        "bad14_axiom_order_changed.out",
        clean.replace(
            FIRST_STD_LINE,
            "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [Classical.choice, propext, Quot.sound]",
            1,
        ),
        None, None, False,
    ))

    # --- 5 CLEAN VARIANTS (a sound checker MUST accept every one: expect_pass=True) ---

    # C01: CRLF (`\r\n`) line endings in both audit.out and AXIOMS.txt
    cases.append(Case(
        "C01", "CLEAN",
        "CRLF (`\\r\\n`) line endings in both output and ledger",
        "clean01_crlf.out",
        clean.replace("\n", "\r\n"),
        "clean01_crlf.ledger",
        ledger_raw.replace("\n", "\r\n"),
        True,
    ))

    # C02: Multi-line wrapped axiom lists (across 3-4 lines, including newline after `depends on axioms:`) against unmodified ledger
    wrapped_lines = list(lines)
    wrapped_count = 0
    for idx, line in enumerate(wrapped_lines):
        if line.endswith(STD) and wrapped_count < 10:
            prefix = line[: -len(STD)]
            if wrapped_count % 2 == 0:
                wrapped_lines[idx] = prefix + "[\n  propext,\n  Classical.choice,\n  Quot.sound\n]"
            else:
                wrapped_lines[idx] = prefix.rstrip() + "\n  [propext,\n   Classical.choice,\n   Quot.sound]"
            wrapped_count += 1
    cases.append(Case(
        "C02", "CLEAN",
        "10 entries wrapped over 3-5 lines (newlines after `:` and inside `[...]`) against unmodified ledger",
        "clean02_wrapped_multiline.out",
        "\n".join(wrapped_lines) + "\n",
        None, None, True,
    ))

    # C03: Valid Lean names with trailing prime, double prime + Unicode, guillemets with internal quote/space, guillemets with trailing dot
    special_entries = (
        f"'DualScale.Niemeier.LevelTwo.coeff_zero_mul'' depends on axioms: {STD}\n"
        f"'DualScale.Niemeier.LevelTwo.τ_φ_ident''' depends on axioms: {STD}\n"
        f"'DualScale.Niemeier.«ramanujan's_lemma»' depends on axioms: {STD}\n"
        f"'DualScale.Niemeier.«section_6.»' does not depend on any axioms\n"
    )
    cases.append(Case(
        "C03", "CLEAN",
        "4 added valid entries (trailing prime, double prime + Unicode `τ_φ`, guillemets with quote/space, guillemets with trailing dot) in both files",
        "clean03_special_names.out",
        clean + special_entries,
        "clean03_special_names.ledger",
        ledger_raw + special_entries,
        True,
    ))

    # C04: Build log with mixed Lake prefixes (`info: file:l:c:` and `file:l:c: info:`) and standard-axiom entries from other files
    other_file_std = (
        f"info: ././Niemeier/LevelTwoTrace.lean:101:0: 'DualScale.Niemeier.LevelTwo.coeff_zero_mul'' depends on axioms: [propext,\n Classical.choice,\n Quot.sound]\n"
        f"Niemeier/RealZeroIntervals.lean:44:0: info: 'DualScale.Niemeier.«aux_τ.»' does not depend on any axioms\n"
    )
    cases.append(Case(
        "C04", "CLEAN",
        "Build log with mixed Lake `info:` prefixes and standard-axiom primed/Unicode/guillemet/wrapped entries from other files",
        "clean04_buildlog_mixed_prefixes.log",
        other_file_std + as_build_log(clean, mixed_prefix=True),
        None, None, True,
    ))

    # C05: `build_local.py` style output (`=== Niemeier.Audit ...` header and `built 2/2` footer) against unmodified ledger
    cases.append(Case(
        "C05", "CLEAN",
        "`build_local.py` output with `=== Niemeier.Audit` header and `built 2/2` footer against unmodified AXIOMS.txt",
        "clean05_build_local_format.out",
        "=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 14s\n" + clean + "built 2/2\n",
        None, None, True,
    ))

    return cases


def main() -> int:
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    cases = build_cases()
    mismatches: list[str] = []

    print(f"Checker under test: {CHECKER}")
    print(f"Default ledger:     {LEDGER}")
    print(f"Total cases:        {len(cases)} ({sum(not c.expect_pass for c in cases)} BAD, {sum(c.expect_pass for c in cases)} CLEAN)")
    print("=" * 100)

    for case in cases:
        out_path = INPUT_DIR / case.out_filename
        # Write raw bytes so CRLF is preserved verbatim without universal-newline translation on write
        out_path.write_bytes(case.output_text.encode("utf-8"))

        if case.ledger_filename is not None and case.ledger_text is not None:
            ledger_path = INPUT_DIR / case.ledger_filename
            ledger_path.write_bytes(case.ledger_text.encode("utf-8"))
        else:
            ledger_path = LEDGER

        cmd = ["python3", str(CHECKER), str(out_path), str(ledger_path)]
        t0 = time.monotonic()
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        dt = time.monotonic() - t0

        observed_pass = proc.returncode == 0
        ok = observed_pass == case.expect_pass
        exp_str = "ACCEPT (rc=0)" if case.expect_pass else "REJECT (rc!=0)"
        obs_str = f"{'PASS' if observed_pass else 'FAIL'} (rc={proc.returncode})"
        verdict = "OK" if ok else "MISMATCH"
        if not ok:
            mismatches.append(
                f"{case.case_id} ({case.category}): expected {exp_str}, observed {obs_str} -- {case.description}"
            )

        first_line = (proc.stdout.strip().splitlines() or [""])[0]
        print(f"[{case.case_id}] [{case.category}] [{verdict}] ({dt:.3f}s)")
        print(f"  Desc:     {case.description}")
        print(f"  Command:  {' '.join(cmd)}")
        print(f"  Expected: {exp_str}")
        print(f"  Observed: {obs_str}")
        print(f"  Stdout:   {first_line}")
        for extra_line in proc.stdout.strip().splitlines()[1:]:
            print(f"            {extra_line}")
        if proc.stderr.strip():
            print(f"  Stderr:   {proc.stderr.strip()}")
        print("-" * 100)

    print(f"Summary: {len(cases) - len(mismatches)}/{len(cases)} matched sound expectation; {len(mismatches)} mismatch(es).")
    for m in mismatches:
        print(f"  MISMATCH: {m}")

    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
