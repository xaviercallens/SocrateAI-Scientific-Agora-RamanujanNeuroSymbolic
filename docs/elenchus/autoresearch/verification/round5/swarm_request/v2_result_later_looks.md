# V2 result, second note relayed by the producer: Ramanujan repository, pull request 13

Commit reviewed: `3a4377e`. Request: `v2_request.md`. First note: `v2_result.md`.

## Two sentences of the first note to read differently

- "It found no false or vacuous Lean statement" was the producer's summary, not a sentence of the report. What the
  report says is in the row "Cross-family verification (V2)" of the record: a verdict per hypothesis, and no
  finding about a Lean statement or a Lean proof.
- "`check_axioms.py` (with 14 controls, all passing)": those controls did not show that the corrected script was
  sound. See the second look below.

## Second look at the corrections (V2)

By: agy, Gemini Carbon (High): same verifier, given the patch and the corrected files.

One run, 2026-12-26T16:22:19Z to 2026-12-26T16:42:50Z, exit code 0, no Lean. Verdict in its report: `FAIL`, because of the script `check_axioms.py`. 6 findings: 3 errors (its own attack script: 6 of 19 inputs got the wrong verdict; an empty list, an empty place between commas, text after the closing bracket and two kinds of cut entries passed), 1 gap (the controls still passed on a copy of the script that allowed every custom axiom except sorryAx), 2 remarks. It judges the two changes to the written proof of H61 correct and complete (own exact check), the counts right, the workflow step in the right directory, and the description of its first report accurate.

Result in the record: fail on the audit script; the rest confirmed. SHA-256 of the report as kept in the repository: `552a93b6f42e6e49db0e1b9ac77eea10a6973c51a264fce695d5d0856cbdb551`.

### Follow-up of the second look

Findings confirmed with the producer's own inputs, then `check_axioms.py` rewritten (second version): a search for the lines that look like an entry and are not one. On that version the verifier's attack script, with only the path of its workspace changed, gave 19 of 19 expected verdicts, and the controls (38 cases, 22 altered copies, counted in the verifier's third report) passed. The third look, next row, found that version unsound as well.

## Third look at the audit script (V2)

By: agy, Gemini Carbon (High): same verifier, given the second version, its controls, the two paragraphs and two real outputs.

One run, 2026-12-26T16:57:15Z to 2026-12-26T17:13:18Z, exit code 0, no Lean. Verdict in its report: `FAIL`. 6 findings: 4 errors, 1 gap, 1 remark. Its 19 earlier inputs now got the expected verdict (19 of 19) and both real outputs passed, but 7 of 16 new bad inputs passed, 3 of 6 new clean inputs were refused, 9 of 10 altered copies of the script that it wrote were seen by no case of the 38, and 8 of 10 probes of the wording and of the workflow showed a false sentence or the refusal of a clean input.

Result in the record: fail on the audit script. SHA-256 of the report as kept in the repository: `72ac19dae9a9a95d3c8fc69d19222e08607a34989490e5bd17937c42fc3318a1`.

### Follow-up of the third look

Findings confirmed with the producer's own inputs, then `check_axioms.py` rewritten a third time, as a whitelist: every line of the output and of the ledger must be part of an entry exactly as Lean prints it, an empty line, a status line of the local build script or, in the ledger, a comment. Build logs are no longer read, so some inputs that the verifier had called clean are refused on purpose. Controls of that version: 60 cases and 34 altered copies of the script (counted in the fourth look's output). Docstring and two paragraphs rewritten. The fourth look, next row, read that version.

## Fourth look at the audit script (V2)

By: agy, Gemini Carbon (High): same verifier, given the third version, its controls, the two paragraphs, the workflow file and the two streams of one real run of `lake lean`.

One run, 2026-12-26T17:30:09Z to 2026-12-26T17:47:24Z, exit code 0, no Lean. Verdict in its report: `PASS WITH NOTES`. 5 findings: 0 errors, 1 gap, 4 remarks. Its 38 bad inputs of the earlier looks were refused (38 of 38). Of 20 new bad inputs, 15 were refused; 2 passed against the real ledger (status lines with digits of another script; a carriage return at the very end of the file) and 3 with an altered ledger (a carriage return inside a comment; odd names between guillemets); it classes the 5 as remarks. 12 of 14 clean inputs were accepted; the other 2 are the ledger given as the output (wrongly listed as clean in the producer's brief) and the output of the local build script when it also compiles an import. 10 of 11 altered copies of the script that it wrote were seen by no case of the 60. Wording: 14 of 17 probes held, 3 with a qualification, no false sentence by its count. In the two stream files Lake's own messages are on the standard error, as the producer said; they do not show a warning of `Audit.lean` itself, a build that is not replayed from a cache, or the hosted runner.

Result in the record: pass with notes. SHA-256 of the report as kept in the repository: `2858b9b178813440ed59bb44057f83072559890e0198b2a025527191c4f858f1`.

### Follow-up of the fourth look

Findings confirmed with the producer's own inputs, then the script tightened, with no change of design: a carriage return is accepted only right before a line feed; control characters and Unicode line separators are refused in names; a name is not empty and does not start with a prime; status lines take ASCII digits and a plain module and file name; a file that is not valid UTF-8 fails with a message. The docstring now says that the output of the local build script is accepted only when the imports are already built. On the current version, the verifier's own scripts of its third and fourth looks (only the path of the workspace changed; six output files, some inputs in two of them): 118 of the 118 inputs that it expects refused are refused; 21 of the 32 that it expects accepted are accepted, and the others are 11 distinct inputs refused on purpose (listed in the record). Of its 21 altered copies, 11 apply as written and 5 have a copy of the same rule in the controls; each of these is caught by a case; the other 5 weaken rules that were removed with the reading of build logs. The controls are now 90 cases and 61 altered copies of the script, each caught by at least one case; they remain examples. The real outputs of Lean kept on the workstation pass.

## State

- The changes made to the audit script and to its controls after the fourth look were read by no second family.
- Everything is in the working tree of the producer workstation: not committed, not pushed.
- Nothing was merged, released or deposited on Zenodo.
- The verifier ran on the same workstation as the producer. No other machine has answered the request, which
  stands. H61, H65 and H76 have been compiled on that one workstation only.
- No human mathematician has read the statements or the proofs.
