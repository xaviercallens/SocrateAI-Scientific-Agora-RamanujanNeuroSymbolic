#!/usr/bin/env python3
"""Summarise the verifier's own inputs (third and fourth looks) run on the current `check_axioms.py`.

The six files read here are the outputs of the verifier's scripts, run by the producer with one line
changed in each, the path of the workspace, which was pointed to a folder that holds the current
version of the checker (the third version, tightened after the fourth look):

  third look   v2_agy_delta3/scripts/step1_attack_check_axioms.py, step2_new_attacks.py, step4_wording_audit.py
  fourth look  v2_agy_delta4/scripts/step1_bad_inputs.py, step2_clean_and_evidence.py, step4_wording_audit.py

In the stored outputs the path of that folder is written `<workspace>`. The third look's first script
holds the inputs of the second look, and the fourth look's first script runs the bad inputs of the
second and third looks again, so some inputs are counted in two files; the counts below are per file.

The verifier's expectation is kept as it wrote it. The current version refuses build logs and any
shape that Lean does not print; the inputs that the verifier expects accepted and that are of that
kind are listed with the reason. Exit code 1 if an input that the verifier expects refused passes,
or if an input is refused that is not in that list.
Usage: summarise_verifier_inputs.py   (reads raw/verifier_look*_on_current_version.txt next to it)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

RAW = Path(__file__).resolve().parent / "raw"
BY_DESIGN = {
    "C02": "entries with a line break after the colon and after the opening bracket: Lean does not print that shape",
    "C04": "a build log (entries with Lake's prefix): no longer read",
    "NC01": "a build log with warnings: no longer read",
    "NC02": "a build log whose path holds a space: no longer read",
    "NC04": "entries with a `<file>:<line>:<col>: info:` prefix: Lean prints an info message without prefix",
    "NC06": "a build log with a warning: no longer read",
    "W09": "the output with warnings of other files in front: refused; in the run kept in `lake_streams.txt` Lake wrote "
           "them to the standard error, which the workflow does not redirect to the file",
    "W10": "the same, with a warning on two lines",
    "CL01": "the ledger itself given as the output: its `#` comments are accepted in the ledger only (the producer's brief "
            "wrongly listed this input as one that must pass)",
    "CL10": "the output of `build_local.py Niemeier.Audit` when it also compiles an import: the messages of that import are "
            "in it; the docstring now says so",
    "SW02": "the same input as CL10, as a probe of the docstring",
}


def blocks(text: str) -> list[tuple[str, bool, bool]]:
    """(identifier, the verifier expects it accepted, it is accepted) for each input of one output file."""
    found: list[tuple[str, bool, bool]] = []
    for line in text.splitlines():
        head = re.match(r"\[(\w+)\] ", line)
        if not head:
            continue
        ident = head.group(1)
        if m := re.search(r"\] exp=(\d) obs=(\d) ", line):                      # fourth look, wording probes
            found.append((ident, m.group(1) == "0", m.group(2) == "0"))
        elif m := re.search(r"\[(REQUIRED_CLEAN|DELIBERATE_REFUSAL)\] \[[^\]]+\] rc=(\d)", line):   # fourth look, step 2
            found.append((ident, m.group(1) == "REQUIRED_CLEAN", m.group(2) == "0"))
        elif m := re.search(r"\[(?:PRIOR_\w+|NEW)\] \[[^\]]+\] \[[^\]]+\] rc=(\d)", line):      # fourth look, step 1
            found.append((ident, False, m.group(1) == "0"))
        elif re.search(r"\[(BAD|CLEAN|REAL)\]", line) or "CLAIM" in line:           # third look: verdict on later lines
            found.append((ident, None, None))  # type: ignore[arg-type]
    return found


def third_look(text: str) -> list[tuple[str, bool, bool]]:
    found: list[tuple[str, bool, bool]] = []
    for ident, kind, body in re.findall(r"^\[(\w+)\] \[([^\]]+)\](?: \[[^\]]+\])? \([\d.]+s\)\n((?:  .*\n)+)", text, flags=re.M):
        if m := re.search(r"Expected:\s+rc=(\d) \| Observed: rc=(\d)", body):
            found.append((ident, m.group(1) == "0", m.group(2) == "0"))
        else:
            observed = re.search(r"Observed:\s+\w+ \(rc=(\d)\)", body).group(1)
            found.append((ident, kind in ("CLEAN", "REAL"), observed == "0"))
    return found


def main() -> int:
    wrong: list[str] = []
    refused: list[str] = []
    totals = [0, 0, 0, 0]
    for name in ("look3_step1", "look3_step2", "look3_step4", "look4_step1", "look4_step2", "look4_step4"):
        text = (RAW / f"verifier_{name}_on_current_version.txt").read_text(encoding="utf-8")
        rows = third_look(text) if name.startswith("look3") else blocks(text)
        if not rows or any(expected is None for _, expected, _ in rows):
            wrong.append(f"{name}: output not understood")
            continue
        bad = [r for r in rows if not r[1]]
        clean = [r for r in rows if r[1]]
        counts = [sum(1 for r in bad if not r[2]), len(bad), sum(1 for r in clean if r[2]), len(clean)]
        totals = [a + b for a, b in zip(totals, counts)]
        print(f"{name}: {len(rows)} inputs; refused {counts[0]} of the {counts[1]} that the verifier expects refused; "
              f"accepted {counts[2]} of the {counts[3]} that it expects accepted")
        wrong += [f"{name} {r[0]}: must be refused, passes" for r in bad if r[2]]
        refused += [r[0] for r in clean if not r[2]]
    refused = list(dict.fromkeys(refused))
    print(f"inputs that the verifier expects accepted and that the current version refuses: {len(refused)}")
    for ident in refused:
        if ident in BY_DESIGN:
            print(f"  {ident}: {BY_DESIGN[ident]}")
        else:
            wrong.append(f"{ident}: refused, and not in the list of inputs refused on purpose")
    wrong += [f"{ident}: listed as refused on purpose, but accepted" for ident in BY_DESIGN if ident not in refused]
    print(f"total over the six files: {totals[0]} of {totals[1]} refused; {totals[2]} of {totals[3]} accepted")
    for line in wrong:
        print("WRONG: " + line)
    print("RESULT: " + ("as expected" if not wrong else "NOT as expected"))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
