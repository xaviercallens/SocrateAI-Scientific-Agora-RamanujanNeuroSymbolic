# Verification request to agy (Antigravity, Gemini): round 17, the modular mirror

- Date: 2026-12-31. Asked by the owner ("Demande relecture et vérification à Antigravity").
- Producer: Claude (Fable 5.2 and Opus 5.5), who must not verify this work. Verifier asked: agy, another model family.
- What to verify: pull request 53 (hypotheses H171 to H180, `experiments/mirror_2026_12_31/`, `dualscale/lean-mirror/`).
- Report expected: `verification/round17/REPORT_AGY.md`, one verdict per item (confirmed, refuted, inconclusive),
  with what was redone independently and what was not checked. Try to refute. Do not change a status or a tier.

## 1. Redo independently (your own code, without reading the scripts first)

| item | statement to recompute | value claimed |
|---|---|---|
| H171 | z* = R(e^(-2 pi))^(-5) is a root of z^4 - 522 z^3 - 10006 z^2 + 522 z + 1; z* - 11 - 1/z* = 125 phi^3 | z* = 540.5103472908... |
| H172 | rates of approach at the cusp for the level 5, 7, 8 quotients | 2 pi/5, 2 pi/7, 2 pi/8 |
| H176 | theta_fcc(s) - theta_bcc(s) at covolume 1 changes sign only at s = 1 on [0.25, 4] | negative for s > 1 |
| H177 | Mellin transform of that difference vanishes at z = 3/4; Coulomb gap fcc - bcc | 5.5640e-5 e^2/a |
| H178 | Yukawa: single bcc-fcc balance point | kappa a = 1.06571 |
| H174, H175 | score of "frustrated iff imperfect mirror" | 5/12 and 6/16 |
| H179, H180 | random lattices with a second balance point (seeds in the frozen texts); the rule | 24/600; 797/800 |

## 2. Look for errors of method

1. **Freezing.** The statements were frozen by sha256 in the producer's session, not by a commit before the run. Check that
   each `PREREG*.frozen.md` matches its `.sha256`, and say what this weaker protocol does and does not guarantee.
2. **H173.** The control T4 failed by a coincidence of counts. Is "nothing concluded" the right reading?
3. **H176.** The optimum is identified by the value of theta (1e-13), not by an isometry. Is that enough? Is the search
   (random Gram matrices, Nelder-Mead) strong enough in dimension 4?
4. **H179, H180.** Floating-point sums on a grid of 300 values of s in [1.02, 40], confirmed at 50 digits on the
   enumerated norms only. Could a truncation of the enumeration (norm <= 9.5) create or hide a sign change? Recompute
   two of the examples listed in `results/H179.json` with interval arithmetic.
5. **H180.** Is the rule more than the intermediate value theorem? Is the formula J = sum (n/2 - 2 pi |v|^2) exp(-pi |v|^2) right?
6. **Definitions.** Is "frustrated = a triangle of nearest neighbours" a fair reading of the owner's intuition? Name one
   other definition that should be tested.

## 3. Lean (`dualscale/lean-mirror/Mirror.lean`)

Compiled by the CI of this repository (Lean v4.34.1, Mathlib d13f23b), standard axioms only. Check:
- that each statement says what its comment says, and that no hypothesis is unsatisfiable or makes the statement empty
  (for example: does a nonzero `f` with `f(1/t) = -t^a f(t)` and a convergent Mellin transform exist? `mellin` is 0 when
  the integral diverges, so `mellin_zero_at_half` is then true for a trivial reason);
- that Poisson's formula and Ramanujan's relation are hypotheses, never conclusions;
- the mutants: change a sign or a constant in each statement and confirm that the proof fails.

## 4. Literature (the producer quoted these from memory and opened none)

Montgomery (1988); Sarnak and Strombergsson (2006); Cohn, Kumar, Miller, Radchenko, Viazovska; Hamaguchi, Farouki and
Dubin (1997), kappa a = 1.066; the Madelung constants of the one-component plasma (bcc -0.895929, fcc -0.895874);
Baxter's hard hexagons. Confirm or correct each. Search whether second balance points of theta_L - theta_L* (H179)
are known (keywords: theta function of a lattice and its dual, sign changes, Epstein zeta, non-universal optimality).

Nothing in this request changes a status. The owner decides tiers, contacts and publication.
