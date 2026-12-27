#!/usr/bin/env python3
"""Controls of the checks of build_paper.py that the cross-family reading of 27 December 2026 found too weak
(findings F1 to F4): each bad input must be refused, and the real files must pass. Exit code 1 if a control fails.

    python3 test_build_paper.py
"""
from __future__ import annotations

import contextlib
import importlib.util
import io
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location("build_paper", HERE / "build_paper.py")
bp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bp)


def refused(fn, *args) -> bool:  # noqa: ANN001
    """True if the call stops the build or returns a list of errors that is not empty."""
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            result = fn(*args)
    except SystemExit:
        return True
    return isinstance(result, list) and len(result) > 0


def main() -> int:
    neg, res = bp.statement_is_negation, {}
    # F1: the conclusion, not a hypothesis, must be the negation
    res["F1: n ≠ 137 → True is not a negation"] = not neg("theorem a (n : ℕ) : n ≠ 137 → True := trivial\n", "a")
    res["F1: ∀ m, m ≠ 137 → m = m is not a negation"] = not neg("theorem a : ∀ m : ℕ, m ≠ 137 → m = m := x\n", "a")
    res["F1: ¬ p ∧ q is not a negation"] = not neg("theorem a : ¬ False ∧ True := x\n", "a")
    res["F1: (a ≠ b) ↔ c is not a negation"] = not neg("theorem a : (1 ≠ 2) ↔ True := x\n", "a")
    res["F1: ¬ ¬ p → False is a negation"] = neg("theorem a (p : Prop) : ¬ ¬ p → False := x\n", "a")
    res["F1: ¬ ∀ n, P n → Q n is a negation"] = neg("theorem a : ¬ ∀ n : ℕ, n = 0 → n = 1 := x\n", "a")
    sources = bp.lean_sources()
    stats = bp.index_stats(bp.strip_lean_comments((bp.REPO / bp.INDEX).read_text(encoding="utf-8")))
    names = stats["new_mutants"] + bp.OLD_MUTANTS + ["cubic_matrix_third_mutant", "even_c_mutant"]
    res[f"F1: the {len(names)} mutants and controls of the text are negations"] = all(neg(sources, n) for n in names)
    res["F1: seventy_nine_exactly and reduction are not"] = not (neg(sources, "seventy_nine_exactly")
                                                                 or neg(sources, "reduction"))
    # F2: a ledger is read with the strict grammar of check_axioms.py
    with tempfile.TemporaryDirectory() as tmp:
        bad = Path(tmp) / "bad.txt"
        bad.write_text("'A.clean' depends on axioms: [propext]\n'A.bad'' depends on axioms: [sorryAx]\n",
                       encoding="utf-8")
        res["F2: a ledger whose primed entry carries sorryAx is not read as clean"] = refused(bp.ledger, bad) or any(
            "sorryAx" in axioms for _, axioms in bp.ledger(bad))
        bad.write_text("'A.b' depends on axioms: [propext]\nthis line is not an entry\n", encoding="utf-8")
        res["F2: a line that is not an entry is refused"] = refused(bp.ledger, bad)
    sizes = [len(bp.ledger(bp.REPO / bp.M / f)) for f in ("ROUND5_AXIOMS.txt", "ROUND8_AXIOMS.txt", "OPEN_ITEMS_AXIOMS.txt")]
    sizes.append(len(bp.ledger(bp.REPO / "dualscale" / "lean-niemeier" / "AXIOMS.txt")))
    res[f"F2: the four real ledgers are read ({sizes})"] = all(sizes)
    # F3: comments are removed before a declaration is looked up or counted
    text = bp.strip_lean_comments("/-\ntheorem ghost : False := sorry\n-/\n-- theorem ghost2 : False\n"
                                  "/- a /- nested -/ theorem hidden : True := trivial -/\ntheorem seen : True := x\n")
    res["F3: declarations inside comments are not found"] = not any(bp.declared(text, n)
                                                                   for n in ("ghost", "ghost2", "hidden"))
    res["F3: a declaration after a nested comment is found"] = bp.declared(text, "seen")
    res["F3: line numbers are kept"] = text.count("\n") == 6
    no_strings = bp.strip_lean_comments('def m : String := "-- not /- a comment"\ntheorem t : True := x\n',
                                        strings=False)
    res["E1 scan: a string literal is dropped, the code after it is kept"] = ("theorem t" in no_strings
                                                                            and "not" not in no_strings)
    # F4: every statement is followed by its own proof; LaTeX comments do not count
    source = (HERE / "main.tex").read_text(encoding="utf-8")
    last = source.rindex("\\begin{proof}")
    res["F4: a commented-out proof is refused"] = refused(bp.check_source, source[:last] + "% " + source[last:])
    res["F4: a proof that follows no statement is refused"] = refused(bp.check_source, "\\begin{proof}x\\end{proof}")
    res["F4: the real main.tex passes"] = not refused(bp.check_source, source)
    for name, ok in res.items():
        print(("ok    " if ok else "WRONG ") + name)
    print(f"{sum(res.values())} of {len(res)} controls pass")
    return 0 if all(res.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
