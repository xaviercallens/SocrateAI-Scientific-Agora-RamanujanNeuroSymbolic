#!/usr/bin/env python3
"""Run `lake comparator` on the four configurations of this directory and check each verdict.

One configuration must be accepted. Three must be rejected, each for its own reason: exit code 1
alone is not enough, because a failed build also gives 1.

Usage:  python3 comparator/run_comparator.py              (from dualscale/lean-niemeier, after `lake build`)
        python3 comparator/run_comparator.py --self-test  (no Lean needed)

`lake comparator` hides the home directory from the build, except the package itself. This package
reads `../lean`, so it must be run from a path outside the home directory (see README.md).
"""
from __future__ import annotations

import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
TAU = r"DualScale\.Elenchus\.Autoresearch\.TauCongruences\.tauSeries"

# configuration -> (expected exit code, line that the output must hold)
EXPECTED: dict[str, tuple[int, str]] = {
    "accept": (0, r"^Your solution is okay!$"),
    "reject_statement": (
        1,
        r"theorem statement do not match: '?DualScale\.Niemeier\.Ramanujan\.tau_mod36'?$",
    ),
    "reject_definition": (1, rf"Const does not match between challenge and target '?{TAU}'?$"),
    "reject_axiom": (1, r"Illegal axiom detected: '?Classical\.choice'?$"),
}


def judge(name: str, code: int, output: str) -> str | None:
    """None if the verdict is the expected one, otherwise the problem."""
    want, pattern = EXPECTED[name]
    if code != want:
        return f"exit code {code}, expected {want}"
    if not re.search(pattern, output, re.MULTILINE):
        return f"exit code {code} as expected, but no line matches {pattern}"
    return None


def self_test() -> int:
    tau = TAU.replace("\\", "")
    good = {
        "accept": (0, "Lean default kernel accepts the solution\nYour solution is okay!\n"),
        "reject_statement": (1, "error: Challenge and solution theorem statement do not match: "
                                "'DualScale.Niemeier.Ramanujan.tau_mod36'\n"),
        "reject_definition": (1, f"error: Const does not match between challenge and target '{tau}'\n"),
        "reject_axiom": (1, "error: Illegal axiom detected: 'Classical.choice'\n"),
    }
    build_failure = (1, "error: build failed\nerror: Child exited with 1\n")
    bad = 0
    for name in EXPECTED:
        for source, (code, output) in {**good, "build failure": build_failure}.items():
            ok = judge(name, code, output) is None
            if ok != (source == name):
                bad += 1
                print(f"WRONG: {name} judged on the output of {source}: accepted={ok}")
    print("self-test: " + ("failed" if bad else "20 cases, all as expected"))
    return 1 if bad else 0


def main() -> int:
    if sys.argv[1:] == ["--self-test"]:
        return self_test()
    if sys.argv[1:]:
        print(__doc__)
        return 2
    problems = 0
    for name in EXPECTED:
        start = time.monotonic()
        run = subprocess.run(
            ["lake", "comparator", "--config", str((HERE / f"{name}.json").relative_to(HERE.parent))],
            cwd=HERE.parent, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors="replace",
        )
        problem = judge(name, run.returncode, run.stdout)
        verdict = "as expected" if problem is None else f"PROBLEM: {problem}"
        print(f"=== {name}: {verdict} ({time.monotonic() - start:.0f} s)", flush=True)
        # The verdict lines; the whole tail if something is wrong. Export lines are very long.
        lines = [l[:300] for l in run.stdout.splitlines()]
        shown = lines[-60:] if problem else [l for l in lines if re.search(r"^error|kernel|okay", l)]
        print("\n".join("    " + l for l in shown), flush=True)
        problems += problem is not None
    print(f"{len(EXPECTED) - problems} of {len(EXPECTED)} verdicts as expected")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
