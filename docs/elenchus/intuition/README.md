# Intuition mode: candidates for lattice physics, strings and the de Sitter window

Written 2026-12-26 by an AI agent. No human review. Nothing here is a result.

| File | Content |
|---|---|
| [REVIEW_NAGA_ENGINE.md](REVIEW_NAGA_ENGINE.md) | review of the genetic engine of Project NAMAGIRI and of its physics files; what was changed |
| [CANDIDATES.md](CANDIDATES.md) | ten statements I01 to I10 taken from entries of the lost notebook, frozen before any run, **not tested** except where `ENGINE_RUN.md` says so |
| [ENGINE_RUN.md](ENGINE_RUN.md), `engine_run.json` | generated: the first run of the new mode on lattice targets and controls |
| `review_runs/` | the script and the output behind finding 1 of the review |
| [FILTERS_RUN.md](FILTERS_RUN.md), `filters_run.json` | generated: three exact filters (product class of the targets, symmetry filter on I08, ratio test on I10) |
| [REVIEW_2.md](REVIEW_2.md), `review_2/` | generated: two pasted analyses of I01 to I10 checked claim by claim; pre-registration, exploration script and its output for I03, I04, I05 |
| [REVIEW_3.md](REVIEW_3.md), `review_3/` | a pasted Lean specification compiled as given (it fails) and read part by part; what was kept is in `ThreeTierChecks.lean` |
| [REVIEW_4.md](REVIEW_4.md), `review_4/` | the second version of that specification: compiled as given (it fails; two parts arrived without indentation), its five additions and its "principles" read claim by claim; the instructions it contains for agents were not executed |
| `../../../dualscale/lean/DualScale/Elenchus/Autoresearch/IntuitionOpen.lean` | the statements behind I03, I04, I05 and I09 that Mathlib cannot prove today, written as `Prop`, with small cases |
| `../../../dualscale/lean/DualScale/Elenchus/Autoresearch/ThreeTierChecks2.lean` | the threshold 2730/691, the control for even c, and the lower bound 19 for the forms a² + ab + cb² with c ≥ 11 |

Reproduce:

```bash
python3 tools/run_physics_intuition.py
python3 -m unittest tests.test_physics_intuition
python3 tools/run_intuition_filters.py
python3 -m unittest tests.test_intuition_filters
python3 docs/elenchus/intuition/review_2/explore.py   # double precision, exploration only
python3 docs/elenchus/intuition/review_2/make_review.py
```

Rules that apply here: a candidate is a guess with a test, a control that must fail and a kill criterion; it becomes
a hypothesis of the autoresearch loop only when it is copied unchanged into `../autoresearch/hypotheses/` and tested
under `../autoresearch/program.md`; no claim of novelty; the other repositories named in the candidates were read,
not written.
