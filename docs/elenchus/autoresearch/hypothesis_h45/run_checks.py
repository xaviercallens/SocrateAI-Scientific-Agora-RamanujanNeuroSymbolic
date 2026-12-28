#!/usr/bin/env python3
"""Run the checks of the Lean file H45Complete.lean (hypothesis H45 of the register) with `lake`, and write one
line per step.

    python3 run_checks.py --root <repository root> --out <folder> [--write-ledger]

Steps
  sources             the sha256 of the Lean file when the run starts (make_report.py compares it with the file
                      it reads), and sources_unchanged at the end of the run.
  exact               `python3 -I h45_exact.py`: exact integer arithmetic on the three series; its lines go to
                      h45_exact_output.jsonl in the output folder.
  build_<module>      `lake build` of the module. The log must hold no "sorry" and no error, no warning on a
                      line that names the file of the module, end with Lake's success line, and every
                      `#print axioms` entry in it must name axioms among propext, Classical.choice, Quot.sound.
                      The module imports H45.lean, a file that was in the repository before this work: the
                      warnings that Lake prints again for that file are counted apart and do not fail the step.
  audit_check         `h45_complete_audit.py --check`: the audit file lists the theorems of the source.
  audit_lean          `lake lean` on the audit file; standard output kept apart from standard error.
  ledger              `check_axioms.py`: what Lean printed against the ledger H45_COMPLETE_AXIOMS.txt.
  ledger_control_*    the same comparison on altered copies; each must be refused.
  replay_<module>     `lake env leanchecker -v`: the kernel replays the declarations of the module.

`--write-ledger` writes the ledger from what Lean printed, before the comparison. It is for the first run: after
that the ledger is a file of the repository and the comparison is the check.
The variable LEAN_WRAP (a command prefix, for instance a lock and a set of cores) is put in front of `lake`.
Exit code 0 only if every step is as expected.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys
import time

NS = "DualScale.Elenchus.Autoresearch"
DIR = "DualScale/Elenchus/Autoresearch"
MODULES = ["H45Complete"]
DEPENDENCIES = ["H45"]  # Lean files of this repository that the modules import, hashed with them
AUDIT = "H45CompleteAudit"
LEDGER = "H45_COMPLETE_AXIOMS.txt"
AUDIT_SCRIPT = "h45_complete_audit.py"
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
ENTRY = re.compile(r"'([^'\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)")


def entries(text: str) -> list[tuple[str, frozenset[str]]]:
    """Name and axioms of every `#print axioms` entry of a text, in order."""
    return [(m.group(1), frozenset(a.strip() for a in (m.group(2) or "").split(",") if a.strip()))
            for m in ENTRY.finditer(text)]


def call(cmd: list[str], cwd: pathlib.Path, out: pathlib.Path, err: pathlib.Path | None = None) -> tuple[int, float]:
    t0 = time.time()
    with open(out, "w", encoding="utf-8") as so:
        if err is None:
            rc = subprocess.run(cmd, cwd=cwd, stdout=so, stderr=subprocess.STDOUT).returncode
        else:
            with open(err, "w", encoding="utf-8") as se:
                rc = subprocess.run(cmd, cwd=cwd, stdout=so, stderr=se).returncode
    return rc, round(time.time() - t0, 1)


def split_entries(text: str) -> list[str]:
    """The entries of an output of `#print axioms`, each with its line breaks."""
    return [part for part in re.split(r"(?m)^(?=')", text) if part.strip()]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--write-ledger", action="store_true")
    a = ap.parse_args()
    root = pathlib.Path(a.root).resolve()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    package = root / "dualscale" / "lean"
    wrap = shlex.split(os.environ.get("LEAN_WRAP", ""))
    checker = root / "dualscale" / "lean-niemeier" / "check_axioms.py"
    ledger = package / DIR / LEDGER
    rows: list[dict] = []

    def record(step: str, command: str, rc: int, seconds: float, ok: bool, **facts) -> None:
        row = {"step": step, "command": command, "rc": rc, "seconds": seconds, **facts, "as_expected": ok}
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)

    def hashes() -> dict[str, str]:
        return {m: hashlib.sha256((package / DIR / f"{m}.lean").read_bytes()).hexdigest()
                for m in MODULES + DEPENDENCIES}

    at_start = hashes()
    record("sources", "-", 0, 0.0, True, sha256=at_start)

    exact = pathlib.Path(__file__).resolve().parent / "h45_exact.py"
    lines_file = out / "h45_exact_output.jsonl"
    rc, seconds = call([sys.executable, "-I", str(exact)], root, lines_file, out / "h45_exact_stderr_output.txt")
    summary = {}
    for line in lines_file.read_text(encoding="utf-8").splitlines():
        if line.strip():
            item = json.loads(line)
            if item.get("summary"):
                summary = item
    record("exact", "python3 -I h45_exact.py", rc, seconds,
           rc == 0 and summary.get("not_as_expected") == 0 and summary.get("rows", 0) > 0,
           rows=summary.get("rows"), checks=summary.get("checks"), controls=summary.get("controls"),
           not_as_expected=summary.get("not_as_expected"),
           script_sha256=hashlib.sha256(exact.read_bytes()).hexdigest())

    for module in MODULES:
        log = out / f"build_{module}_output.txt"
        rc, seconds = call(wrap + ["lake", "build", f"{NS}.{module}"], package, log)
        text = log.read_text(encoding="utf-8")
        found = entries(text)
        facts = {
            "log_lines": text.count("\n"),
            "lines_with_sorry": sum(1 for line in text.splitlines() if "sorry" in line.lower()),
            "lines_with_warning": sum(1 for line in text.splitlines()
                                      if "warning" in line.lower() and f"{module}.lean" in line),
            "lines_with_warning_for_another_file": sum(1 for line in text.splitlines()
                                                       if "warning" in line.lower() and f"{module}.lean" not in line),
            "lines_with_error": sum(1 for line in text.splitlines() if "error" in line.lower()),
            "axiom_entries": len(found),
            "entries_with_another_axiom": sum(1 for _, ax in found if not ax <= STANDARD),
            "success_line": "Build completed successfully" in text,
        }
        ok = (rc == 0 and facts["lines_with_sorry"] == 0 and facts["lines_with_warning"] == 0
              and facts["lines_with_error"] == 0 and facts["entries_with_another_axiom"] == 0
              and facts["axiom_entries"] > 0 and facts["success_line"])
        record(f"build_{module}", f"lake build {NS}.{module}", rc, seconds, ok, **facts)

    log = out / "audit_check_output.txt"
    rc, seconds = call([sys.executable, str(root / "dualscale" / "ci" / AUDIT_SCRIPT), "--check"], root, log)
    record("audit_check", f"python3 dualscale/ci/{AUDIT_SCRIPT} --check", rc, seconds, rc == 0,
           message=log.read_text(encoding="utf-8").strip())

    printed = out / "audit_output.txt"
    rc, seconds = call(wrap + ["lake", "lean", f"{DIR}/{AUDIT}.lean"], package, printed,
                       out / "audit_stderr_output.txt")
    text = printed.read_text(encoding="utf-8")
    found = entries(text)
    audit_names = re.findall(r"(?m)^#print axioms (\S+)$", (package / DIR / f"{AUDIT}.lean").read_text(encoding="utf-8"))
    facts = {"entries": len(found), "names_in_the_audit_file": len(audit_names),
             "same_names_same_order": [n for n, _ in found] == audit_names,
             "entries_with_another_axiom": sum(1 for _, ax in found if not ax <= STANDARD),
             "entries_with_no_axiom": sum(1 for _, ax in found if not ax)}
    record("audit_lean", f"lake lean {DIR}/{AUDIT}.lean", rc, seconds,
           rc == 0 and facts["same_names_same_order"] and facts["entries_with_another_axiom"] == 0 and len(found) > 0,
           **facts)

    if a.write_ledger:
        toolchain = (package / "lean-toolchain").read_text(encoding="utf-8").strip().split(":")[-1]
        today = datetime.date.today()
        header = [
            f"# Axioms of the {len(found)} theorems and lemmas of H45Complete.lean",
            "# (hypothesis H45 of the register: the coefficients of the three seventh order mock theta functions).",
            f"# Standard output of `lake lean {DIR}/{AUDIT}.lean` (Lean {toolchain}), "
            f"{today.day} {today.strftime('%B %Y')}.",
            "# Compared with what Lean prints by ../../../../lean-niemeier/check_axioms.py.",
            "# Lines that start with '#' are comments; every other line is part of an entry, exactly as Lean prints it.",
        ]
        ledger.write_text("\n".join(header) + "\n" + text, encoding="utf-8")

    def compare(step: str, output: pathlib.Path, against: pathlib.Path, expect_ok: bool, what: str) -> None:
        log = out / f"{step}_output.txt"
        rc, seconds = call([sys.executable, str(checker), str(output), str(against)], root, log)
        lines = log.read_text(encoding="utf-8").strip().splitlines()
        record(step, "python3 dualscale/lean-niemeier/check_axioms.py <output> <ledger>", rc, seconds,
               (rc == 0) == expect_ok, altered=what, last_line=lines[-1][:200] if lines else "")

    compare("ledger", printed, ledger, True, "nothing")
    parts = split_entries(text)
    ledger_text = ledger.read_text(encoding="utf-8") if ledger.is_file() else ""
    comments = "".join(line + "\n" for line in ledger_text.splitlines() if line.startswith("#"))
    ledger_parts = split_entries("".join(line + "\n" for line in ledger_text.splitlines() if not line.startswith("#")))
    if len(parts) >= 2 and len(ledger_parts) >= 2:
        work = out / "ledger_controls"
        work.mkdir(exist_ok=True)
        (work / "missing_entry_output.txt").write_text("".join(parts[1:]), encoding="utf-8")
        compare("ledger_control_missing_entry", work / "missing_entry_output.txt", ledger, False,
                "the first entry is removed from what Lean printed")
        poisoned = parts[0].replace("[propext", "[sorryAx, propext", 1)
        poisoned_ok = poisoned != parts[0]
        (work / "sorry_axiom_output.txt").write_text(poisoned + "".join(parts[1:]), encoding="utf-8")
        (work / "sorry_axiom_ledger.txt").write_text(comments + poisoned + "".join(ledger_parts[1:]), encoding="utf-8")
        compare("ledger_control_sorry_axiom", work / "sorry_axiom_output.txt", work / "sorry_axiom_ledger.txt",
                False, "sorryAx is added to the first entry, in what Lean printed and in the ledger alike"
                + ("" if poisoned_ok else " (THE ALTERATION DID NOT APPLY)"))
        if not poisoned_ok:
            rows[-1]["as_expected"] = False
        (work / "swapped_order_ledger.txt").write_text(
            comments + ledger_parts[1] + ledger_parts[0] + "".join(ledger_parts[2:]), encoding="utf-8")
        compare("ledger_control_swapped_order", printed, work / "swapped_order_ledger.txt", False,
                "the first two entries of the ledger are exchanged")
    else:
        record("ledger_controls", "-", 1, 0.0, False, altered="fewer than two entries: no control was possible")

    for module in MODULES:
        log = out / f"replay_{module}_output.txt"
        rc, seconds = call(wrap + ["lake", "env", "leanchecker", "-v", f"{NS}.{module}"], package, log)
        record(f"replay_{module}", f"lake env leanchecker -v {NS}.{module}", rc, seconds, rc == 0,
               log_lines=log.read_text(encoding="utf-8").count("\n"))

    record("sources_unchanged", "-", 0, 0.0, hashes() == at_start)

    with open(out / "lake_steps.jsonl", "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    bad = sum(1 for row in rows if not row["as_expected"])
    print(f"steps: {len(rows)} run, {bad} not as expected", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
