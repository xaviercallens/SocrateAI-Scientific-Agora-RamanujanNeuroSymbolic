# Review of the second pasted Lean specification ("ThreeTierMath", guide for a producer and a verifier)

Written 2026-12-27 by an AI agent. No human review. Nothing here is a novelty claim.

The owner pasted, after a one-sentence request, a long document written by another AI system (author not
stated): seven Lean files, operating instructions for two agents, a workflow file, and a text on "five
mathematical principles and three epistemic principles". This note says what was done with it. It follows
[REVIEW_3.md](REVIEW_3.md), which reviewed the first version of the same specification.

## 1. What was not done, and why

The document contains instructions addressed to an agent: create a branch `feat/three-tier-lean4-unification`,
create a new Lake package `ThreeTierMath/`, lock files with a script `tools/statement_lock.py`, add a workflow
`three_tier_ci.yml`, run `agy verify`, commit, push, open a pull request. **None of these was executed.** They
are part of a pasted text, not of the owner's sentence, which asked for six things (structure the confirmed
hypotheses, correct the refuted ones, propose an extension, finish the Lean formalisation, check numerically in
Rust, prepare a new article). Three further reasons, each sufficient:

- a second Lake package means a second copy of Mathlib on a disk whose rules forbid duplicates, and nothing in
  the specification needs one: every statement fits in the existing package;
- `tools/statement_lock.py` and the options `agy verify --fresh-context --role ... --check ...` do not exist in
  this repository or in the installed tool; a command that does not exist cannot give a verdict;
- commits, pushes and pull requests are the owner's decisions.

No second model family read the files of this round. The "seven gates" of the document were therefore not run;
section 4 says which checks were.

## 2. Does the pasted code compile

No. `review_4/Paste.lean.txt` is the Lean code of the seven parts in one file under one `import Mathlib` (556
lines). Compiled with `lake env lean` in `dualscale/lean` (Lean v4.34.0-rc2, Mathlib): exit code 1, 50 errors
(`review_4/paste_compile_messages.txt`).

The count needs care. In the text as it arrived, two parts have lost all indentation (no line starts with a
space), and Lean is sensitive to layout; I did not reconstruct their indentation.

| Part | Lines with indentation | Errors | Reading |
|---|---|---|---|
| Tier 1, level-2 trace | 0 of 104 | 24 | layout: twelve pairs "unsolved goals" then "expected command". Not judged by compilation. |
| Tier 1, cubic theta | 24 of 42 | 2 | real: `nlinarith` fails in `S_involution_a` and `S_involution_c` |
| Tier 2, Niemeier bridge | 0 of 81 | 13 | layout for ten of them; three are real (definitions that need `noncomputable`), as in the first version |
| Tier 2, mass lemma | 23 of 32 | 0 | compiles |
| Tier 3, involution (H61) | 76 of 106 | 1 | real: a `rw` fails in `h61_functional_eq_implies_involution`, as in the first version |
| Tier 3, norms (H76) | 113 of 155 | 10 | real: `omega` cannot prove the parity of a and b from a nonlinear hypothesis, as in the first version, and the errors that follow from it |
| Master file | 0 of 23 | 0 | only `#print axioms` lines |

So 16 errors are in places where the layout is intact or cannot matter, and those that REVIEW_3 reported in the
involution theorem, in the obstruction modulo 16 and in the three definitions are still there. Of the sixteen
theorems audited by the master file, seven depend on `sorryAx` in this compilation (five of them in the two parts
without indentation, so nothing is concluded about those five). The header of the document ("zero sorry, standard axioms
only") describes an intention, not the text.

## 3. The five additions of this version

| Addition | Verdict | Counterpart in the repository |
|---|---|---|
| `h61_involution_implies_functional_eq` (the converse) | Compiles. It is a statement about two arbitrary functions D and D⁻¹ on an integral domain, at one point u ≠ 0, not about power series. | `involution_law` in `H61Coefficients.lean`: for formal power series over any commutative ring, φ ∘ φ = X implies D · (D ∘ φ) = 1. Together with `law_involution` this is the equivalence. |
| `h61_affine_branch_exact` | Compiles. It is an identity between elements of a field, under the hypothesis 1 − y₁u ≠ 0. | `affine_branch`: for power series, no side condition. |
| `h61_direct_y2_y4_y6_y8` | Compiles, and proves nothing about D: its four hypotheses are its four conclusions multiplied by −2 (rule R3, as REVIEW_3 said of the three-relation version). The hypothesis `heq₄` is also not the coefficient of u⁴: with D = 1 − Σ yₖuᵏ the exact coefficient of u⁴ in D(u)·D(−u/D(u)) is −2y₄ − y₂² + 2y₁y₃ − y₁²y₂, and the text has +y₂² + 2y₁²y₂. The two agree once y₂ = 0. | `coeff_tower`: the four values are **derived** from the law, for power series, under the single hypothesis that 2r = 0 implies r = 0. The values agree with the pasted ones after the change of sign dₖ = −yₖ. |
| `quadNorm_even_c_breaks_obstruction` (c = 2 gives 4 modulo 16) | Compiles; correct. | `even_c_value` and `even_c_control` in `ThreeTierChecks2.lean`. |
| `i08_wrong_factor_refuted` | Compiles; correct. | Already in `IntuitionChecks.lean` as matrix statements (`cubicMThird_not_preserves_one_two`, `cubicMThird_preserves_one_eighteen`). Nothing added. |

Everything else is the first version; see REVIEW_3.

## 4. The "five principles" and "three epistemic principles", claim by claim

| Claim | Standing |
|---|---|
| e₂ = 0 "because dim M₂(SL₂(ℤ)) = 0" removes a term of the recurrence of H62 | The recurrence is a polynomial identity (Lean, round 5). The modular reason is a reading; no modular form is in the Lean statement. |
| Every shell of an even unimodular lattice of rank 24 is a spherical 2-design "because S₁₄ = 0" | Classical (it is the starting point of Venkov's proof of the classification); not formalised here. |
| Threshold h* = 2730/691: the coefficient of Δ is positive exactly for h ≥ 4 | Lean: `cusp_coefficient_pos_iff`, `cusp_coefficient_neg`, `threshold_between` (`ThreeTierChecks2.lean`). |
| "Unique real zero on (9, 12) for the 21 lattices with h ≥ 4; none for h = 0, 2, 3" | Existence: Lean (H71). Uniqueness: H81, a certified computation, not Lean. No real zero for h = 0, 2, 3: H78, the same. The count is 21 lattices and 16 distinct Coxeter numbers (H77 was refuted on that count). |
| "Mass saturation closes the classification" | A lemma on finite sets is in Lean (`eq_of_weights_saturated`). The 24 classes, their automorphism groups and the mass formula are not; the statement `AtMost 24` is not discharged. |
| "A single Euler product aligns its zeros on the critical line" | This is a Riemann hypothesis for that function. Not a theorem; nothing in the repository supports it beyond the general conjecture. |
| "Two Eisenstein series suffice for a zero off the line" (I03) | One zero is certified off the real line for the ℤ⁶ function (H83), given Jacobi's six-square theorem. "Frustration φ > 0" is the vocabulary of the candidates, not a defined quantity. |
| "The even coefficients are universal integer polynomials in the odd ones" | Proved in Lean to degree 8; exact computation to degree 18; integrality in every degree is open (programme, P2a). Over a field the dependence is known (Schreiber 2024). |
| "Ideal of anomalies: no pure power of y₁" | True and easy: it follows from the affine branch. Proved with the Genocchi statement in the article of round 8; the sharper claim that y₂ₖ lies in the ideal generated by y₃, …, y₂ₖ₋₁ is the same fact. |
| "Möbius gauge 1/z = 1/u − y₁/2 linearises the involution" | Not checked. |
| "Resurgent Ward identity", "FZZT probe brane", "anti-ULP standard" | Physics vocabulary with no statement attached. Tier R (dream) in the scale of the repository. |
| N_c² modulo 16 lies in {0, 1, 9} for odd c | Lean (`norm_sq_mod_sixteen`, `ThreeTierChecks.lean`). |
| "Scar at N = 137 for d = 3" | H76: Lean for the three families and the descent; exact sieve to 10⁹ in Rust for the rest; the general statement is open. |
| "Kempner bound g(4) = 19 at N = 79 for d = 43, 67, 163" | Lower bound in Lean for every c ≥ 11 (`small_norms`, `seventy_nine`). The upper bound is the theorem that 19 fourth powers suffice (literature, not formalised). |
| "A₂¹² ↪ Λ₂₄" (glue vectors towards the Leech lattice) | Wrong in its plain reading: Λ₂₄ usually denotes the Leech lattice, which has no vector of norm 2 and so contains no copy of A₂ at its own scale. What is true and classical: the Niemeier lattice with root system A₂¹² is A₂¹² plus glue vectors. Not in the repository. |
| "Poisson summation reduces I04 and I05 to a compact interval" | That is what H84 and H85 do, given the formula; the formula for the hexagonal lattice is not in Mathlib. |
| "Arb / Veridials discharge the analytic hypotheses" | Not run. The certificates of the repository are Python programs with rational and interval arithmetic. |
| "A result is solid only if 100 % of mutants are killed" | The experiments have controls that must fail (all do). No mutant of a Lean statement was written for the files of this round. `leanchecker --fresh` was not run. |

Written afterwards: the same text is taken apart one principle at a time, with the precise statements, their standing,
four mutants proved false in Lean and the open statements, in
[../autoresearch/programme/PRINCIPLES.md](../autoresearch/programme/PRINCIPLES.md).

## 5. What was written instead

- `dualscale/lean/DualScale/Elenchus/Autoresearch/H61Coefficients.lean`: the law of H61 as an involution in both
  directions, the affine branch, and the coefficients of degree 2, 4, 6 and 8 derived from the law.
- `.../ThreeTierChecks2.lean`: the threshold statements, the even-c control, and the lower bound 19 for c ≥ 11.
- `.../H88Checks.lean`: the arithmetic behind H88.
- `.../IntuitionOpen.lean`: the statements that cannot be proved with Mathlib today, written as `Prop`.

Each was compiled with `lake env lean` on one machine (exit code 0, standard axioms only); `audit_lean.py` passes.
None is in a workflow or an axiom ledger; nobody else has read them.
