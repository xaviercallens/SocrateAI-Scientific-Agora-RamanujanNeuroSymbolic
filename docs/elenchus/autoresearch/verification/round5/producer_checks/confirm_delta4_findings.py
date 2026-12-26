#!/usr/bin/env python3
"""Producer's own check of the findings of the fourth look (the verifier's report: v2_agy_delta4).

Usage: confirm_delta4_findings.py <checker read by the verifier> <its controls> <current checker>
                                  <current controls> <ledger>

Part 1. Inputs written here (not the verifier's files), built from the ledger, given to the checker
that the verifier read and to the current one. "bad" means that the current rules refuse it; "bad
(ledger altered)" is the same with a line added to the ledger; "refused on purpose" is an input that
both versions refuse and that the report discusses.
Part 2. Four altered copies of the checker that the verifier read, of the kind of its WM02, WM05,
WM08 and WM10, run through the table of cases that it read: the finding says that no case sees them.
Part 3. The current controls on the current checker.

Exit code 0 only if every finding is confirmed on the version read and the current version behaves
as this file expects.
"""
from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

STD = "[propext, Classical.choice, Quot.sound]"
QUOTE = "'"


def run(script: Path, output: bytes, ledger: bytes, folder: Path) -> tuple[int, bool]:
    (folder / "audit.out").write_bytes(output)
    (folder / "AXIOMS.txt").write_bytes(ledger)
    done = subprocess.run([sys.executable, str(script), str(folder / "audit.out"), str(folder / "AXIOMS.txt")],
                          capture_output=True, text=True, check=False)
    return done.returncode, "Traceback" in done.stderr


def main(argv: list[str]) -> int:
    if len(argv) != 5:
        print(__doc__)
        return 2
    old, old_tests, new, new_tests, ledger_path = (Path(a).resolve() for a in argv)
    ledger = ledger_path.read_text(encoding="utf-8")
    clean = "\n".join(l for l in ledger.splitlines() if not l.startswith(("#", "=== ", "built "))) + "\n"
    as_built = "plan: 1 module(s), 1 job(s)\n=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 9s\n" + clean + "built 1/1\n"
    stale = ("plan: 2 module(s), 2 job(s)\n=== Niemeier.Bridge [Niemeier/Bridge.lean]: rc=0 7s\n" + clean.splitlines()[0] + "\n"
             "=== Niemeier.Audit [Niemeier/Audit.lean]: rc=0 9s\n" + clean + "built 2/2\n")
    # (what, kind, output, ledger, finding, exit code of the version read, exit code of the current version)
    inputs = [
        ("status lines with digits of another script and a second group of brackets", "bad",
         "=== sorryAx [a][b]: rc=0 \u0663s\n" + clean + "built \u0661/\u0661\n", ledger, "3", 0, 1),
        ("carriage return at the very end of the output, in place of the line feed", "bad", clean[:-1] + "\r", ledger, "3", 0, 1),
        ("output that is not valid UTF-8 (two bytes added)", "bad", clean.encode("utf-8") + b"\xff\xfe\n", ledger, "3", 1, 1),
        ("comment of the ledger with a carriage return, then an entry with sorryAx", "bad (ledger altered)",
         clean, ledger + "# note\r'Some.sneaky' depends on axioms: [sorryAx]\n", "4", 0, 1),
        ("line separator U+2028 inside a name between guillemets, in both files", "bad (ledger altered)",
         clean + "'Some.«a\u2028[myAxiom] b»' depends on axioms: [propext]\n",
         ledger + "'Some.«a\u2028[myAxiom] b»' depends on axioms: [propext]\n", "4", 0, 1),
        ("empty name between guillemets, in both files", "bad (ledger altered)",
         clean + f"'«»' depends on axioms: {STD}\n", ledger + f"'«»' depends on axioms: {STD}\n", "4", 0, 1),
        ("name made of two primes, in both files", "bad (ledger altered)",
         clean + f"{QUOTE * 4} depends on axioms: {STD}\n", ledger + f"{QUOTE * 4} depends on axioms: {STD}\n", "4", 0, 1),
        ("output of build_local.py when it also compiles one import", "refused on purpose", stale, ledger, "2", 1, 1),
        ("the ledger given as the output", "refused on purpose", ledger, ledger, "(step 2 of the report)", 1, 1),
        ("unaltered output", "clean", clean, ledger, "(producer)", 0, 0),
        ("output of build_local.py when the imports are built", "clean", as_built, ledger, "(producer)", 0, 0),
        ("unaltered output and ledger with CRLF line ends", "clean", clean.replace("\n", "\r\n"), ledger.replace("\n", "\r\n"), "(producer)", 0, 0),
    ]
    as_expected = True
    print("input | kind | checker read by the verifier | current checker | finding")
    with tempfile.TemporaryDirectory() as folder:
        for what, kind, output, led, finding, want_old, want_new in inputs:
            out_bytes = output if isinstance(output, bytes) else output.encode("utf-8")
            (before, trace_before), (after, trace_after) = (run(s, out_bytes, led.encode("utf-8"), Path(folder)) for s in (old, new))
            note = lambda trace: " with a Python traceback" if trace else ""
            print(f"{what} | {kind} | rc={before}{note(trace_before)} | rc={after}{note(trace_after)} | {finding}")
            as_expected &= (before, after) == (want_old, want_new) and not trace_after
            if "UTF-8" in what:
                as_expected &= trace_before   # the finding: the version read ends with a traceback
        # Part 2
        source = old.read_text(encoding="utf-8")
        for label, a, b in (
            ("an axiom accepted when its name ends like a standard one", "if a not in STANDARD]", "if not a.endswith(tuple(STANDARD))]"),
            ("any line that ends with a carriage return accepted", 'line in ("", "\\r")', '(line == "" or line.endswith("\\r"))'),
            ("order compared on the first two and the last two entries only", "[n for n, _ in got] != [n for n, _ in want]:",
             "[n for n, _ in got[:2] + got[-2:]] != [n for n, _ in want[:2] + want[-2:]]:"),
            ("indented comments accepted in the ledger", 'line.startswith("#")', 'line.lstrip(" ").startswith("#")'),
        ):
            assert source.count(a) == 1, a
            work = Path(folder) / "altered"
            work.mkdir(exist_ok=True)
            (work / "check_axioms.py").write_text(source.replace(a, b), encoding="utf-8")
            (work / "test_check_axioms.py").write_text(old_tests.read_text(encoding="utf-8"), encoding="utf-8")
            (work / "AXIOMS.txt").write_text(ledger, encoding="utf-8")
            # Only the table of cases: the control on the altered copies fails as soon as the text of the script changes.
            done = subprocess.run([sys.executable, "-m", "unittest",
                                   "test_check_axioms.CheckAxiomsControls.test_every_case_gets_the_expected_verdict_and_message"],
                                  cwd=work, capture_output=True, text=True, check=False)
            verdict = [l for l in (done.stdout + done.stderr).splitlines() if l.startswith(("OK", "FAILED"))]
            print(f"cases read by the verifier, on its checker with `{label}`: rc={done.returncode} ({' '.join(verdict)}) | finding 1")
            as_expected &= done.returncode == 0 and verdict == ["OK"]   # the finding: the cases do not see the alteration
    # Part 3
    done = subprocess.run([sys.executable, str(new_tests)], cwd=new_tests.parent, capture_output=True, text=True, check=False)
    tail = [l for l in (done.stdout + done.stderr).splitlines() if l.startswith(("Ran ", "OK", "FAILED", "controls:"))]
    print(f"current controls on the current checker: rc={done.returncode} ({' | '.join(tail)})")
    as_expected &= done.returncode == 0
    print("RESULT: " + ("as expected" if as_expected else "NOT as expected"))
    return 0 if as_expected else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
