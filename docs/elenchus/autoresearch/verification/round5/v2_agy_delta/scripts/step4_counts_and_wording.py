#!/usr/bin/env python3
"""Step 4 audit: count Audit.lean headers & #print axioms lines, check Lean decl counts, and verify workflow working-directory."""
from __future__ import annotations

import re
import sys
from pathlib import Path

DELTA_ROOT = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-delta")
WORKTREE = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-h61-h76")
PRIOR_OUT = Path("/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out")


def audit_lean_headers() -> list[str]:
    issues: list[str] = []
    audit_path = DELTA_ROOT / "after/dualscale/lean-niemeier/Niemeier/Audit.lean"
    lines = audit_path.read_text(encoding="utf-8").splitlines()

    header_re = re.compile(r"^/-!\s+##\s+`([^`]+)`\s+\((\d+)\s+names\)\s+-/\s*$")
    print_re = re.compile(r"^#print\s+axioms\s+(\S+)\s*$")

    sections: list[tuple[int, str, int, list[tuple[int, str]]]] = []
    cur_header: tuple[int, str, int] | None = None
    cur_prints: list[tuple[int, str]] = []

    for lineno, line in enumerate(lines, start=1):
        hm = header_re.match(line)
        if hm:
            if cur_header is not None:
                sections.append((cur_header[0], cur_header[1], cur_header[2], cur_prints))
            cur_header = (lineno, hm.group(1), int(hm.group(2)))
            cur_prints = []
            continue
        pm = print_re.match(line)
        if pm:
            if cur_header is None:
                issues.append(f"Line {lineno}: `#print axioms` before any section header")
            else:
                cur_prints.append((lineno, pm.group(1)))
        elif "#print" in line:
            issues.append(f"Line {lineno}: unexpected `#print` format: {line}")

    if cur_header is not None:
        sections.append((cur_header[0], cur_header[1], cur_header[2], cur_prints))

    print("=== 1. Niemeier/Audit.lean Section Header Counts ===")
    total_claimed = 0
    total_actual = 0
    all_names: list[str] = []
    for lineno, mod, claimed, prints in sections:
        actual = len(prints)
        total_claimed += claimed
        total_actual += actual
        all_names.extend(n for _, n in prints)
        match = "OK" if claimed == actual else "MISMATCH"
        print(f"  line {lineno:3d} | {mod:<32s} | claimed={claimed:2d} | actual={actual:2d} | {match}")
        if claimed != actual:
            issues.append(f"Audit.lean:{lineno} ({mod}): header claims {claimed} names, actual is {actual}")

    print(f"  TOTAL sections={len(sections)}, total_claimed={total_claimed}, total_actual={total_actual}, unique_names={len(set(all_names))}")
    if total_actual != 169 or total_claimed != 169 or len(set(all_names)) != 169:
        issues.append(f"Total Audit.lean counts mismatch: claimed={total_claimed}, actual={total_actual}, unique={len(set(all_names))}")

    # Compare names and order in Audit.lean against AXIOMS.txt
    ledger_path = DELTA_ROOT / "after/dualscale/lean-niemeier/AXIOMS.txt"
    ledger_text = "\n".join(
        l for l in ledger_path.read_text(encoding="utf-8").splitlines()
        if not l.startswith("#") and not l.startswith("===")
    )
    entry_re = re.compile(r"(?:^|\n)'([^\n]+?)'\s+(?:depends on axioms:|does not depend on any axioms)")
    ledger_names = entry_re.findall(ledger_text)
    if all_names != ledger_names:
        issues.append(f"Audit.lean `#print axioms` names differ from AXIOMS.txt (len {len(all_names)} vs {len(ledger_names)})")
    else:
        print("  Audit.lean `#print axioms` list matches AXIOMS.txt 169 names in exact order: OK")
    return issues


def check_lean_decl_counts() -> list[str]:
    issues: list[str] = []
    print("\n=== 2. Declaration Counts in H61.lean, H65.lean, H76.lean (worktree 3a4377e) ===")
    targets = [
        ("H61.lean", WORKTREE / "dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean", 7, 1),
        ("H65.lean", WORKTREE / "dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean", 26, 2),
        ("H76.lean", WORKTREE / "dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean", 32, 0),
    ]
    decl_re = re.compile(r"^\s*(?:private\s+|protected\s+)?(theorem|lemma|def|abbrev|axiom)\s+([A-Za-z0-9_']+)")
    for label, path, exp_thm, exp_lem in targets:
        thms: list[str] = []
        lems: list[str] = []
        defs: list[str] = []
        # Strip block comments /- ... -/ and line comments -- ...
        src = path.read_text(encoding="utf-8")
        src_no_block = re.sub(r"/-.*?-/", "", src, flags=re.DOTALL)
        for line in src_no_block.splitlines():
            line_clean = line.split("--")[0]
            m = decl_re.match(line_clean)
            if m:
                kind, name = m.group(1), m.group(2)
                if kind == "theorem":
                    thms.append(name)
                elif kind == "lemma":
                    lems.append(name)
                elif kind in ("def", "abbrev"):
                    defs.append(name)
                elif kind == "axiom":
                    issues.append(f"{label}: unexpected axiom {name}")
        print(f"  {label}: theorems={len(thms)} (expected {exp_thm}), lemmas={len(lems)} {lems} (expected {exp_lem}), defs={len(defs)}")
        if len(thms) != exp_thm or len(lems) != exp_lem:
            issues.append(f"{label}: got ({len(thms)} thms, {len(lems)} lems), expected ({exp_thm}, {exp_lem})")
    return issues


def check_workflow_working_dir() -> list[str]:
    issues: list[str] = []
    print("\n=== 3. Workflow `.github/workflows/lean_niemeier.yml` Working Directory Check ===")
    wf_path = DELTA_ROOT / "after/.github/workflows/lean_niemeier.yml"
    wf_lines = wf_path.read_text(encoding="utf-8").splitlines()
    for idx, line in enumerate(wf_lines, start=1):
        if 35 <= idx <= 55:
            print(f"  {idx:3d}: {line}")

    wf_text = "\n".join(wf_lines)
    has_job_default = "working-directory: dualscale/lean-niemeier" in wf_text
    has_step = "- name: Controls of the axiom checker (altered outputs must be rejected)\n        run: python3 test_check_axioms.py" in wf_text
    test_exists = (DELTA_ROOT / "after/dualscale/lean-niemeier/test_check_axioms.py").is_file()
    print(f"  Job default working-directory is `dualscale/lean-niemeier`: {has_job_default}")
    print(f"  Step runs `python3 test_check_axioms.py` with no step-level working-directory override: {has_step}")
    print(f"  `dualscale/lean-niemeier/test_check_axioms.py` exists and resolves HERE via `Path(__file__).resolve().parent`: {test_exists}")
    if not (has_job_default and has_step and test_exists):
        issues.append("Workflow step or working directory misconfigured")
    return issues


def main() -> int:
    issues = []
    issues.extend(audit_lean_headers())
    issues.extend(check_lean_decl_counts())
    issues.extend(check_workflow_working_dir())
    print(f"\nStep 4 automated structural issues: {len(issues)}")
    for i in issues:
        print(f"  ISSUE: {i}")
    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
