# Autoresearch loop on the lost notebook — report (2026-11-30)

Written by an AI agent session from the files in this directory; **no human review yet**. Scores are our own rubric, not independently rescored. "Known" means *found in the sources we could open* (arXiv, OEIS, abstracts, a few full texts); Andrews–Berndt Parts I–V, MathSciNet and zbMATH were not accessible.

## 1. Question and answer on novelty
*Did we discover new formulas, sequences or results in the lost notebook?* (details: `LITERATURE_REVIEW.md`, `literature_*.md`)

**No established new mathematics.** Every finding that could be compared (37) is in the literature or in OEIS. What the project did add:
- an exact-arithmetic ledger of the 133 pages (rule R5);
- Lean 4 statements: mock theta identities to q^60 by `decide`, crank/Rogers–Ramanujan coefficient tables, and a Rogers–Ramanujan proof that is a **re-proof**, made after Eberl (Isabelle AFP, 2024) and Lau–Lee–Ono (arXiv, Lean, 2026), which we did not compare with;
- reading differences u₉₈ = −58 (inked −59), v₉₄ = −137 (inked −123), u₁₇₅ = 23000, which agree with the OEIS b-files A007325/A003823 to n < 1200 — these are *reading differences*, not discoveries; the crank slip at q²¹ is known in general (BCCL 2005 misprint), exact detail unconfirmed;
- one weak negative: the 1/E₆ nearest-integer postcard (p. 132) matched nothing we saw. Absence of a hit is not novelty and the reading is uncertain.
Unsearched: pages 65–90, 107–112, 123–132 (residue tables, sixth/tenth-order relations) and 281 sequences.

## 2. Method (`program.md`)
Modelled on Karpathy's *autoresearch* (an agent edits one file under a fixed 5-minute budget, keeps the change if one metric improves, logs everything). Here: one hypothesis file + one experiment script per idea (`experiments/hNN.py`, exact integers/fractions only, own perturbed-statement controls, ≤ 300 s, single CPU process); metric = integer 0–10 = Evidence(0–3) + Non-triviality(0–2) + Novelty status(0–2) + Formalisability(0–3). Round 1: 21 hypotheses. Round 2: the best 8 re-attacked (independent algorithm, hold-out, hand proof, deeper literature search). Then 5 formalised in Lean 4.
Differences from Karpathy: no gradient and no comparable scalar (the rubric is ours), 21 ideas rather than ~100 runs, keep/discard decided by an AI on its own rubric.

**Tools.** CPU only (8 shared cores), no GPU. DeepSeek-Prover is not installed (DeepSeek-Prover-V2-7B exists on Hugging Face, ~15 GB, impractical on this CPU). **JEPA-LeanLM**: not in the local Ollama; it is reachable through the HiveMind OpenRouter gateway (skill `jepa-leanlm-prover`). We tried it after the loop on two small statements ((2m+1)² = 8·⌊m(m+1)/2⌋+1 and 2⌊n(n+1)/2⌋ = n(n+1)): it returned `omega` for both, and **Lean rejected both proofs** (`omega` does not handle the nonlinear terms). Its retrieval index held 169 premises, all from a HiveMind specification, none from Mathlib. It was therefore of no use for these targets; all proofs here were written by hand/agents and judged by the Lean kernel.

## 3. The 21 hypotheses
| id | statement (short) | final status | score |
|---|---|---|---|
| H01 | Ramanujan–Watson congruences, prime powers (calibration) | known | 4 |
| H02 | Rogers–Ramanujan / Göllnitz–Gordon / Andrews–Gordon k=3 (calibration) | known | 3 |
| H03 | zero sets of RR continued-fraction coefficients u_n {3,8,13,23}, v_n {2,4,9}, n < 14000 | known (Andrews, Hirschhorn) | 5 |
| H04 | finite zero sets of prime-modulus theta quotients | **false as stated** (m=11,(a,b)=(1,5): zeros 160,171,182,193,204); corrected structure follows from the quintuple product; finiteness of all zeros unproven | 4→6 |
| H05 | Göllnitz–Gordon continued fraction vanishes on 4n+3 / 4n+2 | known | 5 |
| H06 | coefficients of ∏(1−q^m)^(−k), k ≡ −3 (mod l), vanish at ln+b, 8b+1 ≡ 0 (mod l) | known (Kiming–Olsson 1992) | 5 (reviewer-corrected from 6) |
| H07 | overpartitions: p̄(n) ≡ 8σ(n) (mod 128), n ≡ 7 (mod 8) | known (Kim 2008) | 4 |
| H08 | Watson third-order identities (calibration) | known | 4 |
| H09 | sign laws for φ, χ, ρ | known (Ghosh Dastidar, arXiv 2606.31606) | 3 |
| H10 | K3 mock form congruences, p ∈ {3,5,7,11,23} | known (Miezaki 2012; Miezaki–Waldherr) | 5 |
| H11 | Rademacher term count K_min(n) ≤ ⌈(8π/13)√n/ln n⌉ | inconclusive (ratio creeps to 0.969 at 10⁸; may fail asymptotically) | 5 |
| H12 | ω(q) coefficients: l ∣ c(n) on Legendre classes, l = 5, 7, 11 | keep, evidence only (mod 5 is Waldherr; mod 7, 11 not found in searched sources) | 5→6 |
| H13 | Andrews–Dragonette f(q), K = 40 (calibration) | known | 3 |
| H14 | K3 elliptic genus c(D): 5 ∣ D ⇒ 5 ∣ c(D); 3-, 2-adic laws | keep; (a) is of Dewar–Richter type, (b)–(d) finite only | 5 (reviewer-corrected from 6) |
| H15 | mock theta functions not modular (product-exponent test) | false as stated (11/53 rows periodic); revised form known | 2 |
| H16 | Eisenstein congruence modulus = num(B_k/2k) | known (Swinnerton-Dyer) | 4 |
| H17 | signs/growth of 1/E_k | known; the E₁₂ generalisation was a finite coincidence | 4 |
| H18 | Waring extremal sets, 4th powers/cubes | part (v) false (1008, 1248); corrected form = OEIS A046049 | 4 |
| H19 | Zagier-box Apéry-like recurrences | known (Zagier's six) | 4 |
| H20 | quadratic continued fractions with rational limits | second clause false; 95 hits explained by a hypergeometric ratio | 4 |
| H21 | control: τ(n) ≡ n^a σ_b(n) (mod l), 11 ≤ l ≤ 31 | **false, as expected**; known (Swinnerton-Dyer) | 5 |

Tally: known 13, false 5 (including the negative control), keep/inconclusive 3 (H11, H12, H14), none with novelty score 2, **zero novel**.

## 4. The 8 kept for round 2
H07, H06, H12, H14, H10, H21, H04, H11 (rule: score first; known results only as calibration; at least two subjects). Outcomes: H06 and H07 known with complete hand proofs (48 142 cases, resp. 750 000 cases to 6·10⁶, no failure); H21 refuted as expected; H04's original statement false, corrected structure proved conditionally, Z(m) = (m³+2m+3)/6 observed to m = 103 (found post hoc, hold-out tested); H14(a) hand-proved modulo two classical identities; H12 evidence only (600 000 terms); H10 known, dropped; H11 inconclusive, dropped. See `SELECTION_ROUND1.md`, `SELECTION_FINAL.md`, `deep/`.

## 5. The 5 formalised in Lean 4 (`dualscale/lean/DualScale/Elenchus/Autoresearch/`)
All five compile (`lake env lean`, 0 errors; H04 ≈ 142 s, others ≤ 20 s CPU), no `sorry`, no `axiom`, no `native_decide`, `#print axioms` = propext, Classical.choice, Quot.sound. None is imported by `DualScale.lean`.
- **H21.lean — unconditional.** `NoCongruence l := ∀ a b : ℕ, ¬ ∀ n > 0, (τ n : ZMod l) = n^a · σ_b(n)` proved for l ∈ {11,13,17,19,23,29,31} (`noCongruence_11…31`, `no_congruence_all`) using τ(2)=−24, τ(3)=252, τ(4)=−1472 (from the `PowerSeries` definition via a proved bridge to `decide +kernel`) and Fermat reduction of exponents. A negative control; it is false for l ∈ {2,3,5,7,691}.
- **H06.lean — conditional.** `frobenius_powerSeries` (E^l = expand l E over ZMod l) is **proved unconditionally**. `H06_conditional` and `H06_euler`: coefficient of q^(ln+b) of 1/E^(jl−3) is 0 in ZMod l when 8b+1 ≡ 0 (mod l), **assuming Jacobi's η³ identity** (`hE3`/`hJac`), which Mathlib lacks. No small-case instantiation of the hypotheses was run in Lean.
- **H07.lean — conditional.** `overpartition_mod128`, `overpartition_prime_mod16`, assuming Gauss's identity P·θ₄ = 1 and Jacobi's four-square count for odd m (both explicit hypotheses). Identification of P with the overpartition count is not formalised.
- **H04.lean — conditional + finite.** `H04_conditional` (coefficient formula, finite trivial-zero set, vanishing there) assuming a quintuple-product consequence `hQ`; `decide +kernel` certificates for (m,b) = (5,2),(7,3),(11,5),(13,6) with last zeros 23, 60, 226, 371; `AllZerosFinite` is a bare `def`, open. The false round-1 counterexample is in `results/H04.json`, not in the Lean file; the partition-number list is linked to `PowerSeries` only to p(10).
- **H14.lean — conditional, claim (a) only.** `H14a_conditional` assuming a heat identity and Ramanujan's θE₂ = (E₂²−E₄)/12; `heat_pow_four` (mod-5 algebra) proved. The heat identity was only checked for n < 20, l ∈ {0,1}; claims (b)–(d) are bare `Prop`s, open.
**No unconditional new theorem was produced.** The hypotheses still to remove: Jacobi η³ (H06; would also discharge ramanujan_mod5_of_euler_jacobi), Gauss + Jacobi four-square (H07), quintuple product (H04), heat + derivative identities (H14).

## 6. What was learned
- Almost everything was known (13/21), several re-found blind (Kiming–Olsson, Kim 2008, Swinnerton-Dyer, Miezaki): this calibrates the loop, it does not produce discoveries.
- Our own claims failed repeatedly (H04, H15, H18(v), H20, H17's E₁₂ coincidence); recording the corrections was worth more than the original claims. The negative control H21 worked.
- Mathlib has `pentagonalSeries` but no Jacobi triple/quintuple product and no four-square count, so the deep steps became explicit hypotheses.
- Failure modes met: a round-1 "keep" (H07) was known; post-hoc patterns (H07 prime form, H04 Z(m)); finite windows cannot decide asymptotics (H11); rubric and scores are ours; unreadable sources (a Japanese PDF, scans) left some "known" verdicts resting on abstracts; plan-versus-file drift (H06 dropped l ≠ 2 handling and a Frobenius hypothesis; sketches contained unverified Mathlib names).

## 7. Next steps
1. Run `audit_lean.py` and `mathesis_gate.py` on the five files; human check of the definitions of τ, θ₄, L_c.
2. Remove hypotheses in order of cost: Gauss identity, Jacobi η³ (first check the Lean Jacobi triple product of Lau–Lee–Ono), quintuple product.
3. H04: finiteness of all zeros; link the partition list to `partNum`. 4. H12: literature search for mod 7, 11, and a Lean exercise. 5. H11: certified intervals, or leave open.
6. Finish the unsearched literature gaps; ask a specialist.
7. Human review before anything leaves the repository.

## 8. Round 3 (55 hypotheses)

Added after sections 1-7 (which are unchanged, so their counts and "no unconditional theorem" statement describe the state after round 2). Written by an AI agent session; no human review. Details: `SELECTION_ROUND3.md`, `JEPA_RETEST.md`, `DISCOVERIES.md`.

- **Hypotheses.** H22-H55 added (34 new). By the current result files: known 23, false 7 (H30, H35, H36, H38, H43, H53, H54), keep 3 (H27, H42, H45), discard 1 (H28). No new mathematics established; the three "keep" items are evidence-level (H27 partly in Lean; H45 proved in Lean but trivial; H42 finite certificate only).
- **Section 5 is superseded on one point.** Round 2 said no unconditional theorem had been produced and listed Jacobi's eta-cubed identity as the first hypothesis to remove. It is now proved: `JacobiCube.lean` (`jacobi_cube`, `jacobi_cube_tprod`, `coeff_jacobi_cube`) and `RamanujanCongruences.lean` (`euler_partSeries_mul`, `ramanujan_mod5`, `ramanujan_mod7`, `jacobi_cube_zmod`, `H06_euler_unconditional`). Both files recompiled in this session with `lake env lean`, 0 errors, no `sorry`/`axiom`/`native_decide`; `#print axioms` = propext, Classical.choice, Quot.sound. They are classical theorems formalised (Jacobi, Euler, Ramanujan 1919, Kiming-Olsson 1992), not discoveries. H06 (known) is now unconditional, and the hypotheses of H48 and of `ramanujan_mod5_of_euler_jacobi` are discharged.
- **Adversarial review (second session, 2026-11-30).** Recompiled JacobiCube, RamanujanCongruences, H26, H27, H42, H45 (0 errors; only linter warnings); `#print axioms` re-checked on the main theorems of JacobiCube, RamanujanCongruences and H27 (propext, Classical.choice, Quot.sound only); status counts (23/7/3/1) recounted from the result files; experiments h30 and h45 re-run with the recorded outputs. Wording was weakened where it overreached (H45 "trivial"; H27 modular evidence is not exact verification). This is still AI review, not human review.
- **JEPA-LeanLM retest.** 1/12 (one linear `omega`); it returns the nearest of 169 HiveMind lemmas, not Mathlib; no DeepSeek-Prover route in the gateway; all proofs hand-written.
- **Literature this session** (snippets only): no Lean formalisation of p(5n+4) or p(7n+5) found; nothing found on the cyclotomic-factor pattern of H27 (see `DISCOVERIES.md` for queries and what was not searched). Not novelty.
- **Still open.** H27 converse and the M = +-2 mod 5 families, H42 asymptotics, p(11n+6), H04 finiteness, H07/H14 identities, human review.
- **Book.** Appendix J (`docs/book/etudiant/parts/corollaries_fr.md`, `corollaries_en.md`) explains these results and what Lean does and does not check.
