#!/usr/bin/env python3
"""Second reading of the output files of an evidence folder, for its `make_report.py`.

A run of `run_checks.py` writes one JSON line per step with a flag `as_expected`, and the raw files of each step
(`build_*_output.txt`, `audit_output.txt`, ...). A report that only trusted the flag would accept a line edited
by hand, a missing log or a log of another run. The functions below do not read the flag: they decide again,
from the other fields of the line and from the raw files, and return the list of what does not agree. They were
written after a reading of the three report scripts by a model of another family (27 December 2026), which showed
such cases on altered copies.

Nothing here runs Lean. `ledger_again` runs the checker of the package, `check_axioms.py`, on the saved output of
the audit file and on the ledger as they are now.
"""
from __future__ import annotations

import json
import pathlib
import re
import subprocess
import sys



def _lines(path: pathlib.Path) -> list[str]:
    return path.read_text(encoding="utf-8", errors="replace").splitlines()


def recheck_build(step: dict, log: pathlib.Path) -> list[str]:
    """A build step: exit code 0; the log, read again with the counting rule of the run scripts (a line counts
    when it contains the word, in any case), gives the counts recorded in the line, and none of them is a
    `sorry` or an error."""
    problems: list[str] = []
    name = step.get("step", "?")
    if step.get("rc") != 0:
        problems.append(f"{name}: exit code {step.get('rc')}")
    if not log.exists():
        return problems + [f"{name}: the log {log.name} is missing"]
    text = log.read_text(encoding="utf-8", errors="replace")
    lines = text.splitlines()
    sorry = sum(1 for l in lines if "sorry" in l.lower())
    error = sum(1 for l in lines if "error" in l.lower())
    for key, value in (("lines_with_sorry", sorry), ("lines_with_error", error), ("log_lines", text.count("\n"))):
        if key in step and step[key] != value:
            problems.append(f"{name}: {key} is {step[key]} in the line and {value} in {log.name}")
    if sorry:
        problems.append(f"{name}: {sorry} line(s) of {log.name} mention sorry")
    if error:
        problems.append(f"{name}: {error} line(s) of {log.name} mention an error")
    if step.get("entries_with_another_axiom", 0) != 0:
        problems.append(f"{name}: entries_with_another_axiom = {step['entries_with_another_axiom']}")
    if "success_line" in step and not ("Build completed successfully" in text and step["success_line"]):
        problems.append(f"{name}: no line 'Build completed successfully'")
    if "built_line" in step and not (step["built_line"] and step["built_line"] in text
                                     and "FAILED" not in step["built_line"]):
        problems.append(f"{name}: the line 'built ...' is missing or reports a failure")
    return problems


def recheck_replay(step: dict, log: pathlib.Path) -> list[str]:
    name = step.get("step", "?")
    problems = [] if step.get("rc") == 0 else [f"{name}: exit code {step.get('rc')}"]
    if not log.exists():
        problems.append(f"{name}: the log {log.name} is missing")
    else:
        bad = [l for l in _lines(log) if "error" in l.lower() or re.search(r"rc=[1-9]", l)
               or "uncaught exception" in l.lower()]
        if bad:
            problems.append(f"{name}: {len(bad)} line(s) of {log.name} report a failure")
    return problems


def ledger_again(checker: pathlib.Path, printed: pathlib.Path, ledger: pathlib.Path) -> tuple[int, str]:
    """Run check_axioms.py on the saved output of the audit file and the ledger as it is now."""
    if not printed.exists():
        return 2, f"{printed.name} is missing"
    run = subprocess.run([sys.executable, "-I", str(checker), str(printed), str(ledger)], capture_output=True,
                         text=True, check=False)
    text = (run.stdout + run.stderr).strip().splitlines()
    return run.returncode, (text[-1] if text else "")


def recheck_steps(steps: list[dict], out: pathlib.Path, build_log: dict[str, pathlib.Path] | None = None) -> list[str]:
    """Decide every step again from its fields and its raw file; the flag `as_expected` is not read.

    `build_log` maps a build step to its log when the name is not `<step>_output.txt`.
    """
    problems: list[str] = []
    build_log = build_log or {}
    for s in steps:
        name = s.get("step", "?")
        if name.startswith("build_"):
            problems += recheck_build(s, build_log.get(name, out / f"{name}_output.txt"))
        elif name.startswith("replay_"):
            problems += recheck_replay(s, out / f"{name}_output.txt")
        elif name == "exact":
            if s.get("rc") != 0 or s.get("not_as_expected") != 0:
                problems.append(f"exact: exit code {s.get('rc')}, not as expected {s.get('not_as_expected')}")
        elif name == "audit_check":
            if s.get("rc") != 0:
                problems.append(f"audit_check: exit code {s.get('rc')}")
        elif name == "audit_lean":
            if s.get("rc") != 0 or s.get("entries") != s.get("names_in_the_audit_file") \
                    or not s.get("same_names_same_order") or s.get("entries_with_another_axiom") != 0:
                problems.append("audit_lean: the fields of the line do not say a clean audit")
            if not (out / "audit_output.txt").exists():
                problems.append("audit_lean: audit_output.txt is missing")
        elif name == "ledger":
            if s.get("rc") != 0 or not str(s.get("last_line", "")).startswith("PASS"):
                problems.append("ledger: exit code or last line is not a pass")
        elif name.startswith("ledger_control_"):
            if s.get("rc") == 0:
                problems.append(f"{name}: the altered copy was accepted")
        elif name in ("sources", "sources_unchanged", "inputs", "controls_of_the_checker", "static_audit",
                      "audit_check", "audit_main", "audit_thread", "ledger_main", "ledger_thread", "lake_build"):
            if s.get("rc") != 0:
                problems.append(f"{name}: exit code {s.get('rc')}")
    return problems


def exact_agrees(step: dict, rows: list[dict]) -> list[str]:
    """The exact-arithmetic file read here has the counts that the run recorded for it when it ran the script.
    A line is a control when its `kind` is `control` or, in files without `kind`, when its name starts with
    `control_` or `mutant_` (the rule of thread_exact.py)."""
    body = [r for r in rows if not r.get("summary")]
    def is_control(r: dict) -> bool:
        if "kind" in r:
            return r["kind"] == "control"
        return str(r.get("check", "")).startswith(("control_", "mutant_"))
    controls = sum(1 for r in body if is_control(r))
    checks = len(body) - controls
    problems = []
    for key, value in (("rows", len(body)), ("checks", checks), ("controls", controls)):
        if step.get(key) != value:
            problems.append(f"exact: the run recorded {key} = {step.get(key)}, the file read here has {value}")
    if any(not r.get("as_expected") for r in body):
        problems.append("exact: a line of the file is not as expected")
    return problems


def recheck_mutants(rows: list[dict]) -> list[str]:
    """A changed copy must be refused with its first error in the declaration written beforehand; an unchanged
    copy must be accepted. Decided from `rc`, `errors` and the declarations, not from the flag."""
    problems = []
    for m in rows:
        if m.get("expected") == "fail":
            if m.get("rc") == 0 or not m.get("errors"):
                problems.append(f"mutant {m.get('id')}: accepted by Lean")
            elif m.get("first_error_declaration") != m.get("expected_declaration"):
                problems.append(f"mutant {m.get('id')}: first error in {m.get('first_error_declaration')}, "
                                f"expected in {m.get('expected_declaration')}")
        elif m.get("expected") == "ok":
            if m.get("rc") != 0 or m.get("errors"):
                problems.append(f"mutant {m.get('id')}: the unchanged copy was refused")
        else:
            problems.append(f"mutant {m.get('id')}: no expected outcome")
    return problems


def contiguous_blocks_in_sources(readme: str, sources: list[str]) -> list[str]:
    """Each ```lean block of a README must be a contiguous run of lines of one source (spaces at the ends of the
    lines ignored)."""
    problems = []
    srcs = ["\n".join(l.rstrip() for l in s.splitlines()) for s in sources]
    for block in re.findall(r"```lean\n(.*?)```", readme, re.S):
        text = "\n".join(l.rstrip() for l in block.rstrip("\n").splitlines())
        if not any(text in s for s in srcs):
            problems.append("a block of Lean quoted in the README is not a contiguous part of a source: "
                            + block.strip().splitlines()[0][:80])
    return problems


if __name__ == "__main__":
    print(json.dumps({"module": "evidence_check", "functions": [n for n in dir() if not n.startswith("_")]}))
