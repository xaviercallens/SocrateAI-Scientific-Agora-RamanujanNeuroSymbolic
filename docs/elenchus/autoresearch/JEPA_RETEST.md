# JEPA-LeanLM retest (round 3)

Date: 2026-11-30. Tool: `anse.formal.jepa_leanlm_prover --openrouter` (HiveMind OpenRouter gateway), plus `--retrieve` and `--chat`. Only pure mathematical statements were sent. Data: `jepa_retest.json`.

## Method
12 Lean 4 / Mathlib statements from our own work (3 linear, 3 nonlinear, 3 Finset/sum, 3 q-series/PowerSeries-style). For each: `--prove "<statement> := by"`; if the returned module failed in Lean, one more call with a hint comment (the hint names the right tactic or lemma). Each returned module was compiled in a scratch file with `lake env lean`. All 12 statements were first checked well-typed by hand proofs (all compile; axioms only propext, Classical.choice, Quot.sound). A first version of Q3 used an ambiguous `Finset.antidiagonal`; it was fixed (`Finset.HasAntidiagonal.antidiagonal`) and Q3 re-run, so the Q3 row refers to the corrected statement.

## Results

| id | class | statement (short) | plain | with hint | returned proof (plain) | retrieval relevant? |
|---|---|---|---|---|---|---|
| L1 | linear | a<b -> a+1<=b | FAIL | FAIL | `exact ⟨Nat.min_le_left ..⟩` | no |
| L2 | linear | x+y=10, x=2y+1 -> y=3 | FAIL | FAIL | `Nat.mul_lt_mul_of_pos_right h_lt ..` (unbound `h_lt`) | no |
| L3 | linear | 3n+2<=11 -> n<=3 (Int) | PASS | n/a | `omega` | no |
| N1 | nonlinear | (2m+1)^2 = 8(m(m+1)/2)+1 | FAIL | FAIL | `omega` | no |
| N2 | nonlinear | 2(n(n+1)/2) = n(n+1) | FAIL | FAIL | `omega` | no |
| N3 | nonlinear | 2ab <= a^2+b^2 (Int) | FAIL | FAIL | case split + `Int.mul_nonneg` | weak (`0 <= a*a`) |
| F1 | finset | sum of first n odd = n^2 | FAIL | FAIL | `unfold recruitWeight ..` | no |
| F2 | finset | Gauss: 2 sum_{i<=n} i = n(n+1) | FAIL | FAIL | induction from a HiveMind lemma | no |
| F3 | finset | sum 2^i + 1 = 2^n | FAIL | FAIL | same | no |
| Q1 | q-binom | Pascal for choose | FAIL | FAIL | `Nat.mul_le_mul_left tau0 hq` | no |
| Q2 | q-binom | [n+1]_X = 1 + X [n]_X | FAIL | FAIL | same | no |
| Q3 | PowerSeries | coeff of product (Cauchy) | FAIL | FAIL | `omega` | no |

**Success rate: 1/12 (8%)**, and the single pass is `omega` on a linear integer goal, which any tactic would close. Hinted retries: 0 gains out of 11. Mean latency of a `--prove` call: 1.04 s (0.9 to 1.4 s); `--retrieve` 1.2 to 1.5 s. Compile time dominated by `import Mathlib`.

## What the tool actually does
- The output is not generated for the statement. It is the nearest-neighbour entry of a 169-theorem index (all `hivemind_spec_lean4`, none from Mathlib), with its proof body pasted under our theorem name. Evidence: L2 returned identifiers (`h_lt`, `h_lr`) from a retrieved HiveMind theorem; F2/F3 returned the proof of the retrieved `ef_residual_stays_bounded_under_decay`; Q1/Q2 returned the proof of `waggle_dance_duration_monotone`.
- The hint comment changed nothing: outputs were identical with and without hint (deterministic retrieval, no generation from the prompt).
- `--chat --model hivemind/jepa-leanlm` is served by `hivemind/bee-lean-prover` and returns the same retrieved, unrelated theorem (about bucket partitions) labelled "Verified Proof" with "Tri-Axial Epistemic Audit passed = True". That label certifies the retrieved theorem, not our statement; it must not be read as verification of the request. Keys of the JSON module also show `triaxial_epistemic_audit` axes passing for unrelated modules.
- Retrieval: for 11/12 queries no relevant premise; N3 got `int_mul_self_nonneg`, loosely related and not what the proof needs.

## Comparison with round 2
Round 2 (two statements, N1 and N2): returned `omega` for both, Lean rejected both. Round 3 reproduces exactly that on N1 and N2 (same `omega`), and widens it: 1/12 overall, 0/3 for nonlinear, Finset and series. No progress; behaviour is stable and deterministic.

## Assessment
Not useful for our targets (Rogers-Ramanujan, q-binomial, Finset identities): no generation, an index containing no Mathlib, and a misleading audit label. Its only utility is as a literal syntax-check pipeline for HiveMind-internal Nat lemmas. Reference proofs here were hand-written (see the 12 passing ones in the scratch check; all use standard Mathlib: `Nat.even_mul_succ_self`, `Finset.sum_range_succ`, `Nat.choose_succ_succ`, `PowerSeries.coeff_mul`). A useful retest would need either an index built from Mathlib or a real generative prover.

## DeepSeek-Prover route
`/v1/models` lists 10 names: hivemind/auto, bee-lean-prover, coder, coder-lite, crowd-v1, gemma-core, granite-moe, jepa-leanlm-ollama, mistral-core, qwen35-core. No DeepSeek-Prover entry. `--chat --model hivemind/bee-lean-prover` gave the same retrieval output as above. So there is no DeepSeek-Prover route through this gateway. The separate Cloud Run service `deepseek-prover-v2` (ingress=internal) was not touched and no cloud configuration was changed. Gateway account balance is a virtual HMT credit (each call charged about 0.08 HMT, stated "0.00 EUR"); no credentials were printed.
