#!/usr/bin/env python3
"""Write RESULTS.md from the sources and from the files of `outputs/`.

    python3 make_report.py --root <repository root>

Every number of RESULTS.md is read from a file: the Lean sources of the chain, the audit file and the ledger of
the package `dualscale/lean-niemeier`, `outputs/steps.jsonl` and `outputs/thread_exact_output.jsonl` (written by
run_checks.py, the second one through thread_exact.py) and `outputs/mutants_output.jsonl` (written by
mutants.py). The statements of the section "Statements" are copied from the sources by this script.

Exit code 0 only if: every step, every exact check and every mutant is as expected; the ledger names the theorems
of the two files of the thread, in the order of the audit file, with the three standard axioms only; every step of
the second route (`outputs/lake_route.jsonl`, written by lake_route.py) is as expected; the code of
the two files holds none of the words searched for; the output files were made from the Lean files and from the
scripts thread_exact.py and mutants.py that are read here (same sha256); the file of the mutants lists every
mutant of mutants.py, in its order; every statement of the list STATEMENTS is found in its file; and every block
of Lean quoted in README.md is, line for line, in one of the sources.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
PACKAGE = "dualscale/lean-niemeier"
OWN = ["RootDesign", "RootDesignSpherical"]
LEDGER = "ROOT_DESIGN_AXIOMS.txt"
AUDIT = "Niemeier/RootDesignAudit.lean"
STANDARD = {"propext", "Classical.choice", "Quot.sound"}
ENTRY = re.compile(r"'([^'\n]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)")
WORDS = ["sorry", "admit", "native_decide", "unsafe"]
AUTO = "dualscale/lean/DualScale/Elenchus/Autoresearch"
# step of the thread, file, declaration
STATEMENTS = [
    ("1. The congruence modulo 691", f"{AUTO}/Tau691Unconditional.lean", "ramanujan_tau_691"),
    ("2. Vectors of an even unimodular lattice of rank 24", f"{PACKAGE}/Niemeier/Bridge.lean",
     "int_representationNumber"),
    ("2. Vectors of an even unimodular lattice of rank 24", f"{PACKAGE}/Niemeier/Bridge.lean", "int_sub_dvd"),
    ("2. Vectors of an even unimodular lattice of rank 24", f"{PACKAGE}/Niemeier/Bridge.lean", "leech_dvd"),
    ("3. The 23 lattices with roots", f"{PACKAGE}/Niemeier/Rootful.lean", "rootCount_eq"),
    ("3. The 23 lattices with roots", f"{PACKAGE}/Niemeier/Rootful.lean", "niemeier_representationNumber"),
    ("4. The sum over the roots, in general", f"{PACKAGE}/Niemeier/RootDesign.lean", "card_mul_rootForm"),
    ("4. The sum over the roots, in general", f"{PACKAGE}/Niemeier/RootDesign.lean",
     "rank_mul_rootSum_rootLattice"),
    ("5. One Coxeter number, and the table", f"{PACKAGE}/Niemeier/RootSystems.lean", "components_iff"),
    ("5. One Coxeter number, and the table", f"{PACKAGE}/Niemeier/RootDesign.lean", "rootSum_sumRootLattice_iff"),
    ("5. One Coxeter number, and the table", f"{PACKAGE}/Niemeier/RootDesign.lean",
     "rootSum_sumRootLattice_iff_row"),
    ("6. The 23 lattices: the root sum and the tau function", f"{PACKAGE}/Niemeier/RootDesign.lean",
     "rootSum_lattice"),
    ("6. The 23 lattices: the root sum and the tau function", f"{PACKAGE}/Niemeier/RootDesign.lean",
     "tau_mul_rootSum_lattice"),
    ("7. Spherical designs", f"{AUTO}/SphericalDesign.lean", "IsSphericalDesign"),
    ("7. Spherical designs", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean", "unitRoots"),
    ("7. Spherical designs", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean", "isSphericalDesign_three_unitRoots"),
    ("7. Spherical designs", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean",
     "not_isSphericalDesign_four_unitRoots"),
    ("7. Spherical designs", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean", "niemeier_isSphericalDesign_three"),
    ("7. Spherical designs", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean",
     "niemeier_not_isSphericalDesign_four"),
    ("7. Spherical designs", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean", "niemeier_isSphericalDesign_iff"),
    ("7. Spherical designs", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean", "niemeier_exists_realisation"),
    ("7. Spherical designs", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean", "niemeier_exists_design"),
    ("8. The whole chain in one statement", f"{PACKAGE}/Niemeier/RootDesignSpherical.lean", "tau_to_root_design"),
]
START = re.compile(r"(?:(?:private|protected|noncomputable)\s+)*(?:theorem|lemma|def|structure|abbrev)\s+(\S+)")


def code_only(text: str) -> str:
    """The text without its comments (block comments may be nested)."""
    out, i, depth = [], 0, 0
    while i < len(text):
        if text.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and text.startswith("-/", i):
            depth -= 1
            i += 2
        elif depth:
            i += 1
        elif text.startswith("--", i):
            while i < len(text) and text[i] != "\n":
                i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def read_jsonl(path: pathlib.Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def statement(lines: list[str], name: str) -> tuple[int, list[str]] | None:
    """Line number and lines of the statement of a declaration: from its first line to the `:=` that ends the
    statement (the proof is left out). A definition is given whole, up to the next blank line."""
    for i, line in enumerate(lines):
        m = START.match(line)
        if not m or m.group(1).rstrip(":") != name:
            continue
        is_def = bool(re.match(r"(?:noncomputable\s+)?(?:def|structure|abbrev)\s", line))
        got = []
        for j in range(i, len(lines)):
            text = lines[j]
            if is_def:
                if not text.strip():
                    break
                got.append(text)
                continue
            cut = re.search(r"\s:=(\s|$)", text)
            if cut:
                got.append(text[:cut.start()].rstrip() + " := ...")
                break
            got.append(text)
        return i + 1, got
    return None


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    a = ap.parse_args()
    root = pathlib.Path(a.root).resolve()
    package = root / PACKAGE
    bad = 0
    out = ["# Results read from the output files", "", "Generated by `make_report.py`; do not edit by hand.", ""]

    out += ["## The two files of the thread", "",
            "| File | sha256 (first 16) | Lines | Theorems and lemmas | Definitions |", "|---|---|---|---|---|"]
    theorems, hits, sha_own = 0, {}, {}
    for module in OWN:
        raw = (package / "Niemeier" / f"{module}.lean").read_bytes()
        sha_own[module] = hashlib.sha256(raw).hexdigest()
        text = raw.decode("utf-8")
        code = code_only(text)
        n_thm = len(re.findall(r"(?m)^(?:theorem|lemma)\s", code))
        n_def = len(re.findall(r"(?m)^(?:noncomputable\s+)?(?:def|abbrev|instance)\s", code))
        theorems += n_thm
        out.append(f"| `Niemeier/{module}.lean` | `{sha_own[module][:16]}` | {text.count(chr(10))} | {n_thm} | "
                   f"{n_def} |")
        for word in WORDS:
            hits[word] = hits.get(word, 0) + len(re.findall(rf"\b{word}\b", code))
        hits["axiom (a declaration)"] = hits.get("axiom (a declaration)", 0) + len(
            re.findall(r"(?m)^\s*axiom\b", code))
    found_words = {w: n for w, n in hits.items() if n}
    bad += 1 if found_words else 0
    out += ["", "Words searched for in the code of the two files, comments removed: `sorry`, `admit`, "
            "`native_decide`, `unsafe`, and `axiom` at the start of a declaration. Found: "
            + (", ".join(f"{w} ({n})" for w, n in found_words.items()) if found_words else "none") + ".", ""]

    steps = read_jsonl(HERE / "outputs" / "steps.jsonl")
    by_name = {s["step"]: s for s in steps}
    source_step = by_name.get("sources", {})
    files = source_step.get("files", {})
    now = {m: hashlib.sha256((root / f).read_bytes()).hexdigest() for m, f in files.items()}
    same_sources = bool(files) and now == source_step.get("sha256")
    bad += 0 if same_sources else 1
    out += ["## The chain of modules", "",
            "Read from `outputs/steps.jsonl`, written by `run_checks.py`. Each module was compiled by "
            "`build_local.py` of the package (Lean called on one module in a sandbox with no network, against a "
            "TauCeti checkout already built); it is not `lake build`. The seconds of Lean are those that "
            "`build_local.py` prints for the module; a wait for a lock shared with other jobs of the machine is "
            "not in them.", "",
            "| Step | Module compiled | File | sha256 (first 16) | Seconds of Lean | Lines of the log | with "
            "`sorry` | with a warning | with an error | `#print axioms` entries in the log | of them with another "
            "axiom | `built` line | As expected |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    builds = [s for s in steps if s["step"].startswith("build_")]
    for s in builds:
        bad += 0 if s["as_expected"] else 1
        compiled = s.get("modules_compiled") or []
        last = compiled[-1] if compiled else "-"
        out.append(f"| `{s['step']}` | {', '.join(f'`{m}`' for m in compiled) or '-'} | `{files.get(last, '-')}` | "
                   f"`{now.get(last, '-')[:16]}` | {s.get('lean_seconds', {}).get(last, '-')} | {s['log_lines']} | "
                   f"{s['lines_with_sorry']} | {s['lines_with_warning']} | {s['lines_with_error']} | "
                   f"{s['axiom_entries']} | {s['entries_with_another_axiom']} | `{s.get('built_line')}` | "
                   f"{'yes' if s['as_expected'] else 'NO'} |")
    alone = sum(1 for s in builds if len(s.get("modules_compiled") or []) == 1)
    built_modules = [m for s in builds for m in (s.get("modules_compiled") or [])]
    whole_chain = sorted(built_modules) == sorted(files) and len(set(built_modules)) == len(built_modules)
    bad += 0 if whole_chain else 1
    out += ["", f"{len(builds)} steps; {alone} of them compiled one module and no other. The modules compiled are "
            f"the {len(files)} modules of the step `sources`, each one once: {'yes' if whole_chain else 'NO'}. The "
            f"sha256 of the {len(files)} files when the run started are those of the files read for this report: "
            f"{'yes' if same_sources else 'NO'}.", "",
            "## Axioms, kernel replay and the other steps", "",
            "| Step | Command | Exit code | Seconds, wait for the lock included | As expected |", "|---|---|---|---|---|"]
    for s in steps:
        if s["step"].startswith("build_"):
            continue
        bad += 0 if s["as_expected"] else 1
        out.append(f"| `{s['step']}` | `{s['command']}` | {s['rc']} | {s['seconds']} | "
                   f"{'yes' if s['as_expected'] else 'NO'} |")
    out.append("")
    for s in steps:
        if s["step"] == "exact":
            same_script = s.get("script_sha256") == hashlib.sha256((HERE / "thread_exact.py").read_bytes()).hexdigest()
            bad += 0 if same_script else 1
            out.append(f"`exact`: {s.get('rows')} lines, {s.get('checks')} checks and {s.get('controls')} controls; "
                       f"not as expected: {s.get('not_as_expected')}; made by the script `thread_exact.py` that is "
                       f"in this folder now: {'yes' if same_script else 'NO'}.")
        elif s["step"] == "audit_check":
            out.append(f"`audit_check` printed: {s['message']}")
        elif s["step"] == "audit_lean":
            out.append(f"`audit_lean`: Lean printed {s['entries']} entries for the {s['names_in_the_audit_file']} "
                       f"`#print axioms` lines of the audit file; same names in the same order: "
                       f"{'yes' if s['same_names_same_order'] else 'NO'}; entries with another axiom: "
                       f"{s['entries_with_another_axiom']}; entries with no axiom at all: "
                       f"{s['entries_with_no_axiom']}; modules compiled in the step: "
                       f"{', '.join(s.get('modules_compiled') or []) or '-'}.")
        elif s["step"].startswith("ledger"):
            out.append(f"`{s['step']}` (altered: {s.get('altered', '-')}): exit code {s['rc']}; last line printed: "
                       f"`{s.get('last_line', '')}`")
        elif s["step"].startswith("replay_"):
            out.append(f"`{s['step']}`: {s.get('status_line')}")
    required = ({"sources", "sources_unchanged", "exact", "audit_check", "audit_lean", "ledger",
                 "ledger_control_missing_entry", "ledger_control_sorry_axiom", "ledger_control_swapped_order",
                 "replay_SphericalDesign"} | {f"replay_{m}" for m in OWN})
    missing = sorted(required - set(by_name))
    bad += len(missing)
    out += ["", "Steps that should be in the file and are not: " + (", ".join(missing) if missing else "none") + ".",
            ""]

    out += ["## The second route: `lake build`", "",
            "Read from `outputs/lake_route.jsonl`, written by `lake_route.py`: `lake build` with `lakefile.toml` "
            "and the steps of the workflow `lean-niemeier` that need no network, run by `lake_local.py` of the "
            "package in a sandbox with no network, on checkouts that already exist. The workflow itself did not "
            "run, and nothing was fetched from GitHub.", ""]
    route_file = HERE / "outputs" / "lake_route.jsonl"
    if not route_file.is_file():
        bad += 1
        out += ["NOT RUN: `outputs/lake_route.jsonl` is missing.", ""]
    else:
        route = read_jsonl(route_file)
        out += ["| Step | Command | Exit code | Seconds, wait for the lock included | As expected |",
                "|---|---|---|---|---|"]
        for s in route:
            bad += 0 if s["as_expected"] else 1
            out.append(f"| `{s['step']}` | `{s['command']}` | {s['rc']} | {s['seconds']} | "
                       f"{'yes' if s['as_expected'] else 'NO'} |")
        out.append("")
        route_by = {s["step"]: s for s in route}
        wanted = ["inputs", "controls_of_the_checker", "lake_build", "audit_main", "ledger_main", "audit_check",
                  "audit_thread", "ledger_thread", "static_audit"]
        missing_route = [w for w in wanted if w not in route_by]
        bad += len(missing_route)
        inputs = route_by.get("inputs", {})
        same_lakefile = inputs.get("lakefile_sha256") == hashlib.sha256((package / "lakefile.toml").read_bytes()).hexdigest()
        bad += 0 if same_lakefile else 1
        recorded = inputs.get("sources_sha256") or {}
        same_route_sources = bool(recorded) and all(
            hashlib.sha256((root / rel).read_bytes()).hexdigest() == h for rel, h in recorded.items())
        bad += 0 if same_route_sources else 1
        out.append(f"The {len(recorded)} files of the thread that the route read (the Lean sources, the audit file, the "
                   f"ledger, `lake-manifest.json`) have now the sha256 recorded at the start of the route: "
                   f"{'yes' if same_route_sources else 'NO'}.")
        out.append(f"`inputs`: toolchain `{inputs.get('toolchain')}`; roots of each library in `lakefile.toml`: "
                   + ", ".join(f"`{k}` {v}" for k, v in (inputs.get("roots_of_each_library") or {}).items())
                   + f"; the `lakefile.toml` of the run is the one in the package now: {'yes' if same_lakefile else 'NO'}.")
        b = route_by.get("lake_build", {})
        out.append(f"`lake_build`: the log has {b.get('log_lines')} lines; {b.get('lines_with_sorry')} mention "
                   f"`sorry`, {b.get('lines_with_error')} an error, {b.get('lines_with_warning')} a warning; last "
                   f"line: `{b.get('last_line')}`; modules that Lake built in this run: "
                   f"{len(b.get('modules_built') or [])}, among them "
                   + (", ".join(f"`{m}`" for m in (b.get("thread_modules_built") or [])) or "none of the thread") + ".")
        for name in ("main", "thread"):
            au, le = route_by.get(f"audit_{name}", {}), route_by.get(f"ledger_{name}", {})
            out.append(f"`audit_{name}`: Lean printed {au.get('entries')} entries for the "
                       f"{au.get('print_axioms_lines_in_the_source')} `#print axioms` lines of the file; "
                       f"`ledger_{name}`: exit code {le.get('rc')}; last line printed: `{le.get('last_line', '')}`")
        for name in ("controls_of_the_checker", "audit_check", "static_audit"):
            out.append(f"`{name}`: last line printed: `{route_by.get(name, {}).get('last_line', '')}`")
        out += ["", "Steps that should be in the file and are not: "
                + (", ".join(missing_route) if missing_route else "none") + ".", ""]

    ledger = (package / LEDGER).read_text(encoding="utf-8")
    entries = [(m.group(1), {x.strip() for x in (m.group(2) or "").split(",") if x.strip()})
               for m in ENTRY.finditer("\n".join(l for l in ledger.splitlines() if l.startswith(("'", " "))))]
    audit_names = re.findall(r"(?m)^#print axioms (\S+)$", (package / AUDIT).read_text(encoding="utf-8"))
    same = [n for n, _ in entries] == audit_names
    other = sum(1 for _, ax in entries if not ax <= STANDARD)
    bad += 0 if (same and other == 0 and len(entries) == theorems and entries) else 1
    out += [f"The ledger `{LEDGER}` has {len(entries)} entries; `{AUDIT}` has {len(audit_names)} `#print axioms` "
            f"lines; the two files have {theorems} theorems and lemmas; same names in the same order: "
            f"{'yes' if same else 'NO'}. Entries with an axiom outside `propext`, `Classical.choice`, `Quot.sound`: "
            f"{other}. Entries with no axiom at all: {sum(1 for _, ax in entries if not ax)}.", ""]
    capstone = [ax for n, ax in entries if n.endswith(".tau_to_root_design")]
    bad += 0 if len(capstone) == 1 else 1
    out += ["The entry of `tau_to_root_design` in the ledger: "
            + (", ".join(f"`{x}`" for x in sorted(capstone[0])) if len(capstone) == 1 else "NOT FOUND") + ".", ""]

    out += ["## Statements", "",
            "Copied by this script from the sources: the statement of each declaration, without its proof. The "
            "files of `dualscale/lean` and the files `Bridge`, `Rootful` and `RootSystems` were in the repository "
            "before this work; `RootDesign` and `RootDesignSpherical` are the two files of the thread.", ""]
    title = None
    for step, rel, name in STATEMENTS:
        if step != title:
            out += [f"### {step}", ""]
            title = step
        lines = (root / rel).read_text(encoding="utf-8").split("\n")
        got = statement(lines, name)
        if got is None:
            bad += 1
            out += [f"`{name}`: NOT FOUND in `{rel}`.", ""]
            continue
        out += [f"`{name}`, `{rel}`, line {got[0]}:", "", "```lean"] + got[1] + ["```", ""]

    readme = HERE / "README.md"
    if readme.is_file():
        sources = [(root / f).read_text(encoding="utf-8") for f in sorted(set(files.values()))]
        blocks = re.findall(r"(?ms)^```lean\n(.*?)^```", readme.read_text(encoding="utf-8"))
        absent = [b.strip().splitlines()[0] for b in blocks
                  if not any("\n".join(l.rstrip() for l in b.rstrip("\n").splitlines()).removesuffix(" := ...")
                             in "\n".join(l.rstrip() for l in text.splitlines()) for text in sources)]
        bad += len(absent)
        out += ["## The Lean quoted in README.md", "",
                f"`README.md` quotes {len(blocks)} block(s) of Lean, "
                f"{sum(len([l for l in b.splitlines() if l.strip()]) for b in blocks)} lines that are not empty. "
                "Blocks that are not a contiguous run of lines of one source of the chain (first line shown): "
                + ("; ".join(f"`{l}`" for l in absent) if absent else "none") + ".", ""]

    exact_rows = read_jsonl(HERE / "outputs" / "thread_exact_output.jsonl")
    summary = [r for r in exact_rows if r.get("summary")]
    exact_rows = [r for r in exact_rows if not r.get("summary")]
    out += ["## Exact arithmetic, outside Lean", "",
            "Read from `outputs/thread_exact_output.jsonl`, written by `thread_exact.py`: Python integers and "
            "fractions only. This is a second computation of the numbers that the Lean files prove, by other code; "
            "it is not a proof. A line whose name starts with `control_` or `mutant_` gives the numbers of a "
            "statement that must be seen as false; it is as expected when it is seen as false.", "",
            "| Check | As expected | What the line records |", "|---|---|---|"]
    for r in exact_rows:
        bad += 0 if r.get("as_expected") else 1
        facts = {k: v for k, v in r.items() if k not in ("check", "as_expected")}
        shown = "; ".join(f"{k}: {json.dumps(v, ensure_ascii=False) if not isinstance(v, str) else v}"
                          for k, v in facts.items())
        out.append(f"| `{r['check']}` | {'yes' if r.get('as_expected') else 'NO'} | "
                   f"{shown.replace('|', chr(92) + '|') if shown else '-'} |")
    n_controls = sum(1 for r in exact_rows if r["check"].startswith(("control_", "mutant_")))
    n_checks = len(exact_rows) - n_controls
    n_bad = sum(1 for r in exact_rows if not r.get("as_expected"))
    summary_ok = (len(summary) == 1 and summary[0].get("rows") == len(exact_rows)
                  and summary[0].get("checks") == n_checks and summary[0].get("controls") == n_controls
                  and summary[0].get("not_as_expected") == n_bad and n_checks > 0 and n_controls > 0)
    bad += 0 if summary_ok else 1
    out += ["", f"{len(exact_rows)} lines: {n_checks} checks and {n_controls} controls; {n_bad} not as expected; "
            f"the summary line of the file agrees with these counts: {'yes' if summary_ok else 'NO'}.", ""]

    mutants = read_jsonl(HERE / "outputs" / "mutants_output.jsonl")
    out += ["## Mutants", "",
            "Read from `outputs/mutants_output.jsonl`, written by `mutants.py`. Each mutant is a copy of one file "
            "with one statement or one definition changed and every proof kept. A refusal shows that the proof "
            "depends on the changed part; the last column says why the changed statement is false. \"First "
            "error\" is the first by position in the file.", "",
            "| Mutant | File | Changed declaration | First error expected in | First error found in | Exit code | "
            "As expected | Why the changed statement is false |", "|---|---|---|---|---|---|---|---|"]
    stale = [m["id"] for m in mutants if m.get("source_sha256") != sha_own.get(m["module"])]
    bad += len(stale)
    script = HERE / "mutants.py"
    spec = importlib.util.spec_from_file_location("mutants_of_this_folder", script)
    listed_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(listed_module)
    listed = [row[0] for row in listed_module.MUTANTS]
    whole_list = [m["id"] for m in mutants] == listed
    same_mutants_script = all(m.get("script_sha256") == hashlib.sha256(script.read_bytes()).hexdigest()
                              for m in mutants)
    bad += 0 if (whole_list and same_mutants_script) else 1
    for m in mutants:
        bad += 0 if m.get("as_expected") else 1
        out.append(f"| `{m['id']}` | `{m['module']}.lean` | "
                   f"{'`' + m['mutated_declaration'] + '`' if m['mutated_declaration'] else '(no change)'} | "
                   f"{'`' + m['expected_declaration'] + '`' if m['expected_declaration'] else '(none: must compile)'} | "
                   f"{'`' + m['first_error_declaration'] + '`' if m.get('first_error_declaration') else '(no error)'} | "
                   f"{m.get('rc')} | {'yes' if m.get('as_expected') else 'NO'} | {m['why'].replace('|', chr(92) + '|')} |")
    out += ["", "Mutants made from a Lean file that is not the one read for this report: "
            + (", ".join(stale) if stale else "none") + f". The file lists the {len(listed)} mutants of "
            f"`mutants.py`, all of them, in its order: {'yes' if whole_list else 'NO'}; it was written by the "
            f"script `mutants.py` that is in this folder now: {'yes' if same_mutants_script else 'NO'}.", "",
            "The first error of each refused copy: its line in the copy and the start of Lean's message, with "
            "backticks written as quotes; then the other declarations of the copy in which Lean found an error, "
            "in the order of the file.", ""]
    for m in mutants:
        if m["expected"] == "fail":
            message = (m.get("first_error") or "(no error)").replace("|", "/").replace("`", "'")
            others = [str(d) for d in (m.get("error_declarations") or []) if d != m.get("first_error_declaration")]
            out.append(f"- `{m['id']}`: line {m.get('first_error_line')}, {m.get('errors')} error(s) in all: {message}"
                       + (". Also: " + ", ".join(f"`{d}`" for d in others) if others else ""))
    timed_out = [m["id"] for m in mutants if "timeout" in (m.get("first_error") or "")]
    out += ["", "Refused copies whose first error is Lean's limit of heartbeats (\"deterministic timeout\") and "
            "not a mismatch: " + (", ".join(f"`{i}`" for i in timed_out) if timed_out else "none") + "."]

    # Second reading of the outputs (dualscale/ci/evidence_check.py): every step, the exact file, the mutants and
    # the ledger are decided again from their fields and raw files; the flags `as_expected` are not read.
    sys.path.insert(0, str(root / "dualscale" / "ci"))
    import evidence_check as ec
    second = ec.recheck_steps(steps, HERE / "outputs")
    second += ec.exact_agrees(next((s for s in steps if s["step"] == "exact"), {}), read_jsonl(HERE / "outputs" / "thread_exact_output.jsonl"))
    second += ec.recheck_mutants(mutants)
    rc_again, last_again = ec.ledger_again(root / "dualscale" / "lean-niemeier" / "check_axioms.py",
                                           HERE / "outputs" / "audit_output.txt", package / LEDGER)
    if rc_again != 0:
        second.append(f"check_axioms.py on outputs/audit_output.txt and the ledger as it is now: exit code {rc_again}, {last_again}")
    bad += len(second)
    out += ["", "## Second reading of the outputs", "",
            "Each step, each line of the exact file and each mutant decided again from its fields and from the "
            "raw files of `outputs/` (`dualscale/ci/evidence_check.py`), without the flags `as_expected`; and "
            "`check_axioms.py` run again on `outputs/audit_output.txt` and the ledger as it is now "
            f"(last line: `{last_again}`). Disagreements: "
            + ("; ".join(second) if second else "none") + "."]
    changed = [m for m in mutants if m["expected"] == "fail"]
    controls = [m for m in mutants if m["expected"] == "ok"]
    bad += 0 if (changed and len(controls) == len(OWN)) else 1
    out += ["", f"{sum(1 for m in changed if m.get('as_expected'))} of {len(changed)} changed copies were refused with "
            f"the first error in the expected declaration; {sum(1 for m in controls if m.get('as_expected'))} of "
            f"{len(controls)} unchanged copies were accepted.", "",
            "## Whole file", "",
            f"Every step, every exact check, every mutant, the ledger, the statements and the quoted Lean as "
            f"expected: {'yes' if bad == 0 else 'NO'}.", ""]
    (HERE / "RESULTS.md").write_text("\n".join(out), encoding="utf-8")
    print(f"wrote RESULTS.md; {bad} thing(s) not as expected", file=sys.stderr)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
