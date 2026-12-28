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

**Second look** (`brief_second_look.md`, `REPORT_second_look.md`, commit `79f2595`): verdict **PASS WITH NOTES**;
of the 32 findings, 24 fixed, 7 partly fixed, 1 refused (the English bibliography notes in the book), and 8 new
findings, 3 of them errors (pole-zero cancellations at `s = 4` and `s = 1` for the E8 sums; the sentence of
Section 9 on readings and the count of the findings of version 1.2; `m ≥ 1` and the conclusion in chapter 9 of the
book). All were confirmed and corrected afterwards, with the partial fixes; that last set of corrections has not
been read again. The sentences on H119 in `results/H119.json` and `hypotheses/H119.md` (zeros on two lines) are
left as they were written at the run; the journal gives the correct statement. On the owner's word, H132 is now at
level C in the register (commit `fe1668a`).

**Final look** (`brief_final_look.md`, `REPORT_final_look.md`, commit `7364a88`: the corrections of `44da1f2` and the
final versions with their Zenodo metadata): verdict **FAIL**. The corrections were found right (12 fixed, 2 partly
fixed, 1 refused of the 15 items). Two blocking errors, both in the journal's Zenodo metadata: the sentence that
`paper_principles/zenodo_draft.py` writes on the readings said the reading covered the whole text and mixed the
counts; the description said "65 found in the literature" for all known statements. Four smaller points: the
relation of the round-8 record to the journal (`references`, not `isReferencedBy`), "one sentence" for two in the
round-8 changelog, the H132 action in `verification.json`, a stale README and docstring, and a pronoun in chapter 9
of the book. All confirmed and corrected before publication (the scripts the reader wrote are in
`scripts_final_look/`); these last corrections have not been read again.
