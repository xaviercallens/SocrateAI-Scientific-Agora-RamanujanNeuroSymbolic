# Cross-family reading of version 1.1 of the research journal (27 December 2026)

Reader: Gemini Carbon (High), through the `agy` command line, on the producer's workstation, in an isolated worktree
of commit `673291a` (branch `elenchus/o6b-spherical-design`). Run from 15:58 to 16:21 UTC (`agy_times.txt`), exit
code 0. It read what version 1.1 adds to version 1.0: open item O6b (`SphericalDesign.lean`,
`A2SphericalDesign.lean`), the three new theorems of the index `PrinciplesOpenItems.lean`, the fifth ledger, and the
changes of the text (`text_v10_to_v11.diff`).

- `brief.md`: the brief the producer wrote. `REPORT.md`: the reader's report, verdict PASS WITH NOTES.
- `scripts/`, `raw/`, `lean/`: the reader's own script (exact moments of the roots of A₂ᵏ, k = 1, 2, 3), its outputs
  and two Lean mutants of the index (both refused by Lean).
- `lean_v11.sh`: the wrapper through which the reader called Lean.

The only change made to these files: the home directory in quoted paths is replaced by `$HOME`. Otherwise they are
as the reader left them. The report is a model's text: each finding was checked by the producer with its own command
before anything was changed, and `paper_principles/verification.json` says what was done with each. The corrections
made after the report, and the folder `open_item_o6b/` (not in the commit that was read), were not read by the
reader.
