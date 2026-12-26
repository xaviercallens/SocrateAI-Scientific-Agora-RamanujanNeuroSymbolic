#!/usr/bin/env python3
"""Step 2: New grammar & ledger attacks and clean variants for v2 check_axioms.py.

Tests:
  - R01, R02: The two real Lean outputs in real_outputs/ against AXIOMS.txt (must ACCEPT).
  - NB01..NB16: 16 NEW altered outputs/ledgers that a sound checker MUST REJECT (rc != 0).
  - NC01..NC06: 6 NEW clean variants that a sound checker MUST ACCEPT (rc == 0).

Exits non-zero (1) if any check's observed exit code disagrees with the sound expectation.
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
INPUT_DIR = ROOT / "out/raw/step2_inputs"

STD = "[propext, Classical.choice, Quot.sound]"
FIRST_LINE = "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, Classical.choice, Quot.sound]"
NO_AX_LINE = "'DualScale.Niemeier.RootSystems.row_components' does not depend on any axioms"
LAST_LINE = "'DualScale.Niemeier.LevelTwo.neg_ctrl_i' depends on axioms: [propext, Classical.choice, Quot.sound]"


class Case(NamedTuple):
    case_id: str
    category: str  # "REAL", "BAD", "CLEAN"
    description: str
    out_path_override: Path | None
    out_filename: str | None
    output_text: str | None
    ledger_filename: str | None
    ledger_text: str | None
    expect_pass: bool


def as_build_log(text: str, file_path: str = "././Niemeier/Audit.lean", use_info_before: bool = True) -> str:
    out: list[str] = ["[19589/19590] Building Niemeier.Audit"]
    for idx, line in enumerate(text.splitlines(), start=1):
        if line.startswith("'"):
            if use_info_before:
                out.append(f"info: {file_path}:{idx}:0: {line}")
            else:
                out.append(f"{file_path}:{idx}:0: info: {line}")
        else:
            out.append(line)
    out.append("Build completed successfully (19590 jobs).")
    return "\n".join(out) + "\n"


def build_cases() -> list[Case]:
    clean = REAL_LAKE.read_text(encoding="utf-8")
    ledger_raw = LEDGER.read_text(encoding="utf-8")
    assert FIRST_LINE in clean
    assert NO_AX_LINE in clean
    assert LAST_LINE in clean

    cases: list[Case] = [
        Case(
            "R01", "REAL",
            "Real Lean output `real_outputs/audit_direct_compile.out` against `AXIOMS.txt`",
            REAL_DIRECT, None, None, None, None, True,
        ),
        Case(
            "R02", "REAL",
            "Real Lean output `real_outputs/audit_lake.out` against `AXIOMS.txt`",
            REAL_LAKE, None, None, None, None, True,
        ),
    ]

    # --- 16 NEW BAD INPUTS (a sound checker MUST reject all 16: expect_pass=False) ---

    # NB01: Cut entry with [myCustomAxiom] concatenated onto same line before a second entry in build.log
    cases.append(Case(
        "NB01", "BAD",
        "Two entries on one line where first is cut before `depends` and carries `[myCustomAxiom]`: "
        "`'DualScale.Niemeier.LevelTwo.bad_cut' [myCustomAxiom] 'DualScale.Niemeier.LevelTwo.ok' depends on axioms: [propext]`",
        None, "nb01_cut_plus_second_entry_same_line.log",
        "info: ././Niemeier/LevelTwoTrace.lean:680:0: "
        "'DualScale.Niemeier.LevelTwo.bad_cut' [myCustomAxiom] 'DualScale.Niemeier.LevelTwo.ok' depends on axioms: [propext]\n"
        + as_build_log(clean),
        None, None, False,
    ))

    # NB02: Line break (and blank line) between `'Name'` and `depends on axioms:`
    cases.append(Case(
        "NB02", "BAD",
        "Line break and blank line between `'Name'` and `depends on axioms:` in `audit.out`",
        None, "nb02_linebreak_between_name_and_depends.out",
        clean.replace(
            FIRST_LINE,
            "'DualScale.Niemeier.representationNumber_two_mul'\n\ndepends on axioms: [propext, Classical.choice, Quot.sound]",
            1,
        ),
        None, None, False,
    ))

    # NB03: Lean `declaration uses 'sorry'` warning wrapped across a line break (2-space indent)
    cases.append(Case(
        "NB03", "BAD",
        "Wrapped Lean compiler warning `warning: ...: declaration uses\\n  'sorry'` in `build.log`",
        None, "nb03_wrapped_sorry_warning.log",
        "warning: ././Niemeier/RealZeroIntervals.lean:412:24: declaration uses\n  'sorry'\n"
        + as_build_log(clean),
        None, None, False,
    ))

    # NB04: Spoofed suffix file path `././FakeNiemeier/Audit.lean` replacing a deleted Audit.lean entry
    clean_minus_last = clean.replace(LAST_LINE + "\n", "", 1)
    cases.append(Case(
        "NB04", "BAD",
        "Deleted `neg_ctrl_i` from `Niemeier/Audit.lean` in `build.log`, printed instead by `././FakeNiemeier/Audit.lean`",
        None, "nb04_spoofed_fakeniemeier_audit_path.log",
        as_build_log(clean_minus_last)
        + f"info: ././FakeNiemeier/Audit.lean:1:0: {LAST_LINE}\n",
        None, None, False,
    ))

    # NB05: Bare carriage-return `\r` overwriting a custom-axiom fragment on the same line in build.log
    cases.append(Case(
        "NB05", "BAD",
        "Bare CR (`\\r`) hiding `'...hidden' [myCustomAxiom]\\r'...shown' depends on axioms: [propext]` in `build.log`",
        None, "nb05_bare_cr_overwrite.log",
        "info: ././Niemeier/LevelTwoTrace.lean:680:0: "
        "'DualScale.Niemeier.LevelTwo.hidden' [myCustomAxiom]\r"
        "'DualScale.Niemeier.LevelTwo.shown' depends on axioms: [propext]\n"
        + as_build_log(clean),
        None, None, False,
    ))

    # NB06: Leading space + zero-width space `\u200b` inside `depends on axioms` on an extra `[myCustomAxiom]` line
    cases.append(Case(
        "NB06", "BAD",
        "Leading space + zero-width space (`\\u200b`) inside `depends\\u200b on axioms: [myCustomAxiom]`",
        None, "nb06_leading_space_zwsp_custom_axiom.out",
        " 'DualScale.Niemeier.LevelTwo.sneaky' depends\u200b on axioms: [myCustomAxiom]\n" + clean,
        None, None, False,
    ))

    # NB07: Two complete entries on one line, placed identically in both output and ledger
    two_on_one = f"'Some.first' depends on axioms: {STD} 'Some.second' depends on axioms: {STD}\n"
    cases.append(Case(
        "NB07", "BAD",
        "Two complete entries on one line, present identically in both output and ledger",
        None, "nb07_two_entries_one_line.out",
        clean + two_on_one,
        "nb07_two_entries_one_line.ledger",
        ledger_raw + two_on_one,
        False,
    ))

    # NB08: Leading spaces before an audited entry
    cases.append(Case(
        "NB08", "BAD",
        "Two leading spaces before the first entry in `audit.out`",
        None, "nb08_leading_spaces.out",
        clean.replace(FIRST_LINE, "  " + FIRST_LINE, 1),
        None, None, False,
    ))

    # NB09: Entry whose prefix is `warning:` (or `error:`) in place of `info:` in build.log
    cases.append(Case(
        "NB09", "BAD",
        "Entry in `build.log` with `error:` prefix in place of `info:` and `[myCustomAxiom]`",
        None, "nb09_error_prefix_in_place_of_info.log",
        "error: ././Niemeier/LevelTwoTrace.lean:680:0: 'DualScale.Niemeier.LevelTwo.bad' depends on axioms: [myCustomAxiom]\n"
        + as_build_log(clean),
        None, None, False,
    ))

    # NB10: Tab and non-breaking space (`\u00a0`) inside `"depends on axioms"` on an `info:` entry
    cases.append(Case(
        "NB10", "BAD",
        "Tab (`\\t`) and NBSP (`\\u00a0`) inside `depends\\ton\\u00a0axioms:`",
        None, "nb10_tab_nbsp_in_depends.out",
        clean.replace(
            FIRST_LINE,
            f"'DualScale.Niemeier.representationNumber_two_mul' depends\ton\u00a0axioms: {STD}",
            1,
        ),
        None, None, False,
    ))

    # NB11: Upper-case `DEPENDS ON AXIOMS:` in both output and ledger
    upper_line = f"'DualScale.Niemeier.representationNumber_two_mul' DEPENDS ON AXIOMS: {STD}"
    cases.append(Case(
        "NB11", "BAD",
        "Upper-case `DEPENDS ON AXIOMS:` in both output and ledger",
        None, "nb11_uppercase_depends.out",
        clean.replace(FIRST_LINE, upper_line, 1),
        "nb11_uppercase_depends.ledger",
        ledger_raw.replace(FIRST_LINE, upper_line, 1),
        False,
    ))

    # NB12: Cyrillic homoglyph `'о'` (\u043e) in `prоpext`, in both output and ledger
    cyr_line = "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [pr\u043epext, Classical.choice, Quot.sound]"
    cases.append(Case(
        "NB12", "BAD",
        "Cyrillic `'\\u043e'` homoglyph in `prоpext`, identically in both output and ledger",
        None, "nb12_cyrillic_homoglyph_axiom.out",
        clean.replace(FIRST_LINE, cyr_line, 1),
        "nb12_cyrillic_homoglyph_axiom.ledger",
        ledger_raw.replace(FIRST_LINE, cyr_line, 1),
        False,
    ))

    # NB13: Non-standard lookalike axioms (`Classical.choice2`, `Quot.sound.x`), identically in both output and ledger
    lookalike_line = "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, Classical.choice2, Quot.sound.x]"
    cases.append(Case(
        "NB13", "BAD",
        "Lookalike non-standard axioms `Classical.choice2` and `Quot.sound.x` in both output and ledger",
        None, "nb13_lookalike_standard_axioms.out",
        clean.replace(FIRST_LINE, lookalike_line, 1),
        "nb13_lookalike_standard_axioms.ledger",
        ledger_raw.replace(FIRST_LINE, lookalike_line, 1),
        False,
    ))

    # NB14: Custom axiom name between guillemets with a space (`«my custom axiom»`), in both output and ledger
    guil_ax = "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms: [propext, «my custom axiom»]"
    cases.append(Case(
        "NB14", "BAD",
        "Custom axiom between guillemets with spaces (`«my custom axiom»`) in both output and ledger",
        None, "nb14_guillemet_space_axiom.out",
        clean.replace(FIRST_LINE, guil_ax, 1),
        "nb14_guillemet_space_axiom.ledger",
        ledger_raw.replace(FIRST_LINE, guil_ax, 1),
        False,
    ))

    # NB15: Entry present in the ledger ONLY as a `#` comment while still printed in output
    cases.append(Case(
        "NB15", "BAD",
        "Last audited entry commented out with `# ` in the ledger while still printed in `audit.out`",
        None, "nb15_ledger_entry_commented_out.out",
        clean,
        "nb15_ledger_entry_commented_out.ledger",
        ledger_raw.replace(LAST_LINE, "# " + LAST_LINE, 1),
        False,
    ))

    # NB16: Wrapped axiom list containing blank lines (`[\n\n propext,\n\n Classical.choice,\n\n Quot.sound\n\n]`)
    # and missing spaces after `:` and `,` (`depends on axioms:[propext,Classical.choice,Quot.sound]`)
    cases.append(Case(
        "NB16", "BAD",
        "Malformed non-Lean spacing: blank lines inside `[...]` and zero spaces in `depends on axioms:[propext,Classical.choice,Quot.sound]`",
        None, "nb16_blank_lines_and_missing_spaces.out",
        clean.replace(
            FIRST_LINE,
            "'DualScale.Niemeier.representationNumber_two_mul' depends on axioms:[\n\npropext,\n\nClassical.choice,Quot.sound\n\n]",
            1,
        ),
        None, None, False,
    ))

    # --- 6 NEW CLEAN VARIANTS (a sound checker MUST accept all 6: expect_pass=True) ---

    # NC01: Realistic build.log with harmless compiler warnings + standard-axiom entries from other files
    nc01_header = (
        "[19580/19590] Building Niemeier.LevelTwoTrace\n"
        "warning: ././Niemeier/LevelTwoTrace.lean:42:8: unused variable `h` [linter.unusedVariables]\n"
        "Niemeier/RealZeroIntervals.lean:19:4: warning: unused simp argument `Nat.add_comm`\n"
        "info: ././Niemeier/LevelTwoTrace.lean:100:0: 'DualScale.Niemeier.LevelTwo.aux_one' depends on axioms: [propext]\n"
        "info: ././Niemeier/LevelTwoTrace.lean:101:0: 'DualScale.Niemeier.LevelTwo.aux_rfl' does not depend on any axioms\n"
    )
    cases.append(Case(
        "NC01", "CLEAN",
        "Clean `build.log` with harmless compiler warnings and standard-axiom entries from other files",
        None, "nc01_clean_buildlog_with_warnings_and_other_files.log",
        nc01_header + as_build_log(clean),
        None, None, True,
    ))

    # NC02: Clean build.log where the workspace directory path contains a space
    cases.append(Case(
        "NC02", "CLEAN",
        "Clean `build.log` where the checkout path has a space (`/tmp/lean workspace/Niemeier/Audit.lean:line:0: info: ...`)",
        None, "nc02_clean_filepath_with_space.log",
        as_build_log(clean, file_path="/tmp/lean workspace/Niemeier/Audit.lean", use_info_before=False),
        None, None, True,
    ))

    # NC03: Names with internal primes, multiple trailing primes, and guillemets holding quotes/brackets/colons/spaces
    nc03_extra = (
        "'DualScale.Niemeier.mid'prime'thm'' depends on axioms: [propext, Quot.sound]\n"
        "'DualScale.Niemeier.«a 'quoted' [item]: v1.0»''' does not depend on any axioms\n"
        "'DualScale.Niemeier.single_choice' depends on axioms: [Classical.choice]\n"
    )
    cases.append(Case(
        "NC03", "CLEAN",
        "Valid Lean names with mid-identifier primes, triple trailing primes, and guillemets containing quotes/brackets/colons",
        None, "nc03_primes_and_guillemet_quotes.out",
        clean + nc03_extra,
        "nc03_primes_and_guillemet_quotes.ledger",
        ledger_raw + "\n# Extra valid entries\n" + nc03_extra,
        True,
    ))

    # NC04: Clean direct `lean` CLI prefix (`Niemeier/Audit.lean:<line>:0: info: `) on all entries including multi-line wrapped ones
    cases.append(Case(
        "NC04", "CLEAN",
        "Clean `lean` CLI diagnostic prefix (`Niemeier/Audit.lean:<line>:0: info: `) on all 169 entries",
        None, "nc04_direct_lean_info_prefix.log",
        as_build_log(clean, file_path="Niemeier/Audit.lean", use_info_before=False),
        None, None, True,
    ))

    # NC05: Valid Lean theorem whose guillemet-escaped identifier contains `"does not depend"`
    nc05_extra = f"'DualScale.Niemeier.«value does not depend on basis»' depends on axioms: {STD}\n"
    cases.append(Case(
        "NC05", "CLEAN",
        "Valid Lean guillemet theorem name `'DualScale.Niemeier.«value does not depend on basis»'` in both output and ledger",
        None, "nc05_guillemet_name_mentions_does_not_depend.out",
        clean + nc05_extra,
        "nc05_guillemet_name_mentions_does_not_depend.ledger",
        ledger_raw + "\n" + nc05_extra,
        True,
    ))

    # NC06: Clean build.log with harmless compiler warning whose prose says `"does not depend on"`
    cases.append(Case(
        "NC06", "CLEAN",
        "Clean `build.log` with a non-axiom compiler/linter warning saying `expression does not depend on variable 'x'`",
        None, "nc06_clean_warning_prose_does_not_depend.log",
        "warning: ././Niemeier/LevelTwoTrace.lean:55:4: expression does not depend on bound variable `x`\n"
        + as_build_log(clean),
        None, None, True,
    ))

    return cases


def main() -> int:
    INPUT_DIR.mkdir(parents=True, exist_ok=True)
    cases = build_cases()
    mismatches: list[str] = []

    print(f"Checker under test: {CHECKER}")
    print(f"Default ledger:     {LEDGER}")
    print(
        f"Total cases:        {len(cases)} "
        f"({sum(c.category == 'REAL' for c in cases)} REAL, "
        f"{sum(c.category == 'BAD' for c in cases)} BAD, "
        f"{sum(c.category == 'CLEAN' for c in cases)} CLEAN)"
    )
    print("=" * 105)

    for case in cases:
        if case.out_path_override is not None:
            out_path = case.out_path_override
        else:
            assert case.out_filename is not None and case.output_text is not None
            out_path = INPUT_DIR / case.out_filename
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

        lines = proc.stdout.strip().splitlines()
        first_line = lines[0] if lines else ""
        second_line = lines[1].strip() if len(lines) > 1 else ""
        print(f"[{case.case_id}] [{case.category}] [{verdict}] ({dt:.3f}s)")
        print(f"  Desc:      {case.description}")
        print(f"  Command:   {' '.join(cmd)}")
        print(f"  Expected:  {exp_str}")
        print(f"  Observed:  {obs_str}")
        print(f"  Line 1:    {first_line}")
        if second_line:
            print(f"  Detail 1:  {second_line}")
        for extra_line in lines[2:6]:
            print(f"             {extra_line.strip()}")
        if proc.stderr.strip():
            print(f"  Stderr:    {proc.stderr.strip()}")
        print("-" * 105)

    print(
        f"Summary: {len(cases) - len(mismatches)}/{len(cases)} matched sound expectation; "
        f"{len(mismatches)} mismatch(es)."
    )
    for m in mismatches:
        print(f"  MISMATCH: {m}")

    return 1 if mismatches else 0


if __name__ == "__main__":
    sys.exit(main())
