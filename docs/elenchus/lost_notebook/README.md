# Lost notebook and letters: re-reading the manuscript images

What this directory holds, in reading order:

| File | Content |
|---|---|
| `GOALS.md` | goals of the loop, how each is measured, progress by round, next rounds |
| `LEDGER_SUMMARY.md` | counts per page and the list of mismatches (generated) |
| `IDENTIFICATIONS.md` | which published results the entries correspond to, with citations and a status per family |
| `SEQUENCES.md` | integer sequences taken from the verified checks, compared with the OEIS (pages 1 to 88) |
| `IMPLICATIONS_MATH.md` | what the pages contain and what followed in mathematics; the errors; what a machine can certify |
| `IMPLICATIONS_PHYSICS.md` | counting of states, black holes, string theory, statistical mechanics; what is and is not claimed |
| `pages/pNNN.md` | transcription of manuscript page NNN |
| `checks/pNNN.py` | exact checks of the power-series identities of that page |
| `ledger/pNNN.json` | one row per statement: status, legibility, note, second reader |

Commands:

```bash
python3 tools/lost_notebook/validate_ledger.py            # re-run every check (about 25 minutes)
python3 tools/lost_notebook/validate_ledger.py p013 p049  # selected pages
python3 tools/lost_notebook/summarize.py                  # regenerate LEDGER_SUMMARY
python3 tools/lost_notebook/extract_sequences.py          # regenerate sequences.json
```

Limits. The transcriptions, checks, attributions and the two implication documents were made by
AI agents (two independent readers per page, adversarial review of the documents). No human has
read them. Agreement of 60 coefficients supports a reading and proves nothing. Where a glyph was
settled by the computation and not by the ink, the note of the entry says so. The manuscript
images themselves are not in the repository (`input/` is ignored by git).
