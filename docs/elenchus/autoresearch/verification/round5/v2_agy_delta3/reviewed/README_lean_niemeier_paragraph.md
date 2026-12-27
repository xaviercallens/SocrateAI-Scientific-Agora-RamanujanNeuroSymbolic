**`check_axioms.py` was corrected twice on 2026-12-26 (after the run above), each time after a
verifier of another model family had read it.** First look: (1) an entry whose name holds a prime
(`'foo''`) was not read at all, so a `sorryAx` there passed. No audited name has a prime, so the
169 entries of the ledger were all read; the hole was for a future entry. (2) When the input is a
build log, an entry printed by a file other than `Niemeier/Audit.lean` was dropped before its
axioms were looked at; in CI the separate step that searches the build log for "sorry" covered
`sorryAx` there, and no other non-standard axiom. Second look, at the first correction: an empty
list `[]`, an empty place between two commas, text after the closing bracket and two kinds of
entries cut in the middle still passed, and the controls of that day still passed on a copy of
the script that allowed every custom axiom except `sorryAx`. The script now accepts only the two
shapes that Lean prints (see its docstring), checks the axioms of every entry whatever file
printed it, and fails on a line that starts with a quote and is not an entry, on the words
"depends on axiom" or "does not depend" outside an entry, and on `sorryAx` or Lean's warning for
`sorry` anywhere. What it does not see is written in its docstring. `test_check_axioms.py` holds
the cases (an output, a ledger, the verdict and the words of the message) and altered copies of
the script, each of which must be caught by at least one case; it prints their numbers. The
workflow runs it first. The workflow has not run since these changes. The two reports and the
producer's checks: `docs/elenchus/autoresearch/verification/round5/`.

