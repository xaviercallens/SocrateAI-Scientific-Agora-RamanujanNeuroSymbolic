**`check_axioms.py` was rewritten three times on 2026-12-26 (after the run above), each time
after a verifier of another model family had read it.** First look, at commit `3a4377e`: (1) an
entry whose name holds a prime (`'foo''`) was not read at all, so a `sorryAx` there passed. No
audited name has a prime, so the 169 entries of the ledger were all read; the hole was for a
future entry. (2) When the input is a build log, an entry printed by a file other than
`Niemeier/Audit.lean` was dropped before its axioms were looked at; in CI the separate step that
searches the build log for "sorry" covered `sorryAx` there, and no other non-standard axiom.
Second look, at the first correction: an empty list `[]`, an empty place between two commas, text
after the closing bracket and two kinds of entries cut in the middle still passed, and the
controls of that version still passed on a copy of the script that allowed every custom axiom
except `sorryAx`. Third look, at the second correction (which searched for lines that look like
an entry): a cut entry followed by another entry on its line, a list with empty lines and a
warning for `sorry` printed on two lines still passed, clean build logs were refused, and nine
altered copies of the script written by the verifier were seen by no case of the controls.

The script now works the other way round. Every line of the output and of the ledger must be
part of an entry exactly as Lean prints it, an empty line, a status line of `build_local.py` or,
in the ledger, a comment; a line that is none of these is a failure. It no longer reads a build
log: the sentence above about the log of `lake build` describes the first version, and the step
of the workflow that searches the build log for "sorry" is a separate one. The grammar of an
entry and what the script does not do are in its docstring. `test_check_axioms.py` holds cases (an
output, a ledger, the verdict, the words of the message) and altered copies of the script, each
of which must be caught by at least one case; it prints their numbers. The altered copies are
examples: they do not show that every rule is tested. The workflow runs these controls first.

The workflow has not run since these changes. It gives the script the standard output of
`lake lean Niemeier/Audit.lean`. In one local run with the pinned toolchain, Lake wrote its own
messages and the messages of the other files to the standard error, and the standard output held
the entries only (`producer_checks/raw/lake_streams.txt` in the folder named below); the hosted
runner was not observed. If Lake wrote anything else to the standard output there, the step would
fail and name the lines. The reports of the verifier and the producer's checks:
`docs/elenchus/autoresearch/verification/round5/`.

