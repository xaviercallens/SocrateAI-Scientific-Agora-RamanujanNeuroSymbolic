#!/usr/bin/env python3
"""Second look of the cross-family verifier: the producer's own confirmation of its findings on
`check_axioms.py`, and the same inputs on the corrected script.

The inputs are built here from the ledger; the verifier's input files are not used.
Usage: confirm_delta_findings.py <checker read by the verifier> <its controls> <corrected checker> <corrected controls> <ledger>
Exit code 1 unless (i) the script read by the verifier behaves as its report says (the bad inputs pass, its
two mutants survive the controls) and (ii) the corrected script rejects every bad input and accepts every
clean one, and its controls pass.

Since the third correction of the script (after the third look), a build log is refused whatever it
holds; the input "unaltered output as a build log" is therefore expected to be refused.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

STD = "[propext, Classical.choice, Quot.sound]"
NONE = "does not depend on any axioms"


def clean(ledger: Path) -> str:
    lines = ledger.read_text(encoding="utf-8").splitlines()
    return "\n".join(l for l in lines if not l.startswith("#") and not l.startswith("===")) + "\n"


def as_build_log(text: str) -> str:
    return "\n".join(f"info: ././Niemeier/Audit.lean:{i + 1}:0: {line}" if line.startswith("'") else line
                     for i, line in enumerate(text.splitlines())) + "\n"


def cases(base: str) -> list[tuple[str, str, bool, str]]:
    """(label, output, must pass, finding of the verifier that it confirms or '' if it is the producer's own)."""
    assert NONE in base and STD in base
    other = "info: ././Niemeier/LevelTwoTrace.lean:680:0: 'Other.helper' "
    return [
        ("empty list `[]` where the ledger says no axiom", base.replace(NONE, "depends on axioms: []", 1), False, "2"),
        ("empty list `[]` in an entry of another file (build log)", other + "depends on axioms: []\n" + as_build_log(base), False, "2"),
        ("blank slot `[propext, , Classical.choice, Quot.sound]`", base.replace(STD, "[propext, , Classical.choice, Quot.sound]", 1), False, "2"),
        ("entry cut after `depends on axioms` (no colon)", base + "'Some.cut_entry' depends on axioms\n", False, "3"),
        ("entry cut after `does not depend on any axiom`", base + "'Some.cut_entry' does not depend on any axiom\n", False, "3"),
        ("custom axiom after a closing bracket on the same line", base.replace(STD, STD + ", myAxiom]", 1), False, "1"),
        ("Lean's warning `declaration uses 'sorry'` in a build log",
         "warning: ././Niemeier/LevelTwoTrace.lean:12:8: declaration uses 'sorry'\n" + as_build_log(base), False, "5"),
        ("entry cut after the name (`'Some.cut_entry' dep`)", base + "'Some.cut_entry' dep\n", False, ""),
        ("text after `does not depend on any axioms` on the same line", base.replace(NONE, NONE + ", myAxiom", 1), False, ""),
        ("custom axiom in an entry of another file (build log), no `sorry` anywhere",
         other + "depends on axioms: [propext, myAxiom]\n" + as_build_log(base), False, ""),
        ("unaltered output", base, True, ""),
        # Accepted until the third correction; refused on purpose since: build logs are no longer read.
        ("unaltered output as a build log (no longer read)", as_build_log(base), False, ""),
        ("unaltered output and ledger with CRLF line ends", base.replace("\n", "\r\n"), True, ""),
    ]


def run(checker: Path, output: str, ledger_text: str) -> int:
    with tempfile.TemporaryDirectory() as folder:
        out, led = Path(folder) / "audit.out", Path(folder) / "AXIOMS.txt"
        out.write_bytes(output.encode("utf-8"))
        led.write_bytes(ledger_text.encode("utf-8"))
        return subprocess.run([sys.executable, str(checker), str(out), str(led)], capture_output=True, text=True, check=False).returncode


def controls_on_mutant(checker: Path, tests: Path, ledger: Path, edits: list[tuple[str, str]]) -> tuple[int, str]:
    """Run the controls against a copy of the checker with the given source replacements."""
    source = checker.read_text(encoding="utf-8")
    for old, new in edits:
        if old not in source:
            return -1, "the text to replace is not in the script"
        source = source.replace(old, new, 1)
    with tempfile.TemporaryDirectory() as folder:
        (Path(folder) / "check_axioms.py").write_text(source, encoding="utf-8")
        shutil.copy(tests, Path(folder) / "test_check_axioms.py")
        shutil.copy(ledger, Path(folder) / "AXIOMS.txt")
        done = subprocess.run([sys.executable, "test_check_axioms.py"], cwd=folder, capture_output=True, text=True, check=False)
        last = [l for l in (done.stdout + done.stderr).strip().splitlines() if l.strip()]
        return done.returncode, " | ".join(last[-3:])


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    old_checker, old_tests, new_checker, new_tests, ledger = (Path(a) for a in argv)
    base = clean(ledger)
    bad = 0
    print("input | must pass | script read by the verifier | corrected script | finding")
    for label, output, must_pass, finding in cases(base):
        ledger_text = ledger.read_text(encoding="utf-8")
        if "CRLF" in label:
            ledger_text = ledger_text.replace("\n", "\r\n")
        old_rc, new_rc = run(old_checker, output, ledger_text), run(new_checker, output, ledger_text)
        print(f"{label} | {'yes' if must_pass else 'no'} | rc={old_rc} | rc={new_rc} | {finding or '(producer)'}")
        if (new_rc == 0) != must_pass:
            bad += 1
            print("   ^ the corrected script is wrong on this input")
        if finding and old_rc != 0:
            bad += 1
            print("   ^ the finding is NOT confirmed: the script read by the verifier rejects this input")
    m1 = [("a not in STANDARD", 'a == "sorryAx"')]
    rc, tail = controls_on_mutant(old_checker, old_tests, ledger, m1)
    print(f"controls read by the verifier, on its script with every custom axiom allowed except sorryAx: rc={rc} ({tail}) | finding 4")
    bad += 0 if rc == 0 else 1
    rc, tail = controls_on_mutant(old_checker, old_tests, ledger, [("'(?P<name>[^\\n]+?)'", "'(?P<name>[^'\\n]+)'")])
    print(f"controls read by the verifier, on its script with primed names unread again: rc={rc} ({tail}) | finding 5 "
          f"(the report says the control `test_primed_name_with_sorry` alone still passes; here the whole file is run)")
    rc, tail = controls_on_mutant(new_checker, new_tests, ledger, [])
    print(f"corrected controls on the corrected script: rc={rc} ({tail})")
    bad += 0 if rc == 0 else 1
    print("RESULT:", "as expected" if not bad else f"{bad} deviation(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
