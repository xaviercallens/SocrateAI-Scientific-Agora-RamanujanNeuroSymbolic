#!/usr/bin/env python3
"""Step 5 & 6 helper: Type-strict comparison of live re-runs and all 9 stored outputs vs results/log."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round13-review")
AUTORES = REPO / "docs/elenchus/autoresearch"
OUT_R13 = AUTORES / "experiments/outputs_round13"
RES_DIR = AUTORES / "results"
OUT = Path("/mnt/data/xdev-cache/agora-wt/agy-round13-out")


def strict_equal(a: object, b: object, path: str = "$", ignore_keys: set[str] | None = None) -> list[str]:
    ignore_keys = ignore_keys or set()
    if type(a) is not type(b):
        return [f"{path}: type {type(a).__name__} ({a!r}) != {type(b).__name__} ({b!r})"]
    if isinstance(a, dict):
        diffs: list[str] = []
        ka = set(a) - ignore_keys
        kb = set(b) - ignore_keys
        if ka != kb:
            diffs.append(f"{path}: dict keys differ: only_a={sorted(ka - kb)}, only_b={sorted(kb - ka)}")
        for k in sorted(ka & kb):
            diffs.extend(strict_equal(a[k], b[k], f"{path}.{k}", ignore_keys))
        return diffs
    if isinstance(a, list):
        if len(a) != len(b):
            return [f"{path}: list len {len(a)} != {len(b)}"]
        diffs = []
        for i, (xa, xb) in enumerate(zip(a, b)):
            diffs.extend(strict_equal(xa, xb, f"{path}[{i}]", ignore_keys))
        return diffs
    if a != b:
        return [f"{path}: {a!r} != {b!r}"]
    return []


def main() -> int:
    # Self-test strict_equal against mutants (True vs 1, 1 vs 1.0, missing key)
    assert strict_equal(True, 1) != []
    assert strict_equal(1, 1.0) != []
    assert strict_equal({"a": [1, True]}, {"a": [1, True]}) == []

    failures: list[str] = []

    # 1. Compare live re-runs against outputs_round13
    rerun_exits: dict[str, int] = {}
    for ln in (OUT / "step5_exit_codes.tsv").read_text().splitlines():
        if ln.strip():
            hid, code_s = ln.split("\t")
            rerun_exits[hid] = int(code_s)

    stored_exits: dict[str, int] = {}
    for ln in (OUT_R13 / "exit_codes.tsv").read_text().splitlines():
        if ln.strip():
            parts = ln.split("\t")
            stored_exits[parts[0]] = int(parts[1])

    print("=== 1. Comparing live re-runs against experiments/outputs_round13/ ===")
    for hid in sorted(rerun_exits):
        rerun_path = OUT / f"step5_{hid.lower()}_rerun.json"
        stderr_path = OUT / f"step5_{hid.lower()}_stderr.txt"
        stored_path = OUT_R13 / f"{hid}.json"

        rerun_obj = json.loads(rerun_path.read_text(encoding="utf-8"))
        stored_obj = json.loads(stored_path.read_text(encoding="utf-8"))
        stderr_bytes = stderr_path.read_bytes()

        diffs = strict_equal(rerun_obj, stored_obj, ignore_keys={"seconds"})
        ec_ok = rerun_exits[hid] == stored_exits[hid]
        stderr_ok = len(stderr_bytes) == 0

        print(
            f"  [{hid}] exit_code={rerun_exits[hid]} (stored={stored_exits[hid]}, match={ec_ok}), "
            f"stderr_empty={stderr_ok}, seconds={rerun_obj['seconds']}s (stored={stored_obj['seconds']}s), "
            f"strict_json_diffs={len(diffs)}"
        )
        if not ec_ok:
            failures.append(f"{hid}: rerun exit code {rerun_exits[hid]} != stored {stored_exits[hid]}")
        if not stderr_ok:
            failures.append(f"{hid}: non-empty stderr on rerun: {stderr_bytes[:200]!r}")
        if diffs:
            failures.extend(f"{hid} rerun vs stored: {d}" for d in diffs[:10])

    # 2. Cross-check all 9 outputs_round13/H153..H161.json vs results/H153..H161.json and log_round13.tsv
    print("\n=== 2. Cross-checking all 9 outputs_round13 vs results/*.json and log_round13.tsv ===")
    log_rows: dict[str, list[str]] = {}
    for ln in (AUTORES / "log_round13.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        if ln.strip():
            cols = ln.split("\t")
            log_rows[cols[0]] = cols

    expected_statuses = {
        "H153": "known",
        "H154": "inconclusive",
        "H155": "inconclusive",
        "H156": "false",
        "H157": "false",
        "H158": "false",
        "H159": "known",
        "H160": "known",
        "H161": "keep",
    }

    for num in range(153, 162):
        hid = f"H{num}"
        raw_out = json.loads((OUT_R13 / f"{hid}.json").read_text(encoding="utf-8"))
        res_obj = json.loads((RES_DIR / f"{hid}.json").read_text(encoding="utf-8"))
        stderr_sz = (OUT_R13 / f"h{num}_stderr.txt").stat().st_size

        # Compare raw_out (minus detail) against res_obj["run"]
        raw_run = {k: v for k, v in raw_out.items() if k != "detail"}
        diffs_run = strict_equal(raw_run, res_obj["run"])
        diffs_det = strict_equal(raw_out["detail"], res_obj["run_detail"])

        # Check exit code convention: 1 if cf != ct else (0 if ok else 2)
        want_ec = 1 if raw_out["controls_failed"] != raw_out["controls_total"] else (0 if raw_out["ok"] else 2)
        ec_ok = (stored_exits[hid] == res_obj["exit_code"] == want_ec)

        # Check status
        st = res_obj["status"]
        st_ok = st == expected_statuses[hid]

        # Check log_round13.tsv metric line
        sb = res_obj["score_breakdown"]
        want_metric = (
            f"ok={raw_out['ok']}; {raw_out['cases']} cases; "
            f"controls false {raw_out['controls_failed']}/{raw_out['controls_total']}; "
            f"{raw_out['seconds']} s; score {res_obj['score']} (E{sb['E']} N{sb['N']} V{sb['V']} F{sb['F']})"
        )
        got_metric = log_rows[hid][3]
        want_disp = "kept" if st == "keep" else f"discarded ({st})"
        got_disp = log_rows[hid][4]
        score_sum_ok = sum(sb.values()) == res_obj["score"]

        print(
            f"  [{hid}] status={st} (ok={st_ok}), exit={res_obj['exit_code']} (ok={ec_ok}), "
            f"run_diffs={len(diffs_run)}, detail_diffs={len(diffs_det)}, "
            f"log_metric_ok={got_metric == want_metric}, log_disp_ok={got_disp == want_disp}, "
            f"score_sum_ok={score_sum_ok}, stderr_0={stderr_sz == 0}"
        )

        if diffs_run or diffs_det:
            failures.append(f"{hid}: raw output vs results/{hid}.json diffs: {diffs_run + diffs_det}")
        if not ec_ok:
            failures.append(f"{hid}: exit code mismatch stored={stored_exits[hid]} res={res_obj['exit_code']} want={want_ec}")
        if not st_ok:
            failures.append(f"{hid}: unexpected status {st}")
        if got_metric != want_metric or got_disp != want_disp:
            failures.append(f"{hid}: log_round13.tsv mismatch got=({got_metric!r}, {got_disp!r}) want=({want_metric!r}, {want_disp!r})")
        if not score_sum_ok:
            failures.append(f"{hid}: score breakdown {sb} != {res_obj['score']}")
        if stderr_sz != 0:
            failures.append(f"{hid}: stored stderr not empty ({stderr_sz} bytes)")

    if failures:
        print("\nFAILURES:")
        for f in failures:
            print(" -", f)
        return 1

    print("\nALL STEP 5 RE-RUN AND OUTPUT CONSISTENCY CHECKS PASSED.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
