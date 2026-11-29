#!/usr/bin/env python3
"""Re-run every exact check of the lost-notebook ledger and compare with the recorded status.

Layout (under docs/elenchus/lost_notebook/):
  pages/pNNN.md     transcription of manuscript page NNN ([?] marks uncertain glyphs)
  checks/pNNN.py    defines CHECKS = {entry_id: callable returning (lhs, rhs)}  (qcheck series)
  ledger/pNNN.json  {"page": NNN, "image": "...", "entries": [ {...} ]}

Entry fields: id, latex, legibility (clear|partly|illegible), kind, status, agree_terms, note.
Status values:
  VERIFIED_TO_N  the check agrees on all PS.N coefficients (agree_terms records N)
  MISMATCH       the check disagrees (agree_terms records where); the reading or the page is wrong
  NOT_CHECKED    no exact check written (reason in note)
A ledger may not claim VERIFIED_TO_N without a check that this script reproduces (rule R5).
Exit code 1 on any disagreement between ledger and recomputation.
"""
import glob
import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..", "..", "docs", "elenchus", "lost_notebook")
sys.path.insert(0, HERE)
import qcheck  # noqa: E402

STATUSES = {"VERIFIED_TO_N", "MISMATCH", "NOT_CHECKED"}
LEGIBILITY = {"clear", "partly", "illegible"}


def load_checks(path):
    if not os.path.exists(path):
        return {}
    spec = importlib.util.spec_from_file_location("chk_" + os.path.basename(path)[:-3], path)
    mod = importlib.util.module_from_spec(spec)
    qcheck.set_precision(60)
    spec.loader.exec_module(mod)
    return getattr(mod, "CHECKS", {})


def main():
    only = set(sys.argv[1:])
    errors, totals, pages = [], {s: 0 for s in STATUSES}, 0
    for lp in sorted(glob.glob(os.path.join(ROOT, "ledger", "p*.json"))):
        name = os.path.basename(lp)[:-5]
        if only and name not in only:
            continue
        pages += 1
        led = json.load(open(lp, encoding="utf-8"))
        if not os.path.exists(os.path.join(ROOT, "pages", name + ".md")):
            errors.append(f"{name}: missing transcription pages/{name}.md")
        checks = load_checks(os.path.join(ROOT, "checks", name + ".py"))
        seen = set()
        for e in led.get("entries", []):
            eid, st = e.get("id"), e.get("status")
            if eid in seen:
                errors.append(f"{name}: duplicate id {eid}")
            seen.add(eid)
            if st not in STATUSES or e.get("legibility") not in LEGIBILITY or not e.get("latex"):
                errors.append(f"{name}/{eid}: bad status, legibility or empty latex")
                continue
            totals[st] += 1
            if st == "NOT_CHECKED":
                if not e.get("note"):
                    errors.append(f"{name}/{eid}: NOT_CHECKED needs a note saying why")
                continue
            if eid not in checks:
                errors.append(f"{name}/{eid}: status {st} but no check in checks/{name}.py")
                continue
            try:
                qcheck.set_precision(60)
                lhs, rhs = checks[eid]()
                n = qcheck.agree(lhs, rhs)
                full = n == qcheck.PS.N
                nontrivial = sum(1 for x in qcheck.PS._lift(lhs).c if x) >= 3
            except Exception as ex:  # a check that crashes verifies nothing
                errors.append(f"{name}/{eid}: check raised {type(ex).__name__}: {ex}")
                continue
            if st == "VERIFIED_TO_N" and not (full and nontrivial):
                errors.append(f"{name}/{eid}: ledger says VERIFIED_TO_N, recomputation agrees on {n} terms"
                              + ("" if nontrivial else " (series nearly empty: vacuous check)"))
            if st == "MISMATCH" and full:
                errors.append(f"{name}/{eid}: ledger says MISMATCH, recomputation agrees on all terms")
            if e.get("agree_terms") != n:
                errors.append(f"{name}/{eid}: agree_terms {e.get('agree_terms')} != recomputed {n}")
    print(json.dumps({"pages": pages, "entries": totals, "errors": len(errors)}))
    for e in errors:
        print("ERROR", e)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
