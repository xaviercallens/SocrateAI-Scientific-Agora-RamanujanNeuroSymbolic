# Reading of RAMA v3 and round 13 by a model of another family

- Reader: Gemini Carbon (High) through `agy`, in an isolated worktree made by the AgoraSwarmHermes worktree manager
  (branch `agora/agy/round13-review`, commit `34e2c27`), 29 December 2026. Brief: `brief.md`.
- Report: `REPORT.md`, copied unchanged. Its scripts and outputs are in `scripts/` (no home directory appeared in
  them; none was rewritten).
- Verdict: **ACCEPT WITH NOTES**, 7 findings (3 errors, 3 imprecisions, 1 style). The reader checked the freeze,
  recomputed u three ways to q^8999 and the seven closed forms of H161 to 3000 coefficients with its own code, and
  re-ran h155, h156, h159, h161 (identical outputs, same exit codes).
- The reader also gave a **proof sketch** of H161 (REPORT.md, step 2). The producer checked the ten identities it
  rests on to x^1199 with separate code: `producer_check_of_the_sketch.py` (all true). The sketch has not been read
  by a human; H161 stays OPEN.

Each finding was checked with a command before it was acted on:

| # | finding | action |
|---|---|---|
| 1 | `dissection_v3` indexes past a base (IndexError) when m does not divide the length | confirmed (u to q^300, m = 3: IndexError); fixed: cut to the shortest component, `length_used` recorded; unit test for lengths 300, 301, 302. Round-13 runs used lengths divisible by m: verdicts unaffected |
| 2 | per-theme counts of the register omit `inconclusive` (theme B: 26 but 24 listed) | confirmed; fixed |
| 3 | H160, frozen "Why plausible": periods 16 and 8 swapped | confirmed (period 16 in x, 8 in -x); note added under the Result section, the frozen text kept |
| 4 | the filter of the two-product stage is narrower than the product search (no dilation, bounds 8 and 12) | confirmed by reading; documented in ROUND13.md, not changed |
| 5 | H154's Result says its statement "wrote 'below'"; the word is in H153 | confirmed; corrected |
| 6 | `lean_plan` and `score_reasons.F` name level 15 for hypotheses that are not about it | confirmed; rewritten for H153, H156 to H160 |
| 7 | ROUND13.md's wording of the outside-pool self-test; refused rows kept the reason of the two first stages | confirmed; wording corrected; the reason now says the two-product stage refused too (the stored outputs keep the old text) |

The corrections were not read again by the reader.
