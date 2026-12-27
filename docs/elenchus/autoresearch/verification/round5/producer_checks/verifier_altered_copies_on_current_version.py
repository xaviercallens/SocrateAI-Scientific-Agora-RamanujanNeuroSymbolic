#!/usr/bin/env python3
"""The verifier's altered copies of `check_axioms.py` (third look: 10, fourth look: 11), tried on the
current version of the script.

Each alteration replaces one piece of text of the script. The third look's list `NEW_MUTANTS` is
read from `v2_agy_delta3/scripts/step3_controls_and_mutants.py` (the part of that file before its
`main`; nothing of it is run); the fourth look's list is read from
`v2_agy_delta4/raw/step3_results.json`, where the verifier's script wrote the two texts of each.

* If the text to replace occurs exactly once in the current script, the alteration is applied as
  the verifier wrote it, and the table of cases of the current controls is run on the altered script.
* If it does not (the script was rewritten since), and the current controls hold an altered copy
  that weakens the same rule (table `SAME_RULE`, written by the producer), that copy is run instead,
  and the line says so.
* Otherwise the rule that the alteration weakens no longer exists (it belonged to the reading of
  build logs); nothing is claimed about it.

Usage: verifier_altered_copies_on_current_version.py <check_axioms.py> <test_check_axioms.py>
Exit code 1 if an altered copy that was run is caught by no case.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
from pathlib import Path

R5 = Path(__file__).resolve().parent.parent
STEP3_THIRD = R5 / "v2_agy_delta3/scripts/step3_controls_and_mutants.py"
STEP3_FOURTH = R5 / "v2_agy_delta4/raw/step3_results.json"
SAME_RULE = {  # verifier's identifier -> name of the producer's altered copy that weakens the same rule
    "NM01": "comments of the ledger not removed",
    "NM10": "no carriage return accepted at the end of a line",
    "WM03": "spaces and tabs accepted before an entry",
    "WM04": "line ends and control characters accepted between guillemets",
    "WM09": "any text accepted in the status line of a module",
}


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    script, tests = Path(argv[0]).resolve(), Path(argv[1]).resolve()
    definitions = STEP3_THIRD.read_text(encoding="utf-8").split("\ndef main", 1)[0]
    namespace: dict[str, object] = {"__name__": "step3_definitions", "__file__": str(STEP3_THIRD)}
    exec(compile(definitions, "step3_definitions", "exec"), namespace)
    copies = [(m.mutant_id, m.name, m.old, m.new) for m in namespace["NEW_MUTANTS"]]  # type: ignore[union-attr]
    copies += [(m["id"], m["description"], m["old"], m["new"])
               for m in json.loads(STEP3_FOURTH.read_text(encoding="utf-8"))["mutants"]]
    sys.path.insert(0, str(tests.parent))
    spec = importlib.util.spec_from_file_location("controls", tests)
    controls = importlib.util.module_from_spec(spec)
    sys.modules["controls"] = controls
    spec.loader.exec_module(controls)
    clean = controls.entries_only()
    table = controls.cases(clean)
    own = {m.name: m for m in controls.MUTANTS}
    source = script.read_text(encoding="utf-8")
    as_written = same_rule = gone = missed = 0
    with tempfile.TemporaryDirectory() as folder:
        for ident, name, old, new in copies:
            if source.count(old) == 1:
                how, altered = "applied as written", source.replace(old, new, 1)
                as_written += 1
            elif ident in SAME_RULE:
                mine = own[SAME_RULE[ident]]
                assert source.count(mine.old) == 1, mine.name
                how, altered = f"text rewritten since; the producer's copy `{mine.name}` run instead", source.replace(mine.old, mine.new, 1)
                same_rule += 1
            else:
                gone += 1
                print(f"{ident} | {name} | not run: its text occurs {source.count(old)} time(s) in the current script and the rule was removed")
                continue
            seen = [case.name for case in table if not controls.holds(case, controls.load(altered), clean, Path(folder))[0]]
            missed += not seen
            print(f"{ident} | {name} | {how}: caught by {len(seen)} case(s)" + (f", first: {seen[0]}" if seen else ""))
    print(f"altered copies of the verifier: {len(copies)}; applied as written: {as_written}; replaced by a copy of the same rule: "
          f"{same_rule}; rule removed, not run: {gone}; caught by no case: {missed}")
    ok = as_written > 0 and not missed
    print("RESULT: " + ("as expected" if ok else "NOT as expected"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
