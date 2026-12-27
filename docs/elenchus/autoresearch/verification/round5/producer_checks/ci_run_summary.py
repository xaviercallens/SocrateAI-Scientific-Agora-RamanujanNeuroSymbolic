#!/usr/bin/env python3
"""Summarise one run of the workflow `lean-niemeier` on a hosted runner, from its metadata and its log.

The two input files are fetched with the GitHub command line by someone who can read the repository:

  gh run view <run id> --json databaseId,workflowName,event,status,conclusion,headSha,createdAt,updatedAt,jobs,url > run.json
  gh run view <run id> --log > run.log

They are not kept in this repository (GitHub keeps the log for a limited time); this summary is, and so
is the part of the log that belongs to the step that compares the axioms, written to the third argument.

In that step the workflow runs `lake lean Niemeier/Audit.lean > "$RUNNER_TEMP/audit.out"` and then
`check_axioms.py` on that file. The log of the step therefore shows the standard error of `lake lean`
and the line printed by `check_axioms.py`; what Lean wrote to the standard output went to the file.

Usage: ci_run_summary.py <run.json> <run.log> <file to write with the log of the axioms step>
Exit code 1 if the run did not succeed or if an expected line is missing.
"""
from __future__ import annotations

import datetime
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

STAMP = re.compile(r"^\ufeff?\d{4}-\d\d-\d\dT[\d:.]+Z ")
JOB_LINE = re.compile(r"^\S+ \[\d+/\d+\] (Replayed|Ran|Built) ")


def when(text: str) -> datetime.datetime:
    return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))


def one(lines: list[str], pattern: str, what: str, problems: list[str]) -> str:
    hits = [line for line in lines if re.search(pattern, line)]
    if len(hits) != 1:
        problems.append(f"{what}: {len(hits)} lines match, 1 expected")
        return hits[0] if hits else "(missing)"
    return hits[0]


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 2
    run = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    steps: dict[str, list[str]] = defaultdict(list)
    for line in Path(argv[1]).read_text(encoding="utf-8", errors="replace").splitlines():
        parts = line.split("\t", 2)
        if len(parts) == 3:
            steps[parts[1]].append(STAMP.sub("", parts[2]))
    problems: list[str] = []

    def step(start: str) -> list[str]:
        names = [name for name in steps if name.startswith(start)]
        if len(names) != 1:
            problems.append(f"step that starts with {start!r}: {len(names)} found")
            return []
        return steps[names[0]]

    print(f"workflow: {run['workflowName']} | run {run['databaseId']} | event {run['event']} | commit {run['headSha'][:7]} | "
          f"{run['status']}, {run['conclusion']}")
    if (run["status"], run["conclusion"]) != ("completed", "success"):
        problems.append("the run did not succeed")
    for job in run["jobs"]:
        seconds = int((when(job["completedAt"]) - when(job["startedAt"])).total_seconds())
        print(f"job: {job['name']} | {job['conclusion']} | started {job['startedAt']} | ended {job['completedAt']} | "
              f"{seconds // 60} min {seconds % 60} s")
        not_ok = [s["name"] for s in job["steps"] if s["conclusion"] != "success"]
        print(f"steps: {len(job['steps'])}, of which not successful: {len(not_ok)}" + (f" ({'; '.join(not_ok)})" if not_ok else ""))
        if not_ok:
            problems.append("a step did not succeed")

    controls = step("Controls of the axiom checker")
    print("controls step | " + one(controls, r"^Ran \d+ tests in ", "line `Ran n tests`", problems)
          + " | " + one(controls, r"^(OK|FAILED.*)$", "verdict of the controls", problems))
    print("controls step | " + one(controls, r"^controls: \d+ cases ", "count line of the controls", problems))

    restore = step("Restore the build")
    exact = any(line.startswith("Cache restored from key: ") for line in restore) and not any("Cache hit for restore-key" in line for line in restore)
    restored = any(line.startswith("Cache restored successfully") for line in restore)
    print("restore step | " + ("no cache restored" if not restored else
                               "cache restored, exact key" if exact else "cache restored from the key of an earlier run (restore-key)"))

    build = step("Build (")
    print("build step | " + one(build, r"^Build completed successfully \(\d+ jobs\)\.$", "line `Build completed successfully`", problems)
          + f" | job lines: {sum('] Replayed ' in l for l in build)} Replayed, {sum('] Built ' in l for l in build)} Built"
          + " | built: " + ", ".join(re.sub(r"^.*\] Built (\S+).*$", r"\1", l) for l in build if "] Built " in l))

    axioms = step("Axioms of the theorems")
    kinds = [JOB_LINE.match(line).group(1) for line in axioms if JOB_LINE.match(line)]
    info = [line for line in axioms if line.startswith("info: ")]
    messages = [line for line in info if "depends on axioms" in line or "does not depend on any axioms" in line]
    bare = [line for line in axioms if line.startswith("'")]
    print(f"axioms step, log (standard error of `lake lean`, then the line of check_axioms.py) | {len(axioms)} lines | job lines of Lake: "
          f"{kinds.count('Replayed')} Replayed, {kinds.count('Ran')} Ran, {kinds.count('Built')} Built | lines that start with `warning: `: "
          f"{sum(line.startswith('warning: ') for line in axioms)} | lines that start with `info: `: {len(info)}, of which "
          f"`#print axioms` messages of other files: {len(messages)} | lines that start with a prime (an entry without prefix): {len(bare)}")
    print("axioms step | " + one(axioms, r"^(PASS|FAIL): ", "verdict of check_axioms.py", problems))
    if bare:
        problems.append("an entry without prefix is in the log of the axioms step")

    audit = step("Static audit of the sources")
    print("static audit step | " + one(audit, r"^Audit passed on \d+ file\(s\)\.$", "line `Audit passed`", problems))

    Path(argv[2]).write_text("\n".join(axioms) + "\n", encoding="utf-8")
    for problem in problems:
        print("WRONG: " + problem)
    verdict = one(axioms, r"^(PASS|FAIL): ", "verdict", [])
    if not problems and verdict.startswith("PASS"):
        print("RESULT: the run succeeded; on this runner the standard output of `lake lean` passed check_axioms.py, and Lake's "
              "own messages and those of the other files are in the log of the step, that is, on the standard error")
        return 0
    print("RESULT: NOT as expected")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
