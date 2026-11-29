# T2 queue: Ramanujan letter (Ono) certification run

Status key: OPEN (no proof, no Tier A). None of these items is verified.
Tier A/B/C/X adjudication and mathematical sign-off are reserved for T2.

## Transcription and reading issues

| Page | Item | Issue |
|---|---|---|
| 67 | (b) | Series base unreadable: "1 - 1^1 + 1^2 - 1^3 ... = .596". Needs a clean copy. |
| 67 | (e) | Gamma identity: finite-sum extent on the RHS is ambiguous ("to n terms"). Check the identity numerically at n = 1 (hand estimate about 1.2756 vs 4/pi = 1.2732) and fix the reading. |
| 70 | (2)(a) | "All nos containing an odd no of dissimilar prime divisors" as literally read includes 4 (one distinct prime). The list and constants 3/pi^2, 9/(2 pi^2) match the squarefree reading. T2 to fix the set. |
| 70 | (3) | "+ (1/2) of the no of divisors of n" is not exact at n = 1 (LHS 1; RHS 0.6544) or at n = 2 (LHS 3; RHS 2.695). Likely an asymptotic statement. T2 to decide the intended claim. |
| 71 | (1) | Parameter "6" vs symbol b. Infinite-product integrand convergence and the intended product need T2. |
| 73 | (2), (4), (5), (7), (8), (9) | Uncertain glyphs. Not formalized. |
| 74 | (3), (6), (7) | Uncertain glyphs and fractional powers. Not formalized. |
| 74 | (4) | Parameter ranges (integral limits a) and the psi/phi roles need T2. |
| 75 | (2), (3) | Right-hand sides partly illegible. Not formalized. |
| 75 | (6) | Continued-fraction display partly illegible. Shape is a reconstruction. |
| 76 | (2), (3), (4) | Continued-fraction nesting partly illegible. |
| 76 | (6) | Sign pattern of the continued fraction partly illegible. |

## Mathematical concerns (T2 must adjudicate; no decision made here)

1. **Sign/constant suspicion, page 75 item (4).** The Euler-Maclaurin check gives the leading term 2 zeta(3)/x^3 for sum_k k^2/(e^{kx}-1), because the integral of t^2/(e^{xt}-1) over (0, infinity) equals 2 zeta(3)/x^3. The image reads "3/x^3". The constant terms -1/(12x) and x/1440 agree with Euler-Maclaurin. T2 to adjudicate whether this is a misreading or an error in the manuscript. No candidate is written.
2. **Page 74 item (4)**: the statement psi(p, n) vs phi(p, x) has no formal proof obligation as written. T2 to fix the intended hypotheses.
3. **Page 74 item (8), general n**: needs the Bernoulli-sign convention (Ramanujan's B_{4n} positive vs Mathlib's bernoulli). n = 1 is numerically consistent (hand check, about 0.00193 on both sides).
4. **Page 74 item (5)**: self-reciprocal relation. Numerically consistent at (alpha, beta) = (1, pi) (hand check, about 0.739 on both sides). A conditional Lean statement is written; T2 to confirm the sign and hypothesis set.
5. **Page 73 item (11)**: numerically consistent (hand check, difference about 6e-7). A Lean statement is written.
6. **Page 73 item (1)**: the polylog identity is consistent with the standard formula Li_3(1/2) = (7/8) zeta(3) - (pi^2/12) log 2 + (log 2)^3/6. A Lean statement is written.
7. **Page 67 items (a), (c), (d)**: regularized values. The meaning depends on the summation method (Abel for (a), zeta regularization for (c) and (d)). Lean statements are written; T2 to confirm the regularization.
8. **Page 75 item (7)**: the n = 1 and n = 2 coefficients (2 and 4) match the stated nearest-integer formula (hand check). The statement is a non-trivial claim about a theta-type inverse series; T2 to confirm.
9. **Page 70 item (1)**: 2^p 3^q count (1/2) log(2n) log(3n) / (log 2 log 3). Leading term matches the expected (log n)^2 / (2 log 2 log 3). The exact form is asymptotic; T2 to confirm.
10. **Page 75 item (1)**: Euler-Maclaurin shape confirmed (constant term matches zeta'(-2), and -1/(360x) matches B_4 for t^2 log t). Asymptotic claim; T2 to confirm the intended statement.
11. **Page 76 items (5), (6)**: Rogers-Ramanujan continued fraction at q = e^{-2 pi} and q = e^{-pi}. The fifth-root prefactor matches e^{2pi/5} for (5). T2 to fix the continued-fraction formalization.
12. **Page 73 items (5), (7), (9)**: sums with coth/cosh/sinh terms, numeric check needed before any formalization.
13. **Page 67 item (e)**: the Gamma-ratio identity is consistent at n = 1 (hand estimate). T2 to fix the finite-sum reading and the formal statement.

## Lean candidates written (statements only, unverified)

- `dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno67.lean` (3 defs)
- `dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno73.lean` (4 defs)
- `dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno74.lean` (2 defs)

These files are not built. `lake build` was not run, as instructed. Nothing is proved and no theorem is asserted.

---

## T2 mathematical review (horizon-2 certification loop)

Reviewer: T2 (final math authority per AGENTS.md section 2). Scope: soundness, signs, proof strategy, tier labels for the items in the certification run. No Lean files were changed. No `verify_*.lean`, `.lake/`, `inputs/`, or `*.log` files were read. Arithmetic was re-derived by hand where stated. Verdicts: SOUND, UNSOUND, NEEDS_HUMAN.

### Verified by direct reading or hand computation

**MagicSquare.lean, line 180 (`h_c1 := by ring`)**: UNSOUND.
Reasoning: column 1 is (x+b) + (x-a+b) + (x-a) = 3x + 2b - 2a. This equals 3x only when a = b. Counterexample x=0, a=1, b=0 gives column sum -2. `ring` cannot close the goal, and the doc comment claim "satisfies every magic property with S = 3x" is false. Rows, column 2, and both diagonals were checked and do hold.

**MagicSquare.lean, line 182 (`h_c3 := by ring`)**: UNSOUND.
Reasoning: column 3 is (x+a) + (x+a-b) + (x-b) = 3x + 2a - 2b, which is 3x only when a = b. The arithmetic-progression lemmas for the center row and column are correct. Repair needs a T2 decision: either constrain a = b, or change the parametrization. This is not decided here.

**Rademacher.lean, line 47 (constants)**: SOUND for the constants.
Reasoning: p(n) ~ (1/(4n√3)) exp(π√(2n/3)) is the standard Hardy–Ramanujan leading term, and 2π√(c·n/6) with c=1 equals π√(2n/3). The indexing `coeffs ... (n+1).getD n` is NEEDS_HUMAN (see below).

**ContinuedFraction.lean, RogersRamanujanIdentityHypothesis**: SOUND.
Reasoning: the classical Rogers–Ramanujan continued fraction is R(q) = q^{1/5} (q;q^5)(q^4;q^5) / ((q^2;q^5)(q^3;q^5)). This matches the stated product form. The hypothesis is unused, which is a separate R3 concern for the file owner.

**ModularTransform.lean, DedekindEtaSTransform**: SOUND.
Reasoning: η(-1/τ) = (-iτ)^{1/2} η(τ) is the standard S-transform with principal branch. The exponent sign is correct.

**EtaQuotient / VertexOperatorAlgebra / ArnoldHydrodynamics / F1Falsification arithmetic**: SOUND (arithmetic only).
Reasoning: Σ e/d = 185/6 − 35201/1155 = 823/2310, so c_eff(0) = −823/2310 holds. Σ e = −183 gives weight −183/2. Σ d·e = −1700 gives E0 = 425/6. (−823/2310)/12 = −823/27720 and (−823/2310)/3 = −823/6930 are correct. Whether these falsify the legacy claim is NEEDS_HUMAN (see below).

**SusyBreaking/Basic.lean, line 60 (computed constants)**: SOUND (arithmetic, as reported in the item; not re-derived line by line here).

**Elenchus candidate: ramanujan67_abel_one_minus_two_plus**: SOUND as an Abel sum.
Reasoning: Σ_{k≥0} (−1)^k (k+1) r^k = 1/(1+r)^2 → 1/4 as r → 1−.

**Elenchus candidate: ramanujan67_zeta_cube_sum**: value SOUND, label NEEDS_HUMAN.
Reasoning: ζ(−3) = 1/120 is correct. The statement "1^3+2^3+… = 1/120" is only true under zeta regularization and must be labeled as ζ(−3), not as a convergent sum.

**Elenchus candidate: ramanujan67_zeta_natural_sum**: value SOUND, label NEEDS_HUMAN. Same reasoning: ζ(−1) = −1/12 under regularization.

**Elenchus candidate: ramanujan73_item1_polylog**: SOUND.
Reasoning: Σ_{k≥1} 1/(k^3 2^k) = Li_3(1/2) = (ln 2)^3/6 − (π²/12) ln 2 + (7/8) ζ(3), and Σ_{n≥0} 1/(2n+1)^3 = (7/8) ζ(3). The stated identity matches.

**Elenchus candidate: ramanujan73_item3_hypergeometric**: SOUND (Bauer's series).
Reasoning: Σ (−1)^n (4n+1) ((1/2)_n/n!)^3 = 2/π is the standard Bauer identity.

**Elenchus candidate: ramanujan73_item6_cosh_sum**: SOUND numerically, not proved.
Reasoning: the k=0 term is 1/cosh(π/2) ≈ 0.398537. The k=1 term is −1/(3^5 cosh(3π/2)) ≈ −0.0000739. The k=2 term is ≈ +2.5×10^-7. The partial sum ≈ 0.398463, and π^5/768 ≈ 0.398463. Agreement is to six digits. A Lean proof would need a real derivation.

### Items that need a human decision

Each item below is NEEDS_HUMAN or UNSOUND, with the reason. The reviewer did not decide the convention or tier question.

**BPSEntropy.lean, line 23 (macroscopicEntropy = 2π√(c_eff·n/6))**: SOUND for the leading Cardy term. The claim omits the −c/24 shift, so the name "macroscopic" should be scoped to leading order. The algebraic lemmas are non-vacuous.

**Rademacher.lean, line 51 indexing**: NEEDS_HUMAN. The constants are SOUND, but `coeffs ⟨[(1,-1)]⟩ (n+1) |>.getD n` must be checked against the coefficient convention of `EtaQuotient.coeffs`. p(n) is the coefficient of q^n in ∏(1−q^k)^{−1}, which is the coefficient of q^{n−1/24} in 1/η. The off-by-one must be verified against the code's convention before any theorem depends on it.

**SaddlePoint.lean, line 51 (log asymptotic predicate)**: NEEDS_HUMAN. Saddle-point dominance at cusp 0 holds for 1/η (c=1). Whether the predicate holds for all eta-quotients with positive c_eff is a general claim and must not be attached to a theorem until T2 has decided it. saddlePointEntropy_pos is SOUND as a positivity lemma.

**CFM/Basic.lean, line 24 (constants 4/3, 16/9 π, gap 4/9 π)**: arithmetic SOUND (16/9 π − 4/3 π = 4/9 π). Whether the CFM constant and the elliptic-angle constant are the quantities to compare is NEEDS_HUMAN.

**CFM/Basic.lean, line 75 (weak witness)**: NEEDS_HUMAN. The existential is logically valid, but choosing C := ellipticLeadingReal / truncationAngle makes it trivially true for that C. The result is a statement about one constant, not a refutation of a modulus claim. T2 should decide whether to count it as a refutation.

**AllNAndPropositionsVerified.lean, line 2269 (eq_0722 all-n)**: NEEDS_HUMAN. The theorem is conditional on h_sturm : SturmBoundHolomorphicModularEq12. That is R1-compliant (explicit hypothesis, no axiom). The all-n content rests entirely on the hypothesis, so the label must say "conditional." Whether the hypothesis is true is not decided here.

**AllNAndPropositionsVerified.lean, line 2099 (sturmBound (12,1) = 2)**: NEEDS_HUMAN. Sturm bound for weight k on Γ0(N) is k·ψ(N)/12, with ψ(12) = 24, so k=1 gives 2. The formula is correct for the trivial character. Whether the character χ = (−3/·) needs an adjustment is a T2 call that is not decided here.

**CampaignV2Verified.lean, lines 129 and 132 (sign and shift conventions)**: NEEDS_HUMAN. Internal consistency: c_eff = −Σ r/d gives 1/η a value of +1, which matches partition growth exp(2π√(n/6)) with c > 0. Whether this is the intended cusp-0 convention is NEEDS_HUMAN.

**NormNumVerified.lean, line 40 (c_eff, weight, leading power)**: NEEDS_HUMAN. The norm_num checks are kernel-verified arithmetic. The numeric values (−3505/1386, 25/4, −25/24) were not re-derived because the source data was not reviewed.

**Notebook1.lean, line 17 (c_eff = −25/72, weight 1/2, P = 1/12)**: NEEDS_HUMAN. The hand check in the item is consistent. The sign convention must match the stated source (Notebook 1 p.5).

**Notebook1.lean, line 53 (TIER A label)**: UNSOUND as a tier label. The arithmetic is provable, but the physical readings (torsion-free vacuum, BPS, non-unitarity) are not Tier A content. Those claims must be downgraded to Tier C or X.

**Notebook3.lean, line 22 (c_eff = −119/330)**: arithmetic SOUND (−(6/8+3/10−3/11−5/12) = −119/330; weight 1/2; leading power −15/24). Sign convention NEEDS_HUMAN, shared with Notebook1.

**Notebook3.lean, line 48 (TIER A and "Proof by Reflection")**: UNSOUND as a label. The proofs are unfold + norm_num, not reflection. The header cusp-3 value 109/330 is a comment, not a checked theorem here.

**RamanujanElenchusCanon.lean, line 1900 (RamanujanMod5GenId, Mod7GenId)**: NEEDS_HUMAN. The defs are unproved Prop predicates, and the theorems check finite prefixes by decide. They must not be presented as the all-n congruence. Whether any theorem carries a Tier A label for the all-n claim was not verified here.

**RamanujanHorizon2Core.lean, line 1**: NEEDS_HUMAN. Finite decide checks are correct as stated. Any claim that they establish a general identity is UNSOUND and must be removed or re-labelled.

**HoloAlg/Basic.lean, line 25 (c_eff sign)**: NEEDS_HUMAN. Same sign convention as above.

**HoloAlg/Functors.lean, line 30 (Rademacher asymptotic as definition)**: NEEDS_HUMAN. Constant and normalization need T2 check, as in Rademacher.lean.

**HoloAlg/Functors.lean, line 39 (unused hn : n > 0)**: UNSOUND under R3. An unused primary hypothesis is prohibited. Remove it or justify it mathematically.

**HoloAlg/Act2_Dictionary.lean, line 29 (act2_projection_consistency)**: UNSOUND. The first conjunct is the reflexive identity κ·s = κ·s, so the theorem is in part a tautology. The "conditional on Tier C Ansatz" label is misleading because no ansatz hypothesis is taken.

**HoloAlg/Act3_Resolution.lean, lines 21 and 38 (Tier L and Tier C hypotheses)**: NEEDS_HUMAN. Whether AubinLionsPrinciple and the holographic enstrophy bound are satisfiable is out of scope. The theorems are conditional and R1-compliant.

**HoloAlg/ArnoldHydrodynamics.lean, lines 20 and 38**: NEEDS_HUMAN. Depends on out-of-scope VertexOperatorAlgebra values. The arithmetic is SOUND. The Tier X falsification framing is a T2 call.

**HoloAlg/F1Falsification.lean, lines 28 and 43**: line 28 (c_eff_kerr = 3, "Sen 2012") is NEEDS_HUMAN. The citation must be resolved by the preflight, since the R4 check is mechanical and not a math decision. Line 43 arithmetic is SOUND. Falsification is NEEDS_HUMAN.

**HoloAlg/NewmanModular.lean, line 15 (docstring)**: UNSOUND as an overclaim. The header promises a CuspOrder definition and "exact analytical criteria," but no CuspOrder is defined and no theorem links is_newman_congruent to modularity.

**HoloAlg/NewmanModular.lean, line 45 (mod24_sum_Nd)**: UNSOUND as stated. Natural-number division silently truncates when d does not divide N. This cannot match Newman's N/d condition unless a divisibility hypothesis is added.

**Geometry/PicardFuchs.lean, line 43 (pf_order_topology_map)**: UNSOUND. It is a case split on the definitions of classifyTopology, isBPS, and isSUSYBroken, not a theorem about Picard–Fuchs. The "Tier A" label is not supported because the classifier it covers is Tier C.

**Geometry/PicardFuchs.lean, line 32 (classifyTopology)**: NEEDS_HUMAN. The K3/CY3/Singular map is a heuristic with no geometric justification in the file. The order 3 for Singular is an arbitrary choice.

**Discovery/Notebook1 and Notebook3 line 48 "Tier A"** (see above): UNSOUND labels.

**SusyBreaking/Basic.lean, line 14 (TIER A PROOF)**: UNSOUND as a label. The theorems are arithmetic facts; the physical readings are not formalized.

**SusyBreaking/Basic.lean, lines 28 and 51**: NEEDS_HUMAN. The cross-reference is out of scope. The computeCentralCharge sign must match cEff in EtaQuotient.lean.

**Math/EtaQuotient.lean, line 44 (cEff = −Σ r/d)**: NEEDS_HUMAN. The internal checks are consistent (1/η gives +1, η^24 gives −24). The cusp-0 identification is a T2 decision and is not made here.

**QSeries/EtaQuotient.lean, lines 1, 40-ish (nb1_ch1_is_bps naming), and 251-260 (#eval expected values)**: NEEDS_HUMAN. isBPS is weight-only, so the name overreaches. The #eval comments are not kernel-checked and must not be read as verified claims. The cusp-3 sign is a convention question.

**QSeries/MockTheta.lean, chi0_q_gen docstring**: NEEDS_HUMAN. The identity χ0 = 2F0(q) − φ0(−q) is asserted only in a comment and is not proved here.

**Physics/SpectralGap.lean and SpectralGap/Basic.lean (BPSSpectralGapHypothesis, m2_triad_not_ramanujan_*)**: NEEDS_HUMAN. Physical classification and the E_1 > E_0 direction need a T2 decision. The duplicate m2_triad theorems at k = 6 need a review of what each claims.

**Physics/AubinLions.lean, line 41 (AubinLionsPrinciple)**: UNSOUND as formalized. IsL2Precompact is an arbitrary predicate with no link to L2 compactness. Instantiating it as fun _ => True makes h_al trivially satisfiable. The classical Aubin–Lions lemma also needs time-derivative control, which this statement omits (bounded enstrophy and kinetic energy alone do not give space-time L2 precompactness).

**Physics/CFMVortex.lean, line 21 (cfm_entropy_nonneg)**: UNSOUND as a Tier A result. The bound is stipulated by the structure field conservation_bound. CFMVortexConservationHypothesis is defined but unused.

**Physics/DyadicShell.lean, line 30**: NEEDS_HUMAN. energy_flux is a free field not linked to shell_energy, so the Kolmogorov flux claim is stipulated by the IsInertialCascade hypothesis.

**Physics/Enstrophy.lean, line 30**: NEEDS_HUMAN. h_c : macroscopicEntropy 1 n = 2π holds only at n = 6, so the theorem is not general in n. The n = 6 corollary depends on BPSEntropy (outside this review).

**Physics/HolographicDemonstration.lean, line 38 (bps_halts_kolmogorov_cascade)**: UNSOUND as a name. The theorem proves only summability under the Tier C ansatz. The namespace RAMA.Holography is inconsistent with the rest of the codebase.

**Physics/HolographicDemonstration.lean, line 42 (v_hat ansatz)**: NEEDS_HUMAN. The comparison proof is plausible, but the ansatz itself needs T2 sign-off.

**Physics/MasterDualScale.lean, line 21 (isBPS eq conjunct)**: UNSOUND. The second conjunct is the hypothesis h_bps returned unchanged, so the conclusion restates an input.

**Physics/MasterDualScale.lean, line 28**: NEEDS_HUMAN. The content reduces to aubin_lions_enstrophy_compactness plus the Tier C ansatz, and the AubinLionsPrinciple parameter is inherited (see above).

**Physics/PhaseTransition.lean, line 34 (canonicalHagedornSystem)**: divergence proof SOUND (1/(T_H − T) and the lt_div_iff₀ rewrites check out). The witness is a model choice. The modeling question is NEEDS_HUMAN.

**Phase/Basic.lean, line 41 (mod3_branch_count, finitely_many_limit_states)**: UNSOUND as a Tier A label. Both are decide-checkable arithmetic on literals, and numTopologicalStates := 3 is hard-coded. No derivation connects them to a mod-3 Ramanujan branch result. FractureConjecture and its conditional corollary are fine.

**NS/DyadicShell.lean, line 67 (trivial_zero_solution_exists)**: UNSOUND under R3. This is a u ≡ 0 existence proof, which AGENTS.md names as prohibited. The hypothesis _h_alpha is unused, and Tier A must not be assigned.

**NS/AubinLions.lean, line 94 (KineticEnergyBound, TimeDerivNegativeSobolevBound, HypothesisUOn)**: UNSOUND as formalized. MeasureTheory.integral returns 0 on non-integrable integrands, and GalerkinFamily assumes integrability only for the velocity and vorticity. The bounds can therefore hold vacuously via the junk value 0. Add integrability assumptions for the squared integrands.

**NS/AubinLions.lean, line 79 (enstrophyDensityOn with bps_scaling)**: NEEDS_HUMAN. The constants 11672/10000, 9655/10000, and π/√3 are Tier C heuristics.

**NS/AubinLions.lean, line 34 (TruncatedFlow, ContDiff ℝ ⊤)**: NEEDS_HUMAN. In current Mathlib, ⊤ : WithTop ℕ∞ denotes analytic (ω), not C∞. If so, the definition is analytic, and the intended class must be confirmed.

**NS/AubinLions.lean, line 132 and NS/HypothesisU.lean, line 44**: line 132 is NEEDS_HUMAN, since the theorem restates the assumed principle. HypothesisU.lean line 44 (compactness_step_is_open) is UNSOUND as a label. It is named as an OPEN target, but it is sorry-free and duplicates aubin_lions_subsequence_of_hypothesisU. Under R2 it must be renamed or re-marked; it cannot be OPEN and proved.

**lean4/evo_gate.lean, line 7 (verify_expansion_test)**: UNSOUND as a Tier A label. The identity (q+1)^2 − 2q − 1 = q^2 is correct but is generic ring arithmetic with no η-quotient content.

**lean4/evo_gate.lean, line 14 (η(q)^3 as mock modular shadow)**: UNSOUND. Jacobi's identity gives η^3 = Σ_{n≥0} (−1)^n (2n+1) q^{(2n+1)^2/8}, a holomorphic weight-3/2 theta-type form. A holomorphic modular form has zero shadow, so the mock-modular claim is false as stated.

**lean4/evo_gate.lean, line 13 and lean4/test_macro.lean, line 22 (R4 citation)**: NEEDS_HUMAN. Citation resolution is mechanical and belongs to the preflight, not to math sign-off.

**lean4/test_macro.lean, line 16**: UNSOUND as a Tier A label (same generic ring identity as evo_gate).

**Elenchus candidate: ramanujan74_item5_self_reciprocal (αβ = π)**: NEEDS_HUMAN. The symmetric case α = β = √π satisfies the identity trivially, which is consistent with αβ = π. The general self-reciprocity constant must be checked against the classical formula before the hypothesis is used.

**Elenchus candidate: ramanujan73_item11_arctan_integral**: NEEDS_HUMAN. Not checked here.

**Elenchus candidate: ramanujan74_item8_bernoulli_n1**: NEEDS_HUMAN. Not checked here.

### Summary

- SOUND: MagicSquare line 180 and 182 are UNSOUND, not sound (see above). SOUND items: Rademacher constants, RogersRamanujan hypothesis form, DedekindEtaSTransform, the Elenchus identities for item1, item3, item6 (numeric), and ramanujan67_abel, plus the arithmetic checks listed above.
- UNSOUND (needs repair before sign-off): MagicSquare lines 180, 182; Functors line 39 (R3); Act2_Dictionary line 29; NewmanModular lines 15 and 45; PicardFuchs line 43; DyadicShell line 67; NS/AubinLions line 94; HypothesisU line 44; Physics/AubinLions line 41; CFMVortex line 21; HolographicDemonstration line 38; MasterDualScale line 21; Phase/Basic line 41; SusyBreaking line 14; Notebook1 line 53; Notebook3 line 48; evo_gate lines 7 and 14; test_macro line 16.
- NEEDS_HUMAN: everything else listed above.

## T2 review pass: certification workflow (reviewer: T2 subagent, Haiku 5.5)

Scope note: verdicts below are based on the item descriptions as relayed and on hand arithmetic that can be checked from the task text. The Lean sources were not opened in this pass, and no Lean file was changed. Items that depend on out-of-scope definitions, on source text not inspected here, or on a tier or sign decision are marked NEEDS_HUMAN. Forbidden paths were not read and `lake` was not run.

### Verdict summary

| # | File | Rule | Verdict |
|---|---|---|---|
| 1 | Asymptotics/BPSEntropy.lean | R3 | UNSOUND |
| 2 | Asymptotics/Rademacher.lean | index | NEEDS_HUMAN |
| 3 | Asymptotics/SaddlePoint.lean | Cardy | SOUND (leading term); cEff sign NEEDS_HUMAN |
| 4 | CFM/Basic.lean | 16/9, 4/3 | NEEDS_HUMAN |
| 5 | Discovery/AllNAndPropositionsVerified.lean | series signs | NEEDS_HUMAN |
| 6 | Discovery/AllNAndPropositionsVerified.lean | Sturm conditional | SOUND (arithmetic); hypothesis NEEDS_HUMAN |
| 7 | Discovery/AllNAndPropositionsVerified.lean | M2 Alon-Boppana | NEEDS_HUMAN |
| 8 | Discovery/Notebook1.lean | Tier A norm_num | NEEDS_HUMAN |
| 9 | Discovery/Notebook1.lean | c_eff sign | NEEDS_HUMAN |
| 10 | Discovery/Notebook3.lean | Tier A norm_num | NEEDS_HUMAN |
| 11 | Discovery/Notebook3.lean | c_eff sign, cross-ref | NEEDS_HUMAN |
| 12 | Discovery/RamanujanHorizon2Core.lean | Dyson/crank claims | NEEDS_HUMAN |
| 13 | Geometry/PicardFuchs.lean | vacuity, pfOrder unused | NEEDS_HUMAN |
| 14 | Geometry/PicardFuchs.lean | sign convention | NEEDS_HUMAN |
| 15 | HoloAlg/Act1_TDuality.lean | definitional tautology | NEEDS_HUMAN |
| 16 | HoloAlg/Act1_TDuality.lean | docstring mismatch | UNSOUND (docstring) |
| 17 | HoloAlg/Act2_Dictionary.lean | R3 vacuity | UNSOUND (Tier C ansatz carries no content) |
| 18 | HoloAlg/Act3_Resolution.lean | conditional vacuity | NEEDS_HUMAN |
| 19 | HoloAlg/ArnoldHydrodynamics.lean | doc overclaim | UNSOUND (docstring) |
| 20 | HoloAlg/Basic.lean | sign convention | NEEDS_HUMAN |
| 21 | HoloAlg/F1Falsification.lean | R4 Sen 2012 | UNSOUND (citation unresolved) |
| 22 | HoloAlg/F1Falsification.lean | entropy_ratio | NEEDS_HUMAN |
| 23 | HoloAlg/Functors.lean | sign, Real.sqrt clamp | NEEDS_HUMAN |
| 24 | HoloAlg/NewmanModular.lean | doc overclaim | UNSOUND (docstring) |
| 25 | HoloAlg/NewmanModular.lean | mod24_sum_Nd | UNSOUND (definition) |
| 26 | HoloAlg/Operators.lean | isBPSProtected, W | NEEDS_HUMAN |
| 27 | Math/MagicSquare.lean | parameterizedMagicSquare3 | UNSOUND |
| 28 | Math/MagicSquare.lean | R3 tier | UNSOUND (Tier A not supported until fixed) |
| 29 | NS/DyadicShell.lean | trivial u=0 solution | UNSOUND (R3) |
| 30 | NS/DyadicShell.lean | model sign/cutoff | NEEDS_HUMAN |
| 31 | NS/AubinLions.lean | integral vacuity | UNSOUND (formalization) |
| 32 | NS/AubinLions.lean | conditional adds nothing | NEEDS_HUMAN (tier) |
| 33 | NS/AubinLions.lean | ContDiff ⊤ | NEEDS_HUMAN |
| 34 | NS/HypothesisU.lean | compactness_step_is_open | UNSOUND (R2 naming) |
| 35 | NS/HypothesisU.lean | vorticity bound arithmetic | SOUND (arithmetic); Tier C dependence NEEDS_HUMAN |
| 36 | K3Lock/Basic.lean | elliptic_pf_order_ne_k3 | NEEDS_HUMAN |
| 37 | K3Lock/Basic.lean | Apéry mock residual tier | NEEDS_HUMAN |
| 38 | Math/EtaQuotient.lean | cEff sign | NEEDS_HUMAN |
| 39 | HoloAlg/VertexOperatorAlgebra.lean | is_unitary sign, values | NEEDS_HUMAN (values SOUND by hand check) |
| 40 | Phase/Basic.lean | mod3_branch_count | UNSOUND (tautology labelled Tier A) |
| 41 | Phase/Basic.lean | numTopologicalStates | UNSOUND (Tier A label unsupported) |
| 42 | Phase/Basic.lean | FractureConjecture | NEEDS_HUMAN (acceptable as conditional; conjecture content not checked) |
| 43 | Physics/AubinLions.lean | IsL2Precompact unconstrained | UNSOUND (vacuous compactness conjunct) |
| 44 | Physics/CFMVortex.lean | Tier A conservation field | NEEDS_HUMAN |
| 45 | Physics/DyadicShell.lean | inertial cascade | NEEDS_HUMAN (tier; overstates content) |
| 46 | Physics/Enstrophy.lean | Ω ≥ 0 as enstrophy | UNSOUND (definition does not encode vorticity) |
| 47 | Physics/Enstrophy.lean | macroscopicEntropy constant | NEEDS_HUMAN |
| 48 | Physics/Enstrophy.lean | cited lemma unchecked | NEEDS_HUMAN |
| 49 | Physics/HolographicDemonstration.lean | theorem name overclaim | UNSOUND (name/claim) |
| 50 | Physics/HolographicDemonstration.lean | tier of h_exp_decay | NEEDS_HUMAN |
| 51 | Physics/HolographicDemonstration.lean | BPS growth sign | NEEDS_HUMAN |
| 52 | Physics/MasterDualScale.lean | h_bps pass-through | UNSOUND (BPS conjunct adds nothing) |
| 53 | Physics/MasterDualScale.lean | compactness inherits weakness | UNSOUND (inherits item 43) |
| 54 | Physics/SpectralGap.lean | gap_pos_of_bps | NEEDS_HUMAN (no forbidden pattern; near-vacuous) |
| 55 | Physics/SpectralGap.lean | BPSSpectralGapHypothesis | NEEDS_HUMAN |
| 56 | QSeries/ContinuedFraction.lean | euler_wallis sign | NEEDS_HUMAN |
| 57 | QSeries/ContinuedFraction.lean | RogersRamanujan statement | NEEDS_HUMAN |
| 58 | QSeries/EtaQuotient.lean | isBPS = weight 1/2 | NEEDS_HUMAN |
| 59 | QSeries/MockTheta.lean | definition fidelity | NEEDS_HUMAN |
| 60 | QSeries/ModularTransform.lean | S-transform sign | SOUND |
| 61 | SpectralGap/Basic.lean | triad eigenvalues | NEEDS_HUMAN (inequalities consistent by hand check) |
| 62 | lean4/evo_gate.lean | Tier A label | UNSOUND (label) |
| 63 | lean4/test_macro.lean | Tier A label | UNSOUND (label) |
| 64 | SusyBreaking/Basic.lean | Tier A physics claim | NEEDS_HUMAN |
| 65 | SusyBreaking/Basic.lean | cross-reference unverified | NEEDS_HUMAN |
| 66 | Elenchus/Candidates/RamanujanOno67.lean | identities (a),(c),(d) | SOUND (identities verified) |
| 67 | Elenchus/Candidates/RamanujanOno73.lean | candidate identities | SOUND for (3) and (1),(6),(11) as candidates; NEEDS_HUMAN for transcription |
| 68 | Elenchus/Candidates/RamanujanOno74.lean | conditional (5), n=1 (8) | NEEDS_HUMAN |
| 69 | docs/elenchus/transcriptions/ramanujan-ono-69.md | no identity | NEEDS_HUMAN (no candidate) |
| 70 | docs/elenchus/transcriptions/ramanujan-ono-70.md | set definition, asymptotics | NEEDS_HUMAN |
| 71 | docs/elenchus/transcriptions/ramanujan-ono-71.md | parameter read, convergence | NEEDS_HUMAN |
| 72 | docs/elenchus/transcriptions/ramanujan-ono-75.md | item (4) constant | NEEDS_HUMAN (standard constant disagrees; flagged) |
| 73 | docs/elenchus/transcriptions/ramanujan-ono-76.md | continued fraction signs | NEEDS_HUMAN |

### Reasoning

1. **BPSEntropy.lean, bps_micro_macro_match_conditional (R3): UNSOUND.** One conjunct is the input `h_bps` returned unchanged. The other follows by rewriting with the area law and unfolding a definition into itself. The BPS content is nil, so the theorem must not carry a BPS label. Fix: drop the pass-through conjunct or state a genuine micro-macro comparison.

2. **Rademacher.lean, index convention `p n := coeffs ⟨[(1,-1)]⟩ (n+1) |>.getD n 0`: NEEDS_HUMAN.** Taking index `n+1` and then `getD n` is an off-by-one hazard in the coefficient extraction. The standard `p(n)` is the coefficient of `q^n` in `1/∏(1-q^k)`. Whether this yields `p(n)` depends on the definition of `coeffs`, which is outside what this pass inspected. T2 should confirm with a concrete check at n=0,1,2 (p = 1, 1, 2).

3. **SaddlePoint.lean, Cardy normalization: SOUND for the leading term.** The Cardy growth is `ln ρ(n) ~ 2π√(c n/6)`, the standard form for `L0 = n` with `c/24` shift dropped. The sign question is NEEDS_HUMAN. `cEff` must be positive for growth, and `Real.sqrt` clamping a negative `c_eff` to zero hides this case (see item 23).

4. **CFM/Basic.lean, 4/3 and 16/9: NEEDS_HUMAN.** The constants depend on the fiber elliptic expansion, which was not checked here. The refutation direction must be confirmed separately.

5. **AllNAndPropositionsVerified.lean, eq_d6899de389_all_n, eq_c23aa45585_all_n, eta_all_n_of_jtp: NEEDS_HUMAN.** These are ∀n series identities. The signs and the `seriesNeg` convention need a T2 check against the q-expansion.

6. **Sturm bound `sturmBound 12 1 = 2`: arithmetic SOUND.** Index of Γ0(12) is 12·(3/2)·(4/3) = 24. The bound is k·[SL2:Γ0(N)]/12 = 1·24/12 = 2. The conditional hypothesis `SturmBoundHolomorphicModularEq12` is still not discharged, so the conditional label stands. Its statement needs a separate T2 check.

7. **M2 Alon-Boppana refutations: NEEDS_HUMAN.** Normalization and the fail / actual_reg labels need T2 confirmation against the Alon-Boppana bound `2√(k-1)` (Ramanujan normalization).

8. and 10. **Notebook1 and Notebook3 Tier A norm_num identities.** The hand checks in the reports are correct: c_eff = -25/72 and -119/330, weight 1/2, leading power 1/12 and -15/24. These are identities over the file's own encoding. Whether they qualify as Tier A is a T2 tier decision, so NEEDS_HUMAN. Under the R3 reading, a Tier A label requires a property independent of the definitions. These do not meet that bar.

9. and 11. **c_eff sign (Notebook1, Notebook3, PicardFuchs classification, EtaQuotient): NEEDS_HUMAN.** There is a genuine convention conflict. The file asserts c_eff < 0 as a signed non-unitary index. PicardFuchs classifies K3 exactly when cEff > 0. Both cannot stand under one convention. T2 must fix one convention for c_eff and make all files agree. Item 11 also has an unverified cross-reference to `nb3_vacuum_cusp3_ceff`.

12. **RamanujanHorizon2Core.lean, Dyson rank mod 11 and crank claims: NEEDS_HUMAN.** These are mathematical facts to be adjudicated. Dyson's rank and the crank mod 11 statements are known results (Ramanujan's congruence for p(11n+6) and the rank and crank explanations). The header's specific claim about p(6)=11 needs a direct check and Tier B citation, blocked by item 21 bib gap.

13. and 14. **PicardFuchs.lean: NEEDS_HUMAN.** `pf_order_topology_map` is a case split on a heuristic classifier. It is vacuous if isBPS and isSUSYBroken are trivial. Topology.pfOrder is never connected to a statement. The theorem is labelled Tier A but its doc comment says Tier C heuristic. The tier label is inconsistent with the content.

15. **Act1_TDuality.lean, bps_entropy definitional tautology: NEEDS_HUMAN.** Needs HoloAlg/Functors.lean. If `HoloAlgFunctor` sets `bps_entropy := rademacher_entropy`, the first conjunct is a definitional tautology. The other conjuncts are structure fields.

16. **Act1_TDuality.lean, docstring mismatch: UNSOUND (documentation).** The statement contains no asymptotic claim. It is a finite-n identity plus positivity. Rename the docstring or add the asymptotic content.

17. **Act2_Dictionary.lean, DualScaleProjectionAnsatz: UNSOUND (R3).** The first conjunct holds by definition, and the proof closes it with a bare `simp only`. The ansatz carries no content beyond `is_regular`. `act2_projection_consistency` must not be cited as evidence for the holographic dictionary.

18. **Act3_Resolution.lean, conditional on AubinLionsPrinciple: NEEDS_HUMAN.** Non-vacuity depends on the Physics definition in item 43. Item 43 is UNSOUND, so this conditional inherits that defect until the principle is fixed.

19. **ArnoldHydrodynamics.lean, Arnold isomorphism overclaim: UNSOUND (documentation).** Only `enstrophy_ratio = c_eff/12` and arithmetic are formalized. Either formalize the structure or narrow the docstring.

20. **HoloAlg/Basic.lean, c_eff = -∑ r_d/d sign: NEEDS_HUMAN.** This is the same convention question as items 9 and 11. The proofs are not vacuous.

21. **F1Falsification.lean, Sen 2012 citation: UNSOUND (R4).** `dualscale/refs/bib/dualscale.bib` has no matching Sen 2012 entry. Under R4 the claim cannot be Tier B until the entry is added and resolved. Add the bib entry or downgrade the label.

22. **F1Falsification.lean, (-823/2310)/3 = -823/6930: arithmetic SOUND.** Check: 2310·3 = 6930. The name `entropy_ratio_squared` is consistent only if S ∝ √c. That needs a T2 check, so NEEDS_HUMAN for the naming and the proportionality.

23. **Functors.lean, rademacher_entropy 2π√(cn/6) and the Real.sqrt clamp: NEEDS_HUMAN.** The leading asymptotic is as in item 3. The clamp returns 0 for negative c_eff silently, which can make a non-physical case look like zero entropy. The clamp should be made explicit or guarded by a hypothesis.

24. **NewmanModular.lean, header overclaim (NewmanConditions, CuspOrder, Ono 2004 Thm 1.65): UNSOUND (documentation).** None of these are defined, and `is_newman_congruent` is unused. Narrow the header or formalize the content.

25. **NewmanModular.lean, mod24_sum_Nd with natural-number division: UNSOUND (definition).** For non-divisors `d ∤ N`, the value is silently wrong. Add a hypothesis `d ∣ N` or a guard.

26. **Operators.lean, isBPSProtected (OpW = 1/2) and W eigenvalue convention: NEEDS_HUMAN.** These are physical identifications and need T2 sign-off.

27. **MagicSquare.lean, parameterizedMagicSquare3: UNSOUND.** The summarized arithmetic is correct: column 1 sums to 3x+2b-2a and column 3 to 3x+2a-2b. These are not identically equal to the magic constant for general a, b. `ring` cannot close `h_c1` or `h_c3`, so the claimed proofs cannot stand as written. The docstring claim that every parameterized matrix is magic is false. Fix the construction or remove the claim.

28. **MagicSquare.lean, Tier A label: UNSOUND until item 27 is fixed.** Only the 3x3 invariants and the four arithmetic-progression lemmas are sound. The parameterized construction cannot carry Tier A.

29. **DyadicShell.lean, trivial_zero_solution_exists: UNSOUND (R3).** This is a u ≡ 0 well-posedness proof, which R3 prohibits. The hypothesis `_h_alpha` is unused. Remove the theorem or give it real content.

30. **DyadicShell.lean, shell_rhs sign and cutoff conventions: NEEDS_HUMAN.** The telescoping identity is internally consistent. Whether the model is a valid Katz-Pavlovic model is a T2 question.

31. **AubinLions.lean, integral vacuity (line 94): UNSOUND (formalization).** `MeasureTheory.integral` returns 0 for non-integrable integrands. Only L1 integrability of velocity is assumed. The kinetic and time-derivative bounds can hold trivially for non-L2 fields. Add L2 integrability of the squared integrand to the structure, or use an `eLpNorm`-based bound.

32. **AubinLions.lean, conditional adds no mathematics (line 139): NEEDS_HUMAN (tier).** The compactness content lies in the conditional `AubinLionsCompactnessPrinciple`. Whether the theorem carries Tier A or Tier L is a T2 tier call. It should be labelled as Tier L.

33. **AubinLions.lean, ContDiff ℝ ⊤: NEEDS_HUMAN.** In current Mathlib `⊤` may mean analytic. The docstring says smooth. Use `∞` for C-infinity or fix the docstring.

34. **HypothesisU.lean, compactness_step_is_open: UNSOUND (R2 naming).** It is a proved Tier L conditional that duplicates the prior theorem. Its name suggests an OPEN target under R2. Rename it or remove the duplicate.

35. **HypothesisU.lean, vorticity_l2_bound_of_hypothesisU: arithmetic SOUND.** The bound M = C/(11672/10000) and the if_neg / if_pos steps are consistent. Its inherited dependence on the Tier C `bps_scaling` constant needs T2 review, so NEEDS_HUMAN for the dependency.

36. **K3Lock/Basic.lean, elliptic_pf_order_ne_k3 (2 ≠ 3 by decide): NEEDS_HUMAN.** It has no mathematical content. The docstring discloses this, so it is not a hidden vacuity, but it should not be labelled as a result.

37. **K3Lock/Basic.lean, s12Apery_k3_mock_residual (765005 ≠ 0): NEEDS_HUMAN (tier).** The Apéry recurrence and u_5 = 819005 match A005259 (as summarized). The Tier X mock residual should not sit in a file whose headline results are Tier A. Relabel or move it.

38. **Math/EtaQuotient.lean, cEff = -∑ r_d/d: NEEDS_HUMAN.** Same convention question as items 9 and 11. The shared convention with VertexOperatorAlgebra needs one T2 ruling.

39. **VertexOperatorAlgebra.lean, is_unitary (c_eff > 0) and values: NEEDS_HUMAN.** The norm_num values match a hand check: -823/2310 ≈ -0.3563 and weight -183/2. They are not vacuous. The sign convention for is_unitary is the open question.

40. **Phase/Basic.lean, mod3_branch_count: UNSOUND (tautology).** It checks that a hard-coded list `[0,1,2]` has length 3. It has no mathematical content about continued fractions and cannot carry Tier A.

41. **Phase/Basic.lean, numTopologicalStates = 3 and finitely_many_limit_states: UNSOUND (Tier A label).** The result is `0 < 3` by `decide`. There is no link to the singular-set model.

42. **Phase/Basic.lean, FractureConjecture: NEEDS_HUMAN.** It is a `def Prop` with conditional unpacking only. No sorry, and the conjecture is not asserted, so R2 and R3 are satisfied. The conjecture's content is not checked.

43. **Physics/AubinLions.lean, unconstrained IsL2Precompact: UNSOUND (R3).** Taking `IsL2Precompact := fun _ => True` satisfies AubinLionsPrinciple, so the conclusion carries no compactness content. Constrain the predicate to L2-precompact sets or state the principle with a concrete compactness notion.

44. **Physics/CFMVortex.lean, conservation bound as structure field: NEEDS_HUMAN (tier).** The result is non-vacuous. The Tier A label on a theorem whose main hypothesis is built into the record should be re-adjudicated by T2.

45. **Physics/DyadicShell.lean, inertial_flux_constant_from_min: NEEDS_HUMAN (tier).** The Kolmogorov claim is assumed in `IsInertialCascade`. The theorem is a specialization. Tier A overstates the content. Relabel as conditional.

46. **Physics/Enstrophy.lean, Enstrophy := Ω ≥ 0: UNSOUND (definition).** A non-negativity predicate does not encode vorticity squared. The docstring overclaims. Rename or define enstrophy from vorticity.

47. **Physics/Enstrophy.lean, uniform_enstrophy_bps and macroscopicEntropy 1 n = 2π: NEEDS_HUMAN.** The conditional deduction is non-vacuous. The constant must match the referenced lemma and needs a T2 sign and constant check.

48. **Physics/Enstrophy.lean, cited lemma macroscopicEntropy_at_level_six: NEEDS_HUMAN.** The source file was not in the review set, so this lemma is unchecked.

49. **Physics/HolographicDemonstration.lean, bps_halts_kolmogorov_cascade: UNSOUND (name overclaim).** The proof is a comparison test under an assumed ansatz and an assumed summability hypothesis. It derives no cascade dynamics or Kolmogorov claim. Rename it, e.g. `bps_comparison_under_ansatz`.

50. **HolographicDemonstration.lean, h_exp_decay tier: NEEDS_HUMAN.** The hypothesis is the main analytic content and is not unused. T2 must reconcile the Tier A header with the Tier C ansatz.

51. **HolographicDemonstration.lean, BPS growth sign: NEEDS_HUMAN.** The positivity of `exp(2π√(cn/6))` is correct and no sign inversion is seen. Physical validity of the ansatz is a T2 judgment.

52. **Physics/MasterDualScale.lean, isBPS conjunct as pass-through: UNSOUND.** The `h_bps` input is returned unchanged, so the claim adds nothing about BPS. The docstring claim "all hypotheses are actively used" is false for `h_bps`.

53. **MasterDualScale.lean, compactness conjunct: UNSOUND (inherits item 43).** It depends entirely on the unconstrained AubinLionsPrinciple.

54. **Physics/SpectralGap.lean, gap_pos_of_bps: NEEDS_HUMAN.** It unfolds HasSpectralGap and applies `sub_pos`. It is not a forbidden pattern, but it restates the Tier C hypothesis, so it has no physics content beyond that assumption. Record as near-vacuous.

55. **SpectralGap.lean, BPSSpectralGapHypothesis: NEEDS_HUMAN.** The modelling choice of E_1 > E_0 and the BPS link are domain judgments. R1 and R2 are satisfied, and h_hyp is used.

56. **ContinuedFraction.lean, euler_wallis_det_int_all_k: NEEDS_HUMAN.** The base case k=0 agrees with a hand check. The sign `(-1)^k` for all k needs T2 sign-off. The proof uses a fragile `change` and was not compiled (lake is forbidden in this run).

57. **ContinuedFraction.lean, RogersRamanujanIdentityHypothesis: NEEDS_HUMAN.** Exponent 1/5, Pochhammer grouping and q range need T2 review. It is a hypothesis, not a claimed theorem, and is not R3 vacuous.

58. **EtaQuotient.lean, isBPS = modularWeight = 1/2: NEEDS_HUMAN.** The file's own comment says this is not a unitary BPS count. The identification is a T2 classification.

59. **MockTheta.lean, generators: NEEDS_HUMAN.** Argument orders match the doc comments. Matching the Ramanujan and Andrews-Hickerson definitions and the cited OEIS sequences is a T2 literature judgment.

60. **ModularTransform.lean, η(-1/τ) = (-iτ)^{1/2} η(τ): SOUND.** This is the standard S-transformation with the principal branch on Im τ > 0. The inverse has weight -1/2. The sign convention matches standard usage.

61. **SpectralGap/Basic.lean, triad eigenvalues: NEEDS_HUMAN.** The inequalities λ > 2√(k-1) hold for the stated k by hand check, so the refutations are arithmetically consistent. Whether each value is a genuine eigenvalue of the triad graph needs a T2 judgment.

62. **lean4/evo_gate.lean, ring identity labelled Tier A: UNSOUND (label).** (q+1)² − 2q − 1 = q² is true but has no eta-quotient content. Relabel or remove the Tier A tag.

63. **lean4/test_macro.lean, same identity labelled Tier A: UNSOUND (label).** Same reasoning as item 62.

64. **SusyBreaking/Basic.lean, Tier A physics claims and isSusyBroken := (k ≠ 1/2): NEEDS_HUMAN.** The theorems are norm_num evaluations of definitions. The definition is a modelling choice, not a derived criterion. Tier A status and the physical interpretation need T2 adjudication.

65. **SusyBreaking/Basic.lean, cross-references (EtaQuotient.cEff, deep_burn_cusp3_ceff, 81859/6930): NEEDS_HUMAN.** The references are not in this file and are unverified here. The sign claim for c_eff(0) < 0 depends on item 9.

66. **Elenchus/Candidates/RamanujanOno67.lean, identities (a), (c), (d): SOUND.** Abel sum 1−2+3−… = 1/4 (Abel-regularized). ζ(−1) = −1/12. ζ(−3) = 1/120. These are standard. Item (b) is unreadable and item (e) has an ambiguous extent. Neither has a candidate, and that is correct.

67. **Elenchus/Candidates/RamanujanOno73.lean: SOUND for the stated candidate identities (3), (1), (6), (11) as candidates.** (3) Σ(−1)^n(4n+1)((1/2)_n/n!)³ = 2/π is Bauer's known identity. (6) and (1) and (11) depend on transcription of the source, which is NEEDS_HUMAN. The other items are correctly excluded.

68. **Elenchus/Candidates/RamanujanOno74.lean: NEEDS_HUMAN.** Item (5) is conditional on explicit positivity and product hypotheses. Check that the hypotheses are non-trivial. Item (8) covers only n=1, so it is a partial candidate.

69. **Transcription ramanujan-ono-69.md: NEEDS_HUMAN.** The quoted prime-counting claim has no explicit identity. No candidate is appropriate until the statement is fixed.

70. **Transcription ramanujan-ono-70.md: NEEDS_HUMAN.** The set definition must be resolved. The asymptotic is not exact at n=1,2. The Dirichlet-type values 9/(2π²) and 15/(2π⁴) depend on the squarefree reading.

71. **Transcription ramanujan-ono-71.md: NEEDS_HUMAN.** Parameter b is read uncertainly. Product convergence is a T2 question.

72. **Transcription ramanujan-ono-75.md, item (4) constant: NEEDS_HUMAN.** The summary reads the leading coefficient as 3, while Euler–Maclaurin gives 2ζ(3)/x³. The transcription should be checked against the source before any candidate is written. The flagged discrepancy is correct to raise.

73. **Transcription ramanujan-ono-76.md: NEEDS_HUMAN.** The continued-fraction nesting and signs are partly illegible. Formalizing convergents needs a T2 spec.

### Recommended follow-ups for the human reviewer

- Settle one convention for c_eff sign (items 9, 11, 20, 38, 39, 65) and apply it to every file.
- Decide the Tier A criterion for norm_num identities over the file's own encoding (items 8, 10, and 14 classification, 64).
- Fix the proven-but-unsound items first: BPSEntropy (1), MagicSquare (27–28), DyadicShell (29), AubinLions integral and IsL2Precompact (31, 43), mod24_sum_Nd (25), Sen 2012 bib entry (21).
- Verify compile status of ContinuedFraction, MagicSquare, and the Sturm conditional in a run where `lake` is permitted.
