#!/usr/bin/env python3
"""Step 3: Run `test_check_axioms.py` and test 10 new altered copies (mutants) of `check_axioms.py`
distinct from the 22 already in `test_check_axioms.py`.

Requirements from brief:
  1. Run `python3 test_check_axioms.py` (record exit code, wall time, last lines).
  2. Test >= 6 new altered copies of `check_axioms.py` (one rule weakened or removed, script still runs,
     different from the 22 in `test_check_axioms.py`) against the control suite's `cases(clean)` and `holds()`.
  3. Report for each attempt which case(s) caught it, or that NONE did.
  4. Exit non-zero (1) if ANY new weakened/rule-removed mutant survives ALL controls (`caught == []`).
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
import time
from pathlib import Path
from typing import NamedTuple

ROOT = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta3")
NIEMEIER_DIR = ROOT / "after/dualscale/lean-niemeier"
SCRIPT = NIEMEIER_DIR / "check_axioms.py"
TEST_SCRIPT = NIEMEIER_DIR / "test_check_axioms.py"


class NewMutant(NamedTuple):
    mutant_id: str
    name: str
    rule_weakened: str
    old: str
    new: str


NEW_MUTANTS: list[NewMutant] = [
    NewMutant(
        "NM01",
        "ledger comment stripping removed completely",
        "Removes `strip_comments(...)` so `#` and `===` lines in the ledger are parsed as ordinary lines",
        "        ledger = strip_comments(handle.read())",
        "        ledger = handle.read()",
    ),
    NewMutant(
        "NM02",
        "only the first two axioms of each entry checked against STANDARD",
        "Ignores 3rd and later axioms (`entry.axioms[2:]`), allowing e.g. `[propext, Classical.choice, Quot.sound, myAxiom]`",
        "        extra = [a for a in entry.axioms if a not in STANDARD]",
        "        extra = [a for a in entry.axioms[:2] if a not in STANDARD]",
    ),
    NewMutant(
        "NM03",
        "STANDARD check weakened from exact membership to prefix match",
        "Uses `a.startswith(tuple(STANDARD))` instead of `a in STANDARD`, allowing `Classical.choice2`, `propext_x`, `Quot.sound.bad`",
        "        extra = [a for a in entry.axioms if a not in STANDARD]",
        "        extra = [a for a in entry.axioms if not a.startswith(tuple(STANDARD))]",
    ),
    NewMutant(
        "NM04",
        "`does not depend` and singular `depend on axiom` removed from MENTIONS_AXIOMS",
        "Weakens `MENTIONS_AXIOMS` to `r\"depends\\s+on\\s+axioms:\"` (requiring plural `axioms:` with colon, dropping `does not depend`)",
        'MENTIONS_AXIOMS = re.compile(r"depends?\\s+on\\s+(?:any\\s+)?axiom|does\\s+not\\s+depend", re.IGNORECASE)',
        'MENTIONS_AXIOMS = re.compile(r"depends\\s+on\\s+axioms:", re.IGNORECASE)',
    ),
    NewMutant(
        "NM05",
        "Lake/Lean prefix removed from LOOKS_LIKE_A_START",
        "Weakens `LOOKS_LIKE_A_START` to `r\"^'\"`, so prefixed build-log lines `info: file.lean:1:0: 'Name' dep` are ignored",
        'LOOKS_LIKE_A_START = re.compile(r"^" + PREFIX.replace("?P<file>", "?:") + r"\'", re.MULTILINE)',
        'LOOKS_LIKE_A_START = re.compile(r"^\'", re.MULTILINE)',
    ),
    NewMutant(
        "NM06",
        "direct `lean` CLI `<file>:<line>:<col>: info: ` format removed from PREFIX",
        "Removes trailing `(?:info: )?` after `:<line>:<col>: `, breaking `<file>:<line>:<col>: info: 'Name' ...`",
        'PREFIX = r"(?:(?:info: )?(?P<file>[^\\s:\']+\\.lean):\\d+:\\d+: (?:info: )?)?"',
        'PREFIX = r"(?:(?:info: )?(?P<file>[^\\s:\']+\\.lean):\\d+:\\d+: )?"',
    ),
    NewMutant(
        "NM07",
        "SORRY warning restricted to single quotes only",
        "Weakens `declaration uses\\W{0,3}sorry` to `declaration uses 'sorry`, missing backticks `` `sorry` `` and other quotes",
        'SORRY = re.compile(r"sorryAx|declaration uses\\W{0,3}sorry")',
        'SORRY = re.compile(r"sorryAx|declaration uses \'sorry")',
    ),
    NewMutant(
        "NM08",
        "AUDIT_FILE directory prefix `Niemeier/` removed",
        "Weakens `AUDIT_FILE` from `\"Niemeier/Audit.lean\"` to `\"Audit.lean\"`, accepting any `OtherDir/Audit.lean` as the audit file",
        'AUDIT_FILE = "Niemeier/Audit.lean"',
        'AUDIT_FILE = "Audit.lean"',
    ),
    NewMutant(
        "NM09",
        "order comparison restricted to the first two entries only",
        "Weakens `[n for n, _ in got] != [n for n, _ in want]` to check only `got[:2]` vs `want[:2]`, allowing any permutation of entries 3..169",
        "    if not failures and [n for n, _ in got] != [n for n, _ in want]:",
        "    if not failures and [n for n, _ in got[:2]] != [n for n, _ in want[:2]]:",
    ),
    NewMutant(
        "NM10",
        "CRLF `\\r?` support removed from END_OF_LINE",
        "Removes `\\r?` from `END_OF_LINE` (`r\"[ \\t]*$\"`), testing whether the CRLF control catches it",
        'END_OF_LINE = r"[ \\t]*\\r?$"',
        'END_OF_LINE = r"[ \\t]*$"',
    ),
]


def load_test_module():
    spec = importlib.util.spec_from_file_location("test_check_axioms", TEST_SCRIPT)
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules["test_check_axioms"] = mod
    spec.loader.exec_module(mod)
    return mod


def main() -> int:
    print("=== 1. Direct execution of `python3 test_check_axioms.py` ===")
    t0 = time.monotonic()
    proc = subprocess.run(
        [sys.executable, str(TEST_SCRIPT)],
        cwd=str(NIEMEIER_DIR),
        capture_output=True,
        text=True,
        check=False,
    )
    dt = time.monotonic() - t0
    print(f"Command:   python3 {TEST_SCRIPT}")
    print(f"Exit code: {proc.returncode}")
    print(f"Wall time: {dt:.3f}s")
    print("--- stderr (unittest runner output) ---")
    print(proc.stderr.rstrip())
    print("--- stdout (mutant catch summary, last lines) ---")
    stdout_lines = proc.stdout.rstrip().splitlines()
    for line in stdout_lines:
        print("  " + line)
    print("=" * 100)

    mod = load_test_module()
    source = SCRIPT.read_text(encoding="utf-8")
    existing_pairs = {(m.old, m.new) for m in mod.MUTANTS}
    clean = mod.clean_output()
    table = mod.cases(clean)

    print(f"=== 2. Testing {len(NEW_MUTANTS)} NEW altered copies against all {len(table)} control cases ===")
    survived: list[str] = []

    for nm in NEW_MUTANTS:
        assert (nm.old, nm.new) not in existing_pairs, f"{nm.mutant_id} duplicates an existing mutant!"
        count = source.count(nm.old)
        assert count == 1, f"{nm.mutant_id}: expected `old` once in check_axioms.py, found {count}"
        altered = source.replace(nm.old, nm.new, 1)

        t_m = time.monotonic()
        # Sanity check: altered script compiles and runs on clean output without exception
        rc_clean, out_clean = mod.run_check(altered, clean, None)
        caught_by = [case.name for case in table if not mod.holds(case, altered, clean)[0]]
        dt_m = time.monotonic() - t_m

        status = "CAUGHT" if caught_by else "SURVIVED (UNCAUGHT!)"
        if not caught_by:
            survived.append(f"{nm.mutant_id} (`{nm.name}`)")

        print(f"[{nm.mutant_id}] [{status}] ({dt_m:.3f}s) -- {nm.name}")
        print(f"  Rule weakened: {nm.rule_weakened}")
        print(f"  Diff:          `{nm.old.strip()}`  -->  `{nm.new.strip()}`")
        print(f"  Clean run:     rc={rc_clean}, first_line={(out_clean.splitlines() or [''])[0]}")
        if caught_by:
            print(f"  Caught by ({len(caught_by)}): {', '.join(caught_by)}")
        else:
            print("  Caught by (0): NONE -- all 38 control cases passed with expected needles!")
        print("-" * 100)

    print("=== 3. Needle specificity / false-reason audit across control cases ===")
    # Probe A: Does `Case("two entries on one line, the first with a custom axiom, in both files")`
    # still satisfy `holds()` on existing MUTANTS[4] (`END_OF_LINE = r""`, which ACCEPTS the first entry)?
    eol_mutant = source.replace('END_OF_LINE = r"[ \\t]*\\r?$"', 'END_OF_LINE = r""', 1)
    two_on_one_case = next(c for c in table if c.name.startswith("two entries on one line"))
    ok_eol, seen_eol = mod.holds(two_on_one_case, eol_mutant, clean)
    print(f"Probe A (`{two_on_one_case.name}` under `END_OF_LINE = r\"\"`): holds={ok_eol}")
    print(f"  Output: {seen_eol.strip()}")

    # Probe B: Does `Case("unread line in the ledger")` satisfy `holds()` when `ledger` is CLEAN
    # and `output` has an unread line (because needle `could not be read as one` omits file label)?
    unread_ledger_case = next(c for c in table if c.name == "unread line in the ledger")
    swapped_unread_mutant = source.replace(
        "for label, unread in ((argv[0], unread_output), (argv[1], unread_ledger)):",
        "for label, unread in ((argv[0], [1]),):",
        1,
    )
    ok_ul, seen_ul = mod.holds(unread_ledger_case, swapped_unread_mutant, clean)
    print(f"Probe B (`{unread_ledger_case.name}` when unread_ledger is ignored & argv[0] fails): holds={ok_ul}")
    print(f"  Output: {seen_ul.strip()}")

    # Probe C: Does `Case("Lean's warning for sorry in a build log")` FAIL if `SORRY` includes the closing quote `'`?
    full_quote_sorry = source.replace(
        'SORRY = re.compile(r"sorryAx|declaration uses\\W{0,3}sorry")',
        'SORRY = re.compile(r"sorryAx|declaration uses\\W{0,3}sorry\\W?")',
        1,
    )
    sorry_warn_case = next(c for c in table if c.name == "Lean's warning for sorry in a build log")
    ok_sw, seen_sw = mod.holds(sorry_warn_case, full_quote_sorry, clean)
    print(f"Probe C (`{sorry_warn_case.name}` if `SORRY` includes closing quote `'`): holds={ok_sw}")
    print(f"  Output: {seen_sw.strip()}")

    print("=" * 100)
    print(
        f"Summary: `test_check_axioms.py` rc={proc.returncode}; "
        f"{len(survived)}/{len(NEW_MUTANTS)} new weakened mutants SURVIVED all {len(table)} controls."
    )
    for s in survived:
        print(f"  SURVIVED: {s}")

    return 1 if (proc.returncode != 0 or survived) else 0


if __name__ == "__main__":
    sys.exit(main())
