#!/usr/bin/env python3
"""Controls of the checks of build_paper.py that the cross-family reading of 27 December 2026 found too weak
(findings F1 to F4), and of the checks added with the sections of rounds 9 (R9) and 10 (R10): each bad input must be refused, and
the real files must pass. Exit code 1 if a control fails.

    python3 test_build_paper.py
"""
from __future__ import annotations

import contextlib
import copy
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
    sizes = [len(bp.ledger(bp.REPO / bp.M / f)) for f in ("ROUND5_AXIOMS.txt", "ROUND8_AXIOMS.txt", "OPEN_ITEMS_AXIOMS.txt",
                                                       "JOURNAL_V1_AXIOMS.txt", "SPHERICAL_DESIGN_AXIOMS.txt")]
    sizes.append(len(bp.ledger(bp.REPO / "dualscale" / "lean-niemeier" / "AXIOMS.txt")))
    res[f"F2: the six real ledgers are read ({sizes})"] = all(sizes)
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
    # round 9: the section round9.tex is checked with main.tex, and its words are checked against the result files
    full = bp.paper_source()
    cut = full.rindex("\\begin{proof}", 0, full.index("\\label{rem:energy}"))
    res["R9: the two files together pass"] = not refused(bp.check_source, full)
    res["R9: a commented-out proof in round9.tex is refused"] = refused(bp.check_source, full[:cut] + "% " + full[cut:])
    r9, good = bp.r9, bp.r9.load()

    def altered(hid: str, change) -> dict:  # noqa: ANN001
        bad = copy.deepcopy(good)
        change(bad[hid])
        return bad

    res["R9: the real result files pass"] = not refused(r9.check, good)
    res["R9: a status that is not the one of the text is refused"] = refused(
        r9.check, altered("H103", lambda d: d.update(status="known")))
    res["R9: a control that did not fail is refused"] = refused(
        r9.check, altered("H97", lambda d: d["run_detail"]["controls (True = perturbed statement still holds)"].update(
            {"K1 period 2": True})))
    res["R9: a violation in H104 is refused"] = refused(
        r9.check, altered("H104", lambda d: d["run_detail"].update(violations=[["AB", "1/2"]])))
    res["R9: a Rouche count of 2 is refused"] = refused(
        r9.check, altered("H102", lambda d: d["run_detail"]["certificate"].update({"count 1": 2})))
    res["R9: an enclosure of M(3.48) that reaches 4 is refused"] = refused(
        r9.check, altered("H101", lambda d: d["run_detail"]["M(3.44), M(3.46), M(3.48), M(3.50) (display of the enclosures)"]
                          .__setitem__(2, [3.9, 4.0])))
    res["R9: an enclosure too wide for the decimals printed is refused"] = refused(r9.decimals, 3.9112, 3.9113, 4)
    # round 10: the same checks for round10.tex, and the design errors it names
    cut10 = full.index("\\begin{proof}", full.index("\\label{prop:stackfree}"))
    res["R10: a commented-out proof in round10.tex is refused"] = refused(
        bp.check_source, full[:cut10] + "% " + full[cut10:])
    r10, good10 = bp.r10, bp.r10.load()

    def altered10(hid: str, change) -> dict:  # noqa: ANN001
        bad = copy.deepcopy(good10)
        change(bad[hid])
        return bad

    ctl = "controls (True = perturbed statement still holds)"
    res["R10: the real result files pass"] = not refused(r10.check, good10)
    res["R10: a status that is not the one of the text is refused"] = refused(
        r10.check, altered10("H132", lambda d: d.update(status="known")))
    res["R10: a control that did not fail outside the named design errors is refused"] = refused(
        r10.check, altered10("H131", lambda d: d["run_detail"][ctl].update(
            {next(iter(d["run_detail"][ctl])): True})))
    res["R10: a named design error whose control now fails is refused"] = refused(
        r10.check, altered10("H125", lambda d: d["run_detail"][ctl].update(
            {k: False for k in d["run_detail"][ctl]})))
    res["R10: a word below the cubic stacking in H132 is refused"] = refused(
        r10.check, altered10("H132", lambda d: d["run_detail"].update({"certified negative": [["ABAB", "1/2"]]})))
    res["R10: an enclosure of M_0(3.35) that reaches 4 is refused"] = refused(
        r10.check, altered10("H126", lambda d: d["run_detail"][
            "M_0(3.3), M_0(3.35), M_0(3.4), M_0(3.45) (display of the enclosures)"].__setitem__(1, [3.9, 4.0])))
    # rounds 11 to 13: the same checks for round13.tex, the runs over budget it names, and the proof of H161
    cut13 = full.index("\\begin{proof}", full.index("\\label{thm:h161}"))
    res["R13: a commented-out proof of Theorem H161 is refused"] = refused(
        bp.check_source, full[:cut13] + "% " + full[cut13:])
    r13, good13 = bp.r13, bp.r13.load()

    def altered13(hid: str, change) -> dict:  # noqa: ANN001
        bad = copy.deepcopy(good13)
        change(bad[hid])
        return bad

    res["R13: the real result files pass"] = not refused(r13.check, good13)
    res["R13: H161 no longer kept is refused"] = refused(
        r13.check, altered13("H161", lambda d: d.update(status="known")))
    res["R13: a control that did not fail outside H154 and H155 is refused"] = refused(
        r13.check, altered13("H156", lambda d: d["run"].update(controls_failed=d["run"]["controls_total"] - 1)))
    res["R13: a run over the budget that the text does not name is refused"] = refused(
        r13.check, altered13("H161", lambda d: d["run"].update(seconds=301.0)))
    res["R13: a named run over the budget that is now within it is refused"] = refused(
        r13.check, altered13("H160", lambda d: d["run"].update(seconds=12.0)))
    res["R13: a round that is not the one of the text is refused"] = refused(
        r13.check, altered13("H150", lambda d: d.update(round=11)))
    res["R13: the checker of the proof of H161 passes"] = not refused(r13.proof_check)
    for name, ok in res.items():
        print(("ok    " if ok else "WRONG ") + name)
    print(f"{sum(res.values())} of {len(res)} controls pass")
    return 0 if all(res.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
