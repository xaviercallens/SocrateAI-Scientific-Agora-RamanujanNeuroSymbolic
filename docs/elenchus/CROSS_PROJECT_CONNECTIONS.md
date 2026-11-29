# Where the Ramanujan formalization can be reused (survey, 2026-11-29)

Scope: README-level survey of the author's other **public** repositories. No
file in those repositories was changed. Entries describe a possible reuse, not
work that has been done. Counts and file names were read from READMEs and
declaration headers and were not re-verified by building those projects.

| Repository | What it is | What it could take from this repo |
|---|---|---|
| SocrateAI-Lean-Lib | Lean 4 foundation library (several domains) | Its `Moonshine/RAMA_EtaQuotient.lean` holds exponent arithmetic only; `QSeries/` and `Math/EtaQuotient.lean` give the q-series content. Its `NumberTheory/DedekindSum.lean` is the missing ingredient for a Rademacher multiplier here. |
| SocrateAI-Scientific-Agora-LeanMaster (and the StringTheoryFormalization repo) | Double Field Theory, M24 moonshine arithmetic, K3xT2 | `Physics/RamanujanBridge.lean`: critical dimensions 26 and 10 and the 1/24 zero-point constant as theorems; Cardy growth for BPS multiplicities. |
| SocrateAI-Scientific-DualScaleSimulator | T-duality and string dynamics on K3xT2 | Its HoloAlg sketch uses global axioms; the conditional (hypothesis-parameter) style used here, and the documented sign of `groundStateShift` (-E0), are the template for an R1 cleanup. |
| SocrateAI-Scientific-QuantumFluids | Lean library of quantum-fluid physics | It proves zeta at even integers and a Bose integral; with zeta(-1), zeta(-3) and `casimir_coefficient` this gives a common Casimir / zero-point / Stefan-Boltzmann package. `ono70_hasSum_zeta_eight` duplicates its zeta(8) and should be shared. |
| SocrateAI-Scientific-SectorCausalityTheory | Criterion for physically distinguished self-dual points | Eta S-transformation and the Rogers-Ramanujan characters (Lee-Yang model, c_eff = 2/5) are concrete CFT test cases. |
| SocrateAI-Scientific-MechanicaFluidorum, SocrateAI-Scientific-Mensura | Navier-Stokes programme (Hypothesis U) | Consumers of `NS/` (Aubin-Lions scaffolding). Note: the forwarding theorem `aubin_lions_subsequence_of_hypothesisU` was removed here as equivalent to its hypothesis; downstream code should apply the hypothesis directly. |
| SocrateAI-DualScaleTopologicalUniverseModel-LeanProposal, Mirror-Map-Sieve | Apery-like operators, Calabi-Yau periods | Generating functions are eta quotients; `QSeries` coefficient machinery can certify expansions. |
| SocrateAI-Dual-Scale-Agora-Lab | Outreach hub on Ramanujan, black holes and holography | Its narrative claims should be aligned with the tags used in `docs/book/etudiant/fr/main.md`: only the arithmetic cores are Lean-proved; black-hole statements are cited physics or conjecture. |

## Recommended first three steps

1. Share zeta special values: one module exporting zeta(-1), zeta(-3), zeta(2), zeta(4), zeta(8), used by both this repo and QuantumFluids.
2. Import `Physics/RamanujanBridge.lean` into the string-theory formalization so that 26, 10 and 1/24 are derived, not asserted.
3. Use Lean-Lib's Dedekind sums to state the Rademacher series for p(n) here, then prove log p(n) ~ pi sqrt(2n/3): the Cardy formula at c = 1 as a theorem (student project 5 of the book).
