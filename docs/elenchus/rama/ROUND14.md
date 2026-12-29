# Round 14: the corrections of false hypotheses, re-tested under new ids on new data

Written 2026-12-29 by an AI agent, on the request "correct the false hypotheses where possible". No human review; no
reading by a model of another family; nothing in Lean; no novelty claim.

## What was done

CORRECTIONS.md listed, for several refuted statements, a replacement "not re-tested under a new id". Five of them
were exact and cheap to test again on data never used to find them. Each became a new hypothesis, frozen with its
script before any run (`round14_frozen_sha256.tsv`), and was run once.

| id | corrects | frozen statement, in one line | prediction | outcome | status, score |
|---|---|---|---|---|---|
| H162 | H156 | the 3 closed forms of round 13 for the 3-dissections of GG and 1/GG (2 single products of period 24, 1 sum of two products) hold over 3000 coefficients per component | holds | holds, 2000 new coefficients per component; controls 3/3 false | keep, 5 (E2 N1 V1 F1) |
| H163 | H157 | the 17 closed forms of round 13 for the 3-dissections of R_(7,t) and their reciprocals, t = 1, 2, 3 (9 single products of period 21, 8 sums of two products), over 3000 coefficients | holds | holds; controls 3/3 false | keep, 5 (E2 N1 V1 F1) |
| H164 | H158 | the 4 closed forms of round 13 for the 6-dissections of u and 1/u (2 single products of period 30, 2 sums of two products), over 3000 coefficients, u = H/G | holds | holds, u by a second method; controls 3/3 false | keep, 6 (E3 N1 V1 F1) |
| H165 | H134 | among the balanced words of length 12, ABABACACBCBC is the certified maximiser of D_s at x = 1/10, 1/5, 1/4, 1/3, 2/3, 3/4, 4/5, 9/10 | holds at all eight | holds at all eight; controls 2/2 false | discard, 4 (E2 N1 V1 F0): below the cut |
| H166 | H108 | for n <= 4*10^7 five elements of T_2 suffice; the n needing five are the 27 numbers up to 1559 and 4^a m (a >= 1, m in 59, 286, 466) | exactly 3 new exceptions above 10^7: 59*4^9, 286*4^8, 466*4^8 | exactly those three; controls 2/2 false | keep, 5 (E3 N1 V1 F0) |

The closed forms re-tested by H162 to H164 are those accepted by RAMA v3 in round 13, transcribed by a one-off
extraction into `experiments/r14_forms.py` (expression strings parsed, product exponents cross-checked with the
stored vectors) and checked first against the 1000 coefficients per component that round 13 had used. The new runs
build every form factor by factor (`experiments/r14_common.py`) and the series without `rama_search`.

## The written proof of H161 and the hypotheses that depend on it

H161 (the closed forms of the 3-dissections of u and 1/u) is, on the owner's word of 2026-12-29, worded "proved
(written proof), not found in the sources searched", and its level in the register changed from F to C, as was done for H132. The
proof is `docs/elenchus/autoresearch/hypothesis_h161/PROOF.md`; not in Lean, not read by a human. Its consequences
are recorded without new runs:

- H152 (false): the four period-15 products its run found are A1, A2, B0, B2 of H161 (CORRECTIONS.md now points to H161).
- H154, H155 (inconclusive): their statements are parts of H161; a field `after_the_written_proof_of_H161` was added to
  their result files; the statuses are unchanged (a run is what it was).

## Prior art (searched before the statements were fixed)

`prior_art/*_r14_*`: the OEIS, for the first 15 terms of each of the 13 single-product components of H162 to H164: no
hit. zbMATH Open, five queries: Goellnitz-Gordon continued fraction (the 8-dissection, 2011; "New properties", 2012),
Gordon's continued fraction (4 hits), "m-dissections infinite products" (5 hits, among them McLaughlin 2022 and a 2026
paper on the dissection of the quintuple product), the 6-dissection of the Rogers-Ramanujan continued fraction (one
hit, continued fractions of order 24, 2023), "3-dissection continued fraction" (Somos' identities, 2010). None of
these papers was opened: they are pointers for a human reader, and H162 to H164 make no novelty claim.

## Not done, and why

- The refusals of H156 to H158 (components that RAMA v3 did not express as one or two products) were not re-tested:
  they are statements about a search tool, not about the series.
- H30, H35, H43: their result files record no precise replacement statement, and finding one would mean looking at
  new data before fixing a statement. Left as "no correction".
- H04, H15, H20, H143, H146, H148, H150: their replacements are observations or statements about RAMA's search on a
  given number of coefficients; not re-tested in this round.
- No hypothesis of this round was read by a second model family.

## Protocol deviations

- The freeze is recorded by sha256 in `round14_frozen_sha256.tsv` (written 2026-12-29 12:55 local time, before any
  run), not by a separate commit: the worker that ran the round could not commit. Statements, scripts and results
  reach git in the same commit.
- Before the freeze, an attempt to convert `r14_forms.py` and the 18 prior-art files to LF line endings truncated
  them; `r14_forms.py` was regenerated by the same extraction (and re-checked on the old 1000 coefficients) and the
  lookups were run again, before the freeze and before any run.
- The first launch (four scripts in parallel) did not capture the exit codes; each script was run again and its
  output compared: identical except the field `seconds`. `outputs_round14/exit_codes.tsv` records the exit codes.
