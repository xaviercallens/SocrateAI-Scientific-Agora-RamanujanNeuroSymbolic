# Review of the "NAGA" engine and what was changed for physics (2026-12-26)

Written by an AI agent for the owner. No human review.

## 1. What "NAGA engine" was taken to mean

Nothing in this repository, in the owner's other repositories or in the shared drive is named NAGA. The request was
read as the engine of "Project NAMAGIRI": the genetic search `src/evolution/genetic_rama.py` (its docstring calls it
the "evolutionary intuition engine"), its helpers `population.py` and `fitness.py`, the framework
`rama_framework.py`, and the physics files under `src/physics/`. If another engine was meant, this review does not
cover it.

## 2. What the engine does

- A candidate is an eta quotient: a product of powers of η(q^d), d ≤ 12, with a shift of the power of q.
- The genetic loop keeps a population of candidates, scores each one by an energy
  `0.05·C + 10·I + 0.1·D` (C: number of factors; I: squared error on about 20 coefficients divided by the squared norm
  of the target; D: a penalty on large d and on non-zero weight), keeps the best half, and recombines.
- The physics files then attach words to the result (weight, "central charge", a domain name).

## 3. Findings

Who ran what: a review agent (Claude) read the files and ran scratch scripts; the items below marked "re-run here"
were run again by the session that wrote this file, with the script or test named. The other items are reported
from that agent's review and were not run a second time.

| # | Finding | Status |
|---|---|---|
| 1 | The search fails at the settings the old pipeline used (population 50, 15 generations, 20 coefficients): 2 exact recoveries in 20 runs over five planted targets; the exact inversion `invert_eta_quotient_exact` recovers 5 of 5 | re-run here: `review_runs/ga_versus_inversion.py`, output `review_runs/ga_versus_inversion.json` |
| 2 | The random generator was never seeded: two runs differ | re-run here: fixed, test `test_seeded_runs_are_identical` |
| 3 | The series are floats (`numpy.float64`); a small energy is called an "exact match" | read here; an exact integer check was added |
| 4 | The shift of the power of q is stored and printed but never enters the fit | read here (`rama_framework.py`, `get_q_expansion` is called without the shift) |
| 5 | The penalty D pushes towards weight 0. The theta series of a lattice of rank d has weight d/2, so for lattice physics the energy pushes away from the right answers | read here |
| 6 | For a single eta quotient the search is not needed: the repository already has a deterministic exact inversion, and the current database is filled by it, not by the genetic engine | read here (`src/math_engine/exact_qseries.py`); the statement on the database is the review agent's |
| 7 | `src/physics/holoalg.py` had the sign of the effective central charge reversed: 1/η gave −1 | re-run here: fixed, test `test_central_charge_sign` |
| 8 | `src/physics/domain_mapper.py` raised an error for a negative central charge, and its outputs are strings chosen by keywords | re-run here: guarded, output now carries `epistemic_status`; test `test_domain_mapper_does_not_crash_and_says_what_it_is` |
| 9 | The Lean gate of `fitness.py` proves statements about the exponents only; it never sees the target series | review agent, read only |
| 10 | `holoalg.py`: cusp orders too large by a factor, "Navier-Stokes blowup is precluded" printed for every state | review agent, run by it; **not changed here** |
| 11 | `query_db.py`: two views fail on a missing column; "Unitarity holds" computed on positive values only | review agent, run by it on a copy; **not changed here** |
| 12 | `src/physics/wrt_radial_extractor.py`: outputs at small t are numerical noise | review agent, run by it; **not changed here** |
| 13 | `src/evolution/rama_gpu_engine.py`, `rama_gpu_evolution.py`, `scripts/rama_engine.py`: random or mock candidates, no q-series | review agent; **not changed here** |

The physics that is standard and exact in the repository (`src/physics/saddle_point.py`, `exact_qseries.py`): the
weight, the leading power of q, the effective central charge at each cusp, the growth exponent of the coefficients.
The other physical words attached to a result ("BPS", "Kerr", "enstrophy", "confinement") are labels without a
derivation.

## 4. What was changed

Existing files, small and compatible changes:

- `src/evolution/genetic_rama.py`: new argument `seed`; one generator for every random choice; the diversity count
  no longer depends on the order of the factors; after a run, `last_exact_prefix` gives the number of leading
  coefficients that the returned state reproduces exactly.
- `src/evolution/population.py`: takes the generator of the engine.
- `src/evolution/fitness.py`: `exact_matched_prefix`, integers only.
- `src/physics/holoalg.py`: sign of the central charge (finding 7).
- `src/physics/domain_mapper.py`: finding 8.

New files, the intuition mode for lattice physics:

- `src/physics/lattice_theta.py`: exact counts of lattice points (cubic lattices with or without alternating
  charges, the triangular lattice with or without three charges, its hole translate); "atoms" whose Dirichlet series
  is a product of two L-functions; an exact rational fit with a score that is an integer (the number of leading
  coefficients that can be matched); the reading of the Epstein zeta function of the lattice as an elementary factor
  times L-functions, with the vertical lines that carry the zeros of the elementary factor.
- `src/evolution/intuition.py`: a seeded genetic search over sub-dictionaries of atoms with that exact score, the
  exhaustive search used as its control, and the "card": the only form in which the engine may state a candidate
  (status `INTUITION_OPEN`, a test and a control that must fail are mandatory).
- `tools/run_physics_intuition.py`: the fixed list of targets and controls; writes `engine_run.json` and
  `ENGINE_RUN.md`.
- `tests/test_physics_intuition.py`: 31 tests. Five are controls in which an altered input must be refused (a changed
  coefficient inside or outside the fitted window, a wrong character, a wrong product, a mutated target); others check
  that a wrong use raises an error. Not every positive test has its own control.

Where the genetic search is used now: for sums of several atoms, where no exact inversion exists. For a single eta
quotient, use the inversion.

## 5. What the first run shows, and what it does not

`ENGINE_RUN.md` is generated. In short: on 160 coefficients (40 fitted, 120 held out) the engine recovers the
entries p117-01 and p117-02 of the lost notebook, the formulas of candidates I01, I02, I03 and identity (i) of I08,
and it reports that the alternating sums of Z², Z⁴, Z⁸ and the three-charge sum of the triangular lattice have their
elementary zeros exactly on Re s = rank/2. The three controls fail as they must, and rock salt (rank 3) has no
combination in the dictionary.

It does not show: any identity of power series (finitely many coefficients); any zero of any function (the lines are
read from a factor, the L-functions are not evaluated); anything about candidates I04 to I07, I09, I10, which were
not run.

## 6. Not done, in order of value

1. One kernel of exact invariants for `holoalg.py`, `domain_mapper.py` and `query_db.py` (findings 10, 11).
2. Targets of odd rank (rock salt, the Bain path of the de Sitter repository): they need theta series of weight 3/2,
   which are not sums of the present atoms.
3. Cusp forms as atoms, to reach rank 24 (the Leech lattice of the FrustratedOptimality repository).
4. Exact radial limits at roots of unity in place of `wrt_radial_extractor.py` (finding 12).
5. Retire or quarantine the mock and GPU scripts (finding 13).
