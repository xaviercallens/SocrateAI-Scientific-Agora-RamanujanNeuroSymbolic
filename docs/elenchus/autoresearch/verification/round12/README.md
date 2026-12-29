# Reading of RAMA v2 and round 12 by a model of another family

- Reader: Gemini Carbon (High) through `agy`, in an isolated worktree made by the AgoraSwarmHermes worktree manager
  (branch `agora/agy/round12-reading`, commit `433175b`), 28-29 December 2026. Brief: `brief.md`.
- Report: `REPORT.md`, copied unchanged. Its scripts and outputs are in `scripts/`, with the home directory
  written as `$HOME` (no other change).
- Verdict: **ACCEPT WITH NOTES**, 7 findings (2 errors, 4 imprecisions, 1 style). The reader checked the freeze,
  compiled the 28 specs with its own code (28 of 28 agree), recomputed the unpredicted products and the page-50
  numerators, and re-ran the three experiments (identical outputs).

Each finding was checked with a command before it was acted on:

| # | finding | action |
|---|---|---|
| 1 | 5 of the 13 predicted entries of H150 were already candidates of the first version, not near misses | confirmed (p006-03v, p006-05, p034-04, p034-05, p034-07); corrected in H150, ROUND12.md, the register |
| 2 | compiler: a factor (-1; q) at x^0 was treated as zero | confirmed; fixed (factor 2), unit test added. The reader's expected coefficients for sum q^n (-1;q)_n end "4, 8"; by hand they are 1, 2, 2, 4, 4, 6, which the fixed compiler gives |
| 3 | "every near miss" in H150: only 13 of the 25 were compiled | corrected |
| 4 | identification window 267, not 266 (265-266 for shifted series) | corrected in H151 |
| 5 | the theta-sum stage accepted sparse polynomials whose fourth theta exponent is beyond the range | confirmed (1 + x^90 + x^140 over f(-x)); fixed: a fourth exponent of each term must lie in the window; unit test and a self-test class of 50 such decoys (0 accepted) added. Consequence: one random calibration, f(x^a, -x^a) = phi(-x^4a) with a = 23, is now refused as underdetermined; the calibration generator redraws that case |
| 6 | the self-test counted acceptances, not right numerators | fixed: the numerator found must give the series back |
| 7 | the +-1 check ran before the product search; "22 written numerators" (4 are the reader's) | fixed and corrected |

After the fixes the three experiments were rerun (`experiments/outputs_round12/after_fix/`): same verdicts and
same details, except the text of the reason for three refused m = 7 components. The reader also gave the
literature for p031-06 and p031-07 (classical, via the quintuple product) and for the 2-dissection; these
references were not opened here and are marked as the reader's. The corrections were not read again.
