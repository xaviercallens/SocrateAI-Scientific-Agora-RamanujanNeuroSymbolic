#!/usr/bin/env python3
"""Step 1 independent audit script for Round 10 (H110..H143) claims, hashes, controls, and macros."""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path

REPO = Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/review-round10-journal")
AR = REPO / "docs/elenchus/autoresearch"
IDS = [f"H{i}" for i in range(110, 144)]


def main() -> None:
    tsv_rows = {}
    with (AR / "round10_frozen_sha256.tsv").open(encoding="utf-8") as f:
        rd = csv.DictReader(f, delimiter="\t")
        for r in rd:
            tsv_rows[r["id"]] = r

    assert sorted(tsv_rows) == IDS, "TSV ids mismatch"

    hash_mismatches = []
    bug_fixes = {}
    deviations = {}
    non_failed_controls = {}
    max_sec = 0.0
    max_sec_id = ""

    for hid in IDS:
        res = json.loads((AR / "results" / f"{hid}.json").read_text(encoding="utf-8"))
        md = (AR / "hypotheses" / f"{hid}.md").read_text(encoding="utf-8")

        # Frozen text above '## Result\n'
        marker = "\n## Result\n"
        assert marker in md, f"{hid}: no ## Result marker"
        frozen_part = md[: md.index(marker) + 1]  # includes trailing newline before ## Result
        h_file = hashlib.sha256(frozen_part.encode("utf-8")).hexdigest()
        if h_file != tsv_rows[hid]["sha256_file_at_freeze"] or h_file != res["frozen_file_sha256"]:
            # Try with/without trailing newline
            frozen_part2 = md[: md.index(marker)]
            h_file2 = hashlib.sha256(frozen_part2.encode("utf-8")).hexdigest()
            if h_file2 != tsv_rows[hid]["sha256_file_at_freeze"] or h_file2 != res["frozen_file_sha256"]:
                hash_mismatches.append((hid, "file", h_file, h_file2, tsv_rows[hid]["sha256_file_at_freeze"], res["frozen_file_sha256"]))

        h_stmt = hashlib.sha256(res["statement"].strip().encode("utf-8")).hexdigest()
        h_stmt_raw = hashlib.sha256(res["statement"].encode("utf-8")).hexdigest()
        if tsv_rows[hid]["sha256_statement_text"] not in (h_stmt, h_stmt_raw) or res["frozen_statement_sha256"] != tsv_rows[hid]["sha256_statement_text"]:
            hash_mismatches.append((hid, "stmt", h_stmt, h_stmt_raw, tsv_rows[hid]["sha256_statement_text"], res["frozen_statement_sha256"]))

        if res.get("bug_fixes_after_first_run") not in (None, "None."):
            bug_fixes[hid] = res["bug_fixes_after_first_run"]
        if res.get("protocol_deviations") not in (None, "None."):
            deviations[hid] = res["protocol_deviations"]

        ctls = res["run_detail"]["controls (True = perturbed statement still holds)"]
        held = {k: v for k, v in ctls.items() if v is not False}
        if held:
            non_failed_controls[hid] = {
                "held": held,
                "controls_field": res.get("controls"),
                "status_note": res.get("status_note"),
                "has_design_error_word": ("design error" in res.get("status_note", "").lower()
                                          or "design error" in res.get("controls", "").lower()),
            }

        sec = float(res["run"]["seconds"])
        if sec > max_sec:
            max_sec = sec
            max_sec_id = hid

    # Check H125 and H126 sharper 2-factor majorant at sigma = 2.2 and sigma = 3.3
    h125 = json.loads((AR / "results/H125.json").read_text(encoding="utf-8"))
    m1_22_hi = h125["run_detail"]["M_1(2.15), M_1(2.2), M_1(2.3), M_1(2.4) (display of the enclosures)"][1][1]
    x_22 = 2.0 ** (-2.2)
    sharp_m1_22 = m1_22_hi * (1.0 - x_22) / (1.0 + x_22)

    h126 = json.loads((AR / "results/H126.json").read_text(encoding="utf-8"))
    m0_33_hi = h126["run_detail"]["M_0(3.3), M_0(3.35), M_0(3.4), M_0(3.45) (display of the enclosures)"][0][1]
    x_33 = 2.0 ** (-3.3)
    sharp_m0_33 = m0_33_hi * (1.0 - x_33) / (1.0 + x_33)

    report = {
        "hash_mismatches": hash_mismatches,
        "max_seconds": {"id": max_sec_id, "seconds": max_sec, "printed_TenMaxSeconds": f"{max_sec:.0f}"},
        "bug_fixes_after_first_run": bug_fixes,
        "protocol_deviations": deviations,
        "non_failed_controls": non_failed_controls,
        "H123_D4_counterexample_to_prose_rule": h123_check(),
        "H125_sharper_2factor_at_2.2": {"M1_2.2_upper": m1_22_hi, "factor_(1-x)/(1+x)": (1 - x_22) / (1 + x_22), "true_majorant_at_2.2": sharp_m1_22},
        "H126_sharper_2factor_at_3.3": {"M0_3.3_upper": m0_33_hi, "factor_(1-x)/(1+x)": (1 - x_33) / (1 + x_33), "true_majorant_at_3.3": sharp_m0_33},
    }
    print(json.dumps(report, indent=2))


def h123_check() -> dict:
    h123 = json.loads((AR / "results/H123.json").read_text(encoding="utf-8"))
    out = {}
    for name, c in h123["run_detail"]["cases"].items():
        n1, n2 = c["first two layers (n1, n2)"]
        p = c["p"]
        # check if n2/n1 is a power of p
        ratio = n2 / n1
        k = round(math.log(ratio, p))
        is_power = (n1 * (p ** k) == n2)
        if is_power != c["agree"]:
            out[name] = {"n1_n2": [n1, n2], "p": p, "ratio_is_power_of_p": is_power, "agree": c["agree"], "a(n1)_a(n2)": c["a(n1), a(n2)"], "N": c["N (coefficients in X)"]}
    return out


if __name__ == "__main__":
    main()
