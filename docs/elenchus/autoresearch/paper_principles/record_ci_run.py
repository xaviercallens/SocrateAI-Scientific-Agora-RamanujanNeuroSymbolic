#!/usr/bin/env python3
"""Write ci_run.json: one run of the workflow lean-autoresearch on a hosted runner, from what the GitHub command line
gives.

    python3 record_ci_run.py RUN_ID

Reads `gh run view RUN_ID --json ...` and the log of the run (`gh run view RUN_ID --log`) and keeps: the run id, the
commit, the event, the conclusion, the start and end of the run and the duration of its job, the conclusion of each
step, the number of lines `Build completed successfully` and the lines that start with `PASS:` (the comparisons of
the axioms with the eight ledgers). Exit code 1, and no file written, if the run is not a completed and successful run
of lean-autoresearch or if the log does not hold exactly eight PASS lines (one per ledger). The GitHub token of the environment is not
used: `gh` uses its own login.
"""
from __future__ import annotations

import datetime
import json
import os
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO_SLUG = "xaviercallens/SocrateAI-Scientific-Agora-RamanujanNeuroSymbolic"


def gh(*args: str) -> str:
    env = {k: v for k, v in os.environ.items() if k not in ("GITHUB_TOKEN", "GH_TOKEN")}
    return subprocess.run(["gh", *args, "--repo", REPO_SLUG], check=True, capture_output=True, text=True,
                          env=env).stdout


def seconds(a: str, b: str) -> int:
    f = "%Y-%m-%dT%H:%M:%SZ"
    return int((datetime.datetime.strptime(b, f) - datetime.datetime.strptime(a, f)).total_seconds())


def main(argv: list[str]) -> int:
    if len(argv) != 1 or not argv[0].isdigit():
        print(__doc__)
        return 2
    run = json.loads(gh("run", "view", argv[0], "--json",
                        "databaseId,headSha,event,status,conclusion,workflowName,createdAt,updatedAt,jobs"))
    log = gh("run", "view", argv[0], "--log")
    lines = [re.sub(r"^\S+Z ", "", line.split("\t", 2)[-1]) for line in log.splitlines()]
    passes = [line.strip() for line in lines if line.strip().startswith("PASS:")]
    build = sum(1 for line in lines if "Build completed successfully" in line)
    if run["workflowName"] != "lean-autoresearch" or run["status"] != "completed" or run["conclusion"] != "success":
        print(f"FAIL: run {argv[0]} is {run['workflowName']}, {run['status']}, {run['conclusion']}")
        return 1
    if len(passes) != 8:
        print(f"FAIL: {len(passes)} PASS lines in the log, 8 expected")
        return 1
    job = run["jobs"][0]
    dur = seconds(job["startedAt"], job["completedAt"])
    out = {
        "run": run["databaseId"], "workflow": run["workflowName"], "commit": run["headSha"], "event": run["event"],
        "conclusion": run["conclusion"], "started": run["createdAt"], "ended": run["updatedAt"],
        "job": job["name"], "duration": f"{dur // 60} min {dur % 60} s",
        "steps": [[s["name"], s["conclusion"]] for s in job["steps"]],
        "build_lines": build, "pass_lines": passes,
        "source": "gh run view --json and gh run view --log, read by record_ci_run.py",
    }
    (HERE / "ci_run.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({k: out[k] for k in ("run", "commit", "conclusion", "duration", "build_lines", "pass_lines")},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
