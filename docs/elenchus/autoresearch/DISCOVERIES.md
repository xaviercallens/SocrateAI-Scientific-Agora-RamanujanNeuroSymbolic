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
