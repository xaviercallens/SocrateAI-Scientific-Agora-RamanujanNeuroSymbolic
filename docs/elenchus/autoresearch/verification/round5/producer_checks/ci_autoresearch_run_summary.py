#!/usr/bin/env python3
"""Summary of one run of the workflow lean-autoresearch, from what the GitHub command line gives.

    gh run view <id> --json workflowName,headSha,event,status,conclusion,createdAt,updatedAt,jobs,databaseId,url > run.json
    gh run view <id> --log > run.log
    python3 ci_autoresearch_run_summary.py run.json run.log > raw/ci_run_<id>.txt

Exit code 1 if the run, one of its steps or one of the expected lines of its log is missing or not successful.
"""
from __future__ import annotations

import datetime
import json
import re
import sys
from pathlib import Path


def main() -> int:
    run = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    # a log line is: job <tab> step <tab> timestamp, one space, message
    messages = [re.sub(r"^\S+ ", "", line.split("\t", 2)[2]) for line in
                Path(sys.argv[2]).read_text(encoding="utf-8", errors="replace").splitlines() if line.count("\t") >= 2]
    ok = run["workflowName"] == "lean-autoresearch" and run["status"] == "completed" and run["conclusion"] == "success"
    print(f"workflow: {run['workflowName']} | run {run['databaseId']} | event {run['event']} | commit {run['headSha'][:7]} | "
          f"{run['status']}, {run['conclusion']}")
    ok &= len(run["jobs"]) == 1
    job = run["jobs"][0]
    stamp = lambda t: datetime.datetime.strptime(t, "%Y-%m-%dT%H:%M:%SZ")
    seconds = int((stamp(job["completedAt"]) - stamp(job["startedAt"])).total_seconds())
    print(f"job: {job['name']} | {job['conclusion']} | started {job['startedAt']} | ended {job['completedAt']} | "
          f"{seconds // 60} min {seconds % 60} s")
    failed = [s["name"] for s in job["steps"] if s["conclusion"] != "success"]
    print(f"steps: {len(job['steps'])}, of which not successful: {len(failed)}")
    ok &= not failed
    audit = [m for m in messages if m.startswith("ok: Round5Audit.lean lists ")]
    print("audit file step | " + (audit[0] if len(audit) == 1 else "LINE NOT FOUND"))
    ok &= len(audit) == 1
    built = [re.search(r"Built DualScale\.Elenchus\.Autoresearch\.(H\d\d) \(([\d.]+m?s)\)", m) for m in messages]
    built = [(b.group(1), b.group(2)) for b in built if b]
    done = [m for m in messages if re.fullmatch(r"Build completed successfully \(\d+ jobs\)\.", m)]
    print("build step | modules compiled by Lake, with the time Lake prints: " + ", ".join(f"{n} ({t})" for n, t in built)
          + f" | `{done[0] if done else 'LINE NOT FOUND'}` printed {len(done)} times")
    ok &= [n for n, _ in built] == ["H61", "H65", "H76"] and len(done) == 3
    replayed = sum("Replayed Mathlib" in m for m in messages)
    print(f"build step | lines that say Lake compiled a module of Mathlib: {sum(bool(re.search(r'Built Mathlib', m)) for m in messages)}"
          f" | lines `Replayed Mathlib...`: {replayed}")
    verdict = [m for m in messages if m.startswith("PASS: ")]
    print("axioms step | " + (verdict[0] if len(verdict) == 1 else "LINE NOT FOUND"))
    ok &= len(verdict) == 1 and "68 entries, identical to the ledger" in verdict[0]
    replays = [m.split()[-1].rsplit(".", 1)[-1] for m in messages if m.startswith("replaying DualScale.Elenchus.Autoresearch.")]
    print("replay step | leanchecker printed `replaying` for: " + ", ".join(replays) + " | the step succeeded, so each call ended with exit code 0")
    ok &= replays == ["H61", "H65", "H76"]
    sorry = [m for m in messages if "sorry" in m.lower() and "grep" not in m and "mentions sorry" not in m and "no sorry" not in m]
    print(f"lines of the log that mention sorry, outside the text of the step that looks for it: {len(sorry)}")
    ok &= not sorry
    print("RESULT: the run succeeded; H61, H65 and H76 were compiled, checked against the ledger and replayed on a hosted runner"
          if ok else "RESULT: FAILURE")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
