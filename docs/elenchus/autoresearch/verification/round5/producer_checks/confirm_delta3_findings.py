#!/usr/bin/env python3
"""Producer's own check of the findings of the third look (the verifier's report: v2_agy_delta3).

Usage: confirm_delta3_findings.py <checker read by the verifier> <its controls> <corrected checker>
                                  <corrected controls> <ledger>

Part 1. Inputs written here (not the verifier's files), built from the ledger. Each is given to the
checker that the verifier read and to the corrected one. "bad" means that a sound checker must
refuse it; "clean build log" means an input that the verifier counted as clean and that the corrected
checker refuses on purpose, because it no longer reads build logs.
Part 2. Three altered copies of the checker that the verifier read (its NM02, NM03, NM09), run
through the table of cases that it read: the finding says that no case sees them.
Part 3. The corrected controls on the corrected checker.

Exit code 0 only if every finding is confirmed on the old pair and the corrected pair behaves as
this file expects.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

STD = "[propext, Classical.choice, Quot.sound]"
NONE = "does not depend on any axioms"
OTHER = "info: ././Niemeier/LevelTwoTrace.lean:680:0: "


def run(script: Path, output: str, ledger: str, folder: Path) -> int:
    (folder / "audit.out").write_bytes(output.encode("utf-8"))
    (folder / "AXIOMS.txt").write_bytes(ledger.encode("utf-8"))
    return subprocess.run([sys.executable, str(script), str(folder / "audit.out"), str(folder / "AXIOMS.txt")],
                          capture_output=True, text=True, check=False).returncode


def build_log(clean: str) -> str:
    return "\n".join(f"info: ././Niemeier/Audit.lean:{i + 1}:0: {line}" if line.startswith("'") else line
                     for i, line in enumerate(clean.splitlines())) + "\n"


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    old, old_tests, new, new_tests, ledger_path = (Path(a).resolve() for a in argv)
    ledger = ledger_path.read_text(encoding="utf-8")
    clean = "\n".join(l for l in ledger.splitlines() if not l.startswith(("#", "=== ", "built "))) + "\n"
    log = build_log(clean)
    first = next(l for l in clean.splitlines() if l.endswith(STD))
    name = first[: first.index(" depends on axioms")]
    last = clean.splitlines()[-1]
    # (what, kind, output, ledger, finding)
    inputs = [
        ("cut entry, custom axiom and another entry on one line, entry of another file in a build log", "bad",
         OTHER + "'Some.bad_cut' [myAxiom] 'Some.ok' depends on axioms: [propext]\n" + log, ledger, "1"),
        ("carriage return alone hiding a custom axiom, same place", "bad",
         OTHER + "'Some.hidden' [myAxiom]\r'Some.shown' depends on axioms: [propext]\n" + log, ledger, "1"),
        ("Lean's warning for sorry on two lines, in a build log", "bad",
         "warning: ././Niemeier/RealZeros.lean:12:8: declaration uses\n  'sorry'\n" + log, ledger, "2"),
        ("the same warning with colour codes around the word", "bad",
         "warning: ././Niemeier/RealZeros.lean:12:8: declaration uses '\x1b[33msorry\x1b[0m'\n" + log, ledger, "2"),
        ("line of the ledger that is not an entry (`unquoted_bad: [sorryAx]`)", "bad",
         clean, ledger + "DualScale.Niemeier.unquoted_bad: [sorryAx]\n", "2, 4"),
        ("empty line between the name and the words, first entry", "bad",
         clean.replace(name + " depends", name + "\n\ndepends", 1), ledger, "3"),
        ("entry of another file cut after its name, the words on the next line", "bad",
         OTHER + "'Other.cut_thm'\ndepends on axioms: [propext]\n" + log, ledger, "3"),
        ("list with empty lines and no space after colon and comma, first entry", "bad",
         clean.replace("depends on axioms: " + STD, "depends on axioms:[\n\npropext,\n\nClassical.choice,Quot.sound\n\n]", 1), ledger, "3"),
        ("last entry printed by `././FakeNiemeier/Audit.lean` in place of the audit file", "bad",
         build_log(clean).replace("././Niemeier/Audit.lean:%d:0: %s" % (len(clean.splitlines()), last),
                                  "././FakeNiemeier/Audit.lean:1:0: " + last), ledger, "3"),
        ("space before an entry with a custom axiom, zero-width space in the words", "bad",
         clean + " 'Some.sneaky' depends\u200b on axioms: [myAxiom]\n", ledger, "4"),
        ("name between guillemets that holds the words `does not depend`, in both files", "clean",
         clean + f"'Some.«value does not depend on basis»' {NONE}\n",
         ledger + f"'Some.«value does not depend on basis»' {NONE}\n", "4"),
        ("build log whose path holds a space", "clean build log",
         log.replace("././Niemeier/Audit.lean", "/tmp/lean workspace/Niemeier/Audit.lean"), ledger, "4"),
        ("build log with a warning that holds the words `does not depend`", "clean build log",
         "warning: ././Niemeier/Zeros.lean:3:4: expression does not depend on the bound variable\n" + log, ledger, "4"),
        ("unaltered output", "clean", clean, ledger, "(producer)"),
        ("unaltered output as `build_local.py` prints it", "clean",
         "=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 14s\n" + clean + "built 2/2\n", ledger, "(producer)"),
        ("unaltered output and ledger with CRLF line ends", "clean",
         clean.replace("\n", "\r\n"), ledger.replace("\n", "\r\n"), "(producer)"),
    ]
    as_expected = True
    print("input | kind | checker read by the verifier | corrected checker | finding")
    with tempfile.TemporaryDirectory() as folder:
        for what, kind, output, led, finding in inputs:
            before, after = run(old, output, led, Path(folder)), run(new, output, led, Path(folder))
            print(f"{what} | {kind} | rc={before} | rc={after} | {finding}")
            if finding != "(producer)":
                as_expected &= before == (1 if kind.startswith("clean") else 0)   # the finding: the old checker is wrong
            else:
                as_expected &= before == 0
            as_expected &= after == (0 if kind == "clean" else 1)
        # Part 2
        source = old.read_text(encoding="utf-8")
        for label, a, b in (
            ("only the first two axioms of an entry checked", "for a in entry.axioms if a not in STANDARD", "for a in entry.axioms[:2] if a not in STANDARD"),
            ("an axiom accepted when its name starts like a standard one", "if a not in STANDARD]", "if not a.startswith(tuple(STANDARD))]"),
            ("order compared on the first two entries only", "[n for n, _ in got] != [n for n, _ in want]", "[n for n, _ in got[:2]] != [n for n, _ in want[:2]]"),
        ):
            assert source.count(a) == 1, a
            work = Path(folder) / "altered"
            work.mkdir(exist_ok=True)
            (work / "check_axioms.py").write_text(source.replace(a, b), encoding="utf-8")
            (work / "test_check_axioms.py").write_text(old_tests.read_text(encoding="utf-8"), encoding="utf-8")
            (work / "AXIOMS.txt").write_text(ledger, encoding="utf-8")
            # Only the table of cases: the other control of that file compares the script with its own list of
            # altered copies, and fails as soon as the text of the script changes, whatever the cases see.
            done = subprocess.run([sys.executable, "-m", "unittest", "test_check_axioms.CheckAxiomsControls.test_every_case_gets_the_sound_verdict"],
                                  cwd=work, capture_output=True, text=True, check=False)
            verdict = [l for l in (done.stdout + done.stderr).splitlines() if l.startswith(("OK", "FAILED"))]
            print(f"cases read by the verifier, on its checker with `{label}`: rc={done.returncode} ({' '.join(verdict)}) | finding 5")
            as_expected &= done.returncode == 0   # the finding: the controls do not see the alteration
    # Part 3
    done = subprocess.run([sys.executable, str(new_tests)], cwd=new_tests.parent, capture_output=True, text=True, check=False)
    tail = [l for l in (done.stdout + done.stderr).splitlines() if l.startswith(("Ran ", "OK", "FAILED", "controls:"))]
    print(f"corrected controls on the corrected checker: rc={done.returncode} ({' | '.join(tail)})")
    as_expected &= done.returncode == 0
    print("RESULT: " + ("as expected" if as_expected else "NOT as expected"))
    return 0 if as_expected else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
