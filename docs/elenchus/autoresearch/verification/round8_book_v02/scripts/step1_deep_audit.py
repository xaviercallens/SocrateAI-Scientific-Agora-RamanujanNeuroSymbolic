#!/usr/bin/env python3
"""Deep Step 1 audit: check all result JSONs cited in paper_round8 Tables 2 & 3, book chapters, H45.md, and elenchus_checks/README.md."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-review-r8-book")
OUT = Path("/mnt/data/xdev-cache/agora-wt/agy-review-r8-book-out")
AR = REPO / "docs/elenchus/autoresearch"


def read_jsonl(p: Path) -> list[dict]:
    return [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]


def main() -> None:
    issues: list[str] = []

    # 1. Check mutant schemas & raw verification in the 3 evidence folders
    for folder in ("thread_tau_designs", "open_item_o6b_e8", "hypothesis_h45"):
        muts = read_jsonl(AR / folder / "outputs/mutants_output.jsonl")
        print(f"=== {folder}: {len(muts)} mutant rows; keys={sorted(muts[0].keys())} ===")
        for m in muts:
            rc = m.get("rc", m.get("exit_code", m.get("returncode")))
            exp = m["expected"]
            if exp == "fail" and (rc == 0 or rc is None):
                issues.append(f"{folder} mutant {m.get('id') or m.get('name')} expected fail but rc={rc}")
            if exp == "ok" and rc != 0:
                issues.append(f"{folder} witness {m.get('id') or m.get('name')} expected ok but rc={rc}")

    # 2. Check elenchus_checks/README.md matches make_readme.py output AND check H107, H108, H109 JSONs
    sys.path.insert(0, str(REPO / "dualscale/rust/elenchus_checks"))
    for hid in ("H107", "H108", "H109"):
        d = json.loads((AR / "results" / f"{hid}.json").read_text(encoding="utf-8"))
        print(f"=== {hid}.json: status={d['status']}, score={d.get('score')}, range={d.get('run', {}).get('range')} ===")

    # Check if make_readme.py output equals committed README.md
    # Run make_readme logic in a temp copy in OUT
    tmp_rust = OUT / "tmp_rust_readme_check"
    tmp_rust.mkdir(exist_ok=True)
    for fn in ("make_readme.py", "OUTPUT.jsonl", "PROBE_OUTPUT.jsonl", "OUTPUT.meta.json",
               "NORM_SQUARES_OUTPUT.jsonl", "NORM_SQUARES_OUTPUT.meta.json"):
        (tmp_rust / fn).write_bytes((REPO / "dualscale/rust/elenchus_checks" / fn).read_bytes())
    subprocess.run(["python3", str(tmp_rust / "make_readme.py")], check=True)
    gen_readme = (tmp_rust / "README.md").read_text(encoding="utf-8")
    com_readme = (REPO / "dualscale/rust/elenchus_checks/README.md").read_text(encoding="utf-8")
    if gen_readme != com_readme:
        issues.append("dualscale/rust/elenchus_checks/README.md differs from make_readme.py output!")
    else:
        print("elenchus_checks/README.md: byte-identical to make_readme.py output.")

    # 3. Inspect every results/H*.json mentioned in paper_round8 Table 2 (kept) and Table 3 (corrections)
    ids_to_dump = [
        "H04", "H11", "H12", "H14", "H15", "H18", "H20", "H21", "H27", "H30", "H35", "H36", "H38",
        "H42", "H43", "H45", "H53", "H54", "H61", "H62", "H63", "H64", "H65", "H66", "H68", "H69",
        "H71", "H75", "H76", "H77", "H78", "H79", "H80", "H81", "H82", "H83", "H84", "H85", "H86", "H87", "H88"
    ]
    summary_dump = {}
    for hid in ids_to_dump:
        d = json.loads((AR / "results" / f"{hid}.json").read_text(encoding="utf-8"))
        summary_dump[hid] = {
            "status": d.get("status"),
            "score": d.get("score"),
            "round": d.get("round"),
            "range": (d.get("run") or {}).get("range") if isinstance(d.get("run"), dict) else d.get("range"),
            "evidence": str(d.get("evidence") or d.get("status_note") or "")[:400],
            "counterexample": str(d.get("counterexample") or "")[:300],
            "review_2026_12_28": d.get("review_2026_12_28"),
        }
    (OUT / "step1_h_results_summary.json").write_text(json.dumps(summary_dump, indent=2, ensure_ascii=False), encoding="utf-8")

    # 4. Also check dualscale/ci/evidence_check.py if it exists!
    ev_script = REPO / "dualscale/ci/evidence_check.py"
    if ev_script.exists():
        res = subprocess.run(["python3", str(ev_script), "--help"], capture_output=True, text=True)
        print("evidence_check.py --help:", res.stdout, res.stderr)

    print("Issues found:", len(issues), issues)


if __name__ == "__main__":
    main()
