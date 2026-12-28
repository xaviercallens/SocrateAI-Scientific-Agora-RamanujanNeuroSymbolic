#!/usr/bin/env python3
"""Run the checks of the thread "from the tau function to the designs of the Niemeier lattices" in the package
`dualscale/lean-niemeier` (Lean v4.36.0, TauCeti), and write one line per step.

    NIEMEIER_OUT=<folder for compiled files> python3 run_checks.py --root <repository root> --out <folder>
                                                                   [--write-ledger]

The Lean steps use `dualscale/lean-niemeier/build_local.py` (see the README of that package): `lean` is called on
each module inside a sandbox with no network, against a TauCeti checkout that is already built. It is not
`lake build`: the route of the workflow `lean-niemeier` is not run here.

Steps
  sources             the sha256 of the Lean files of the chain when the run starts (make_report.py compares them
                      with the files it reads), and sources_unchanged at the end of the run.
  exact               `python3 -I thread_exact.py`: exact integer arithmetic; its lines go to
                      thread_exact_output.jsonl in the output folder.
  build_<n>_<module>  `build_local.py <module>` for each module of the chain, in an order in which each one only
                      imports modules built before it: ten files of `../lean` (the tau function, the congruence
                      modulo 691) and one repaired copy, seven files of the package (Bridge, Rootful, ...,
                      RootSystems), SphericalDesign of `../lean`, and the two files written for the thread. A
                      module named on the command line is compiled again whatever its date. Every module that the
                      step compiles must end with rc=0, the last one must be the module named, the line `built`
                      must not say FAILED, and the log must hold no "sorry" and no "error"; for the two files of
                      the thread it must hold no warning either. The modules that each step compiled are written
                      in its line (make_report.py checks that the chain was compiled, each module once).
  audit_check         `root_design_audit.py --check`: the audit file lists the theorems of the two sources.
  audit_lean          `build_local.py Niemeier.RootDesignAudit`; its standard output is what Lean prints.
  ledger              `check_axioms.py`: what Lean printed against the ledger ROOT_DESIGN_AXIOMS.txt.
  ledger_control_*    the same comparison on altered copies; each must be refused.
  replay_<module>     `build_local.py --replay <module>` (`leanchecker -v`): the kernel replays the declarations of
                      the module, for SphericalDesign and for the two files of the thread.

`--write-ledger` writes the ledger from what Lean printed, before the comparison. It is for the first run: after
that the ledger is a file of the repository and the comparison is the check.
The variable LEAN_WRAP (a command prefix, for instance a lock and a set of cores) is put in front of each call of
`build_local.py`. Exit code 0 only if every step is as expected.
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

DS = "DualScale.Elenchus"
CHAIN = [
    f"{DS}.LostNotebook.RogersRamanujan", f"{DS}.Autoresearch.JacobiCube", f"{DS}.LostNotebook.PartitionMod5",
    f"{DS}.Autoresearch.H06", f"{DS}.Autoresearch.RamanujanCongruences", f"{DS}.Autoresearch.TauCongruences",
    f"{DS}.Autoresearch.Tau691", f"{DS}.Autoresearch.Tau691Unconditional", f"{DS}.Autoresearch.Tau691Corollaries",
    f"{DS}.Autoresearch.TauDerivative",
    "Niemeier.Bridge", "Niemeier.Rootful", "Niemeier.Ramanujan", "Niemeier.Shells", "Niemeier.Frustrated",
    "Niemeier.Complete", "Niemeier.RootSystems",
    f"{DS}.Autoresearch.SphericalDesign",
    "Niemeier.RootDesign", "Niemeier.RootDesignSpherical",
]
OWN = ["Niemeier.RootDesign", "Niemeier.RootDesignSpherical"]
REPLAY = [f"{DS}.Autoresearch.SphericalDesign"] + OWN
AUDIT = "Niemeier.RootDesignAudit"
LEDGER = "ROOT_DESIGN_AXIOMS.txt"
AUDIT_SCRIPT = "root_design_audit.py"
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
ENTRY = re.compile(r"'([^'\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)")
STATUS = re.compile(r"(?m)^=== (\S+) \[[^\]]*\]: rc=(-?\d+) (\d+)s$")
BUILT = re.compile(r"(?m)^built (\d+)/(\d+)( FAILED)?$")


def entries(text: str) -> list[tuple[str, frozenset[str]]]:
    """Name and axioms of every `#print axioms` entry of a text, in order."""
    return [(m.group(1), frozenset(a.strip() for a in (m.group(2) or "").split(",") if a.strip()))
            for m in ENTRY.finditer(text)]


def call(cmd: list[str], cwd: pathlib.Path, out: pathlib.Path, env: dict[str, str],
         err: pathlib.Path | None = None) -> tuple[int, float]:
    t0 = time.time()
    with open(out, "w", encoding="utf-8") as so:
        if err is None:
            rc = subprocess.run(cmd, cwd=cwd, stdout=so, stderr=subprocess.STDOUT, env=env).returncode
        else:
            with open(err, "w", encoding="utf-8") as se:
                rc = subprocess.run(cmd, cwd=cwd, stdout=so, stderr=se, env=env).returncode
    return rc, round(time.time() - t0, 1)


def split_entries(text: str) -> list[str]:
    """The entries of an output of `#print axioms`, each with its line breaks."""
    return [part for part in re.split(r"(?m)^(?=')", text) if part.strip()]


def source_of(root: pathlib.Path, module: str) -> pathlib.Path:
    rel = module.replace(".", "/") + ".lean"
    for base in ("dualscale/lean-niemeier/compat", "dualscale/lean-niemeier", "dualscale/lean"):
        if (root / base / rel).is_file():
            return root / base / rel
    raise SystemExit(f"no source for {module}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--write-ledger", action="store_true")
    a = ap.parse_args()
    root = pathlib.Path(a.root).resolve()
    out = pathlib.Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    package = root / "dualscale" / "lean-niemeier"
    if not os.environ.get("NIEMEIER_OUT"):
        raise SystemExit("set NIEMEIER_OUT to the folder of the compiled files")
    env = dict(os.environ)
    wrap = shlex.split(os.environ.get("LEAN_WRAP", ""))
    build = wrap + [sys.executable, str(package / "build_local.py")]
    checker = package / "check_axioms.py"
    ledger = package / LEDGER
    rows: list[dict] = []

    def record(step: str, command: str, rc: int, seconds: float, ok: bool, **facts) -> None:
        row = {"step": step, "command": command, "rc": rc, "seconds": seconds, **facts, "as_expected": ok}
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)

    def hashes() -> dict[str, str]:
        return {m: hashlib.sha256(source_of(root, m).read_bytes()).hexdigest() for m in CHAIN}

    at_start = hashes()
    record("sources", "-", 0, 0.0, True, sha256=at_start,
           files={m: str(source_of(root, m).relative_to(root)) for m in CHAIN})

    exact = pathlib.Path(__file__).resolve().parent / "thread_exact.py"
    lines_file = out / "thread_exact_output.jsonl"
    rc, seconds = call([sys.executable, "-I", str(exact)], root, lines_file, env,
                       out / "thread_exact_stderr_output.txt")
    summary = {}
    for line in lines_file.read_text(encoding="utf-8").splitlines():
        if line.strip():
            item = json.loads(line)
            if item.get("summary"):
                summary = item
    record("exact", "python3 -I thread_exact.py", rc, seconds,
           rc == 0 and summary.get("not_as_expected") == 0 and summary.get("rows", 0) > 0,
           rows=summary.get("rows"), checks=summary.get("checks"), controls=summary.get("controls"),
           not_as_expected=summary.get("not_as_expected"),
           script_sha256=hashlib.sha256(exact.read_bytes()).hexdigest())

    for number, module in enumerate(CHAIN, 1):
        log = out / f"build_{number:02d}_{module.split('.')[-1]}_output.txt"
        rc, seconds = call(build + [module], package, log, env)
        text = log.read_text(encoding="utf-8")
        status = [(m.group(1), int(m.group(2)), int(m.group(3))) for m in STATUS.finditer(text)]
        built = BUILT.search(text)
        found = entries(text)
        facts = {
            "modules_compiled": [s[0] for s in status],
            "lean_seconds": {s[0]: s[2] for s in status},
            "built_line": built.group(0) if built else None,
            "log_lines": text.count("\n"),
            "lines_with_sorry": sum(1 for line in text.splitlines() if "sorry" in line.lower()),
            "lines_with_warning": sum(1 for line in text.splitlines() if "warning" in line.lower()),
            "lines_with_error": sum(1 for line in text.splitlines() if "error" in line.lower()),
            "axiom_entries": len(found),
            "entries_with_another_axiom": sum(1 for _, ax in found if not ax <= STANDARD),
        }
        ok = (rc == 0 and bool(status) and status[-1][0] == module and all(s[1] == 0 for s in status)
              and built is not None and built.group(3) is None and built.group(1) == built.group(2)
              and facts["lines_with_sorry"] == 0 and facts["lines_with_error"] == 0
              and facts["entries_with_another_axiom"] == 0
              and (module not in OWN or facts["lines_with_warning"] == 0))
        record(f"build_{number:02d}_{module.split('.')[-1]}", f"build_local.py {module}", rc, seconds, ok, **facts)

    log = out / "audit_check_output.txt"
    rc, seconds = call([sys.executable, str(root / "dualscale" / "ci" / AUDIT_SCRIPT), "--check"], root, log, env)
    record("audit_check", f"python3 dualscale/ci/{AUDIT_SCRIPT} --check", rc, seconds, rc == 0,
           message=log.read_text(encoding="utf-8").strip())

    printed = out / "audit_output.txt"
    rc, seconds = call(build + [AUDIT], package, printed, env, out / "audit_stderr_output.txt")
    text = printed.read_text(encoding="utf-8")
    found = entries(text)
    audit_file = package / (AUDIT.replace(".", "/") + ".lean")
    audit_names = re.findall(r"(?m)^#print axioms (\S+)$", audit_file.read_text(encoding="utf-8"))
    status = [(m.group(1), int(m.group(2))) for m in STATUS.finditer(text)]
    facts = {"entries": len(found), "names_in_the_audit_file": len(audit_names),
             "same_names_same_order": [n for n, _ in found] == audit_names,
             "entries_with_another_axiom": sum(1 for _, ax in found if not ax <= STANDARD),
             "entries_with_no_axiom": sum(1 for _, ax in found if not ax),
             "modules_compiled": [s[0] for s in status],
             "stderr_bytes": (out / "audit_stderr_output.txt").stat().st_size}
    record("audit_lean", f"build_local.py {AUDIT}", rc, seconds,
           rc == 0 and facts["same_names_same_order"] and facts["entries_with_another_axiom"] == 0
           and len(found) > 0 and facts["modules_compiled"] == [AUDIT], **facts)

    if a.write_ledger:
        toolchain = (package / "lean-toolchain").read_text(encoding="utf-8").strip().split(":")[-1]
        today = datetime.date.today()
        header = [
            f"# Axioms of the {len(found)} theorems and lemmas of Niemeier/RootDesign.lean and",
            "# Niemeier/RootDesignSpherical.lean (the thread from the tau function to the designs of the Niemeier",
            "# lattices: docs/elenchus/autoresearch/thread_tau_designs/README.md).",
            f"# Standard output of `NIEMEIER_OUT=<dir> python3 build_local.py {AUDIT}` (Lean {toolchain}), "
            f"{today.day} {today.strftime('%B %Y')}.",
            "# Compared with what Lean prints by check_axioms.py.",
            "# Lines that start with '#' are comments; the lines `overlay:`, `plan:`, `===` and `built` are status",
            "# lines of build_local.py; every other line is part of an entry, exactly as Lean prints it.",
        ]
        ledger.write_text("\n".join(header) + "\n" + text, encoding="utf-8")

    def compare(step: str, output: pathlib.Path, against: pathlib.Path, expect_ok: bool, what: str) -> None:
        log = out / f"{step}_output.txt"
        rc, seconds = call([sys.executable, str(checker), str(output), str(against)], root, log, env)
        lines = log.read_text(encoding="utf-8").strip().splitlines()
        record(step, "python3 dualscale/lean-niemeier/check_axioms.py <output> <ledger>", rc, seconds,
               (rc == 0) == expect_ok, altered=what, last_line=lines[-1][:200] if lines else "")

    compare("ledger", printed, ledger, True, "nothing")
    entry_lines = "".join(line + "\n" for line in text.splitlines() if line.startswith(("'", " ")))
    other_lines = "".join(line + "\n" for line in text.splitlines() if line and not line.startswith(("'", " ")))
    parts = split_entries(entry_lines)
    ledger_text = ledger.read_text(encoding="utf-8") if ledger.is_file() else ""
    comments = "".join(line + "\n" for line in ledger_text.splitlines() if line.startswith("#"))
    ledger_parts = split_entries("".join(line + "\n" for line in ledger_text.splitlines()
                                         if line.startswith(("'", " "))))
    if len(parts) >= 2 and len(ledger_parts) >= 2:
        work = out / "ledger_controls"
        work.mkdir(exist_ok=True)
        (work / "missing_entry_output.txt").write_text(other_lines + "".join(parts[1:]), encoding="utf-8")
        compare("ledger_control_missing_entry", work / "missing_entry_output.txt", ledger, False,
                "the first entry is removed from what Lean printed")
        k = next((i for i, part in enumerate(parts) if "[propext" in part), 0)
        poisoned = parts[k].replace("[propext", "[sorryAx, propext", 1)
        poisoned_ok = poisoned != parts[k] and len(ledger_parts) == len(parts) and ledger_parts[k] == parts[k]
        (work / "sorry_axiom_output.txt").write_text(
            other_lines + "".join(parts[:k]) + poisoned + "".join(parts[k + 1:]), encoding="utf-8")
        (work / "sorry_axiom_ledger.txt").write_text(
            comments + "".join(ledger_parts[:k]) + poisoned + "".join(ledger_parts[k + 1:]), encoding="utf-8")
        compare("ledger_control_sorry_axiom", work / "sorry_axiom_output.txt", work / "sorry_axiom_ledger.txt",
                False, f"sorryAx is added to entry number {k + 1}, in what Lean printed and in the ledger alike"
                + ("" if poisoned_ok else " (THE ALTERATION DID NOT APPLY)"))
        if not poisoned_ok:
            rows[-1]["as_expected"] = False
        (work / "swapped_order_ledger.txt").write_text(
            comments + ledger_parts[1] + ledger_parts[0] + "".join(ledger_parts[2:]), encoding="utf-8")
        compare("ledger_control_swapped_order", printed, work / "swapped_order_ledger.txt", False,
                "the first two entries of the ledger are exchanged")
    else:
        record("ledger_controls", "-", 1, 0.0, False, altered="fewer than two entries: no control was possible")

    for module in REPLAY:
        log = out / f"replay_{module.split('.')[-1]}_output.txt"
        rc, seconds = call(build + ["--replay", module], package, log, env)
        text = log.read_text(encoding="utf-8")
        line = re.search(r"(?m)^=== replay (\S+): rc=(-?\d+) (\d+)s .*$", text)
        record(f"replay_{module.split('.')[-1]}", f"build_local.py --replay {module}", rc, seconds,
               rc == 0 and line is not None and line.group(1) == module and line.group(2) == "0",
               status_line=line.group(0) if line else None, log_lines=text.count("\n"))

    record("sources_unchanged", "-", 0, 0.0, hashes() == at_start)

    with open(out / "steps.jsonl", "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    bad = sum(1 for row in rows if not row["as_expected"])
    print(f"steps: {len(rows)} run, {bad} not as expected", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
