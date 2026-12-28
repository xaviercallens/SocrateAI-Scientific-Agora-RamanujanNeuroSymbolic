#!/usr/bin/env python3
"""Step 3: Compare rerun outputs against experiments/outputs_round11/ and results/H144..H149.json."""
import json
import pathlib

REPO = pathlib.Path("/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/round11-reading")
OUT = pathlib.Path("/mnt/data/xdev-cache/agora-wt/agy-round11-out")
RERUN = OUT / "rerun_outputs"
ORIG_OUT = REPO / "docs/elenchus/autoresearch/experiments/outputs_round11"
RES_DIR = REPO / "docs/elenchus/autoresearch/results"


def strip_seconds(d: dict) -> dict:
    return {k: v for k, v in d.items() if k != "seconds"}


def main() -> None:
    exit_codes = {}
    for line in (RERUN / "exit_codes.tsv").read_text(encoding="utf-8").splitlines()[1:]:
        script, ec, wall = line.split("\t")
        exit_codes[script] = {"exit_code": int(ec), "wall_sec": float(wall)}

    comparisons = {}
    for n in range(144, 150):
        hid = f"H{n}"
        sname = f"h{n}"
        rerun_raw = (RERUN / f"{sname}.out").read_text(encoding="utf-8").strip()
        rerun_err = (RERUN / f"{sname}.err").read_text(encoding="utf-8").strip()
        orig_raw = (ORIG_OUT / f"{hid}.json").read_text(encoding="utf-8").strip()
        res_json = json.loads((RES_DIR / f"{hid}.json").read_text(encoding="utf-8"))

        rerun_obj = json.loads(rerun_raw)
        orig_obj = json.loads(orig_raw)

        expected_ec = 0 if orig_obj["ok"] else 2
        actual_ec = exit_codes[f"{sname}.py"]["exit_code"]

        # Compare against results/H14N.json run and run_detail
        res_run_no_sec = strip_seconds(res_json["run"])
        rerun_run_no_sec = strip_seconds({k: v for k, v in rerun_obj.items() if k != "detail"})

        comparisons[hid] = {
            "exit_code": actual_ec,
            "expected_exit_code": expected_ec,
            "exit_code_matches": (actual_ec == expected_ec),
            "stderr_empty": (rerun_err == ""),
            "matches_outputs_round11_modulo_seconds": (strip_seconds(rerun_obj) == strip_seconds(orig_obj)),
            "matches_results_run_modulo_seconds": (rerun_run_no_sec == res_run_no_sec),
            "matches_results_run_detail": (rerun_obj["detail"] == res_json["run_detail"]),
            "orig_seconds": orig_obj["seconds"],
            "rerun_seconds": rerun_obj["seconds"],
        }

    # Also compare h146_after_run.py output (lines 2..end; line 1 is h146.py JSON with seconds)
    ar_rerun_lines = (RERUN / "h146_after_run.out").read_text(encoding="utf-8").strip().splitlines()
    ar_orig_lines = (ORIG_OUT / "h146_after_run_output.txt").read_text(encoding="utf-8").strip().splitlines()
    ar_err = (RERUN / "h146_after_run.err").read_text(encoding="utf-8").strip()
    comparisons["h146_after_run"] = {
        "exit_code": exit_codes["h146_after_run.py"]["exit_code"],
        "stderr_empty": (ar_err == ""),
        "line1_json_matches_modulo_seconds": (
            strip_seconds(json.loads(ar_rerun_lines[0])) == strip_seconds(json.loads(ar_orig_lines[0]))
        ),
        "genome_lines_exact_match": (ar_rerun_lines[1:] == ar_orig_lines[1:]),
    }

    out_path = OUT / "step3_compare_outputs.json"
    out_path.write_text(json.dumps(comparisons, indent=2), encoding="utf-8")
    print(json.dumps(comparisons, indent=2))


if __name__ == "__main__":
    main()
