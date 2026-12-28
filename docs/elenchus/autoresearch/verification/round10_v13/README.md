# Readings of 28 December 2026: round 10 in the journal (1.3 draft), the H45 dossier, the book (1.1 draft)

Two readings by a model of another family (agy, "Gemini Carbon (High)", Gemini family) of commit `607f3bc`
(branch `docs/h45-dossier-round10`), each in an isolated worktree made by the AgoraSwarmHermes worktree manager,
with a brief that asked to refute the texts and forbade commit, push, pull request and comments.

| file | content |
|---|---|
| `brief_journal.md`, `REPORT_journal.md` | Section 9 of the journal (round 10), the version 1.3 paragraphs, `CohnKumar2007`, the new sentence of the round-8 article. Verdict **REJECT**, 16 findings (6 errors). |
| `brief_dossier_book.md`, `REPORT_dossier_book.md` | `hypothesis_h45/DOSSIER.md` and the new and changed parts of the book. Verdict **ACCEPT WITH NOTES**, 16 findings (5 errors), and one source: Bringmann and Kane (2010), where parts 4 and 5 of H45 are found in the language of ranks. |
| `scripts_journal/`, `scripts_dossier_book/` | the reader's own scripts, copied unchanged (they write to the reader's output folder on the producer's machine; not run from here) |
| `sharper_factor_at_2.py`, `outputs/` | written by the producer after the reading, to check finding 4 of the journal report in exact arithmetic |

The reports are copied unchanged; they contain no home-directory path. The producer read both in full and
confirmed each finding with a command or against the file it names before correcting it. What was done with each
finding of the journal report is in `../../paper_principles/verification.json` (printed in the journal); for the
dossier and the book:

- errors: the equality case of the second inequality in chapter 10 (now: `s_{i+2} = s_i`, the three words of two
  letters); `m ≥ 1` for `B(m)`; two stale lines of `hypothesis_h45/README.md` removed; a note added to
  `Hickerson1988b`; the grammar of one sentence;
- Bringmann–Kane (2010): read by the producer in the reader's copy (Theorem 1.1(2), Table 2 of the appendix),
  added to the bibliography, the dossier, chapter 9 and 12 of the book and the journal; parts 4 and 5 of H45 are no
  longer said to be unfound; the register status of H45 is unchanged, left to the owner;
- imprecisions and style: all corrected (OEIS entries, constant terms, `7m + 2`, five kinds of statements,
  `zenodo.json` of the book, word classes, the hand argument of H131, French phrasing), except the English notes
  of the bibliography in the French book (finding 16), kept.

The corrections were made after the readings and are not covered by them.
