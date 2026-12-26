#!/usr/bin/env python3
"""Where Lake writes what, for `lake lean Niemeier/Audit.lean`: the two streams of one real run.

`raw/lake_lean_audit_stdout.txt` and `raw/lake_lean_audit_stderr.txt` are the standard output and the
standard error of

    python3 lake_local.py lean Niemeier/Audit.lean > <stdout file> 2> <stderr file>

run by the producer on 2026-12-26 (Lean v4.36.0; `lake_local.py` starts `lake` with both streams
inherited). The workflow redirects the standard output only, and `check_axioms.py` refuses any line
that is not an entry: this script shows what each stream held in that run. It is one run on one
machine, with the toolchain that the workflow pins; the hosted runner was not observed.

Usage: lake_streams.py <check_axioms.py> <AXIOMS.txt>      Exit code 1 if the standard output is not
accepted by the checker, or if the standard error holds no message of Lake (nothing to show then).
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys
from pathlib import Path

RAW = Path(__file__).resolve().parent / "raw"


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    out, err = RAW / "lake_lean_audit_stdout.txt", RAW / "lake_lean_audit_stderr.txt"
    for path in (out, err):
        data = path.read_bytes()
        print(f"{path.name}: {len(data)} bytes, {data.count(b'\n')} lines, SHA-256 {hashlib.sha256(data).hexdigest()[:16]}")
    lines = err.read_text(encoding="utf-8").splitlines()
    jobs = sum(1 for l in lines if re.match(r"\S \[\d+/\d+\] ", l))
    warnings = sum(1 for l in lines if l.startswith("warning: "))
    infos = sum(1 for l in lines if l.startswith("info: ") and ("depends on axioms" in l or "does not depend on any axioms" in l))
    print(f"standard error: {jobs} job lines of Lake (`[n/m] Replayed ...`, `[n/m] Ran ...`), {warnings} lines that start with "
          f"`warning: `, {infos} `#print axioms` messages of other files with Lake's prefix `info: `")
    stdout_lines = out.read_text(encoding="utf-8").splitlines()
    foreign = sum(1 for l in stdout_lines if l.startswith(("warning: ", "info: ", "error: ")) or re.match(r"\S \[\d+/\d+\] ", l))
    print(f"standard output: {foreign} lines with a prefix or a job mark of Lake")
    done = subprocess.run([sys.executable, argv[0], str(out), argv[1]], capture_output=True, text=True, check=False)
    print(f"check_axioms.py on the standard output: rc={done.returncode} | {done.stdout.splitlines()[0]}")
    ok = done.returncode == 0 and jobs > 0 and foreign == 0
    print("RESULT: " + ("in this run Lake wrote its own messages and those of the other files to the standard error; the standard "
                        "output held the entries only" if ok else "NOT as expected"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
