#!/usr/bin/env python3
"""Step 1 independent audit of all numbers in main.tex, round9.tex, PRINCIPLES.md,
REGISTER.md, open_hypotheses_review/README.md, ci_run.json, and *_AXIOMS.txt."""
from __future__ import annotations

import datetime
import importlib.util
import json
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/ram-review-journal-v12")
AR = REPO / "docs/elenchus/autoresearch"
LEAN_AR = REPO / "dualscale/lean/DualScale/Elenchus/Autoresearch"
LEAN_NIEM = REPO / "dualscale/lean-niemeier"

sys.path.insert(0, str(AR / "paper_principles"))
import build_paper as bp

print("=== 1. HYPOTHESIS RESULT FILES (results/H*.json) ===")
res_files = sorted((AR / "results").glob("H*.json"), key=lambda p: int(p.stem[1:]))
print(f"Total H*.json files: {len(res_files)} ({res_files[0].stem} .. {res_files[-1].stem})")
by_status = Counter()
by_round = {}
for p in res_files:
    d = json.loads(p.read_text(encoding="utf-8"))
    st = d["status"]
    rnd = int(str(d.get("round") or "2").split(" ")[0].replace("-deep", ""))
    by_status[st] += 1
    by_round.setdefault(rnd, Counter())[st] += 1
    by_round[rnd]["all"] += 1
print("Overall status counts:", dict(by_status))
cum = 0
cum_false = 0
for rnd in sorted(by_round):
    c = by_round[rnd]
    cum += c["all"]
    cum_false += c["false"]
    print(f"  Round {rnd:2d}: all={c['all']:2d} keep={c['keep']:2d} known={c['known']:2d} false={c['false']:2d} discard={c['discard']:2d} | cum_all={cum:3d} cum_false={cum_false:2d}")

print("\n=== 2. AXIOM LEDGERS (*_AXIOMS.txt) ===")
spec = importlib.util.spec_from_file_location("check_axioms", LEAN_NIEM / "check_axioms.py")
ca = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ca)

ar_ledgers = [
    "ROUND5_AXIOMS.txt",
    "ROUND8_AXIOMS.txt",
    "OPEN_ITEMS_AXIOMS.txt",
    "JOURNAL_V1_AXIOMS.txt",
    "SPHERICAL_DESIGN_AXIOMS.txt",
    "ROUND9_KERNELS_AXIOMS.txt",
    "E8_SPHERICAL_DESIGN_AXIOMS.txt",
    "H45_COMPLETE_AXIOMS.txt",
]
total_ar = 0
for name in ar_ledgers:
    p = LEAN_AR / name
    entries, stray = ca.parse(ca.strip_comments(p.read_text(encoding="utf-8")))
    no_ax = sum(1 for e in entries if len(e.axioms) == 0)
    std_only = sum(1 for e in entries if set(e.axioms) <= {"propext", "Classical.choice", "Quot.sound"} and len(e.axioms) > 0)
    non_std = [e.name for e in entries if not set(e.axioms) <= {"propext", "Classical.choice", "Quot.sound"}]
    total_ar += len(entries)
    print(f"  {name:32s}: entries={len(entries):3d}, with_std_ax={std_only:3d}, no_ax={no_ax:2d}, stray={len(stray)}, non_std={non_std}")
print(f"  Sum across 8 autoresearch ledgers: {total_ar}")

for name in ["AXIOMS.txt", "ROOT_DESIGN_AXIOMS.txt"]:
    p = LEAN_NIEM / name
    entries, stray = ca.parse(ca.strip_comments(p.read_text(encoding="utf-8")))
    no_ax = sum(1 for e in entries if len(e.axioms) == 0)
    non_std = [e.name for e in entries if not set(e.axioms) <= {"propext", "Classical.choice", "Quot.sound"}]
    print(f"  lean-niemeier/{name:22s}: entries={len(entries):3d}, no_ax={no_ax:2d}, stray={len(stray)}, non_std={non_std}")

print("\n=== 2b. COMPARE REGISTER.MD LEAN COUNTS vs COMMENT-STRIPPED DECL COUNTS ===")
import make_register as mr
for hid, files in sorted(mr.LEAN_FILES.items()):
    for rel in files:
        p = REPO / rel
        raw = p.read_text(encoding="utf-8")
        reg_n = len(re.findall(r"^(?:theorem|lemma)\s", raw, re.M))
        clean_n = len(bp.DECL.findall(bp.strip_lean_comments(raw)))
        if reg_n != clean_n:
            print(f"  MISMATCH {hid} {p.name}: REGISTER says {reg_n}, real DECL count={clean_n}")
        else:
            print(f"  OK {hid} {p.name}: {clean_n}")

print("\n=== 3. CI_RUN.JSON CHECK ===")
ci = json.loads((AR / "paper_principles/ci_run.json").read_text(encoding="utf-8"))
t0 = datetime.datetime.fromisoformat(ci["started"].replace("Z", "+00:00"))
t1 = datetime.datetime.fromisoformat(ci["ended"].replace("Z", "+00:00"))
diff = int((t1 - t0).total_seconds())
print(f"  started={ci['started']} ended={ci['ended']} wall_diff={diff}s ({diff//60} min {diff%60} s), recorded job duration={ci['duration']!r}")

print("\n=== 4. PROGRAMME & RUST & OPEN_HYPOTHESES_REVIEW OUTPUTS ===")
exp_text = (AR / "programme/explore_mordell5_output.txt").read_text(encoding="utf-8")
diffs = [m.group(1) for m in re.finditer(r"difference =\s*(\S+)", exp_text)]
print(f"  explore_mordell5_output.txt: {len(diffs)} points, raw diffs={diffs}, max_float={max(abs(float(x)) for x in diffs):.3e}")

o1_text = (AR / "programme/o1_mordell/o1_check_output.txt").read_text(encoding="utf-8")
o1_pts = re.findall(r"^t = (\S+)", o1_text, re.M)
o1_bnds = [x for x in re.findall(r"^\s+[FL]: .*\|diff\| <=\s+(\S+)\s+PASS$", o1_text, re.M)]
print(f"  o1_check_output.txt: pts={o1_pts}, max_bound_raw={max(o1_bnds, key=float)}")

inv_lines = (AR / "programme/involution_tower_output.txt").read_text(encoding="utf-8").splitlines()
print(f"  involution_tower_output.txt last line: {inv_lines[-1]}")

cat_out = json.loads((AR / "programme/catalan_involution_output.txt").read_text(encoding="utf-8"))
print(f"  catalan_involution_output.txt: D_coeffs={cat_out['D_coefficients']}, controls={cat_out['controls_that_must_fail']}")

rust_meta = json.loads((REPO / "dualscale/rust/elenchus_checks/OUTPUT.meta.json").read_text(encoding="utf-8"))
rust_lines = [json.loads(l) for l in (REPO / "dualscale/rust/elenchus_checks/OUTPUT.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
print(f"  Rust OUTPUT.meta.json: {rust_meta}")
for rl in rust_lines:
    print(f"    Rust row: { {k: rl[k] for k in rl if k in ('check', 'range', 'controls_failed', 'controls_total', 'ok', 'all_checks_hold_and_all_controls_fail')} }")

for fn in ["h12_n_below_160000_output.txt", "h14_D_below_100000_output.txt", "h42_m60_to_260_output.txt"]:
    p = AR / "open_hypotheses_review/outputs" / fn
    if p.exists():
        print(f"\n  --- {fn} ---")
        print("\n".join("    " + l for l in p.read_text(encoding="utf-8").splitlines()[:30]))
    else:
        print(f"  MISSING: {p}")

print("\n=== 5. AUDIT_LEAN.PY CHECK (PRINCIPLES.md E1 '22 open targets (sorry)') ===")
out = subprocess.run(["python3", str(REPO / "dualscale/ci/audit_lean.py"), "--root", str(REPO / "dualscale/lean/DualScale")],
                     capture_output=True, text=True)
print("  audit_lean.py stdout:")
for l in out.stdout.splitlines()[:25]:
    print("   ", l)

print("\n=== 6. CERTIFIED TABLE (H78, H81, H83, H87, H88) & H45/H68/H84/H85/H12/H14/H42 RESULT JSONS ===")
for hid in ["H12", "H14", "H42", "H45", "H68", "H78", "H81", "H83", "H84", "H85", "H87", "H88"]:
    d = json.loads((AR / f"results/{hid}.json").read_text(encoding="utf-8"))
    print(f"  {hid}: status={d.get('status')} before={d.get('status_before_review')} round={d.get('round')} run={d.get('run')} review={str(d.get('review_2026_12_28'))[:90]}")
