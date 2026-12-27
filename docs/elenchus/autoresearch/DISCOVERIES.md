# Did the loop (55 hypotheses) find a discovery or a corollary? (2026-11-30)

Written by an AI agent session. No human review. Short answer: **no established new mathematics. Yes to new Lean corollaries of our proved results, all of them formalisations of classical theorems.** "Known" means found in the sources opened by the loop; absence of a hit is not novelty.

## (i) New-to-this-repository Lean theorems (corollaries of our proved results; the mathematics is classical)

Compiled by me in this session with `flock ... lake env lean <file>` from `dualscale/lean`: both files, 0 errors (JacobiCube 17.5 s, RamanujanCongruences 22.3 s wall; one linter warning, unused variable `hk`, JacobiCube.lean:214). `grep sorry|axiom|native_decide` on both files: no hit (the only "axiom" hit is the comment line stating there is none). `#print axioms` in a scratch copy (scratchpad, not the repo) for `jacobi_cube`, `jacobi_cube_tprod`, `coeff_jacobi_cube`, `ramanujan_mod5`, `ramanujan_mod7`, `H06_euler_unconditional`, `euler_partSeries_mul`, `jacobi_cube_zmod`: all depend on exactly `propext, Classical.choice, Quot.sound`. The modules they import (RogersRamanujan, PartitionMod5, H06) were already built; I did not rerun those. Independent adversarial review (a second session, 2026-11-30): recompiled JacobiCube (19 s) and RamanujanCongruences (24 s) with the flock command, 0 errors, same single warning; re-ran `#print axioms` on all eight names above in a scratch copy, all exactly propext, Classical.choice, Quot.sound; read the statements: none is vacuous, `hb`, `hjl` and the prime hypothesis are used, the only `decide` is on `ZMod 7` (kernel, not `native_decide`). `RamanujanCongruences` has no .olean yet (only its imports are built), which is why the axiom check used a copy.

| Lean name (namespace `DualScale.Elenchus.Autoresearch...`) | statement | classical? |
|---|---|---|
| `JacobiCube.jacobi_cube` | `(pentagonalSeries ℤ)^3 = Σ (-1)^m (2m+1) X^(m(m+1)/2)` in `ℤ⟦X⟧` | Jacobi 1829 (via the triple product); proof route here is the finite triple product differentiated at z=1, built on our Rogers–Ramanujan files |
| `JacobiCube.jacobi_cube_tprod` | same, with `(∏' n, (1 - X^(n+1)))^3` | same |
| `JacobiCube.coeff_jacobi_cube` | explicit coefficient formula | same |
| `RamanujanCongruences.euler_partSeries_mul` | `partSeries * eulerSeries = 1` (discharges hypothesis `hEuler` of PartitionMod5) | Euler |
| `RamanujanCongruences.ramanujan_mod5` | `5 ∣ card (Nat.Partition (5n+4))` for all n, **no hypothesis** | Ramanujan 1919 |
| `RamanujanCongruences.ramanujan_mod7` | `7 ∣ card (Nat.Partition (7n+5))` for all n, no hypothesis | Ramanujan 1919 |
| `RamanujanCongruences.jacobi_cube_zmod` | Jacobi's identity over `ZMod l` | corollary |
| `RamanujanCongruences.H06_euler_unconditional` | for prime l, j with 3 ≤ jl, 8b+1 ≡ 0 (mod l): coefficient of q^(ln+b) of `(E^(jl-3))⁻¹` over `ZMod l` is 0; the `hJac` hypothesis of H06 is gone | Kiming–Olsson 1992 for j=1 |

So the conditional statements of round 2 (`ramanujan_mod5_of_euler_jacobi`, `H06_euler`) are now unconditional: both hypotheses (Euler product times pentagonal theorem, Jacobi cube) are proved. Mod 7 is new in the repository but the argument is the classical one: E^6 = J·J and (2m+1)^2+(2m'+1)^2 = 7(8n+6) forces 7 | 2m+1 because −1 is not a square mod 7.

What these are not: nothing here is a new theorem of mathematics. They are, to my knowledge, the first Lean proofs of these statements *in this repository*; I searched (below) and did not find an existing Lean formalisation of p(5n+4) or p(7n+5), but a web search with snippets cannot rule one out (Lean Zulip, Mathlib PRs, and the 2026 Lau–Lee–Ono Lean work cited in REPORT.md were not read).

Not derivable by the same method (checked by reasoning, not by Lean): mod 11 (p(11n+6)), because E^10 is not a product of two copies of Jacobi cubes, so the two-triangular-number argument has no analogue. We did not try.

## (ii) The 34 new hypotheses, by status (from `results/H22..H55.json`, not rescored)

Status as in the current result files (counted by script): **known 23 (H22–H26, H29, H31–H34, H37, H39–H41, H44, H46–H52, H55), false 7 (H30, H35, H36, H38, H43, H53, H54), keep 3 (H27, H42, H45), discard 1 (H28)**. `SELECTION_ROUND3.md` (22/7/3/2) predates later updates: it lists H26 as discard and H45 at its round-3 score; the result files now say H26 known (negative finite-window statement) and H45 keep 9 after round 2.

- **Keep, evidence plus partial Lean (H26, H27, H42, H45 recompiled by the reviewing session: 0 errors, no `sorry`; `#print axioms` of `cyclotomic_dvd_L0`/`L1` = propext, Classical.choice, Quot.sound; the experiment numbers below are recorded results, not all re-run):**
  - H27, cyclotomic factors of the finite Rogers–Ramanujan (Schur) polynomials L0(M), L1(M). Lean (`H27.lean`, recorded): for every d with 5 | d and every k, Φ_d | L0(k d + d − 1) and Φ_d | L1(k d). Not proved: the converse (no other factors) and the families M ≡ ±2 mod 5. Numerical agreement: 9.7 million (d, M, family) cases, d ≤ 2200, M ≤ 2200 by a second algorithm that evaluates the recurrence at a primitive d-th root of unity in a prime field (two primes): a nonzero value refutes exactly, but a zero is only modular agreement, so beyond the exact range this is strong evidence, not exact verification, and for M > 93 only d ≤ 2200 is covered (not all d); exact over Z[x]/Φ_d for d ≤ 120, M ≤ 400. Evidence, not proof, outside the Lean part.
  - H42, rank–crank inequality M(m,n) ≤ N(m,n) for n ≥ m², m ≥ 7: 362 442 cases, 0 violations, but T(m)/m² creeps to 0.944 at m = 72 and may exceed 1. Lean: skeleton and a few lemmas only (`H42.lean`), no theorem.
  - H45, order-7 mock theta ordering a0 ≤ a1 ≤ a2: **proved for all n in Lean** (`ordering`, `a1_pos`, `a2_pos`), but the result file itself calls it "a three-line corollary of the definitions, mathematically trivial". Review note: that is the result file's self-assessment and is too strong as a description of the formal proof, which is about 100 lines (termwise identities such as T1 = (1+q^n) T0 and nonnegativity of coefficients); it is elementary and probably folklore, not a deep result, and the Lean statement is about the explicit series defined in `H45.lean` (agreement with the mock theta definitions is by inspection of the docstrings, not checked by Lean). The equality sets and zeros of a0 are not in Lean.
- **Known, value is formalisation (H26 is a known/negative finite-window item):** H22/H23 (Schur polynomials at q = ±1 are Fibonacci), H29 (Gaussian binomial at −1), H31/H40 (Frobenius, coloured partitions), H32/H33 (triangular numbers and sums of two/three squares), H48 (τ odd iff odd square, conditional on the Jacobi cube, which is now proved), H49/H55 (scratch Lean only, not in repo). Of these only the Frobenius mechanism of H31/H40 is already used by the new Lean files (via H06).
- **False:** H30 (unimodality of Schur polynomials fails: L0(q,11)), H35, H36, H38 (η⁵ has a zero at 1560, known), H43, H53, H54. These are corrections of our own conjectures and are valid results.
- **Discard:** H28 (monotonicity is generic, 3/6 controls also monotone).
- **JEPA-LeanLM retest** (`JEPA_RETEST.md`): 1/12 pass, and the one pass was `omega` on a linear goal. It returns the nearest of 169 HiveMind lemmas, no Mathlib; no DeepSeek-Prover route exists in the gateway. Every Lean proof in this round was written by hand and judged by the kernel.

## (iii) Anything possibly new

Candidates: only H27 (the full cyclotomic-factor pattern of the finite Rogers–Ramanujan polynomials) and, much more weakly, H42 and the equality sets of H45.

Search record. Loop agents, 2026-11-30 (recorded in `results/H27.json` etc.): web search 'cyclotomic polynomial factors of Schur polynomials Rogers-Ramanujan finite q-Fibonacci divisibility' (found arXiv 2403.10817, math/0108193, math/0701802, Cigler 1604.07977 abstract only, Pan math/0508546 for the first family); OEIS by initial terms (uninformative); H42: 'Chan Mao inequalities ranks and cranks of partitions M(m,n) N(m,n)' (snippets); H45: three web queries plus OEIS A053275–A053277 pages.
This session (web search, standard mode, 2026-11-30, snippets only): (1) 'Lean 4 Mathlib Ramanujan congruence p(5n+4) mod 5 formal proof Jacobi identity eta cubed': no Lean formalisation found; found arXiv 2509.00532 (short classical proof). (2) 'Ramanujan congruence p(7n+5) mod 7 formalized Lean theorem prover partitions': none found. (3) 'cyclotomic factors Schur polynomials Rogers-Ramanujan finite sums divisible by cyclotomic polynomial index divisible by 5': nothing on the statement; related only (Stanton arXiv 2507.00433, Warnaar math/0108193, Hidaka–Itoh 2403.10817).
Not searched: zbMATH, MathSciNet, MathOverflow, Andrews–Berndt volumes, Lean Zulip, Mathlib PRs, Cigler's full text (the M ≡ ±2 mod 5 family was found, by abstract, in the circle of 1604.07977). Not read in full: any paper above.

**Strong caveat.** Snippet-level searches failing to find a statement is weak evidence. H27's 5 | d family is now a Lean theorem but is a divisibility that a specialist may regard as folklore (roots-of-unity evaluation of Schur's sum). The "discovery" is at best a conjectural complete list of d, supported by 9.7 million exact cases. I do not claim it is new.

## (iv) What remains open

- H27: converse direction and the M ≡ ±2 mod 5 families (plan: evaluate the Schur–Andrews sum at M-th roots of unity; estimated 1–2 hours by the result file); no proof for general M of the full d-list.
- H42: asymptotic proof, or a certified counter-range for huge m. H45: equality sets and zeros of a0 in Lean (hand proof only).
- H04: finiteness of all zeros; H12: mod 7 and 11 literature check; H11 inconclusive; H07 and H14 still conditional on identities (H07: Gauss and four-square; H14: heat and derivative identities). Jacobi's cube no longer blocks H48 or H06, so H48 can now be formalised.
- p(11n+6) ≡ 0 mod 11 is not covered; needs a different argument.
- Human review of definitions (τ, θ₄, L_c) and of all scores; a specialist question on H27.

## (iv) Addendum 2026-12-25: τ congruences, the 691 congruence, weight-12 rigidity, H27 family `d = M`

Written by an AI agent session. No human review. **No new mathematics**: every statement below is classical (Ramanujan 1916, Carlitz, Pan 2006). The value is the kernel check. Each file was compiled with `flock ... lake env lean <file>` from `dualscale/lean`: 0 errors, 0 warnings. `#print axioms` (scratch copies) on the theorems named below: `propext, Classical.choice, Quot.sound` only. `dualscale/ci/audit_lean.py`: passed on 102 files. `tools/mathesis-gate/mathesis_gate.py --report-only --skip-footprints` on `Elenchus/Autoresearch`: hygiene and vacuity pass (footprints not run).

| File | Lean name | statement | source |
|---|---|---|---|
| `TauCongruences.lean` | `tau_odd_iff`, `tau_mod3`, `tau_mod5`, `tau_mod7`, `tau_mod23` | τ(n) odd iff n is an odd square; 3 ∣ τ(3n); 5 ∣ τ(5n); 7 ∣ τ(n) for n ≡ 0,3,5,6 mod 7; 23 ∣ τ(n) for n a non-residue mod 23 | Ramanujan 1916 |
| `Tau691.lean` | `tau_sigma_691_iff_theta`, `theta_coeff_two` | 691-congruence ⇔ integrality of E₁₂ + (24h − 65520/691)Δ; its q² coefficient is 196560 − 576h | classical |
| `Tau691Unconditional.lean` | `qExpansion_discriminant` | the analytic q-expansion of Mathlib's Δ is the formal series X·∏(1−Xⁿ)²⁴ | bridge analytic/formal |
| | `deltaIdentity`, `e12Identity` | 1728Δ = E₄³ − E₆², 691E₁₂ = 441E₄³ + 250E₆² as formal power series | classical; Mathlib's dimension formula and Sturm bound |
| | `ramanujan_tau_691` | 691 ∣ τ(n) − σ₁₁(n) for all n, no hypothesis | Ramanujan 1916 |
| `Tau691Corollaries.lean` | `weight12_qExpansion`, `isNiemeierTheta_of_modularForm` | a level-one weight-12 form with a₀ = 1 is E₁₂ + (a₁ − 65520/691)Δ; with integer coefficients and a₁ = 24h it has the Niemeier shape | classical |
| | `tau_formula` | 756τ(n) = 65σ₁₁(n) + 691σ₅(n) − 691·252·Σσ₅(i)σ₅(n−i), n ≥ 1 | Ramanujan |
| | `e8Identity`, `sigma_seven_convolution` | E₄² = E₈; σ₇(n) = σ₃(n) + 120Σσ₃(i)σ₃(n−i), n ≥ 1 | classical |
| `TauStabilisation.lean` | `H21_tau_eq`, `tau_three`, `tau_four` | the truncated-product τ of `H21.lean` equals the infinite-product τ; τ(3) = 252, τ(4) = −1472 | closes the "stabilisation NOT proved" remark of H21 |
| `H27Carlitz.lean` | `cyclotomic_dvd_L0_self_iff` | for M > 0: Φ_M ∣ L0(X, M) ⇔ M ≡ ±2 mod 5 | Carlitz; Lemma 1.1 of Cigler arXiv:1604.07977 |
| | `cyclotomic_dvd_L0_of_H27` | the "if" direction of H27 for L0 (both families) | Carlitz; Pan 2006 (via Cigler) |

Still not proved:

- The full congruences τ(n) ≡ nσ₃(n) mod 7, τ(n) ≡ nσ₁(n) mod 5, τ(n) ≡ n²σ₁(n) mod 3 (only the vanishing cases are). They need Ramanujan's derivative identities for E₂, which Mathlib does not have as q-expansion statements.
- Anything about lattices. `isNiemeierTheta_of_modularForm` reduces the Niemeier statement to one input, that the theta series of an even unimodular lattice of rank 24 is a level-one modular form of weight 12; no lattice is defined.
- The converse of H27 (no other cyclotomic factors) for d ≠ M, and the L1 family Φ_{M+1} ∣ L1(M).

**H27 literature update (2026-12-25).** Read: J. Cigler, *Some divisibility properties of q-Fibonacci numbers*, arXiv:1604.07977 (via alphaXiv; statements below are from reading notes, equation numbers to be rechecked against the PDF before any citation). With F_{n+1}(q) = L0(q, n): Lemma 1.1 (attributed to Carlitz) is "Φ_n ∣ F_{n+1} iff n ≡ ±2 mod 5"; equation (1.7) (attributed to H. Pan, Discrete Math. 306 (2006) 2118–2127) is F_{5n} ≡ 0 mod Φ_{5n}; Theorem 2.1 gives divisibility of F_{5^k m} by [5^k]_{q^m}; Corollary 1.2 evaluates F_{kn+ℓ} at a primitive k-th root of unity through ordinary Fibonacci numbers and the values F_ℓ(ζ_k), G_ℓ(ζ_k), ℓ < k. Consequence for H27: **both divisibility families of H27 are in the literature** (the d = M family exactly; the 5 ∣ d family at least for d = M+1, and for d ∣ M+1 by the periodicity argument of `H27.lean` or Theorem 2.1), contrary to the earlier note that the 5 ∣ d family "was not found". Corollary 1.2 is the natural tool for the converse; it was not formalised and no proof of the converse was derived from it here. What was not found in this source: the completeness statement (the list of d is exhaustive for every M). Pan's paper itself was not read. Not searched: zbMATH, MathSciNet. The completeness statement remains evidence only (`experiments/h27_round2.py`).

## (v) Addendum 2026-12-25 (later): full congruences mod 5 and 7, and the lattices

Written by an AI agent session. No human review, no second agent. **No new mathematics**: Ramanujan 1916 (`Ramanujan1916`), Hecke, Conway–Sloane (`ConwaySloane1988`). This addendum proves the mod 5 and mod 7 congruences and the lattice item listed as "still not proved" in (iv), and corrects (iv) on one point: the full congruences mod 5 and 7 did **not** need Ramanujan's differential system. The mod 3 congruence (for n ≡ 1 mod 3) and the converse of H27 stay open. *(Later the same day the mod 3 congruence was proved, see (vi).)*

### (v.1) `TauDerivative.lean` (package `dualscale/lean`, Lean v4.34.0-rc2)

Route: one formal identity, the logarithmic derivative of the product, `θΔ = E₂Δ` with `θ = X d/dX` and `E₂ = 1 − 24 Σ σ₁(n) Xⁿ`. With `1728Δ = E₄³ − E₆²`, `E₄² = E₈` and Fermat on divisor sums: mod 5, `E₄ ≡ 1` and `E₆ ≡ E₂`, so `3Δ ≡ 1 − E₂²`; mod 7, `E₆ ≡ 1` and `E₄² ≡ E₂`, so `6Δ ≡ E₄³ − 1`. Applying `θ` and cancelling a unit of `(ℤ/p)⟦X⟧` gives the result.

| Lean name | statement |
|---|---|
| `theta_pentagonal`, `theta_tauSeries` | `θ ∏(1−Xⁿ) = −(Σσ₁(n)Xⁿ) ∏(1−Xⁿ)`; `θΔ = E₂Δ` |
| `tau_recurrence` | `n τ(n) = τ(n) − 24 Σ_{i+j=n} σ₁(i) τ(j)` |
| `tau_sub_one_dvd`, `tau_even`, `tau_mod3_two`, `tau_mod24` | `24 ∣ (n−1) τ(n)`; `8 ∣ τ(2n)`; `3 ∣ τ(3n+2)`; `24 ∣ τ(n)` for n even, n ≢ 1 mod 3 |
| `tau_mod5_full` | `5 ∣ τ(n) − n σ₁(n)` for all n |
| `tau_mod7_full` | `7 ∣ τ(n) − n σ₃(n)` for all n |
| `neg_ctrl_five`, `neg_ctrl_seven`, `neg_ctrl_mod24` | the weights cannot be exchanged (`τ(2) − 2σ₃(2) = −42`, `τ(2) − 2σ₁(2) = −30`); `24 ∤ τ(1)` |

Checks: `lake build DualScale.Elenchus.Autoresearch.TauDerivative` completed (8772 jobs), no error and no warning in the new file; `#print axioms` on 14 names (all of the table, plus `red_tau_five`, `red_tau_seven`), from a scratch file importing the built module: `propext, Classical.choice, Quot.sound` only; `audit_lean.py` passed on 103 files; mathesis gate report-only on `Elenchus/Autoresearch` (38 files): hygiene and vacuity pass (footprints not run).

### (v.2) `dualscale/lean-niemeier` (second package, Lean v4.36.0, TauCeti as trust base)

The single missing input of (iv), modularity of the theta series of an even unimodular lattice of rank 24, exists in TauCeti (`TauCeti2026`, commit `d91980bd`), the library already used by milestone M5 of SocrateAI-Scientific-FrustratedOptimality. The package imports `../lean`, TauCeti and the Leech files of FrustratedOptimality; see its `README.md` for statements, trust base and build route.

| File | Lean name | statement |
|---|---|---|
| `Bridge.lean` | `int_representationNumber` | `691 r_L(2m) = 65520 σ₁₁(m) + (691 r_L(2) − 65520) τ(m)` in ℤ, L even unimodular of rank 24, with the integer `tau` |
| | `int_sub_dvd`, `int_mod_five`, `int_mod_seven` | `r_L(2m) ≡ r_L(2) τ(m)` mod 65520; `≡ r_L(2)·mσ₁(m)` mod 5; `≡ r_L(2)·mσ₃(m)` mod 7 |
| | `leech_isNiemeierTheta`, `leech_dvd`, `leech_four` | the Leech lattice has the shape `IsNiemeierTheta 0`; `65520 ∣ r(2m)`; `r(4) = 196560` |
| `Rootful.lean` | `niemeier_isNiemeierTheta`, `niemeier_four` | the 23 lattices with roots have the shape with h = Coxeter number; `r(4) = 196560 − 576h` |
| | `niemeier_representationNumber` | `r_N(2m) = r_Leech(2m) + (number of roots)·τ(m)` |
| `Frustrated.lean` | `frustrated_tau`, `abs_tau_le` | the analytic τ of FrustratedOptimality is the integer `tau`; `|τ(n)| ≤ (6/5) n⁶` |
| | `niemeier_LSeries` | `Σ r_N(2n) n^{−s} = (65520/691) ζ(s)ζ(s−11) + (24h − 65520/691) Σ τ(n) n^{−s}` for Re s > 12 |
| | `leech_pos`, `niemeier_pos` | every even norm ≥ 4 (Leech), ≥ 2 (the 23) is represented |

Checks. Route used: `build_local.py` (no fetch; `lean` v4.36.0 inside `bwrap` without network), against the TauCeti checkout and compiled Mathlib of FrustratedOptimality's M5. The 145 TauCeti modules of the Niemeier lattices that were not yet compiled were compiled from TauCeti's sources (rc 0 each, no warning, about 25 minutes). The nine files of `../lean` in the import chain compile unchanged under v4.36.0 except `JacobiCube.lean` (copy with four proof-only edits, `compat.patch`); `Tau691Corollaries.lean` gives two linter warnings there (line 101), none under v4.34.0-rc2. `Bridge`, `Rootful`, `Frustrated`: rc 0, no warning; the 27 `#print axioms` lines give `propext, Classical.choice, Quot.sound` only (`AXIOMS.txt`). Mathesis gate report-only on the three files: hygiene and vacuity pass. Kernel replay with `leanchecker -v` (same toolchain, one module per call, imports trusted): rc 0 for the 18 modules of the chain that are not TauCeti's. For the 145 TauCeti modules compiled here, see `dualscale/lean-niemeier/REPLAY.md`. **Not done:** `lake build` with the package's `lakefile.toml` (it would fetch and rebuild TauCeti and Mathlib); `leanchecker --fresh`; any review by a second agent or a human.

Link with FrustratedOptimality (reading by the AI, not a result). Its F8/F9/F21 experiments study the Dirichlet series of the 24 Niemeier lattices numerically; `niemeier_LSeries` is the formal decomposition those series rest on, and the constant `65520/691 ≈ 94.82` appears to be the `E` of its note FD-M6 (its `2E ≈ 189.64` equals `2·65520/691` to the digits given). `niemeier_pos` and `leech_pos` give the support `n ≥ 1` (roots) and `n ≥ 2` (Leech) used in the setup of its conjecture B2. Nothing here says anything about the zeros.

### Still not proved

*(List as written before addendum (vi). Two of its items changed there: the first one is now proved, and the first claim of the second one was wrong.)*

- **[Proved since, see (vi.1)]** `τ(n) ≡ n² σ₁(n) (mod 3)` for `n ≡ 1 (mod 3)`. The formal route gives nothing there (`E₂, E₄, E₆ ≡ 1`, `1728 ≡ 0` mod 3). Possible route, hand reasoning by the AI, not formalised and not checked by anyone: mod 3, `Δ ≡ X ∏(1−X^{3n})⁸`, so the congruence would follow from the cubic theta identity `Σ_{k≥0} (Σ_{d ∣ 3k+1} (d/3)) Xᵏ = ∏ (1−X^{3n})³/(1−Xⁿ)` (the function `c(q)` of `BorweinBorwein1991`; first six coefficients 1, 1, 2, 0, 2, 1 checked by hand), which Mathlib does not have.
- **[First claim wrong, see (vi.1): TauCeti proves pairwise non-isometry]** That TauCeti's 23 lattices are pairwise non-isometric, that the list of 24 is complete, any bound on the number of roots of a general even unimodular lattice of rank 24, anything on zeros of the Niemeier Dirichlet series.
- The converse of H27 for d ≠ M and the L1 family (unchanged from (iv)).
- Human reading: the definitions of the 23 lattices in TauCeti, and every statement of this addendum.

## (vi) Addendum 2026-12-25 (night): the four open items of (v), and round 4 (H56–H60)

Written by an AI agent session. A second AI agent ran the round-4 experiments, a third read TauCeti's definitions. **No human review. No new mathematics**: every statement below is classical or a short corollary of classical results. All Lean files are in the second package `dualscale/lean-niemeier` (Lean v4.36.0); its `README.md` has the statements, the trust base and the build routes.

### (vi.1) The four items listed as open in (v)

| Item of (v) | State now |
|---|---|
| `τ(n) ≡ n²σ₁(n) (mod 3)` for n ≡ 1 mod 3 | **Proved**, and more: `tau_mod36`, `36 ∣ τ(n) − n²σ₁(n)` for every n (`Niemeier/Ramanujan.lean`). Route: Ramanujan's three differential equations, which the Mathlib of November 2026 has for functions on the upper half-plane; they are transferred to `ℤ⟦X⟧` (`ramanujan_E2/E4/E6`), then `1728Δ = E₄³ − E₆²` is expanded. The cubic theta identity suggested in (v) was not needed. Not available in the main package (older Mathlib). Modulo 9 this is equation (1.2) of `BalakrishnanCraigOno2020`. |
| TauCeti's 23 definitions read by nobody | **Read by two AI agents, still by no human.** Tables of glue codes, glue orders and root counts agree with Table 6 of `ManningCoe2023` (which reproduces Conway–Sloane p. 407) in all 23 rows; the one difference is a misprint in that source (628 for 528). A third AI agent then read the statements of the five new Lean files against their prose: no statement wrong or vacuous; nine imprecisions in comments and in the README (a missing `m ≥ 1`, a missing "p prime", "the zero" for an existence statement, and smaller ones), all corrected. Details and the list of what nobody checked: `dualscale/lean-niemeier/REVIEW_DEFINITIONS.md`. |
| "Nothing proves the 23 lattices distinct, nor the list complete" | **The first half of that sentence was wrong.** TauCeti proves that the 24 rows are pairwise non-isometric; `niemeier_isometry_iff` restates it with its axioms printed. Completeness is still not proved; `complete_of_atMost` (`Niemeier/Complete.lean`) derives it from one explicit hypothesis, the upper bound 24 of Niemeier's theorem (`Niemeier1973`), and `not_atMost_twentyThree` shows 23 would be false. |
| `lake build` never run; FrustratedOptimality not declared | **Declared and run, offline.** `lakefile.toml` now requires the package `lean-m5` of FrustratedOptimality at commit `c4df5a5`; `lake update` and `lake build` were run without network on existing checkouts (`lake_local.py`); `lake-manifest.json` was written by Lake. Result: `lake update` rc 0 (nothing fetched); `lake build` rc 0 in 38 min 58 s (19572 jobs, 377 TauCeti modules and 27 others compiled, Mathlib taken as already compiled), rc 0 again after the last files were added (2 min 6 s), and a third run that compiles nothing. Not run: the same build on a fresh clone that fetches from GitHub; only the existence of the three pinned commits in the three public repositories was checked. |

### (vi.2) Round 4: H56–H60

Statements fixed before the first run; each script is exact, single process, under 300 s, with its own perturbed-statement controls. Files: `hypotheses/H56..H60.md`, `experiments/h56..h60.py`, `results/H56..H60.json`, `log_round4.tsv`. The five scripts were re-run unchanged by the orchestrating agent: same verdicts, same counts. Statuses are those of the experiment agent and were not changed after the Lean proofs.

| id | statement | experiment | status | Lean (`Niemeier/…`) |
|---|---|---|---|---|
| H56 | `τ(n) ≡ n²σ₁(n) (mod 36)`; `Δ = P³θ²A + 36P²(θA)² + 13824(θA)³ + 432P·θA·θ²A − 432(θ²A)²` | n ≤ 20000, 0 counterexamples, gcd of the differences exactly 36; 9/9 controls false | `known` | `Ramanujan.lean`: `tau_mod36`, `tauSeries_five_terms`, `neg_ctrl_72` |
| H57 | the gcd of the shells `r_N(2m)`, m ≥ 1, is `24·gcd(h, 2730)` (65520 for Leech) | m ≤ 3000, 19 values of h; 3/3 controls false | `discard` (easy corollary) | `Shells.lean`: `niemeier_dvd_iff`, `leech_dvd_iff` |
| H58 | `24 ∣ r_N(2m)`, and `r_N(2m)/24` is odd iff h is odd and m is an odd square | m ≤ 20000, 18 values of h, 360000 cases; 5/5 controls false | `discard` (easy corollary) | `Shells.lean`: `niemeier_dvd24`, `niemeier_parity` |
| H59 | for coprime m, n: `65520(24h·r_N(2mn) − r_N(2m)r_N(2n)) = (691·24h − 65520)·r_Λ(2m)r_Λ(2n)` | 166649 cases; 5/5 controls false; empty for h = 0 | `discard` (algebraic corollary) | `Hecke.lean`: `niemeier_mul`, with `tau_mul_coprime`, `tau_prime_pow` |
| H60 | `L(Δ,s) ≠ 0` for Re s ≥ 12; `Z_N(s) = 0 ⟺ −Z_Λ(s)/(24L(Δ,s)) = h`; no common zero for different h | finite parts only (bound on τ for n ≤ 20000, tail sum, coefficient identity); 3/3 controls false | `discard` (short deduction) | `Zeros.lean`: `LSeries_tau_ne_zero` (constant 6/25, not the 1/30 of the statement), `niemeier_zero_iff`, `niemeier_no_common_zero`, `leech_zero_not_shared` |

Remarks.
- H57 and H58 hold for every integer h, not only for Coxeter numbers of lattices (46 other values tested): they are facts about the formula `E₁₂ + (24h − 65520/691)Δ`. The Lean statements are about TauCeti's lattices.
- One prescribed check failed and was reported, not tuned: the formula `((θ₃¹² + θ₄¹² + θ₂¹²)/2)²` given to the experiment agent for `D₁₂²` is the theta series of the odd lattice `D₁₂⁺ ⊕ D₁₂⁺` (first mismatch at the coefficient of x⁴: 85584 against 183888). The error was in the prescription written by the orchestrating agent. The glue formula the experiment agent used instead matches to q¹⁰⁰.
- Correction made after the loop: the experiment agent attributed arXiv:2005.10345 to four authors; it has three (`BalakrishnanCraigOno2020`). Page 1 was read by the orchestrating agent; equation (1.2) is as quoted.
- Link with FrustratedOptimality (reading by the AI, not a result of that repository): `niemeier_ne_zero_of_leech_zero` says that no zero of the Leech series in Re s > 12 is a zero of the series of a lattice with roots; `leech_zero_not_shared` applies it to a zero in the box certified in its milestone M3 (an existence statement: nothing says the box holds one zero only); `niemeier_zero_iff` describes the zeros of the 23 other series in Re s > 12 as the level sets `−Z_Λ/(24L(Δ,·)) = h` of one function. No zero of a series with roots is proved to exist, so those level sets could be empty as far as Lean knows. Nothing is said for Re s ≤ 12.

### (vi.3) Checks

All run by the AI session that wrote the files, on one machine, on 2026-12-25 and the night that followed. Details: `dualscale/lean-niemeier/README.md` (build) and `REPLAY.md` (kernel replay).

- Compilation, route 1 (`build_local.py`, one `lean` per module, sandbox without network): every module rc 0. `AXIOMS.txt`: 75 theorems, `propext`, `Classical.choice`, `Quot.sound` only.
- Compilation, route 2 (`lake build` with the `lakefile.toml`, offline): rc 0, four runs, the last one after the final comment corrections.
- Kernel replay (`leanchecker`, one module per call): 29 modules that are not TauCeti's and 377 TauCeti modules, all rc 0. One TauCeti module crashed the checker at the first call (the tool also picked up its sub-module); replayed alone it passes. `REPLAY.md` gives the facts.
- Main package (Lean v4.34.0-rc2): `lake build` of `TauDerivative` and `TauStabilisation`, rc 0 (only comments changed in two files there).
- `audit_lean.py` (new files: no open target), mathesis gate report-only (all checks pass), `validate_refs.py` (passed).
- Round 4 scripts: each run twice (experiment agent, then orchestrating agent), same verdicts.
- Not run: `lake build` on a fresh clone that fetches from GitHub; `leanchecker --fresh`; any check by a human.

### (vi.4) Still not proved

- Completeness of the table of 24 without the hypothesis `AtMost 24`; uniqueness of the lattice with a given root system; that the root system of each row is, abstractly, the one in its name.
- The existence of a zero of `Z_N` in Re s > 12 for a lattice N with roots; anything for Re s ≤ 12; non-vanishing of `L(Δ,s)` beyond Re s ≥ 12.
- Congruences for τ modulo 27, 2¹¹, 5³, 7²; Lehmer's question.
- The converse of H27 for d ≠ M and the L1 family (unchanged from (iv)).
- Human reading of TauCeti's definitions and of every statement of (v) and (vi).

## (vii) Addendum 2026-12-26: the three items left open in (vi), and round 5 (H61–H76)

Written by an AI agent in one working session. No human has read the statements. No novelty claim: literature was searched at the level of titles, abstracts and snippets only (see (vii.3)).

### (vii.1) The three items of (vi.4), in Lean (`dualscale/lean-niemeier`, Lean v4.36.0)

| Item of (vi.4) | What is now proved | What is still not proved |
|---|---|---|
| Congruences modulo 27, 2¹¹, 5³, 7² | `Niemeier/Congruences.lean`: τ(n) ≡ n²σ₇(n) mod 540 (hence 27) for all n; τ(n) ≡ nσ₉(n) mod 1050 (hence 25) for all n, and mod 49 for n ≡ 3, 5, 6 (mod 7); τ(n) ≡ 5n²σ₇(n) − 4nσ₉(n) mod 125 for 5 ∤ n; seven negative controls (among them: 343 fails at n = 3 on the non-residues, and the form modulo 125 fails at n = 5) | **2¹¹: nothing.** For powers of 2 the repository only has the factor 4 of 36 and 8 ∣ τ(2n). Also open: 3⁴ and higher (3⁶, 3⁷); the classical σ₇₁ form modulo 5³ (it agrees with the Lean form for n ≤ 20000: H72, a computation); modulo 7² the classes n ≡ 0, 1, 2, 4 (mod 7), where τ(n) ≡ nσ₉(n) fails; the rule modulo 23 on the residues |
| A zero for a lattice with roots | `Niemeier/RealZeros.lean`: a real zero in (9, 12) of the continued series for the 21 lattices with h ≥ 4. `Niemeier/ComplexZero.lean`: two kernel-checked certificates for A₁²⁴, each with exactly one zero in a closed disk inside Re s > 12: centre 12.366224027679 + 14.008192766625 i (radius 10⁻⁶) and centre 12.100399082433666 + 168.991008299453984 i (radius 10⁻⁷). The second is the zero the floating-point scan of round 4 had reported. Both disks lie in Re s > 12 (`a1_disk_re`, `a1_high_disk_re`) | Any zero for A₂¹²; a real zero for A₁²⁴ or Leech; any non-real zero with Re s ≤ 12; counts of zeros outside the two disks (the conjugates of the two zeros are zeros too; Lean does not state it) |
| Completeness of the 24; uniqueness per root system | `Niemeier/RootSystems.lean`: the enumeration step. A multiset of simply-laced components of total rank 24, all with numRoots = rank·h for one h, is the component multiset of exactly one of the 23 rows; there are exactly 23 such multisets | **Venkov's lemma** (the roots of such a lattice satisfy these conditions), **uniqueness of the lattice for a given root system** and **uniqueness of Leech**. None is formalised here or in TauCeti. Completeness still rests on the hypothesis `AtMost 24` |

The copy `compat/FrustratedOptimality/LeechZeroGen.lean` differs from the original by three `set_option` lines (README, section "compat").

The statements (not the proofs) of the four new files were read by a second AI agent of another model. It found no wrong or vacuous Lean statement; it found one false sentence in the prose ("the only zeros": the conjugates are zeros too), one docstring that said more than its statement, and seven smaller points. All were applied: five theorems added (three on the disks, two controls), the rest in the prose (`dualscale/lean-niemeier/REVIEW_DEFINITIONS.md`, section 7).

### (vii.2) Round 5: thirteen hypotheses, three replacements

Thirteen statements were fixed before any run (H61–H73). Eight come from a survey of the lost-notebook ledger made by a sub-agent (H61–H68); five from the Lean work on τ and the lattices (H69–H73). Three were false as stated; each was replaced by a new id written after seeing the failure (H74–H76), as the program requires. 16 experiments, each run once (H65 twice: the second run after a display-only fix; the exact results are the same), the longest 120.9 s. Statements tried in all, counting the 71 controls: 244 (`log_round5.tsv`). Every one of the 71 perturbed statements is false, as required.

| id | Statement (short) | Status | Score (E N V F) | What the run showed |
|---|---|---|---|---|
| H61 | Lost notebook p. 57: the zeros of Ramanujan's entire Rogers–Ramanujan function obey D(u)·D(−u/D(u)) = 1 | keep | 6 (3 1 1 1) | True modulo (u⁹, x⁸⁰); gives y₂ = 0, y₄ = y₁y₃ (Ramanujan), y₆ = 2y₁y₅ + y₃² − y₁³y₃ and y₈ = 3y₃y₅ + 3y₁y₇ − 6y₁²y₃² − 5y₁³y₅ + 3y₁⁵y₃: the law gives every even-indexed y from the odd-indexed ones (`experiments/h61_consequences.py`). Zeros 10 and 11 confirmed by a second method. A derivation exists (symmetry j → −1−j−k of the exponent), not checked by a second reader |
| H62 | Level-2 trace identities: `3[xⁿ](Q/R) + [xⁿ](1/φ) = 4[x²ⁿ](1/φ)`, and k = 2..6 | keep | 5 (2 1 1 1) | True for n ≤ 200; G₃ = 27Q³ − 12R², G₄ = 81Q⁴ − 48QR², G₅ = 243Q⁵ − 180Q²R², G₆ = 729Q⁶ − 648Q³R² + 48R⁴ |
| H63 | Schur's polynomials, 5 ≤ M ≤ 16: the non-cyclotomic cofactor is irreducible | **false** | 4 | L1(q,5) = Φ₅Φ₆: cofactor 1. The 23 others certified irreducible |
| H75 | Same for 6 ≤ M ≤ 24 (17..24 out of sample) | keep | 5 (3 1 1 0) | 38 of 38 certified irreducible (degrees 6 to 143), 16 out of sample |
| H64 | Every n ≤ 10⁷ is a sum of ≤ 8 squares of Loeschian numbers; 8 needed iff n = 16ʲ(16t+8) | **false** | 4 | 137 needs 9; 121·16ʲ and 137·16ʲ need 8 |
| H76 | Same with the families m ≡ 8 (mod 16), m = 121, m = 137, up to 4·10⁷ | keep | 6 (3 1 1 1) | True; no violation among the 3·10⁷ new values. "If n needs ≥ 8 then 16n does" is proved by hand |
| H65 | Lost notebook p. 52, degree 9: α(1−α) = (1/5)((c−1)/(c²+1))⁸ with c = 2^(1/3) | keep | 7 (3 1 1 2) | Exact in ℚ(√5, 2^(1/3)) and ℚ(√5, 10^(1/3)); false with 4^(1/3) |
| H66 | Rank table of the coefficients of ηⁿ on coprime products (p. 122) | **false** | 4 | 22 of 23 predicted ranks exact; n = 46 has rank 7, not 8, on the window a, b ≤ 100 |
| H67 | Lost notebook p. 110: the λ table and Hurwitz's theorem for H_k, k ≤ 100 | known | 4 | True (Hurwitz 1899) |
| H68 | Crank tables of p. 61 complete beyond n = 320 | keep | 6 (3 1 1 1) | Complete to n = 5000 (8th root of unity) and 10000 (6th and cube roots), with 214 added |
| H69 | Mass formula in rank 24 with the orders of Aut written from memory | **false** | 3 | Excess exactly 1/47943914618880000: one order wrong (A₇²D₅²) |
| H74 | Same with \|G₂(A₇²D₅²)\| = 4 | known | 4 | Mass formula and the q-coefficient identity both exact; mean of h = 2730/691 |
| H70 | The 23 Niemeier root systems are the rank-24 ADE systems that are 2-designs | known | 5 | True: 23 of 10458; none is a 4-design; E₈ is, in rank 8 |
| H71 | Real zeros: in (9,10) for h = 4, (10,11) for h = 5, (11,12) for h ≥ 6 | keep | 7 (3 1 1 2) | All 76 signs decided by rational enclosures |
| H72 | Classical table for τ modulo 2¹¹..2¹⁴, 3⁶, 3⁷, 5³, 7, 7², 23, 23² | known | 4 | True for n ≤ 20000; every exponent exact; Lean forms agree with the classical ones |
| H73 | Δ² has no zero coefficient up to 30000; Leech minimal vectors: 11-design, not 12 | known | 4 | True on the range |

Kept (score ≥ 5 and V ≥ 1): H61, H62, H65, H68, H71, H75, H76. "Kept" means "survived this round", nothing more.

What looks most worth a human reading: H61 (a one-line reason for two of Ramanujan's relations, and a relation he did not write), H76 (an exact description of the exceptional numbers in a Waring-type problem that Ramanujan raises in his letter to Hardy on fourth powers), H75 (38 irreducibility certificates with no known reason), H71 (ready to be turned into Lean).

### (vii.3) Limits of this round

- **Literature.** Queries are listed in each `results/HNN.json`. Only search snippets were read. The two papers most likely to contain H61 and H62 (Andrews, *Adv. Math.* 191 (2005); Berndt–Bialek, *Trans. AMS* 357 (2005)) could not be opened (HTTP 403). V = 1 means "not found in snippets".
- **H61**: verified to finite order; the derivation is a sketch.
- **H66**: a rank on a finite window is a lower bound; "r(46) = 8" for the infinite table is not refuted.
- **H68**: one secondary source describes a table of 22 values modulo a + 1 + 1/a, where page 61 has two; not reconciled.
- **H69/H74**: the value (2, 4) for A₇²D₅² is supported by two exact identities but was not read verbatim in a source this round.
- **H74, H75, H76** were written after seeing data. H75 and H76 each contain an out-of-sample range.
- Scores were given by the agent that ran the experiments (producer = scorer for this round).

### (vii.4) Checks

All run on 2026-12-26 by the AI session that wrote the files, on one machine, after the last source change (the review corrections). Details: `dualscale/lean-niemeier/README.md` and `REPLAY.md`.

- Compilation, route 1 (`build_local.py`): `Congruences`, `RealZeros`, `ComplexZero`, `RootSystems`, `Audit` rc 0; the copy of `LeechZeroGen` rc 0. `AXIOMS.txt`: 129 theorems, `propext`, `Classical.choice`, `Quot.sound` only (one theorem uses no axiom). No `sorry`, no `native_decide`, no new `axiom`.
- Kernel replay (`leanchecker`, one module per call) of these six modules: all rc 0. The replay of `ComplexZero` makes the kernel evaluate the two certificates again.
- Compilation, route 2 (`lake build` with the extended `lakefile.toml`, offline): rc 0, 19586 jobs, no error.
- `audit_lean.py` on `Niemeier/` (13 files, no open target), mathesis gate report-only (axiom hygiene and vacuity pass), `validate_refs.py` (passed).
- Round 5: each of the 16 scripts run once by the agent that wrote it (H65 twice). No second agent re-ran them.
- Statements of the four Lean files: read by a second agent of another model ((vii.1)).
- Not run: `lake build` on a fresh clone that fetches from GitHub; `leanchecker --fresh`; a replay of the `.olean` files written by `lake build`; the main package's own `lake build` (nothing changed there); any check by a human.

### (vii.5) Still not proved (replaces (vi.4))

- **Completeness of the table of 24** without the hypothesis `AtMost 24`: Venkov's lemma, the uniqueness of the lattice with a given root system, and the uniqueness of the Leech lattice are not formalised. Only the enumeration of the 23 root systems is.
- **Zeros**: any zero for A₂¹²; a real zero for A₁²⁴ or for the Leech lattice; any non-real zero with Re s ≤ 12 for any of the 24 lattices; the number of zeros in any region; the finer location of the real zeros (H71 is a computation).
- **Congruences for τ**: modulo 2¹¹ (and 2¹², 2¹³, 2¹⁴); modulo 3⁴ and higher; the σ₇₁ form modulo 5³ and anything for 5 ∣ n; modulo 7² for n ≡ 0, 1, 2, 4 (mod 7); modulo 23 on the residues; Lehmer's question.
- **Round 5**: every kept statement is a finite verification. H61 to all orders (a derivation is sketched), H62 for all n, H65's reading of the manuscript (two fields were tried), H68 for all n, H75 and H76 beyond their ranges. None is in Lean.
- The converse of H27 for d ≠ M and the L1 family (unchanged from (iv)).
- Human reading of TauCeti's definitions and of every statement of (v), (vi) and (vii).

## (viii) Addendum 2026-12-26 (later): proofs for H61, H62, H65, H71, H76

Written by an AI agent. No human review. Nothing here is a novelty claim. This addendum supersedes, for the five hypotheses below, these sentences of (vii): in (vii.5), "every kept statement is a finite verification", "H61 to all orders (a derivation is sketched)", "H62 for all n", "None is in Lean", and "(H71 is a computation)" in the line on zeros; in (vii.3), "H61: verified to finite order; the derivation is a sketch". Their statements were not changed.

### (viii.1) What is proved

| Id | Written proof | Lean | Proved | Not proved |
|---|---|---|---|---|
| H62 | `deep/H62.md` | `lean-niemeier/Niemeier/LevelTwoTrace.lean` (19 names) | Everything, for every n, and for every k instead of k ≤ 6: `E6^k · T_k = G_k` with G₀ = 3, G₁ = 3Q, G₂ = 9Q², G_{k+3} = 3Q·G_{k+2} − 4R²·G_k. Also three relations: R = 4φ³ − 3Qφ, 4Q(x²) = 5φ² − Q, 2R(x²) = 3Q(x²)φ − φ³ | The modular reading (trace from Γ₀(2)) |
| H65 | `deep/H65.md` | `lean/DualScale/Elenchus/Autoresearch/H65.lean` (26 theorems, 2 lemmas) | Both rows, in any field of characteristic 0 with s² = 5, c³ = 2, t³ = 10, and over ℝ; the reading with 4^(1/3) is false | That α is the singular modulus of degree 9 |
| H71 | `deep/H71.md` | `lean-niemeier/Niemeier/RealZeroIntervals.lean` (21 names) | For every natural h: negative at 10 iff h ≤ 4, negative at 11 iff h ≤ 5; a real zero in (9,10) for h = 4, (10,11) for h = 5, (11,12) for h ≥ 6; four negative values for h ≤ 3; the same for any analytic continuation of the series of a row | Uniqueness of the zero; a zero or its absence for h = 0, 2, 3 |
| H76 | `deep/H76.md` | `lean/DualScale/Elenchus/Autoresearch/H76.lean` (32 theorems) | For every j: 16^j·m with m ≡ 8 (mod 16), m = 121, m = 137 is not a sum of 7; 16^j·121 needs exactly 8; 137 needs 9; 16^j·137 (j ≥ 1) exactly 8 | That 8 terms suffice for every n ≠ 137, and that no other number needs 8 (open; computed to 4·10⁷) |
| H61 | `deep/H61.md` (whole statement except the closed form of y₃) | `lean/DualScale/Elenchus/Autoresearch/H61.lean` (7 theorems, 1 lemma) | In Lean: the functional equation G(1/D, −u/D) = −D·G(D, u) for the finite truncations −1−k−M ≤ j ≤ M, k < K (stable under j → −1−j−k; they exhaust ℤ × ℕ), in any commutative ring | In Lean: the infinite sums, the uniqueness of the root, the law D(u)·D(−u/D(u)) = 1. On paper and in Lean: the closed form of y₃ |

### (viii.2) Checks

- `dualscale/lean` (Lean v4.34.0-rc2), `lake env lean` on each file, one at a time: H61 rc 0 (12 s), H65 rc 0 (146 s), H76 rc 0 (29 s), no warning. `#print axioms` on every theorem (7, 26, 32; the three lemmas of H61 and H65 were not printed then, see (ix)): `propext`, `Classical.choice`, `Quot.sound` only.
- `dualscale/lean-niemeier` (Lean v4.36.0), `build_local.py`: `RealZeroIntervals` rc 0 (40 s, last run), `LevelTwoTrace` rc 0 (29 s), `Audit` rc 0, no warning. `AXIOMS.txt`: 169 names (129 before), standard axioms only. `leanchecker` replay of the three modules: rc 0.
- `audit_lean.py` and the mathesis gate: pass on `Niemeier/` (15 files) and on `lean/DualScale/Elenchus/Autoresearch` (41 files).
- `experiments/h62_proof.py`: exact check of the steps of the proof of H62 to x²⁴⁰ and k ≤ 12, all true, 60 s; run three times with the same result (by the author, by the second reader, and after two comments of the script were corrected).
- `lake build` of `dualscale/lean-niemeier`, offline (`lake_local.py`), run twice (after the two new files, then after the rewording of one header): rc 0, 19590 jobs, 2 min 55 s and 1 min 30 s; 343 `#print axioms` entries, 341 with the three standard axioms and 2 with none. `lake lean Niemeier/Audit.lean` compared with `AXIOMS.txt` by `check_axioms.py`: pass, 169 entries.
- CI: a workflow for `dualscale/lean-niemeier` was written the same day (`.github/workflows/lean_niemeier.yml`: `lake exe cache get`, `lake build`, axioms against `AXIOMS.txt`). It had not run when this was written, so no CI run has compiled these files. The three files of `dualscale/lean` are not imported by `DualScale.lean` and no CI job compiles them.
- One agent wrote the statements, the proofs and the documents. A second agent, which wrote none of them, then read the five Lean files (statements and definitions, not the tactic scripts) and the five written proofs against the frozen statements, and recomputed the arithmetic with its own exact scripts. It found no wrong or vacuous Lean statement and one arithmetic slip in a written proof (H71: a bound printed as "> 195" was 194.87 with the rounded constant 0.9716; with the exact constant 3731/3840 it is 195.37; the sign does not change). Its other remarks were about wording ("the real zero" where only existence is proved; "every symmetric truncation" where Lean treats one family of windows; "the odd orders hold identically"), three unjustified exchanges of sums in `deep/H61.md`, a weak control in `H61.lean`, and two wrong comments in `experiments/h62_proof.py`. All were applied the same day; the general statement that the law only constrains the even orders is now proved in `deep/H61.md`. Not read by the second agent: the tactic proofs, the literature, the modular reading in `deep/H62.md`, the closed form of y₃. No human has read any of this.

### (viii.3) Still not proved

Unchanged from (vii.5), except for the five lines above. In particular: H61 in Lean; the open direction of H76; τ modulo 2¹¹; Venkov's lemma and the uniqueness statements behind the completeness of the list of 24; any zero for A₂¹².

## (ix) Addendum 2026-12-26 (evening): (viii) read by a second model family, first CI run, corrections

Written by an AI agent. No human review. Nothing here is a novelty claim. No statement of (vii) or (viii) changes, and the five Lean files of H61, H62, H65, H71, H76 are identical to commit `3a4377e`. The record, with every output, is `verification/round5/README.md`; it is generated from the files next to it.

### (ix.1) Who checked, and where

- **Second model family.** A model of another family (Gemini Carbon (High), through the `agy` command line, on the author's workstation) checked commit `3a4377e`: verdict `PASS WITH NOTES`, 8 findings (2 errors in the script `check_axioms.py`, 1 gap in the written proof of H61, 5 remarks on counts and wording), none about a Lean statement or a Lean proof. Two runs: the first was cut by the 40-minute limit of the command line before it wrote a report; the second wrote the report kept in `verification/round5/v2_agy/REPORT.md`. Its verdicts by hypothesis: H61, H65, H71 confirmed with remarks, H62 and H76 confirmed; for H61 and H76 it rates the Lean statement weaker than the frozen hypothesis, as (viii.1) already says.
- **CI.** This replaces the sentence of (viii.2) "It had not run when this was written". The workflow `lean-niemeier` ran once on a hosted runner (run 51957673105): `Build completed successfully (19590 jobs).`, `PASS: 169 entries, identical to the ledger`, `Audit passed on 15 file(s).`, 23 min 35 s. It covers H62 and H71. H61, H65 and H76 are still compiled by no CI job: they have been compiled on one machine only, the author's workstation, by the producer and by the verifier. Added later the same day: a workflow for these three files, `lean-autoresearch` (`.github/workflows/lean_autoresearch.yml`: one `lake build` call per module, the axioms of their 68 theorems and lemmas against `ROUND5_AXIOMS.txt`, a kernel replay with `leanchecker`). It then ran for the first time on commit `37d0a7f` (run 52000334424, hosted runner): the 12 steps succeeded in 4 min 17 s, with `PASS: 68 entries, identical to the ledger; 68 with no axiom other than propext, Classical.choice, Quot.sound; 0 with no axiom`. So the sentence "compiled by no CI job" no longer holds for H61, H65 and H76. Before that, its steps were run on the author's workstation on 26 December 2026 ([lean_autoresearch_local_run.sh](verification/round5/producer_checks/lean_autoresearch_local_run.sh), outputs in [raw/lean_autoresearch_local_first_run.txt](verification/round5/producer_checks/raw/lean_autoresearch_local_first_run.txt) and [raw/lean_autoresearch_local_run.txt](verification/round5/producer_checks/raw/lean_autoresearch_local_run.txt)): Lake built the three modules (160 s, 265 s, 28 s), `PASS: 68 entries, identical to the ledger; 68 with no axiom other than propext, Classical.choice, Quot.sound; 0 with no axiom`, the script refused a ledger with one entry removed and an output with `sorryAx` added, and `leanchecker` ended with exit code 0 on each module.
- **Other machines.** A request was published on the message bus of the swarm (event `amcp-c1a0b98224104aed`), and the result of the run above after it (event `amcp-2220e5b4bd5f4cab`). No other machine had answered when this was written.
- **Static scan** by the audit service of the swarm: the five files in 19 pieces, no forbidden token; a pattern scan, not a kernel check.

### (ix.2) What the second family found, and what was done

Each finding was confirmed by the producer with one command before anything was changed (`verification/round5/producer_checks/`). The corrections are later than the reviewed commit. The same verifier then read the corrections (second look, no Lean): verdict `FAIL`, 6 findings (3 errors in the corrected `check_axioms.py`, 1 gap in its controls, 2 remarks); it judges the two changes to the written proof of H61 correct and complete. A third look, at the second version of that script: verdict `FAIL`, 6 findings (4 errors, 1 gap in the controls, 1 remark on the wording). The script was then rewritten as a whitelist that no longer reads build logs. A fourth look, at that third version: verdict `PASS WITH NOTES`, 5 findings (0 errors, 1 gap in the controls, 4 remarks). The script and its controls were tightened after that report; no second family has read these last changes. The three later reports are `verification/round5/v2_agy_delta/DELTA_REPORT.md`, `v2_agy_delta3/DELTA3_REPORT.md` and `v2_agy_delta4/DELTA4_REPORT.md`; what they found in the script is in the first item below.

- `dualscale/lean-niemeier/check_axioms.py` did not read an entry whose name holds a prime, and, on a build log, dropped the entries printed by other files before looking at their axioms. In both cases an entry with `sorryAx` passed. No audited name has a prime, so the 169 entries of the ledger had all been read; the holes concerned future entries. First correction: primed names are read and the axioms of every entry are checked. The second look showed that this version still accepted an empty list `[]`, an empty place between two commas, text after the closing bracket and two kinds of entries cut in the middle, and that its 14 controls still passed on a copy of the script that allowed every custom axiom except `sorryAx`. Second correction: a search for the lines that look like an entry and are not one. A third look showed that this version still accepted a cut entry followed by another entry on its line, a list with empty lines and a warning for `sorry` printed on two lines, that it refused clean build logs, and that nine altered copies of the script written by the verifier were seen by no case of the controls. Third correction: every line of the output and of the ledger must be part of an entry exactly as Lean prints it, an empty line, a status line of the local build script or, in the ledger, a comment; a line that is none of these is a failure, and build logs are no longer read. The fourth look passed that version with notes: no error; against the real ledger, the only bad inputs that passed held no entry (a status line with digits of another script, a carriage return at the very end of the file); with an altered ledger, a carriage return inside a comment and odd names between guillemets passed; ten altered copies of the script that it wrote were seen by no case. After it the rules were tightened without a change of design (a carriage return only right before a line feed, no control character in a name, ASCII digits in status lines, a clean failure on a file that is not UTF-8) and controls were added; no second family has read these last changes. The grammar of an entry and what the script does not do are written in its docstring. The controls are cases (an output, a ledger, the verdict, the words of the message) and altered copies of the script, each of which must be caught by a case; their numbers and their output are in `verification/round5/README.md`. The altered copies are examples, not a proof that every rule is tested. The workflow runs the controls first; it ran with them on commit `9af16db` (run 51991368280, hosted runner): every step succeeded, and the comparison of the axioms passed on the standard output of `lake lean` there too (`verification/round5/producer_checks/raw/ci_run_51991368280.txt`).
- `deep/H61.md`, section on the zeros: the vanishing of a term was justified by a substitution z = x^(−m) inside Z[[x]], where the result does not live. The statement was true (exact check on 56 pairs modulo x¹²⁰, 0 mismatch); the paragraph is now argued in Z((x)). One clause was added to step 3 about the negative powers of D(u).
- Counts: `H61.lean` holds 7 theorems and 1 lemma, `H65.lean` 26 theorems and 2 lemmas; the documents gave the theorems only, and the producer's `#print axioms` had not covered the three lemmas. Printed now: `H61.two_mul_choose_two` and `H65.mul_one_sub_lt` use `propext`, `Classical.choice`, `Quot.sound`; `H65.s_ne_zero` uses `propext`, `Quot.sound`.
- One title of `dualscale/lean-niemeier/README.md` said "the real zero" (uniqueness is not proved); two comment headers of `Niemeier/Audit.lean` gave a wrong number of names. Both corrected; `Audit.lean` was compiled again and its output is identical to the ledger (169 entries).
- Mutants: the verifier wrote 15. It counts 12 rejected at the changed statement, and does not count its three mutants of H65, where it had narrowed the imports and Lean stopped first on a missing instance. The producer compiled those three again with the imports of `H65.lean`: Lean rejects each inside the changed theorem. A rejected mutant shows that the proof does not go through for the changed claim; it does not prove the changed claim false.

### (ix.3) Not hypotheses of this loop: the intuition candidates

`docs/elenchus/intuition/CANDIDATES.md` holds ten candidates I01 to I10 for lattice physics, frozen on 2026-12-26. They carry no id of this loop and are in no ledger. They are guesses: an exact run agrees with the coefficient formulas of I01, I02, I03 and with identity (i) of I08 on 160 coefficients, and nothing else about them has been tested.

### (ix.4) Still not proved

Unchanged from (viii.3).

## (x) Round 6 (H77–H82), 2026-12-26 (night)

Written by an AI agent. No human review. Nothing here is a novelty claim. The statements H77 to H80 were frozen before the first computation; H81 and H82 are repaired statements, each written to a new file before its first run. The numbers of this section are generated from `results/H77.json` to `results/H82.json`; the runs are in `log_round6.tsv`. Evidence is exact: Python integers and rational or fixed-point interval arithmetic with outward rounding (`experiments/round6_lib.py`).

| id | statement in short | status | score | what the run showed |
|---|---|---|---|---|
| H77 | F = −ζ(s)ζ(s−11)/L(Δ, s) is positive and strictly increasing on (9, 12), so for each of the 19 Coxeter numbers h ≥ 4 of the 24 lattices Z_h has exactly one zero in (9, 12). | `false` | 4 (E3 N1 V0 F0) | False as written, by the count only: the list has 16 distinct values h ≥ 4 (21 lattices), not 19. The analytic claims (a), (b), (c) are certified by interval arithmetic: ζ′/ζ(−1) = 1.98505, ζ′/ζ(−1/2) = 1.73583, |correction| ≤ 0.0275 on [9, 12]. Run: 147 cases, controls false 3/3, 5.3 s. |
| H78 | For h = 0, 2, 3 (Leech, A₁²⁴, A₂¹²), Z_h < 0 on [6, 12), hence no zero in the real interval (0, 12). | `keep` | 7 (E3 N1 V1 F2) | The three sub-claims are certified on their whole intervals: L(Δ, s) ≥ 0.565 on [6, 12]; on [7, 9] the ζ term is ≤ 0.986 and the L term ≤ −16.68; ζ(s−11) ≤ 0 on [6, 7] and [9, 12). The last two steps (sign of Z_h, functional equation) are logic, not computation. First run, no fix. Run: 222 cases, controls false 3/3, 3.5 s. |
| H79 | The coprime table of the coefficients of η⁴⁶ has rank 7 on the doubled window a, b ≤ 200. | `false` | 4 (E3 N1 V0 F0) | False: the rank is 8 over ℚ, modulo two large primes and on the transposed table. The H66 window still gives 7. Run: 837 cases, controls false 4/4, 7.2 s. |
| H80 | The zeta function of A₂¹² has no zero with Re s ≥ 12.001 and |Im s| ≤ 1000, and none with Re s ≥ 12.2 at any height. | `keep` | 5 (E2 N1 V1 F1) | Certified at the second iteration (first run inconclusive: 1999 of 2000 boxes, the box at the pole failed by design). Floating-point exploration, not evidence: no event on Re s = 12.001 up to height 10⁵. Run: 2197 cases, controls false 3/3, 23.7 s. |
| H81 | H77 with the count corrected: the 16 distinct Coxeter numbers h ≥ 4 (new id, same computation). | `keep` | 7 (E3 N1 V1 F2) | Certified by interval arithmetic for the 16 values; not an independent test of H77 (same script, same run design). Run: 147 cases, controls false 3/3, 5.2 s. |
| H82 | H79 repaired (new id, fresh window): rank 8 on the tripled window a, b ≤ 300. | `keep` | 4 (E3 N1 V0 F0) | True on the window: rank 8 again (45 × 38 table). A finite window gives only rank ≥ 8 for the infinite table. Run: 1710 cases, controls false 3/3, 51.0 s. |

Counts over the 6 ids: `false`: 2 (H77, H79); `keep`: 4 (H78, H80, H81, H82). Of the four frozen statements, 2 are false as written and 2 are kept. H80 needed two iterations; both are in the log.

### What is not proved

- No hypothesis of this round (H77 to H82) is in Lean. The certificates are interval computations by a library written in this round and read by nobody else; their analytic inputs (Euler–Maclaurin with Lehmer's remainder bound, the functional equation of ζ, the Mellin representation of L(Δ, s), Hecke's bound |τ(n)| ≤ (6/5)n⁶ for the tails, the Euler product bound) are taken as known.
- H77 and H81: the uniqueness of the zero is certified on (9, 12) only; the list of 24 Coxeter numbers is taken from the literature. H81 is the same computation as H77 with the count corrected, so it is not an independent confirmation.
- H78: the passage from [6, 12) to (0, 12) uses the functional equation of Z_h, taken as known; real s ≤ 0 and s > 12 are not part of the statement.
- H79 and H82: the rank of the infinite table of η⁴⁶ is not determined. The finite ranks are 7 (a, b ≤ 100), 8 (≤ 200), 8 (≤ 300), which gives rank ≥ 8 only.
- H80: nothing for 12 < Re s < 12.001, nothing above height 1000 for Re s < 12.2, and no zero of the zeta function of A₂¹² with Re s > 12 is exhibited. The scan to height 10⁵ is double-precision exploration (tier X); a line scan can miss a zero. A by-product of the scan, a floating-point candidate zero near 11.957647 + 7563.665439 i, has Re s < 12, is outside the statement, and is not certified.
- H61 of round 5, full statement: `dualscale/lean/DualScale/Elenchus/Autoresearch/H61Full.lean` (written in the same session, after the six runs above) compiles with `lake env lean` (exit code 0, no warning, standard axioms only on its 62 theorems). It proves, in S⟦x⟧⟦u⟧ for any commutative ring S: the functional equation for the infinite sums, the existence and uniqueness of the root D(u) = 1 + O(u), and D(u)·D(−u/D(u)) = 1 (`H61_full`, `H61_rogersRamanujan`). It does not prove: Euler's expansion linking the double series to the form of `hypotheses/H61.md`; the relations between the coefficients y_k; the closed forms of y₁ and y₃; the link with the zeros. The file was compiled by its producer only: it is in no ledger, in no workflow, not in `Round5Audit.lean`, and no other model or person has read it.

## (xi) Round 7 (H83–H87), 2026-12-26

Written by an AI agent. No human review. Nothing here is a novelty claim. The statements H83 to H86 were frozen by the orchestrating agent before the first computation; H87 is a new statement, written to a new file after the run of H86 and before its own first run. The rows and the list below are generated from `results/H83.json` to `results/H87.json` (order of the runs: H86, H84, H85, H83, H87); the launches are in `log_round7.tsv`. Evidence is exact: Python integers, fractions, and integer-endpoint interval arithmetic with outward rounding (`experiments/round6_lib.py`, `experiments/round7_lib.py`, and the 8192-bit arithmetic inside `experiments/h87.py`).

| id | statement in short | status | score | what the run showed |
|---|---|---|---|---|
| H86 | ∣M − G − T∣ ≤ 20000 t⁴ at t = 1/10, 1/20, 1/40, 1/80 for G = Σ q^(n(n+1)/2)(−q; q)_n, with T = 1 − 3t + (57/2)t² − (921/2)t³. | `discard` | 3 (E2 N0 V1 F0) | True as written: at t = 1/10, 1/20, 1/40, 1/80 the certified values of (M - G - T)/t^4 are 3031.99, 4690.47, 6678.87, 8954.85, all below 20000. But the statement is too weak to test its title: the bound also holds with 57/2 replaced by 28 at these four points (the control named in H86.md does not fail), and at t = 1/10 it holds with T replaced by 0. Outside the statement, the certified values at t = 1/160 and 1/320 are 11832.29 and [16273.4, 16276.7]: they grow instead of settling near 10447, and a decimal exploration (not evidence) gives a coefficient of t^3 near -436.5 = -873/2, not -921/2. So the reason given under 'Why plausible' (tail = sum L(-2k, chi_-8) t^k/k!) is contradicted at k = 3 by the exploration; H87 states this as a testable claim. Launches: 2. Run: 4 cases, controls false 3/3, 0.1 s. |
| H84 | a(p²) + a(p⁶) − 2a(p³) > 0 for every p in (0, 1) (honeycomb against triangular lattice). | `keep` | 7 (E3 N1 V1 F2) | True on the certified computation, given the Poisson formula for a. (i) D(p)/p^2 >= 2378/4563 = 0.5211 > 0 for every p in (0, 2/5] (explicit rational bound, decreasing in p). (ii) for every p in [3/10, 1): y <= 1/5 and B(y)/y >= 19/144 = 0.1319 > 0, so D > 0 (Poisson formula taken as known). Since 3/10 < 2/5, (i) and (ii) cover (0, 1). (iii) independently of the Poisson formula, D > 0 on [1/4, 3/4] by 316 cells, smallest certified lower bound 3.349e-05, smallest cell width 1.221e-04. Launches: 1. Run: 318 cases, controls false 2/2, 0.2 s. |
| H85 | 2a(p³) + a(p¹²) − 3a(p⁴) > 0 for every p in (0, 1) (kagome against triangular lattice). | `keep` | 7 (E3 N1 V1 F2) | True on the certified computation, given the Poisson formula for a. (i) D(p)/p^3 >= 44/25 = 1.7600 > 0 for every p in (0, 1/2] (explicit rational bound, decreasing in p). (ii) for every p in [9/20, 1): y <= 3/10 and B(y)/y >= 136729/1893458 = 0.0722 > 0, so D > 0 (Poisson formula taken as known). Since 9/20 < 1/2, (i) and (ii) cover (0, 1). (iii) independently of the Poisson formula, D > 0 on [2/5, 17/20] by 336 cells, smallest certified lower bound 3.726e-05, smallest cell width 6.061e-05. Launches: 1. Run: 338 cases, controls false 2/2, 0.4 s. |
| H83 | F = −16(1 − 2^(3−s))L(s, χ₋₄)ζ(s−2) + 4(1 − 2^(1−s))ζ(s)L(s−2, χ₋₄) has exactly one zero in the disk ∣s − (3.3149 + 8.9535i)∣ ≤ 1/100; its Dirichlet coefficients are those of θ₄⁶ for n ≤ 2000. | `keep` | 6 (E3 N1 V1 F1) | True on the certified computation. (a) Exactly one zero in the closed disk, by three counts that agree: Rouche against the linear part of a Taylor model of degree 8 (margin 0.1123, two Euler-Maclaurin parameter sets) and the argument principle on 24 arcs (winding number 1). The zero lies within 1e-18 of 3314864430569251953850797934043e-30 + 8953504442999017374108242782118e-30 i (i.e. 3.314864430569251953... + 8.953504442999017374... i); every point of the disk has real part >= 3.3049 > 3.3. (b) The 2000 coefficients agree. Launches: 1. Run: 2076 cases, controls false 3/3, 65.3 s. |
| H87 | New id after H86: the same tail with −873/2 in place of −921/2, at twelve points t = 1/10 … 1/20480, with the window (8500, 9500) for the six smallest t. | `keep` | 5 (E3 N1 V1 F0) | True on the certified computation (twelve points, a finite check). (a) ∣M - G - T'∣ <= 20000 t^4 at t = 1/10, ..., 1/20480. (b) (M - G - T')/t^4 = 8939.93, 9124.88, 9220.88, 9269.81, 9294.51, 9306.92 at t = 1/640, ..., 1/20480, all inside (8500, 9500); the last two points, 9294.51 and 9306.92, had never been computed before the statement was fixed (prediction written in H87.md: between 9270 and 9330). (c) with -921/2, the T of H86, the values are 24300, 39845, 70661, 132150, 255055, 500827: the bound 20000 of H86 is violated at each of the six points. So at these points the tail of the formula is consistent with a coefficient -873/2 for t^3 and not with -921/2. Launches: 3. Run: 12 cases, controls false 3/3, 75.4 s. |

Counts over the 5 ids: `discard`: 1 (H86); `keep`: 4 (H84, H85, H83, H87). More than one launch: H86 (2), H87 (3); the fixes are in the scripts (a non-vacuity check for H86; the precision and a display helper for H87), never in a statement, and are described in the result files.

### What is not proved

- No hypothesis of this round is in Lean. The certificates are interval computations by code written in this round and read by nobody else.
- H86: that the coefficient of t^3 is -921/2 (four points with a bound of 20000 t^4 cannot show it, and the exploration says it is not); anything about the asymptotic expansion as t -> 0; anything about L-values.
- H84: the Poisson formula for a (taken as known; the certificate on [p1, 1) depends on it); a Lean proof; any statement about energies of non-lattice configurations other than this one comparison.
- H85: the Poisson formula for a (taken as known; the certificate on [p1, 1) depends on it); a Lean proof; any statement about energies of non-lattice configurations other than this one comparison.
- H83: that F is the analytic function attached to the alternating sum over Z^6 beyond these 2000 Dirichlet coefficients (the identity of all coefficients is Jacobi's theorem, taken as known, not proved here); any other zero of F; anything about the real part of zeros in general; a Lean proof. The interval code (round7_lib) is new and has been read by nobody else.
- H87: that the tail has an asymptotic expansion, or that its coefficient of t^3 is -873/2 (twelve points cannot prove a limit; they are consistent with it, and the values 9294.5, 9306.9 suggest a next coefficient near 9320, which is a guess); what -873/2 is; any relation with L-values. The claim of the filter run that the tail is sum L(-2k, chi_-8) t^k/k! predicts -921/2 = -2763/6 and is contradicted at these points by (c); whether some other character, scaling or normalisation fits was not examined. The ledger entry p021-02 itself gives only 1 - 3t + 57t^2/2 + O(t^3) and is not contradicted.

## (xii) Round 8 (H88), 2026-12-27

Written by an AI agent. No human review. Nothing here is a novelty claim. One hypothesis, written to a new file after the results of H86 and H87 and before its own first run; it is the corrected form of the intuition candidate I10, whose reading "one real character" H87 had contradicted. The row is generated from `results/H88.json`; the launches are in `log_round8.tsv`.

| id | statement in short | status | score | what the run showed |
|---|---|---|---|---|
| H88 | For G = Σ q^(n(n+1)/2)(−q; q)_n and M as in H86, M − G − Σ_(k≤5) c_k t^k = c₆t⁶ + c₇t⁷ + O(t⁸) at t = 1/640 … 1/81920, where Σ c_k t^k = e^(11t/60) Σ g_k (t/60)^k/k! and Σ g_k y^(2k)/(2k)! = cosh(3y)/(2cosh(10y) − 1). | `keep` | 6 (E3 N1 V1 F1) | Second launch of experiments/h88.py: ok = True, 8 cases, 488.0 s under the lock, exit code 0. True on the certified computation (eight points, a finite check). (a) R_j - c_6 = -493535.3, -255152.2, -129794.9, -65468.6, -32879.3, -16476.1, -8247.2, -4125.9 at t = 1/640, ..., 1/81920, each inside the window 2|c_7| t (1056821, 528410, 264205, 132103, 66051, 33026, 16513, 8256). (b) R_j - c_6 - c_7 t_j = 34875.190230, 9053.009905, 2307.753772, 582.685849, 146.401931, 36.692560, 9.184698, 2.297622, each inside the window 2|c_8| t^2 (75336.001574, 18834.000393, 4708.500098, 1177.125025, 294.281256, 73.570314, 18.392579, 4.598145); the ratio to c_8 t^2 is 0.92586, 0.96135, 0.98025, 0.99002, 0.99498, 0.99748, 0.99874, 0.99937, so the residual approaches c_8 t^2. The two points never computed before the statement was fixed: R_12 = 8542829.18335 (c_6 + c_7 t + c_8 t^2 = 8542829.194941; written in H88.md: near 8542829.2) and R_13 = 8546950.503198 (value 8546950.504648; written: near 8546950.5). The two ends of every enclosure of R_j agree to the six decimals printed. |

Controls: 4 of 4 perturbed statements are false, as required: K1: c_4 = 223713/24 (best single cosh(rho y)/cosh(y)); K2: c_5 = -30663603/120 (same single function); K3: c_6 (1 + 1/1000) in the windows; K4: cosh(y) in place of cosh(3y). Positive control: with T_3 and division by t^4 the script reproduces the six values stored in results/H87.json (t = 1/640, ..., 1/20480) to the nine digits printed.

Two launches: the first was stopped after 20 minutes without output (script too slow), the second is the recorded one and took 488.0 s, above the budget of 300 s. The fix is in the script, not in the statement.

### What is not proved

- H88: that M − G has an asymptotic expansion; that its coefficients are the c_k for every k; a proof for any single coefficient. Eight points, two of them predicted in writing, are a finite check.
- The generating function was found by a search over about 1.4 million combinations fitted on four coefficients (exploration, not evidence). The data not used by the search are c₄ and the two fresh points.
- In Lean there is only the arithmetic of the coefficients and the identity cosh(15y) = cosh(5y)(2cosh(10y) − 1) (`H88Checks.lean`).
- Whether the statement is in the literature: two web queries, titles and snippets only. I expect it to follow from the transformation formulas of the fifth-order mock theta functions.

### After the run

After the run, on the same day: the series of H88 is term by term the expansion of e^(11t/60) J(t), where J(t) = pi^(-1/2) int e^(-x^2) cosh(3wx)/(2cosh(10wx) - 1) dx and w = (t/15)^(1/2), a Mordell integral. An exploration (130-digit decimals at eight points, not certified) and a double-precision probe in Rust then find psi1(e^(-t)) = M(t) [phi0(-p^2) + ((sqrt 5 - 1)/2) p^(-4/5) phi1(-p^2)] - e^(11t/60) J(t) with p = e^(-pi^2/t), where phi0 and phi1 are two other fifth-order mock theta functions. Read afterwards: the main term is the classical transformation under tau -> -1/tau (thesis of Zwegers, arXiv:0807.4834, Proposition 4.13, second component: same constant, same ratio sin(pi/5)/sin(2pi/5), same exponents). The thesis omits the correction term for the fifth order and says it can be given with the integral of Mordell; Watson 1937 and Gordon and McIntosh 2003, where it should be written, were not read. So the novelty of H88 is probably nil; with N = 0 the score would be 5. The status and the score recorded here are those of the run and are not changed; the comparison with the literature is owed. See programme/PROGRAMME.md, statement P1.
