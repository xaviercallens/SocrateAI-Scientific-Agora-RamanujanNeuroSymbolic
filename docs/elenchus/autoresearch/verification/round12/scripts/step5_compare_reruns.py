#!/usr/bin/env python3
"""Step 5: Compare live re-runs of h150.py, h151.py, h152.py, and h150_h152_after_run.py
against experiments/outputs_round12/ and results/H150..H152.json (type-strict, excluding runtime seconds);
verify p031-06 and p031-07 in docs/elenchus/rama/ledger_candidates.jsonl;
inspect p050-15..20 in sequences.json; and derive the algebraic form of the two refused m=3 components!"""
import json
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round12-reading")
OUT = Path("/mnt/data/xdev-cache/agora-wt/agy-round12-out")
EXP_OUT = REPO / "docs/elenchus/autoresearch/experiments/outputs_round12"
RES_DIR = REPO / "docs/elenchus/autoresearch/results"


def strict_equal(a, b, ignore_keys=("seconds",)) -> bool:
    if type(a) is not type(b):
        return False
    if isinstance(a, dict):
        ka = {k for k in a if k not in ignore_keys}
        kb = {k for k in b if k not in ignore_keys}
        return ka == kb and all(strict_equal(a[k], b[k], ignore_keys) for k in ka)
    if isinstance(a, list):
        return len(a) == len(b) and all(strict_equal(x, y, ignore_keys) for x, y in zip(a, b))
    return a == b


def main() -> None:
    print("=== 1. STRICT COMPARISON OF LIVE RE-RUNS AGAINST STORED OUTPUTS & RESULT FILES ===")
    for hid, num, expected_rc in (("H150", "150", 2), ("H151", "151", 0), ("H152", "152", 2)):
        rerun_path = OUT / f"step5_h{num}_rerun.json"
        stderr_path = OUT / f"step5_h{num}_stderr.txt"
        stored_out_path = EXP_OUT / f"{hid}.json"
        stored_stderr_path = EXP_OUT / f"h{num}_stderr.txt"
        res_path = RES_DIR / f"{hid}.json"

        rerun = json.loads(rerun_path.read_text(encoding="utf-8"))
        stored_out = json.loads(stored_out_path.read_text(encoding="utf-8"))
        res_doc = json.loads(res_path.read_text(encoding="utf-8"))

        stderr_txt = stderr_path.read_text(encoding="utf-8")
        stored_stderr_txt = stored_stderr_path.read_text(encoding="utf-8")

        eq_out = strict_equal(rerun, stored_out)
        # Compare rerun["detail"] vs res_doc["run_detail"] (excluding added "after_run (...)" key in H150/H152)
        res_detail_clean = {k: v for k, v in res_doc["run_detail"].items() if not k.startswith("after_run")}
        eq_res_detail = strict_equal(rerun["detail"], res_detail_clean)
        rerun_meta = {k: v for k, v in rerun.items() if k != "detail"}
        eq_res_run = strict_equal(rerun_meta, res_doc["run"])

        print(
            f"[{hid}] rerun==outputs_round12/{hid}.json: {eq_out} | "
            f"rerun.detail==results/{hid}.json[run_detail]: {eq_res_detail} | "
            f"rerun_meta==results/{hid}.json[run]: {eq_res_run} | "
            f"stderr_empty: {stderr_txt == '' == stored_stderr_txt} | "
            f"seconds(stored={stored_out['seconds']}, rerun={rerun['seconds']})"
        )
        assert eq_out and eq_res_detail and eq_res_run and stderr_txt == ""

    # Compare after_run
    after_rerun = json.loads((OUT / "step5_after_run_rerun.json").read_text(encoding="utf-8"))
    after_stored = json.loads((EXP_OUT / "after_run_output.txt").read_text(encoding="utf-8"))
    res150_after = json.loads((RES_DIR / "H150.json").read_text(encoding="utf-8"))["run_detail"][
        "after_run (experiments/h150_h152_after_run.py)"
    ]
    res152_after = json.loads((RES_DIR / "H152.json").read_text(encoding="utf-8"))["run_detail"][
        "after_run (experiments/h150_h152_after_run.py)"
    ]
    print(
        f"[after_run] rerun==after_run_output.txt: {strict_equal(after_rerun, after_stored)} | "
        f"==H150[after_run]: {strict_equal(after_rerun, res150_after)} | "
        f"==H152[after_run]: {strict_equal(after_rerun, res152_after)}"
    )
    assert strict_equal(after_rerun, after_stored)
    assert strict_equal(after_rerun, res150_after)
    assert strict_equal(after_rerun, res152_after)

    # 2. Check ledger_candidates.jsonl and ledger_near_misses.jsonl for p031-06 and p031-07
    print("\n=== 2. CHECKING docs/elenchus/rama/ledger_candidates.jsonl & ledger_near_misses.jsonl ===")
    cands = [
        json.loads(line)
        for line in (REPO / "docs/elenchus/rama/ledger_candidates.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    near = [
        json.loads(line)
        for line in (REPO / "docs/elenchus/rama/ledger_near_misses.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    cand_by_id = {c["id"]: c for c in cands}
    near_by_id = {c["id"]: c for c in near}
    for pid in ("p031-06", "p031-07"):
        print(f"  {pid} in ledger_candidates.jsonl: {pid in cand_by_id}, in ledger_near_misses.jsonl: {pid in near_by_id}")
        print(f"    candidate record: {cand_by_id.get(pid)}")

    # Check how many of the 28 compiled_specs were in ledger_candidates vs ledger_near_misses vs neither!
    specs = json.loads((REPO / "docs/elenchus/rama/compiled_specs.json").read_text(encoding="utf-8"))["specs"]
    in_cand = [s["id"] for s in specs if s["id"] in cand_by_id]
    in_near = [s["id"] for s in specs if s["id"] in near_by_id]
    in_other = [s["id"] for s in specs if s["id"] not in cand_by_id and s["id"] not in near_by_id]
    print(f"  Of 28 specs in compiled_specs.json:")
    print(f"    already in v1 ledger_candidates.jsonl ({len(in_cand)}): {in_cand}")
    print(f"    in v1 ledger_near_misses.jsonl ({len(in_near)}): {in_near}")
    print(f"    in neither ({len(in_other)}): {in_other}")

    # 3. Inspect page-50 entries p050-15..20 in sequences.json!
    seqs = json.loads((REPO / "docs/elenchus/lost_notebook/sequences.json").read_text(encoding="utf-8"))
    print("\n=== 3. ALL PAGE-50 ENTRIES IN sequences.json ===")
    for k in sorted(seqs):
        if k.startswith("p050"):
            print(f"  {k}: kind={seqs[k].get('kind')}, latex={seqs[k].get('latex')}")


if __name__ == "__main__":
    main()
