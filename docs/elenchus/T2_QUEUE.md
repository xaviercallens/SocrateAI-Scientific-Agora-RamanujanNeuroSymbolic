# T2 queue: Ramanujan letter (Ono) certification run

Status key: OPEN (no proof, no Tier A). None of these items is verified.
Tier A/B/C/X adjudication and mathematical sign-off are reserved for T2.

## Transcription and reading issues

| Page | Item | Issue |
|---|---|---|
| 67 | (b) | Series base unreadable: "1 - 1^1 + 1^2 - 1^3 ... = .596". Needs a clean copy. |
| 67 | (e) | Gamma identity: finite-sum extent on the RHS is ambiguous ("to n terms"). Check the identity numerically at n = 1 (hand estimate about 1.2756 vs 4/pi = 1.2732) and fix the reading. Layer-0 update (mpmath, 30 digits, consistency review 2026-11-29): with the finite sum over k = 0..n-1, both sides agree to 30 digits at n = 1 (= 4/pi), 2 and 3; the 1.2756 hand estimate was a truncation error. Numerical evidence only; the scan reading stays [?]. No Lean candidate. |
| 70 | (2)(a) | "All nos containing an odd no of dissimilar prime divisors" as literally read includes 4 (one distinct prime). The list and constants 3/pi^2, 9/(2 pi^2) match the squarefree reading. T2 to fix the set. (Later pass: item 190 finds the squarefree reading forced by the values.) |
| 70 | (3) | "+ (1/2) of the no of divisors of n" is not exact at n = 1 (LHS 1; RHS 0.6544) or at n = 2 (LHS 3; RHS 2.695). Likely an asymptotic statement. T2 to decide the intended claim. |
| 71 | (1) | Parameter "6" vs symbol b. Infinite-product integrand convergence and the intended product need T2. (Later pass: item 183 and AUDIT_2026-11-29.md section 4; product convergence and the b reading are numerically supported, statement still OPEN.) |
| 73 | (2), (4), (5), (7), (8), (9) | Uncertain glyphs. Not formalized. |
| 74 | (3), (6), (7) | Uncertain glyphs and fractional powers. Not formalized. |
| 74 | (4) | Parameter ranges (integral limits a) and the psi/phi roles need T2. |
| 75 | (2), (3) | Right-hand sides partly illegible. Not formalized. |
| 75 | (6) | Continued-fraction display partly illegible. Shape is a reconstruction. |
| 76 | (2), (3), (4) | Continued-fraction nesting partly illegible. |
| 76 | (6) | Sign pattern of the continued fraction partly illegible. (Later pass: item 196; only the alternating pattern reproduces the stated value.) |

## Mathematical concerns (T2 must adjudicate; no decision made here)

1. **Sign/constant suspicion, page 75 item (4).** The Euler-Maclaurin check gives the leading term 2 zeta(3)/x^3 for sum_k k^2/(e^{kx}-1), because the integral of t^2/(e^{xt}-1) over (0, infinity) equals 2 zeta(3)/x^3. The image reads "3/x^3". The constant terms -1/(12x) and x/1440 agree with Euler-Maclaurin. T2 to adjudicate whether this is a misreading or an error in the manuscript. No candidate is written. Layer-0 update (mpmath, consistency review 2026-11-29): with leading coefficient 2, the full transcribed right side (through x^7/159667200) matches the sum to 2.3e-16 at x = 0.2, 8.8e-13 at x = 0.5 and 4.9e-10 at x = 1. With 3 it is off by about 9.6 at x = 0.5. Numerical evidence only.
2. **Page 74 item (4)**: the statement psi(p, n) vs phi(p, x) has no formal proof obligation as written. T2 to fix the intended hypotheses.
3. **Page 74 item (8), general n**: needs the Bernoulli-sign convention (Ramanujan's B_{4n} positive vs Mathlib's bernoulli). n = 1 is numerically consistent (hand check, about 0.00193 on both sides).
4. **Page 74 item (5)**: self-reciprocal relation. Numerically consistent at (alpha, beta) = (1, pi) (hand check, about 0.739 on both sides). A conditional Lean statement is written; T2 to confirm the sign and hypothesis set.
5. **Page 73 item (11)**: numerically consistent. The earlier hand-check figure "difference about 6e-7" is wrong (see item 108: residual -4.5e-15; mpmath at 25 digits in the 2026-11-29 consistency review gives 1.3e-26). A Lean statement is written; it is not proved.
6. **Page 73 item (1)**: the polylog identity is consistent with the standard formula Li_3(1/2) = (7/8) zeta(3) - (pi^2/12) log 2 + (log 2)^3/6. A Lean statement is written.
7. **Page 67 items (a), (c), (d)**: regularized values. The meaning depends on the summation method (Abel for (a), zeta regularization for (c) and (d)). Lean statements are written; T2 to confirm the regularization.
8. **Page 75 item (7)**: the n = 1 and n = 2 coefficients (2 and 4) match the stated nearest-integer formula (hand check). The statement is a non-trivial claim about a theta-type inverse series; T2 to confirm. **Superseded by items 171 and 194:** the literal nearest-integer reading is FALSE (143 mismatches for n <= 200, first at n = 20: 7336 vs 7336.516).
9. **Page 70 item (1)**: 2^p 3^q count (1/2) log(2n) log(3n) / (log 2 log 3). Leading term matches the expected (log n)^2 / (2 log 2 log 3). The exact form is asymptotic; T2 to confirm.
10. **Page 75 item (1)**: Euler-Maclaurin shape confirmed (constant term zeta(3)/(4 pi^2) equals -zeta'(-2), and -1/(360x) matches B_4 for t^2 log t). Asymptotic claim; T2 to confirm the intended statement.
11. **Page 76 items (5), (6)**: Rogers-Ramanujan continued fraction at q = e^{-2 pi} and q = e^{-pi}. The fifth-root prefactor matches e^{2pi/5} for (5). T2 to fix the continued-fraction formalization.
12. **Page 73 items (5), (7), (9)**: sums with coth/cosh/sinh terms, numeric check needed before any formalization. Layer-0 hints (mpmath, 30 digits, consistency review 2026-11-29; these are not readings of the scan): (5) matches 19 pi^7/56700 to 4e-31 if the denominators "17, 27, 37" are read as 1^7, 2^7, 3^7; (9) matches pi^7/23040 to 5e-32 if "17, 37" are read as 1^7, 3^7; (7) as transcribed gives 3.23633e-5 vs 3.23635e-5, so it agrees only to 5 significant digits and the transcribed form is probably not exact.
13. **Page 67 item (e)**: the Gamma-ratio identity is consistent at n = 1 (hand estimate). T2 to fix the finite-sum reading and the formal statement. Layer-0 update: with the sum over k = 0..n-1 it agrees to 30 digits at n = 1, 2, 3 (see the table above).

## Lean candidates written (statements only, unverified)

- `dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno67.lean` (3 defs)
- `dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno73.lean` (4 defs)
- `dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno74.lean` (2 defs)

These files are not built. `lake build` was not run, as instructed. Nothing is proved and no theorem is asserted. (Superseded on the build point: later rounds built all candidate files with `lake build`; see CERTIFICATION_LOOP.json and AUDIT_2026-11-29.md section 1. Building only checks that the statements typecheck; nothing is proved.)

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

**Elenchus candidate: ramanujan73_item3_hypergeometric**: SOUND (Bauer's series). **Overturned by item 180:** the classical value is right, but the series is not absolutely summable, so the Lean `tsum` is 0 and the Prop as encoded is false.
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

**Elenchus candidate: ramanujan74_item5_self_reciprocal (αβ = π)**: NEEDS_HUMAN. The symmetric case α = β = √π satisfies the identity trivially, which is consistent with αβ = π. The general self-reciprocity constant must be checked against the classical formula before the hypothesis is used. (Later passes: items 169 and 184 rate it SOUND numerically; still not proved.)

**Elenchus candidate: ramanujan73_item11_arctan_integral**: NEEDS_HUMAN. Not checked here. (Later passes: items 108 and 168.)

**Elenchus candidate: ramanujan74_item8_bernoulli_n1**: NEEDS_HUMAN. Not checked here. (Later passes: items 109, 170 and 184.)

### Summary

- SOUND: MagicSquare line 180 and 182 are UNSOUND, not sound (see above). SOUND items: Rademacher constants, RogersRamanujan hypothesis form, DedekindEtaSTransform, the Elenchus identities for item1, item3 (overturned for the Lean encoding by item 180), item6 (numeric), and ramanujan67_abel_one_minus_two_plus, plus the arithmetic checks listed above.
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
| 66 | Elenchus/Candidates/RamanujanOno67.lean | identities (a),(c),(d) | SOUND (values correct; statements only, not proved in Lean) |
| 67 | Elenchus/Candidates/RamanujanOno73.lean | candidate identities | SOUND for (1),(6),(11) as candidates; (3) overturned to UNSOUND as encoded (item 180); NEEDS_HUMAN for transcription |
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

67. **Elenchus/Candidates/RamanujanOno73.lean: SOUND for the stated candidate identities (3), (1), (6), (11) as candidates.** (3) Σ(−1)^n(4n+1)((1/2)_n/n!)³ = 2/π is Bauer's known identity (but see item 180: the `tsum` encoding is false because the series is only conditionally convergent). (6) and (1) and (11) depend on transcription of the source, which is NEEDS_HUMAN. The other items are correctly excluded.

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

---

## T2 review pass: certification-loop audit findings (2026-11-29)

Scope: 97 items that the certification-loop auditors routed to T2. No Lean file was changed.

**How to read the verdicts.** Each verdict applies to the Lean artifact as it is currently stated and labelled:
- **SOUND**: the mathematics, the sign and the label are correct, or the auditor's concern is not upheld.
- **UNSOUND**: the statement, the sign, the label or the docstring is wrong or claims too much. The arithmetic can still be correct.
- **NEEDS_HUMAN**: this pass could not settle it.

**How the checks were done.** Hand derivations are noted in each item. Numbers were checked in float64. mpmath was not available, so the residuals quoted below come from plain-float quadrature and series sums. Exact `Fraction` arithmetic was used for the eta-quotient invariants.

### Conventions fixed by this pass (they apply to every item below)

- **C1, sign of the q-exponent.** The leading q-exponent of prod eta(d tau)^{r_d} is **+sum(d r_d)/24**. This is the standard order at infinity, and it equals h - c/24 in physics notation. For 1/eta it gives -1/24 = -c/24 with c = 1. `NormNumVerified.leading_power` and `Notebook1/3.leading_power` follow this convention. `groundStateShift` (Campaign, AllN and Canon modules) and `SusyBreaking.E0` return the negative, -sum(d r_d)/24. Under the name "E_0" that is sign-inverted: it would make the Casimir energy of 1/eta equal +1/24. Fix: rename them (`negLeadingExponent`) or flip the sign, then re-audit every ledger or certificate E0 column that was produced from them.
- **C2, cusp-0 growth.** c_eff(0) = -sum r_d/d is **correct**. For tau = it with t -> 0+, eta(d i t) ~ (d t)^{-1/2} exp(-pi/(12 d t)). So the product grows like exp((pi/(12t)) c_eff(0)), which is Cardy's exp(pi c/(12 t)). In Ligozat's normalization, c_eff(0) = -(24/N) ord_0. No gcd factor or width factor is needed in this growth normalization.
- **C3, growth at cusp a/c.** c_eff(a/c) = -(1/c^2) sum gcd(d,c)^2 r_d/d is **correct**, and so is `QSeries.EtaQuotient.cuspCEff`. Check: for 1/eta it gives c_eff(1/k) = 1/k^2, which is exactly the exp(pi sqrt(2n/3)/k) growth of the k-th Rademacher term. The Cardy exponent 2 pi sqrt(c n/6) uses the **largest** c_eff over all cusps, and that largest value must be > 0. Cusp 0 need not be the largest.
- **C4, Ramanujan theta functions as eta products.** Write E_d = (q^d;q^d)_inf. The encodings used across the repository are correct, and were re-derived here:
  - phi(q) = E2^5/(E1^2 E4^2) and phi(-q) = E1^2/E2.
  - psi(q) = E2^2/E1 and psi(-q) = E1 E4/E2.
  - f(q) = (-q;-q)_inf = E2^3/(E1 E4) and f(-q) = E1.
  - chi(q) = E2^2/(E1 E4) and chi(-q) = E1/E2.

  These product forms are classical Tier B facts (Berndt, *Ramanujan's Notebooks III*, Ch. 16, Entry 22). `dualscale.bib` has **no** entry for that book. Add one (R4).
- **C5, "Tier L".** "Tier L" is not in the AGENTS.md schema (A/B/C/X). Proposed mapping: Tier C (conditional), with the hypothesis cited as Tier B. This is a repository-wide policy decision, so it is left to a human (item 75).

### Items

**Asymptotics**

74. **BPSEntropy.lean:63 `bps_micro_macro_match_conditional`: UNSOUND.** `saddlePointEntropy` and `macroscopicEntropy` are the same expression. So conjunct 1 is `h_area_law` after unfolding, and conjunct 2 is `h_bps` handed back. No micro-macro match is shown. It must not be counted as Tier C content.
75. **BPSEntropy.lean:27 `macroscopicEntropy` duplicates `saddlePointEntropy`: UNSOUND as an identity.** "Micro = macro" holds by definition. Keep one definition. A real bridge needs an asymptotic statement as a hypothesis or as an OPEN target, for example log a(n) ~ 2 pi sqrt(c n/6).
76. **Rademacher.lean:48 `partition_eventually_pos`: SOUND in logic, worthless as a corollary.** The proof is valid and not vacuous. But p(n) >= 1 for every n is provable with no hypothesis. Demote it to a sanity lemma and do not count it as a result.
77. **Rademacher.lean:42 `RademacherFirstOrderHypothesis`: SOUND.**
    - The formula p(n) ~ e^{pi sqrt(2n/3)}/(4 n sqrt 3) is the correct Hardy-Ramanujan asymptotic.
    - `p n` is the n-th coefficient of 1/(q;q)_inf with no q^{-1/24} offset. The replayed values 1,1,2,3,5,7,11,15,22,30 are p(0..9).
    - The hypothesis is a true theorem (Hardy-Ramanujan 1918). Everything downstream stays conditional, never Tier A.
    - R4: `dualscale.bib` has no Hardy-Ramanujan 1918 or Rademacher 1937 entry. Add one.
78. **SaddlePoint.lean:58 `SaddlePointLogAsymptotic` normalization: SOUND.** By C2/C3, 2 pi sqrt(c_eff n/6) agrees with the cusp-0 convention in `cEff`, as long as cusp 0 is the dominant cusp. It is a predicate only and stays OPEN. As the docstring says, cEff > 0 at cusp 0 is not sufficient. The correct condition is that the maximum over cusps is positive and the leading coefficient does not vanish.

**CFM**

79. **CFM/Basic.lean:74 `lipschitzModulus_ne_cfm_of_elliptic`: UNSOUND as content.** After the rewrite it is 16/9 pi != 4/3 pi, and C and alphaPrime play no role. Acceptable as a helper lemma, with no tier credit.
80. **CFM/Basic.lean:84 `exists_pos_lipschitzModulus_eq_elliptic_ne_cfm`: UNSOUND as evidence.** The witness C = ellipticLeadingReal / truncationAngle produces the match by construction. Nothing about fiber geometry or Galerkin truncation is involved.
81. **CFM/Basic.lean:57 `cfm_elliptic_angle_refuted`: UNSOUND as a falsification. The arithmetic is SOUND.**
    - Constantin-Fefferman-Majda (CFM1996) is a qualitative regularity criterion: Lipschitz coherence of the vorticity direction in high-vorticity regions. It has no universal leading constant "4/3 pi" that could be falsified.
    - What the theorem proves is that two chosen normalizations differ.
    - The provenance of 4/3 and 16/9 in `cfm_ledger.csv` needs a human. Until it is documented, `Status=FAIL` should read "normalization mismatch", not "CFM refuted".

**Discovery: signs and eta encodings**

82. **NormNumVerified.lean:37 `leading_power = +sum d r_d / 24`: SOUND.** This is convention C1. The repository-wide inconsistency lies in `groundStateShift` (item 86).
83. **CampaignV2Verified.lean:856 `eq_2847c49f95_identity` (psi/psi(-) = chi/chi(-)): SOUND as stated. The concern is upheld for tiering.** Under C4, both sides are E2^3/(E1^2 E4), so the check is a multiset identity. The Ramanujan content is exactly the C4 product forms, which are Tier B and need the Berndt III bib entry.
84. **CampaignV2Verified.lean:850 `eq_460927b577_identity` (f/f(-) = psi/psi(-)): SOUND as stated, same caveat as item 83.** By C4, f(q)/f(-q) = E2^3/(E1^2 E4) = psi(q)/psi(-q).
85. **CampaignV2Verified.lean:832, the `eq_*_identity` theorems proved by `decide` on 16 coefficients: SOUND concern.** These are O(q^16) checks. Their label must be "agrees to O(q^16)". They are Tier A only for the truncation, never for the full identity. All-n status comes only from the AllN modules, and some of those results are conditional (item 91).
86. **CampaignV2Verified.lean:37, AllN:651, Canon `groundStateShift = -sum d r_d / 24`: UNSOUND as named.** Under the name E_0 the sign is inverted (C1). Examples: it gives E0(1/eta) = +1/24, but the true vacuum exponent is -1/24; it gives E0(psi) = -1/8, but the leading exponent is +1/8. The arithmetic is internally consistent. Rename or flip the function, and re-audit the ledger E0 values.
87. **CampaignV2Verified.lean:29 `cEffCusp0 = -sum r_d/d`: SOUND.** See C2. It agrees with Ligozat's ord_0 = (N/24) sum r_d/d up to the positive factor 24/N. It is valid for Cardy/BPS use only when cusp 0 is dominant (C3).
88. **AllN:2538 `cfm_constant_ne_elliptic`, `cfm_elliptic_gap_exact`, `cfm_elliptic_gap_nonzero`: SOUND as arithmetic, with no CFM content (item 81).** They must not be counted as refutations.
89. **AllN:2085 `eq_460927b577_all_len`, `eq_2847c49f95_all_len`: SOUND, concern upheld.** They hold for all lengths because fpsMul is commutative and associative. The encodings at lines 1976-1981 were re-derived here and are correct (C4). The Ramanujan content is Tier B.
90. **AllN:692 `baseEtaFPS := eulerPentCoeff`: SOUND as a definition. R4 action is required.**
    - Identifying it with prod(1-q^m) is exactly Euler's pentagonal number theorem, which is true.
    - Every "etaFPS" theorem is Tier A about the pentagonal series, and Tier B about the products.
    - Add a bib entry, for example Andrews, *The Theory of Partitions*, Thm 1.6. If the theorem is in Mathlib, link to it instead; this pass did not check that.
91. **AllN:1920 / 1939 `eq_d6899de389_eta_all_n_of_jtp`, `eq_c23aa45585_eta_all_n_of_jtp`: SOUND as conditionals. Tier C.**
    - `h_phi_neg` follows from `h_phi` together with the substitution rule E1(-q) = E2^3/(E1 E4), since phi(-q) = E2^5/((E2^3/(E1E4))^2 E4^2) = E1^2/E2. That rule needs its own lemma.
    - The unconditional `eq_*_all_n` theorems about the root-counting phiCoeff/psiCoeff are genuine Tier A results.
92. **AllN:2264 `eq_0722eebfe8_all_n_conditional`: SOUND as a conditional (Tier C, not A).** Checks made here:
    - `sturmBound 12 1 = k [SL2:Gamma0(12)]/12 = 24/12 = 2` is the correct Sturm bound. It also holds for M_k(Gamma0(N), chi); see Ono2004, Thm 2.58.
    - Dropping the positive width factor and the gcd(c, N/c) factor in `cuspOrderScaledPos` is valid for a sign test, and `>= 0` is the correct holomorphy criterion.
    - psi^3(q)/psi(q^3) = E2^6 E3/(E1^3 E6^2) has weight 1, sum d r_d = 0 and sum (12/d) r_d = 0.
    - prod d^{r_d} = 2^4/3, so the character is (-3/.) times a square. This matches the claimed chi_{-3}.
    - The psi(-x) and psi(x^2) encodings in the lhs/rhs are correct.
    - All the analytic content enters through `h_sturm`, so the result is not Tier A.
93. **AllN:2543 `m2_alon_boppana_fail_*`: UNSOUND for the k = p+1 variants. NEEDS_HUMAN for the "actual_reg" variants.**
    - Every eigenvalue of a k-regular graph satisfies |lambda| <= k. So lambda = 5.94 against k = 3, 7.88 against k = 4, and 11.64 against k = 6 cannot describe any graph. Remove these variants.
    - The reg-6/8/12 comparisons hold arithmetically. They rest on float eigenvalues (item 158).
94. **AllN:2582 S12 / Apery residual: NEEDS_HUMAN.**
    - The recurrence (n+1)^3 u_{n+1} = (34n^3+51n^2+27n+5) u_n - n^3 u_{n-1} is Apery's, and u_5 = 819005 matches OEIS A005259.
    - The truncating `Int` division is exact because Apery numbers are integers. That is a theorem, but no lemma states it, and `decide` confirms only n <= 5.
    - "Order-3" is correct if it means the order of the Picard-Fuchs ODE (Beukers-Peters). The recurrence itself has 3 terms (order 2), and the docstring should say so.
    - The constant 54000 has no provenance. The residual 765005 refutes nothing in Lean until the source of 54000 is documented.
95. **AllN:2741 typo refutations: SOUND as refutations of the literal OCR strings. NEEDS_HUMAN for typo04 and typo14.**
    - All 13 encodings typo01-typo13 were re-derived here under C4, and each one faithfully encodes its quoted string.
    - The auditor's typo13 concern is not upheld. `[(10,-1),(20,3),(40,-1),(14,1)]` is the correct encoding of f(x^10) f(-x^14), not a partial term. The "31" is simply the garbled OCR string being refuted.
    - These refutations show that the transcription is wrong. They do not show that Ramanujan made an error. Two examples of the true forms: phi^2(q) - phi^2(q^5) = 4q chi(q) f(-q^5) f(-q^20), and phi(q) phi(-q) = phi^2(-q^2).
    - typo04: the RHS has two readings, 8 psi^3(x)/phi(x^3) * phi(-x^3) and 8 psi^3(x)/(phi(x^3) phi(-x^3)). The encoding uses the first.
    - typo14: the "cleared denominator" step cannot be reconstructed from the file.
    - Tier: X on the transcription only.

**Geometry and notebooks**

96. **PicardFuchs.lean:43 `pf_order_topology_map`: UNSOUND label.** It restates the if-branches of `classifyTopology`, and `pfOrder` never appears in it. It is not a Tier A result.
97. **PicardFuchs.lean:28 `Topology.pfOrder`: UNSOUND.**
    - `K3_Surface => 2` is wrong. One-parameter lattice-polarized K3 families have **order-3** Picard-Fuchs operators, the symmetric square of an order-2 operator; Apery zeta(3) / Beukers-Peters is an example. Order 2 belongs to elliptic curves.
    - It also contradicts `AllN.k3PfOrder := 3`.
    - `Singular => 3` is arbitrary.
    - The weight/cEff classifier has no justification and remains a Tier C heuristic.
98. **Notebook1.lean:63 "1/12 cancels the q^(-1/2) multiplier": UNSOUND docstring.**
    - eta(3t) eta(8t)/eta(9t) has sum d r_d = 2, so its leading exponent is 1/12. With the header prefactor q^{-1/2}, the total is q^{-5/12}. Nothing cancels.
    - sum d r_d = 2 is not 0 mod 24, so the form has a nontrivial multiplier system and is not on Gamma0(N) with trivial character.
    - Whether the header prefactor is itself a transcription error needs a human.
99. **Notebook1.lean:53 "TIER A" labels: UNSOUND as physics labels. The arithmetic is SOUND.** -(1/3 + 1/8 - 1/9) = -25/72. "BPS-protected", "non-unitary signed index", "K3" and "weight-3/2 shadow eta^3" are not proved. The only Tier A content is "the functional c_eff evaluates to -25/72" (and the same for the weight). The sign of leading_power follows C1.
100. **Notebook3.lean:48: UNSOUND labels, arithmetic SOUND.** Same reasoning as item 99. "Torsion-free vacuum" and "BPS-protected" are interpretations, not theorems.

**RamanujanElenchusCanon / Horizon2Core**

101. **Canon:1954 `ramanujan_mod5_all_n_conditional`, `ramanujan_mod7_all_n_conditional`: SOUND as conditionals. Tier C.** The hypothesis `h_gen` is a true classical identity, for example sum p(5n+4) q^n = 5 (q^5;q^5)^5/(q;q)^6. It needs a Tier B citation in the bib before it can be called Tier L/C.
102. **Canon:2968 Machin and Ramanujan 1/pi brackets: SOUND as statements about rational partial sums.** The labels must say "rational approximant bracket". Nothing proves convergence to pi.
103. **Horizon2Core:2200 `sturmBound 24 2 = 3`: UNSOUND (the docstring and the theorem disagree).**
    - `sturmBound idx k2 = idx*k2/24 + 1` takes k2 = 2k.
    - For the weight-2 form eq_0722eebfe8^2 named in the docstring, the bound is `sturmBound 24 4 = 5`.
    - The value 3 is the weight-1 bound. It is valid for eq_0722eebfe8 itself, where 3 >= 2 is enough.
    - Fix the docstring or the conjunct. Also note that `AllN.sturmBound N k = k psi(N)/12` uses a different (+1-free) convention; unify the two.
104. **Horizon2Core:2185 cubic continued fraction cusp orders: UNSOUND scope. The arithmetic is SOUND.**
    - sum d r_d = 8, so Ono Thm 1.64/1.65 does not apply.
    - The leading exponent 8/24 = 1/3 does match G(q) = q^{1/3} eta(t) eta(6t)^3/(eta(2t) eta(3t)^3).
    - Apply the formula to the cube [(1,3),(2,-3),(3,-9),(6,9)] instead. Its sum d r_d = 24, it is in scope, and its orders (0, 0, -1, 1) are consistent with the values computed here.
    - The general lemma must assume d | N, because of the `Nat` division N/d. Here every d divides 6, so the computed values are correct.
    - The header claim of a "general level-N Ono Thm 1.64-1.65" should read "additivity of the cusp-order numerators".
105. **Horizon2Core:24 mock theta "proving" claims: NEEDS_HUMAN on attribution. The tier concern is upheld.**
    - All four relations are O(q^15) checks only.
    - The 5th-order relations chi_0 = 2F_0 - phi_0(-q) and q chi_1 = 2qF_1 + phi_1(-q) are classical relations from the lost notebook.
    - The 6th-order relations belong to Andrews-Hickerson (1991, *Ramanujan's lost notebook VII*), so that attribution is correct for the 6th-order family. Whether this exact rho/lambda/psi_6 form appears there needs a human.
    - R4: there is no AndrewsHickerson1991 bib entry.
106. **Horizon2Core:2341 Chudnovsky and level-2 (882) brackets: UNSOUND docstring. The arithmetic is SOUND.**
    - Chudnovsky term ratio: 6!/(3!·1!^3) = 120, so t1 = -120(A+B)/C^3.
    - Level-2 series: (4k)!/(k!^4 256^k) is 3/32 at k = 1 and 315/8192 at k = 2. With 1123 + 21460 = 22583, 1123 + 42920 = 44043, and the powers 882^3 and 882^5, every stated term checks out.
    - "Traps pi" is an overclaim: only the rational partial sums are bracketed.

**Elenchus candidates (pages 67, 73, 74)**

107. **RamanujanOno67.lean:24: SOUND.**
    - The Abel sum of 1-2+3-... is lim x/(1+x)^2 = 1/4.
    - zeta(-1) = -1/12, and zeta(-3) = -B_4/4 = 1/120 with Mathlib's B_4 = -1/30.
    - The Abel and zeta-regularized readings are the standard reading of Ramanujan's "constant of the series" (Berndt I, Ch. 6).
    - Items (c) and (d) should be proved outright from `riemannZeta_neg_nat_eq_bernoulli`, which would make them Tier A.
108. **RamanujanOno73.lean:44 "agree to about 6e-7": SOUND concern; the docstring is wrong.**
    - Independent check (Simpson rule, n = 20000): the residual of item (11) is -4.5e-15, consistent with an exact identity.
    - Fix the docstring, and also concern #5 near the top of this file, which repeats the 6e-7 figure.
    - Items (1), (3) and (6) also agree numerically: the item (6) residual is 1.1e-16.
109. **RamanujanOno74.lean:25: SOUND.**
    - Item 5 residuals: 1.0e-14 at (1, pi) and -3.6e-15 at (2, pi/2).
    - Item 8 (n = 1) residual: -2.2e-19. The docstring's "6 significant figures" understates this.
    - The n = 1 statement uses the literal 1/240, so it does not depend on the Bernoulli convention.
    - For general n, use Ramanujan's positive convention, B_{2n} = |bernoulli (2n)|, so B_4 = 1/30 = -bernoulli 4.

**HoloAlg**

110. **Act2_Dictionary.lean:29 `act2_projection_consistency`: UNSOUND.** It is a vacuous tautology: an x = x conjunct plus a restated `is_regular`. Nothing in it is conditional. Remove it from the tier counts, or relabel it as a definitional check.
111. **Act1_TDuality.lean:19 `act1_tdual_asymptotics`: UNSOUND.** Its conjuncts are a definitional unfolding and two structure fields. No T-duality, asymptotics or Rademacher content is proved.
112. **Act1_TDuality.lean:19 unused `hn` and sqrt clamping: UNSOUND (R3, unused primary hypothesis).** The ">= 0" result comes from Real.sqrt clamping negative arguments to 0, not from any physics.
113. **Act3_Resolution.lean:32 `act3_macroscopic_enstrophy_bound`: UNSOUND label.** It is modus ponens on `h_al`. Any constant M >= 0 would give the same conclusion. The "Theorem 3" framing is not justified.
114. **Act3_Resolution.lean:34 fidelity of `Physics.AubinLionsPrinciple`: UNSOUND as "Tier L".**
    - It has no time-derivative hypothesis.
    - Without one, uniform energy and enstrophy bounds do not give precompactness in L^2_t L^2_x. Counterexample: u_a(t,x) = sin(t/a) phi(x) is uniformly bounded in energy and enstrophy, converges weakly to 0, and has no strongly convergent subsequence.
    - With an abstract `IsL2Precompact` predicate, it is not a statement of the Aubin-Lions lemma at all.
115. **F1Falsification.lean:28 `c_eff_kerr := 3`: UNSOUND (unsourced; R4 fail).**
    - The Kerr/CFT central charge is c_L = 12J (Guica-Hartman-Song-Strominger 2009), which depends on J.
    - This pass found no standard normalization that gives 3.
    - The cited "Sen 2012" is not in `dualscale.bib`.
116. **F1Falsification.lean:31 `entropy_ratio_squared`: UNSOUND naming. The arithmetic is SOUND (-823/2310 / 3 = -823/6930).**
    - When c < 0, 2 pi sqrt(c n/6) is not real; Lean's sqrt clamps it to 0. So the actual (S_DB/S_Kerr)^2 is 0, not c/3, and the defined quantity is not a squared ratio.
    - The "falsification" is just c_eff(0) < 0 restated.
117. **ArnoldHydrodynamics.lean:27: UNSOUND.**
    - The Virasoro algebra is not isomorphic to diff(S^1) (or Vect(S^1)). It is the central extension of Vect(S^1) by the Gelfand-Fuks cocycle.
    - Arnold's result concerns Euler flow as a geodesic flow on a diffeomorphism group.
    - The header claim is false as written, and `enstrophy_ratio := c/12` is a bare definitional choice.
118. **HoloAlg/Basic.lean:29 no d > 0 guard: UNSOUND definitions. The c_eff sign is SOUND (C2).**
    - An entry (0, r) silently drops out of c_eff (r/0 = 0 in Q), which can flip `isUnitary` and change whether CategoryN accepts a state.
    - Add `0 < d` to the structure.
    - `q_shift_24` is never used. Either use it or remove it.
119. **NS/AubinLions.lean:133 `aubin_lions_subsequence_of_hypothesisU`: UNSOUND as a compactness result.** The hypothesis has the same shape as the conclusion, and the proof is modus ponens. It replaced an axiom with an equivalent hypothesis.
120. **NS/AubinLions.lean:118 `AubinLionsCompactnessPrinciple`: UNSOUND. The principle is false for some admissible families, even on a bounded Omega.**
    - Counterexample: take phi(x) = exp(-|x|^2) (analytic) and u_a(t,x) = g_a(t) phi(x), with g_a = 0 on [0,1] and g_a(t) = sin^2((t-1)/a) on [1,T].
    - The kinetic-energy bound holds.
    - The increment bound ∫|u(t)-u(0)|^2 <= B t holds with B = ||phi||^2: it is 0 for t <= 1 and at most ||phi||^2 <= B t for t >= 1.
    - The enstrophy is uniformly bounded. This assumes `HypothesisUOn` is a uniform enstrophy bound, as its docstring says.
    - No subsequence converges uniformly in t in L^2. So `h_al` is false for this family, and the conditional theorem is vacuous there.
    - Unbounded Omega adds a second failure mode: translating bumps lose mass to infinity.
    - Correct target: Simon (1987), Cor. 4. Bounded in L^inf(0,T;X) with X compactly embedded in B, and d_t u bounded in L^r(0,T;Y) with r > 1, gives relative compactness in C([0,T];B). It needs a bounded Lipschitz domain.
    - R4: there are no Simon 1987 or Lions 1969 bib entries.
121. **NS/AubinLions.lean:99 integrals with no integrability assumption: UNSOUND definitions.** Mathlib assigns the junk value 0 to the integral of a non-integrable function, so all three predicates can hold vacuously. Add `MemLp _ 2` hypotheses for the velocity and the increments.
122. **NS/AubinLions.lean:34 `TruncatedFlow (_a)` and `GalerkinFamily`: UNSOUND (overclaim; unused parameter).** The structures encode no NS equation, no divergence-free condition and no Galerkin projection.
123. **NS/AubinLions.lean:35 `ContDiff ℝ ⊤`: UNSOUND as a spec mismatch, low severity.** In current Mathlib, ⊤ : WithTop ℕ∞ means analytic. Use `ContDiff ℝ ∞` to get the documented "smooth". This is harmless for trigonometric modes, but it should match the docstring.
124. **NS/AubinLions.lean:46 `bps_scaling` and the c_eff decimals: UNSOUND under R5.** 6667/10000 is not 2/3. The constants pi/sqrt3, 1.1672, 0.9655, 0.4141 and 1.7 have no provenance, which needs a human. These values multiply the enstrophy inside `HypothesisUOn`.
125. **Functors.lean:48 `is_physical`: UNSOUND (junk value).** It is proved by `Real.sqrt_nonneg` alone and never uses unitarity or BPS.
126. **Functors.lean:26 `CategoryF` / `DualScaleFunctor`: UNSOUND (overclaimed names).** There are no morphisms and no composition laws, and the objects are nonnegative reals.
127. **Functors.lean:35 `rademacher_entropy = 2 pi sqrt(c n/6)`: SOUND as a formula.** At c = 1 it equals pi sqrt(2n/3), the Hardy-Ramanujan exponent. For general eta-quotients it is the leading growth only under C3. Its identification with BPS black-hole entropy is a physics claim and is not signed off.
128. **NewmanModular.lean:18: UNSOUND (overclaim).** The criterion (Newman / Gordon-Hughes / Ligozat) also needs d | N, an integral weight (sum r_d even), and, for trivial character only, prod d^{r_d} a square. The promised CuspOrder definition and the modularity theorem do not exist.
129. **NewmanModular.lean:45 `mod24_sum_Nd` with `Nat` division N/d: UNSOUND.** Add a guard that d | N and d > 0.
130. **Operators.lean:34 `isBPSProtected := weight = 1/2`, `isUnitary := c_eff(0) > 0`: UNSOUND naming.** Neither is the physical property its name claims. c_eff(0) > 0 is a growth condition at one cusp, not unitarity. Rename them, for example to `isWeightHalf` and `hasPositiveCusp0Growth`.
131. **VertexOperatorAlgebra.lean:29: UNSOUND (overclaim). The arithmetic is SOUND.** Exact recomputation here: sum r = -183, so k = -183/2, and c_eff(0) = -823/2310. There is no VOA structure. The Tier X negative result about the functional itself stands.

**K3Lock, Math, NS shell, Phase, Physics**

132. **K3Lock/Basic.lean:110 `sym2_recurrence_variable`: UNSOUND statement. The proof is genuine.** Because the witnesses may depend on u, the existential holds trivially for any u satisfying hL2. Restate it as "for all u" with the explicit `symSquareRecurrence` coefficients. The non-vacuous content is `symSquareRecurrence_annihilates_sq`.
133. **K3Lock/Basic.lean:91 `sym2_recurrence` coefficients: SOUND.** Check: the roots of the symmetric square are alpha^2, beta^2 and alpha·beta. Then e1 = a^2 - b, e2 = a^2 b - b^2 and e3 = b^3. The characteristic polynomial is x^3 + (b - a^2) x^2 + (a^2 b - b^2) x - b^3, which matches the stated coefficients. A "for all u" statement with explicit coefficients would be stronger; that is a recommendation, not an error.
134. **Math/EtaQuotient.lean:6: UNSOUND (overclaim). The sign convention is SOUND (C2).** Nothing connects the file to Mathlib's eta, and the import is unused. "c_eff(Delta) = -24" means exponential decay at cusp 0. It is -24 times a growth rate, not a central charge.
135. **NS/DyadicShell.lean:67 `trivial_zero_solution_exists`: UNSOUND under R3.** R3 explicitly bans u ≡ 0 well-posedness proofs, and `_h_alpha` is an unused primary hypothesis. Demote it to a non-tier lemma.
136. **NS/DyadicShell.lean:59 `GlobalWellPosednessRegularized` without a positivity guard: UNSOUND. The degenerate case is confirmed by hand.**
    - When alphaPrime <= 0, sqrt = 0 and 1/0 = 0. Since k_n n > 0, the data forces u0 ≡ 0 and `regularize ≡ 0`.
    - Every component then has derivative 0, so u ≡ 0 is the unique solution and the target is trivially provable in that range. Add `0 < alphaPrime`.
    - T2 note: for alphaPrime > 0 the target is also provable and not deep. It is a finite-dimensional ODE: inactive modes have zero derivative, so they stay at 0.
    - In the truncated system the nonlinear terms telescope to zero, so energy obeys |dE/dt| <= 2 nu k_max^2 E. Picard-Lindelöf and Gronwall then give global existence and uniqueness in both time directions.
    - Reclassify it from "OPEN Tier C" to a provable Tier A target.
137. **NS/DyadicShell.lean:30 `shell_rhs` sign: SOUND.**
    - It matches the Katz-Pavlović / Desnyansky-Novikov form da_j/dt = lambda^j a_{j-1}^2 - lambda^{j+1} a_j a_{j+1} - nu lambda^{2j} a_j, with k_n = lambda^n, and the n = 0 case is correct.
    - The concern is upheld that the energy theorems are about a fixed state and use the unregularized RHS.
    - R4: there is no Katz-Pavlović bib entry.
138. **NS/HypothesisU.lean:45 `compactness_step_is_open`: UNSOUND label.** The proof assumes its own conclusion. The principle behind it is false as stated (item 120), so it is not Tier L.
139. **NS/HypothesisU.lean:49 name `TimeDerivNegativeSobolevBound`: UNSOUND naming.** It is an L^2 increment bound measured from t = 0, not a bound on d_t u in H^{-1}.
140. **Phase/Basic.lean:24 `FractureConjecture`: UNSOUND as an OPEN target.** The record ⟨0, le_refl 0, 3⟩ satisfies it trivially, because nothing ties it to NS. It does not encode Conjecture 4.
141. **Physics/AubinLions.lean:41 `AubinLionsPrinciple`: UNSOUND as "Tier L".** Same as item 114.
142. **Physics/AubinLions.lean:55 free coupling κ in `h_holo`: UNSOUND.** A large enough κ satisfies the bound for any bounded enstrophy set. It also compares an enstrophy with a dimensionless entropy, which is dimensionally incoherent.
143. **Physics/CFMVortex.lean:28 `CFMVortexConservationHypothesis`: UNSOUND.** It is dimensionally incoherent and unused (grep confirms no references outside its definition). BHMR2008 does resolve in the bib, but that paper on the fluid/gravity correspondence contains no such bound. Remove the citation or relabel it.
144. **Physics/Enstrophy.lean:30 `uniform_enstrophy_bps`: UNSOUND label.** It only rewrites its hypotheses, and `_h_kappa` is discarded. R4 fail: grep confirms there is no Strominger-Vafa 1996 entry in `dualscale.bib`.
145. **Physics/MasterDualScale.lean:28: UNSOUND label.** Its content is h_al applied to a bounded set, plus h_bps restated. It is not a "Master Dual-Scale Theorem".
146. **Physics/SpectralGap.lean:32 `gap_pos_of_bps`: UNSOUND label.** It is a one-step restatement of its hypothesis, which ⟨0, 1⟩ satisfies trivially.
147. **QSeries/ContinuedFraction.lean:117 `RogersRamanujanIdentityHypothesis`: UNSOUND encoding.**
    - Zero functions satisfy it, because R and qPoch are unconstrained.
    - This supersedes item 57 above, which said "not R3 vacuous". It is satisfiable in that way.
    - The product shape q^{1/5}(q;q^5)(q^4;q^5)/((q^2;q^5)(q^3;q^5)) is the standard one.
    - Fix: tie R to the limit of the continued-fraction convergents, and tie qPoch to products.
148. **QSeries/ContinuedFraction.lean:5 "Tier L": NEEDS_HUMAN.** This is the repository-wide schema decision in C5.
149. **QSeries/EtaQuotient.lean:106 `isBPS := weight = 1/2`: UNSOUND naming.** Rename it to `isWeightHalf`, or add a positivity condition. This supersedes item 58 above.
150. **QSeries/EtaQuotient.lean:68 `cuspCEff` and the "cusp 3 dominant" claim: SOUND.**
    - The formula is C3 (derivation above).
    - The level-N and gcd(c, N/c) factors belong to the width-normalized order of vanishing, not to the growth rate.
    - Dominance check, in exact `Fraction` arithmetic over every c | 27720 = lcm(1..12): the largest values are 81859/6930 (about 11.81) at c = 3, 43123/4620 at c = 4, 25796/3465 at c = 6 and 79669/11550 at c = 5. Cusp 0 gives -823/2310.
    - So cusp 1/3 dominates, as claimed.
151. **QSeries/EtaQuotient.lean:97 `onoModularityCongruences` docstring: UNSOUND.**
    - Integral weight is indeed omitted from the list of conditions.
    - The docstring is also wrong in the other direction. In Ono Thm 1.64, prod d^{r_d} does **not** need to be a square: it determines the character chi(d) = ((-1)^k s / d). A square is needed only for trivial character.
    - Correct the list of omitted conditions.
152. **Physics/HolographicDemonstration.lean:42 `bps_halts_kolmogorov_cascade`: UNSOUND as designed and named. The proof is valid.**
    - `h_exp_decay` is provable: n^{3/2} e^{-2 pi sqrt(c n/6)} <= C n^{-2} eventually, so the series is summable. Discharge it.
    - The guard `0 < c_eff ->` is redundant.
    - The name claims far more than an ansatz plus a comparison test.
153. **Physics/PhaseTransition.lean:21 `HagedornSystem`: UNSOUND label.** The Hagedorn behaviour is a divergence of Z(T), driven by a density of states rho(E) ~ e^{E/T_H}. S(T) = 1/(T_H - T) is not the standard object. The structure is unused.
154. **lean4/evo_gate.lean:10: UNSOUND label.** Confirms item 62 above.
155. **lean4/test_macro.lean:17: UNSOUND label.** Confirms item 63 above.

**SpectralGap, SusyBreaking, ModularTransform**

156. **SpectralGap/Basic.lean:92 the k = p+1 theorems: UNSOUND.** |lambda| <= k for a k-regular graph, so these say nothing about any graph (same as item 93). Remove them. The reg-6/8/12 variants (2(p+1)) are the meaningful ones.
157. **SpectralGap/Basic.lean:45 `isRamanujanSpectrum`: UNSOUND definition.**
    - It requires the bound for the trivial eigenvalues ±k as well.
    - k > 2 sqrt(k-1) is equivalent to (k-2)^2 > 0, which is true for every k != 2. So any spectrum list that contains k makes every k-regular graph (k >= 3) non-Ramanujan.
    - Exclude ±k, as the standard (LPS1988) definition does.
    - The singleton use [lambda_2] is not connected to any adjacency matrix.
158. **SpectralGap/Basic.lean:81 float-derived lambda_2 values: NEEDS_HUMAN.**
    - The exact rationals match the float64 strings, but they are not certified eigenvalues.
    - The margins are large (5.94^2 = 35.3 against 4·5 = 20), so any certified enclosure with error below 1 would make the result rigorous. One way: an exact characteristic polynomial with a rational sign change, or interval arithmetic.
    - Without such a certificate this is not Tier A. A human must also confirm that the degree is 2(p+1) and that the graph is the one intended.
159. **SusyBreaking/Basic.lean:89 `isSusyBroken k := k != 1/2` labelled "TIER A PROOF": UNSOUND label.** The physics is true by definition only, and "Kerr" and "SUSY breaking" have no formal content.
160. **SusyBreaking/Basic.lean:48 E0 := -(1/24) sum d e = +425/6: UNSOUND naming under C1. The arithmetic is SOUND.**
    - Recomputed here: sum d r = -1700, so the defined E0 is 425/6 and the standard order at infinity is -425/6.
    - "Positive ground-state shift" holds only under the inverted convention.
    - c_eff(0) = -823/2310 has the correct sign under C2.
161. **QSeries/ModularTransform.lean:34 1/eta weight -1/2 transform: SOUND as a conditional algebraic step.** The S-transformation eta(-1/tau) = sqrt(-i tau) eta(tau) with the principal branch is correct: Re(-i tau) > 0 on the upper half-plane, so the principal branch is well defined. Its label should be "conditional lemma", since no eta is constructed or linked to Mathlib. It is not a Tier A fact about Dedekind's eta.

**Elenchus candidate identities (OPEN; Prop definitions only)**

162. **Ono67 (a), Abel 1-2+3-... = 1/4: SOUND.** See item 107.
163. **Ono67 (c), zeta(-1) = -1/12: SOUND.** The zeta-regularized reading is the intended one. It can be proved from Mathlib, and then it can be promoted.
164. **Ono67 (d), zeta(-3) = 1/120: SOUND.** Same as item 163.
165. **Ono73 (1), polylog: SOUND.** Float residual 1.6e-12, at the level of the series truncation error. The identity is equivalent to Landen's Li_3(1/2) = (7/8) zeta(3) - (pi^2/12) log 2 + (log 2)^3/6, using sum 1/(2n+1)^3 = (7/8) zeta(3).
166. **Ono73 (3), Bauer 2/pi: SOUND. (Overturned by item 180 for the Lean encoding.)** This is Bauer's classical 1859 series. The averaged partial sums agree to 1e-9 with the slow alternating convergence. R4: add a bib entry.
167. **Ono73 (6), cosh sum = pi^5/768: SOUND.** Float residual 1.1e-16.
168. **Ono73 (11), arctan integral: SOUND.** Residual -4.5e-15 (see item 108).
169. **Ono74 (5), self-reciprocal relation: SOUND.** The hypotheses α, β > 0 and αβ = π are explicit and used. Residuals are 1e-14 and -3.6e-15.
170. **Ono74 (8), n = 1: SOUND.** Residual -2.2e-19. For the general-n convention, see item 109.

### Summary of this pass

- **Signs (decided):**
  - The positive q-exponent convention C1 is adopted. `groundStateShift` and `SusyBreaking.E0` are sign-inverted under their E_0 name.
  - The c_eff conventions C2 and C3 are correct.
  - The `shell_rhs` and S-transform signs are correct.
- **Real mathematical errors found:**
  - `pfOrder K3 = 2` should be 3.
  - `isRamanujanSpectrum` makes every graph non-Ramanujan once ±k is in the list.
  - The k = p+1 Alon-Boppana comparisons are impossible (lambda > k).
  - `sturmBound 24 2` uses the weight-1 value under a weight-2 docstring.
  - `AubinLionsCompactnessPrinciple` is false (counterexample in item 120).
  - The DyadicShell target is trivial when alphaPrime <= 0, and provable when alphaPrime > 0.
  - The "Virasoro isomorphic to diff(S^1)" claim is false.
  - The `onoModularityCongruences` docstring wrongly requires a square for Thm 1.64.
  - The Ono73 docstring's 6e-7 figure is wrong; the true residual is 4e-15.
- **R4 gaps found:** Berndt Notebooks III, Hardy-Ramanujan 1918, Rademacher 1937, Euler pentagonal / Andrews 1976, Andrews-Hickerson 1991, Simon 1987, Lions 1969, Strominger-Vafa 1996, Sen 2012, Guica-Hartman-Song-Strominger 2009, Katz-Pavlović, Bauer 1859.
- **Still NEEDS_HUMAN:** items 94 (where 54000 comes from), 95 (how to read typo04 and typo14), 105 (exact form of the mock theta identities in the source), 148 (the Tier L schema), 158 (certifying the eigenvalues), and the provenance of the constants in items 81 and 124.

---

## Candidate pass: pages 69, 70, 71, 75, 76 (statements only, unverified)

All eight pages already had transcriptions, so no image in inputs/ was opened.
New files. Each builds with `lake build` and has no warnings:
`DualScale/Elenchus/Candidates/RamanujanOno70.lean`, `RamanujanOno71.lean`,
`RamanujanOno75.lean`, `RamanujanOno76.lean`.
Page 69 states no identity, so it has no file.

The Prop definitions are statements only. The one proved block is in Ono70:
`ono70_indicator_eq_moebius`, `ono70_oddSqfree_hasSum_of_dirichlet`,
`ono70_item2b_of_dirichlet` and `ono70_item2c_of_dirichlet`. These are conditional
reductions to explicit Dirichlet-series hypotheses that are not proved. `#print axioms`
shows only propext, Classical.choice and Quot.sound. Nothing here is Tier A.

Layer-0 numerics used mpmath and are float or high-precision evidence, not certificates.

171. **Ono75 (7), literal "nearest integer" reading: LIKELY FALSE. This supersedes the hand check in item 8.** The coefficients of 1/(1 - 2x + 2x^4 - 2x^9 + ...) are the overpartition numbers 1, 2, 4, 8, 14, 24, ... . They were computed exactly as integers and compared with round((cosh(pi sqrt n) - sinh(pi sqrt n)/(pi sqrt n))/(4n)) for n = 1..200. There are 143 mismatches. The first is n = 20: the coefficient is 7336 and the RHS is 7336.516. `ono75_item7_nearest_integer_literal` states the literal reading and must not be promoted. T2: decide the intended (asymptotic) statement, and whether to prove the negation as a negative control. That needs a rigorous bound on cosh(pi sqrt 20).
172. **Ono75 (5), "1/1000 - 10^-440 x 1.0125 nearly": numerically consistent.** With 520 digits and an Euler-Maclaurin tail from k = 20000, the deficit is 1.012494035e-440. The terms decay slowly, like e^{-1000}/k^2, so truncation alone is misleading: at k < 6000 the deficit appears as 5e-408. The candidate reads "nearly" as |deficit - 1.0125e-440| <= 5e-445. T2: confirm this reading.
173. **Ono75 (1): numerically consistent.** With the -1/(360x) term included, the residual is 1.3e-7, 1.3e-10 and 1.3e-13 at x = 10, 100 and 1000, which is O(x^-3). The candidate states only that the residual tends to 0. That is weaker than Ramanujan's "&c." expansion.
174. **Ono70 (2) set reading (squarefree, odd Omega).** Under this reading, (2)(a), (2)(b) and (2)(c) are consistent at Layer 0. The density is 0.303955 vs 3/pi^2 = 0.303964 at N = 2e5. The 1/n^2 sum is 0.455944 vs 0.455945 (truncated at 2e5). The 1/n^4 sum agrees to 1e-11. The reduction to sum mu^2/n^s = zeta(s)/zeta(2s) and sum mu/n^s = 1/zeta(s) is proved in Lean; those two Dirichlet hypotheses are not. T2: adjudicate the reading. If it is accepted, the next step is to discharge the hypotheses from Mathlib.
175. **Ono70 (1), (3), (4): asymptotic readings chosen.**
    - (1): the error is read as o(log n). The Layer-0 values of (count - formula)/log n are -0.0056, -0.011 and -0.0125 at n = 1e6, 1e12 and 1e30. These do not show convergence to 0 at these sizes. T2: decide whether o(log n) is the right claim. Equidistribution of p log 2 + q log 3 suggests it is, but this was not checked. (Resolved by item 189: o(log n) is the Hardy-Littlewood 1922 result.)
    - (3): read as the Dirichlet form, error O(sqrt n). The (1/2) d(n) term is not captured.
    - (4): read as count ~ K N / sqrt(log N) with K in (0.764, 0.765).
176. **Ono71: hypotheses 0 < a < b + 1/2 chosen; the glyph "6" is read as b.** At Layer 0, (a, b) = (1, 2) agrees to 13 digits. (1/2, 1) gives 0.636639 vs 0.636620, a gap of 2e-5 that is not resolved. **Superseded by item 183 and AUDIT_2026-11-29.md section 4: the gap was a quadrature error; both sides equal 2/pi to 30 digits at (1/2, 1), and also agree at (1, 2) and (0.3, 0.7). The formula has no defect at these points; the statement remains OPEN.** It is likely quadrature precision on the slowly converging infinite product, but this is not established. T2: confirm the hypotheses, and re-run at higher precision, for example via the |Gamma(a+ix)|^2 closed form of the integrand.
177. **Ono76 (1), (5), (6): continued fractions formalized as limits of the finite truncations `ono76CF`.**
    - (5) and (6) agree to 50 digits at depth 60.
    - (6) uses numerators (-1)^k e^{-k pi}. That is the sign pattern that matches the RHS, but the scan is partly illegible.
    - (1) agrees to about 1e-9 at x = 2 and x = 7/3. It converges slowly at x = 1.
    - The range x > 0 is assumed.
178. **Ono76 (4): possible transcription error.** The transcription reads the numerator as 1 - 3u + 4u^2 - 3u^3 + u^4. The published form (Berndt) is 1 - 2u + 4u^2 - 3u^3 + u^4. No candidate was written. T2: check against the scan.
179. **Tooling note (T0).** `dualscale/ci/audit_lean.py` counts the word "sorry" inside docstrings as an open target. It flags RamanujanOno73.lean:10 and RamanujanOno74.lean:10, which have no `sorry` tactic. The new files avoid the word.

---

## T2 review pass: re-audit of certification-loop findings and candidate pages 70, 71, 75, 76 (2026-11-29, second pass)

Scope: the 84 auditor items routed to T2 in this run. No Lean file was changed. Conventions C1 to C5 from the first pass still apply.

Most auditor items repeat findings that items 74 to 179 already settled. Those are listed in the cross-reference table, with any verdict change marked. Items 180 onward are new, or overturn an earlier verdict.

**How the checks were done.**
- Numerics used mpmath 1.3.0 at 40 to 480 digits. Scripts are in the session scratchpad and are not certificates.
- Exact integer arithmetic was used for the overpartition and 2^p 3^q counts.
- Lean definitions were read directly where a verdict depends on their exact form: AllN:2170-2280, NS/AubinLions.lean:28-145, Physics/SpectralGap.lean, Canon:1826-1845, NormNumVerified.lean:1-40, and every candidate file.

### Verdict changes to earlier items

180. **Item 166 is overturned. Ono73:32 `ramanujan73_item3_hypergeometric` is UNSOUND: the Prop is false as encoded.**
    - Bauer's identity sum (-1)^n (4n+1) ((1/2)_n/n!)^3 = 2/pi is true classically.
    - It converges only conditionally. mpmath gives |t_n| sqrt n = 0.70922, 0.71745, 0.71826, 0.71834 at n = 10, 100, 1000, 10000, approaching 4/pi^{3/2} = 0.71835. So |t_n| is about 0.718/sqrt n, and sum |t_n| diverges.
    - In Mathlib, `Summable` over ℝ is unconditional summability, which is equivalent to absolute summability (`summable_abs_iff`). The series is not `Summable`, so `tsum` returns its junk value 0, and the Prop reduces to 0 = 2/pi. That is false.
    - Item 166 checked the classical value, not the Lean semantics.
    - Required fix: `Tendsto (fun N => ∑ n ∈ Finset.range N, t n) atTop (𝓝 (2/π))`.
    - Every other `∑'` candidate was rechecked for absolute convergence: Ono73 (1) and (6), Ono74 (8), Ono75 (1) and (5), Ono70 (2b) and (2c). Their terms are O(r^n), O(e^{-ck}) or O(1/n^2), so none of them has this defect.
181. **Item 92 is overturned. AllN:2269 `eq_0722eebfe8_all_n_conditional` is UNSOUND as a conditional: it is circular.**
    - `SturmBoundHolomorphicModularEq12 lhs rhs` (line 2180) is the implication (proxy lhs = true) → (proxy rhs = true) → (agreement for n ≤ 2) → (∀ n, agreement). Here the proxy is the Bool check `IsWeight1Level12EtaComb`.
    - The theorem instantiates it at exactly `eq_0722eebfe8_lhs`/`rhs`. All three premises are already proved there by `decide`: `eq_0722eebfe8_modular_level12_weight1` and `eq_0722eebfe8_prefix_16`.
    - So for this pair, h_sturm is logically equivalent to the conclusion. The theorem has the form A → A, and the Sturm bound does no work.
    - Item 92's arithmetic checks still stand: Sturm bound 2, weight 1, character chi_{-3}, and the encodings.
    - Sound replacement: take the hypothesis `∀ lhs rhs, SturmBoundHolomorphicModularEq12 lhs rhs` (Sturm 1987; Ono 2004, Thm 2.58), or better, a semantic predicate "f ∈ M_1(Γ0(12), chi_{-3})" in place of the Bool proxy.
    - The universal form is true only if the proxy is sound: it must accept only genuine holomorphic forms in that space. Ligozat's conditions, the multiplier and the character must be certified. That soundness is unproved, so the replacement is Tier C at best, with the proxy's soundness recorded as an OPEN lemma.
182. **The reasoning of item 120 is corrected. The verdict UNSOUND stands. NS/AubinLions.lean:118 `AdmitsStrongL2SubsequenceLimit` is satisfiable by junk values, so `AubinLionsCompactnessPrinciple` is not false in Lean. It is trivially true.**
    - Proof sketch. Let fam be any family whose velocity components v(a,t) are in L^2(Ω). This includes item 120's counterexample, where v = g(t) times a Gaussian.
    - Case vol(Ω) > 0: Lebesgue measure has no atoms, so there is a measurable g on Ω with ∫_Ω g^2 = ∞. If vol(Ω) = ∞, take g = 1. Otherwise take g = sum_j 2^{j/2} 1_{A_j}, where A_j are disjoint subsets of Ω with vol(A_j) = 2^{-j} vol(Ω).
    - Set u₀ t x = (g x, 0, 0). Then (v₁ - g)^2 is not integrable, because (a+b)^2 ≤ 2a^2 + 2b^2 would otherwise put g in L^2. The integrand dominates (v₁ - g)^2, so it is not integrable either.
    - Mathlib then returns 0 for the integral (`integral_undef`), and 0 < ε^2. Take seq k = alphaPrime/(k+1).
    - Case vol(Ω) = 0: every integral is 0, so the predicate holds outright.
    - Conclusion: the "strong L^2 limit" has no compactness content in the intended regime. `aubin_lions_subsequence_of_hypothesisU` and `compactness_step_is_open` prove nothing.
    - Item 120's counterexample stays valid for the intended L^2 semantics. It shows that the principle would be false once u₀ is required to be in L^2(Ω) and the family is required to be L^2-valued.
    - Fix: require `MemLp (u₀ t) 2 (volume.restrict Ω)` and `MemLp (v) 2`, and require a bounded Lipschitz Ω (Simon 1987, Cor. 4). With those hypotheses in place, item 120 applies, and the principle must also carry a genuine bound on ∂_t u in L^r(0,T;Y).
183. **Item 176 is resolved. Ono71 `ono71_item1_gamma_product_integral` is SOUND, and the 2e-5 gap was a quadrature artifact.**
    - The identity prod_{k≥0}(1 + x^2/(c+k)^2) = Γ(c)^2/|Γ(c+ix)|^2 for c > 0 makes the integrand |Γ(a+ix)|^2 Γ(b+1)^2 / (Γ(a)^2 |Γ(b+1+ix)|^2), as the docstring says.
    - At (a,b) = (1/2, 1) this reduces in closed form to tanh(pi x)/(pi x (1+x^2)). Its integral is 0.63661977236758134308, which equals 2/pi = RHS to 20 digits.
    - With the Gamma closed form, (1,2), (0.3,0.9) and (2,1.7) also agree to 18 digits.
    - This is Ramanujan's classical formula (first letter to Hardy; Hardy, *Ramanujan*, Lecture XI). The glyph read as "6" is b, which settles the reading.
    - Hypothesis check: a > 0 rules out a zero factor. b > a - 1/2 > -1/2 makes b+k+1 > 0 and every Gamma argument b+1/2, b-a+1/2, b-a+1 positive.
    - The factors are 1 + O(k^{-2}) and positive, so the product is `Multipliable` and `∏'` is not a junk value. The integrand decays like x^{2(a-b-1)}, which is integrable iff a < b + 1/2, so the integral is not a junk value either.
    - R4: add a Berndt or Hardy bib entry.
184. **Items 109 and 170: the residual figures are updated. The verdict SOUND stands.**
    - At 50 digits, Ono74 (8) at n = 1 has residual 5.2e-54, and Ono74 (5) has residuals 0, 0 and -1.3e-51 at α = 1, 2 and 1/2. These are noise-floor values.
    - The earlier figure -2.2e-19 was float64 noise. The auditor's 2e-34 was a lower-precision run.
    - The docstrings' "6 significant figures" (Ono74:36) is wrong and should say "agrees to working precision (≥ 50 digits)".

### New items

185. **AllN:2177 `SturmBoundHolomorphicModularEq`: UNSOUND as a hypothesis.**
    - It has no modularity premise, so it is false. Counterexample: f = 0 and g = indicator of n = sturmBound N k + 1 agree up to the bound but are not equal.
    - grep confirms it has no use outside its definition. Delete it, or add a modularity premise. It must never be assumed.
186. **Canon:1840 `partition_pentagonal_recurrence_all_n`: SOUND as a lemma. UNSOUND as a "partition" result.**
    - It is `fpsMul_inv_right` (line 693, hypothesis f 0 = 1) specialised to baseEtaFPS. That is the defining property of the computed inverse.
    - It becomes Euler's partition recurrence only through two facts: Euler's pentagonal theorem (proved only for n < 20 by `pentagonal_product_matches_baseEta_20`) and 1/prod(1-q^n) = sum p(n) q^n.
    - Both facts are true but Tier B here, so the "partition" reading is Tier B. The auditor's scope note on Canon:1826 is upheld: above n = 20, every Domain-2 "partition" statement is about the inverse of the pentagonal series. See item 90.
187. **NormNumVerified.lean:10 docstring: UNSOUND.**
    - "`by rfl` only checks type identity" is false. `rfl` checks definitional equality, and the kernel checks it just as it checks `norm_num`. For closed rational terms both establish the same fact.
    - "Tier A+" is not in the A/B/C/X schema. The content is Tier A rational arithmetic about a local `EtaQuotient` structure. No modular or Ramanujan property is involved.
    - The `leading_power` sign is correct: C1, item 82.
188. **Ono67 header (line 12): the docstring is UNSOUND (it says "two items" but three are stated). The mathematics is SOUND.**
    - The three statements are (a) Abel sum 1/(1+r)^2 → 1/4, (c) zeta(-1) = -1/12 and (d) zeta(-3) = 1/120 (items 162-164).
    - The filter 𝓝[<] 1 keeps r in (-1, 1) eventually, where the series converges absolutely, so the `tsum` is not a junk value.
    - The reading question is settled by items 107 and 162-164 (Berndt I, Ch. 6).
189. **Ono70 (1) `ono70_item1_smooth23_count`: SOUND. The o(log n) reading is correct.**
    - (1/2) log(2n) log(3n)/(log 2 log 3) is the triangle area plus the half-boundary term for #{(p,q) ≥ 0 : p log 2 + q log 3 < log n}.
    - Hardy and Littlewood (1922, lattice points of a right-angled triangle) proved that the error is o(log n), because log 2/log 3 is irrational.
    - Exact counts give count - formula = -0.077, -0.30, -0.87, -0.43, +0.41 at n = 1e6, 1e12, 1e30, 1e60, 1e100. The error stays O(1) over this range, and (c-F)/log n = 0.0018 at 1e100. This is consistent with the claim and resolves the doubt raised in item 175.
    - The junk values at n = 0 and 1 (log = 0) do not affect `Tendsto atTop`.
    - R4: add a Hardy-Littlewood 1922 bib entry.
190. **Ono70 (2)(a) `ono70_item2a_density`: SOUND. The squarefree reading is confirmed.**
    - The density of {μ = -1} is (6/pi^2 - 0)/2 = 3/pi^2, because sum_{n≤N} μ(n) = o(N) (equivalent to PNT).
    - The other reading, odd ω(n) with n not required squarefree, has density 1/2, not 3/pi^2. Values (b) and (c) are also correct only under the squarefree reading (item 191). So the reading is determined by the values.
191. **Ono70 (2)(b), (2)(c) and the conditional reductions: SOUND.**
    - Check: (ζ(2)/ζ(4) - 1/ζ(2))/2 = (15/pi^2 - 6/pi^2)/2 = 9/(2pi^2). Also ζ(4)/ζ(8) = (pi^4/90)/(pi^8/9450) = 105/pi^4 and 1/ζ(4) = 90/pi^4, so (105 - 90)/(2pi^4) = 15/(2pi^4).
    - The pointwise lemma 1_{μ=-1} = (μ^2 - μ)/2 is correct. ¬Squarefree 0 and μ 0 = 0 make the n = 0 term consistent.
    - Both hypotheses are true, absolutely convergent Dirichlet values, and both are used.
    - Next step: discharge them from Mathlib's L-series results for μ and μ^2 (ζ(s)/ζ(2s)). Until then the result is Tier C, a conditional with true hypotheses.
192. **Ono70 (3) `ono70_item3_divisor_sum`: SOUND as a true statement (Dirichlet 1849, hyperbola method). Whether it is the faithful reading is NEEDS_HUMAN.**
    - The stated O(sqrt n) form is a theorem.
    - Ramanujan's "+ (1/2) d(n)" suggests he claimed a sharper error term than O(sqrt n). With an O(sqrt n) error the (1/2)d(n) term is meaningless, since d(n) = o(n^ε).
    - The transcription does not settle which error exponent was claimed. A human must check the scan or the Berndt/Hardy commentary.
    - The candidate must be recorded as "a weaker true reading", not as Ramanujan's claim.
193. **Ono70 (4) `ono70_item4_two_squares`: SOUND.**
    - This is the Landau-Ramanujan theorem (Landau 1908). K = 0.7642236535... lies in (0.764, 0.765).
    - Counting with a, b ∈ ℕ (zero allowed) is the standard B(N). The junk values at N = 0 and 1 do not matter for the limit.
    - R4: add a Landau 1908 bib entry.
194. **Ono75 (7) `ono75_item7_nearest_integer_literal`: the encoding is faithful, and the Prop is FALSE. Never promote it.**
    - Independent exact recomputation: the coefficients 1, 2, 4, 8, 14, 24, 40, 64, 100, 154, 232 are the overpartitions p̄(n) (OEIS A015128), and 1/phi(-q) = (-q;q)/(q;q).
    - p̄(20) = 7336 against RHS 7336.5161, and p̄(19) = 5400 against 5400.1142. There are 143 mismatches in 1..200, the first at n = 20. The difference reaches -1570.9 at n = 200.
    - The RHS is exactly the k = 1 term of Zuckerman's exact series p̄(n) = (1/2pi) sum_{k odd} sqrt k A_k(n) d/dn(sinh(pi sqrt n/k)/sqrt n). Check: (1/2pi) d/dn(sinh(pi sqrt n)/sqrt n) = (cosh(pi sqrt n) - sinh(pi sqrt n)/(pi sqrt n))/(4n).
    - The k = 3 term grows like e^{pi sqrt n/3}, so no nearest-integer statement can hold for large n.
    - Mathematically correct reading: p̄(n)/RHS → 1, or more sharply p̄(n) = RHS + O(e^{pi sqrt n/3}/sqrt n) (Zuckerman 1939, Tier B; add a bib entry).
    - Whether to prove the negation as a negative control (it needs a certified enclosure of cosh(pi sqrt 20)) is an engineering choice and is not a soundness question.
195. **Ono75 (5) `ono75_item5_near_identity`: SOUND.**
    - Encoding check: the Lean index k ↦ (k+1)^{k-1}/(1001+k)^{k+1} gives 1/1001, 1/1002^2, 3/1003^3, ..., which is correct. `zpow` at k = 0 gives 1^{-1} = 1.
    - The terms are about e^{-1000}/k^2, so the series is absolutely summable and `tsum` is not a junk value.
    - Independent check at 480 digits (direct sum to k = 20000 plus mpmath `sumem` tail): deficit = 1.01249403491e-440. That agrees with the first pass to 9 digits.
    - |deficit - 1.0125e-440| = 0.60e-445 ≤ 5e-445, so the Prop is numerically true with margin.
    - "Nearly" read as five significant figures is the natural reading of "1.0125 × 10^-440 nearly".
    - Not certified (R5). Promotion needs a rigorous enclosure.
196. **Ono76 (6) `ono76_item6_rogers_ramanujan_pi`: SOUND. The alternating sign pattern is confirmed.**
    - This is the Rogers-Ramanujan continued fraction at q = -e^{-pi}, with numerators q^k = (-1)^k e^{-k pi}, exactly as encoded.
    - It is Ramanujan's first-letter value. Depth 60 agrees to 2e-41 at 40 digits.
    - The all-plus pattern converges to 0.958650181596, not to the target 1.04507771616. So the target value fixes the sign pattern even where the scan is illegible.
197. **Ono76 (5) and (1): SOUND.**
    - (5) agrees exactly at 40 digits at depth 60. It is R(e^{-2pi}), Ramanujan's first-letter value.
    - (1) agrees to 1.4e-10 at x = 2, 3.0e-12 at x = 7/3 and 3e-17 at x = 5, all at depth 40000. The error decreases with depth, as expected for slow convergence. This is the classical continued fraction for (Γ((x+1)/4)/Γ((x+3)/4))^2 (Berndt II, Ch. 12).
    - The truncation recursion `ono76CF` matches the docstring.
    - Range: the classical result holds for x > 0, so the hypothesis is adequate.
    - R4: add Berndt II.
198. **Physics/SpectralGap.lean:27 `BPSSpectralGapHypothesis`: well-posed. The label is UNSOUND (item 146 is confirmed).**
    - It is a predicate on one `sys`, not a claim about all systems. It is satisfiable (E_1 = E_0 + 1) and refutable (E_1 = E_0), so it is not inconsistent.
    - `gap_pos_of_bps` is `sub_pos.mpr` applied to the hypothesis. That is "Conditional Tier A" only in the empty sense.
    - The hypothesis ties `isBPS` (weight 1/2) to an arbitrary pair of spectrum functions, so it has no physical content.
199. **HoloAlg/Act2_Dictionary.lean:19 `DualScaleProjectionAnsatz`: UNSOUND (R3, a `Prop := True` in disguise).**
    - Conjunct 1 holds by definition of `DualScaleFunctor`. Conjunct 2 is `mul_nonneg` applied to the structure field `is_physical`.
    - The ansatz is provable for every objG and κ with no hypothesis, and `act2_projection_consistency` proves it.
    - A "Tier C ansatz" must be able to fail. Delete it, or make it an assumption about something the definitions do not already fix.
200. **Physics/MasterDualScale.lean:25 `hc_nonneg`: the observation is SOUND. The hypotheses are not jointly unsatisfiable.**
    - The repository's showcase BPS witnesses, nb1 (cEff -25/72) and nb3 (-119/330), violate `0 ≤ cEff`, so the theorem cannot be applied to them.
    - Other weight-1/2 quotients satisfy it, so the theorem is not vacuous. Example: [(1,-2),(2,3)] has weight (−2+3)/2 = 1/2 and c_eff(0) = -(−2 + 3/2) = 1/2.
    - Under C3, the correct growth condition is max over cusps of c_eff > 0, not cusp 0. The label stays UNSOUND (item 145).
201. **NS/HypothesisU.lean:19 `vorticity_l2_bound_of_hypothesisU`: the deduction is SOUND. The "Tier A" label is UNSOUND.**
    - The division by 11672/10000 is valid.
    - The hypothesis `HypothesisUOn` contains the unsourced R5 constants of item 124, and the integrals in it can be junk values (items 121 and 182). A conditional built on it is Tier C at most.
202. **Geometry/PicardFuchs.lean:34 against Notebook1 "K3": UNSOUND (cross-file contradiction is confirmed).**
    - With weight 1/2 and cEff = -25/72 < 0, the classifier returns `Singular`.
    - Under C3, the sign of cusp-0 c_eff is the wrong discriminant in any case.
    - The K3 label in Notebook1 has no formal support (items 97 and 99). Remove it.
203. **Notebook1.lean:4 "mock modular shadow eta^3": UNSOUND.**
    - A finite eta-quotient is a (weakly holomorphic) modular form with a multiplier system. Its shadow is 0, so η^3 cannot be its shadow.
    - η^3 is the shadow of mock modular objects such as Mathieu-moonshine H(τ) or the Appell-Lerch sums. None of these appears in the file.
204. **HoloAlg/ArnoldHydrodynamics.lean:32 negative "enstrophy ratio": UNSOUND as an enstrophy.**
    - Enstrophy is ≥ 0, but c/12 with c = -823/2310 is negative. So the quantity is not an enstrophy ratio under any sign convention.
    - The arithmetic -823/27720 is correct.
    - The docstring's "(prefactor pi)" does not appear in the definition.
    - See also item 117.
205. **HoloAlg/Basic.lean:41 `partition_function_id`: UNSOUND as a formalization (a string placeholder).**
    - It must not be cited as Z(τ).
    - The c_eff sign is correct (C2). The ground_energy sign is inverted under C1 (item 86).
206. **Geometry/TDuality.lean:31: SOUND. The scope warning is upheld.**
    - R ↦ α'/R is an involution on the radius, and R + α'/R is invariant. Both statements are correct and not vacuous.
    - With a radius-only `StringVacuum` the statement is complete, because the radius is the only data field.
    - "T-duality" there means the radius map only. No momentum-winding exchange is modelled. Label it "radius involution (Tier A)".
207. **Horizon2Core:1990 `cuspOrderNum`/`cuspOrderDen`: the formula is SOUND under d | N and c | N.**
    - Write N = c·m. Then gcd(c^2, N) = c·gcd(c, m) = c·gcd(c, N/c). Substituting shows that sum (N/d) gcd(d,c)^2 r_d / (24 gcd(c^2,N)) equals Ligozat's (N/24) sum gcd(c,d)^2 r_d / (gcd(c,N/c) c d).
    - Without d | N, the `Nat` division N/d truncates and the identity fails.
    - Add both divisibility guards. This is the same action as items 104 and 129.
208. **Horizon2Core:1300 Glaisher: SOUND as a power-series identity (all d, all n). The combinatorial reading is not formalized.**
    - prod (1-q^{dn})/(1-q^n) = 1/prod_{d∤n}(1-q^n) is the correct generating-function form of Glaisher's theorem.
    - Translating it to "partitions with no part repeated d or more times" needs the standard generating-function lemmas, which are Tier B and not proved. Docstrings must say "generating-function form".
209. **Horizon2Core:2287 NC11: SOUND as a negative control, with its scope narrowed.**
    - c_eff(0) < 0 is the correct sign under C2. It refutes "c_eff(0) > 0".
    - It does not refute positive growth of the form, because the dominant cusp can be positive. Examples: 109/330 at cusp 3 here, and 81859/6930 for deep_burn (item 150).
    - Reword "legacy sign-inverted positive claims" to "claims that cusp-0 c_eff is positive".
210. **QSeries/Basic.lean:57 and MockTheta.lean:306: the concern is SOUND.**
    - No lemma links `mul`, `inv` or `pow` to Mathlib `PowerSeries`.
    - Every `decide` coefficient theorem is Tier A only for "the executable truncation outputs these integers". Agreement with mock theta or other analytic series is Tier B, by OEIS or literature comparison.
    - The natural first link is a lemma `coeff (mul f g) n = ∑ ...`.
211. **K3Lock/Basic.lean:147 and dualscale/AGENTS.md M4.2 "S12 certified Tier B": UNSOUND claim. The residue question is NEEDS_HUMAN (item 94).**
    - Nothing in Lean or the bib supports Tier B for S12. The only S12 facts proved are u_5 = 819005, Apéry's recurrence for n ≤ 5, and arithmetic against the unsourced 54000.
    - The AGENTS.md row should revert to "provisional Tier C". The provenance of 54000 still needs a human.

### Cross-reference: auditor items that were already adjudicated (verdict unchanged unless noted)

| Auditor item | Earlier verdict |
|---|---|
| BPSEntropy:63, :27 | 74, 75 UNSOUND |
| Rademacher:42/48 | 76, 77 (SOUND hypothesis; corollary has no content; the p(n) link is Tier B via item 90) |
| SaddlePoint:58 | 78 SOUND (OPEN; dominant-cusp caveat) |
| CFM/Basic:57, :74, :84; AllN:2538 | 81, 79, 80, 88 |
| NormNumVerified:37; CampaignV2:36; Math/EtaQuotient:49; QSeries/EtaQuotient:79; SusyBreaking:48 | C1, items 82, 86, 160. The certified E0 values 5/8, 425/6 and -1/12 inherit the inverted sign |
| CampaignV2:856, :850, :832; AllN:2085 | 83, 84, 85, 89 |
| AllN:2543; SpectralGap:92, :81, :45 | 93, 156, 158 (NEEDS_HUMAN), 157 |
| AllN:2571 / S12 | 94 NEEDS_HUMAN |
| AllN:2600 typos | 95. typo04 and typo14 are NEEDS_HUMAN. typo14 differs at q^0 (2 vs 1), which suggests an encoding error rather than an OCR typo, but that cannot be settled without the scan |
| PicardFuchs:43, :22 | 96, 97 (order 3 for K3) |
| Notebook1:62, :53; Notebook3:49 | 98, 99, 100 |
| Canon:1954, :2968; Horizon2Core:2339 | 101, 102, 106 |
| Act1:19, :21; Act3:32 | 111, 112, 113 |
| F1Falsification:27, :31 | 115, 116 |
| ArnoldHydrodynamics:9 | 117 |
| Functors:59, :35 | 126, 127 |
| NewmanModular:48 | 128, with 151's correction: a square product is needed only for trivial character |
| Operators:34; VOA:29; Math/EtaQuotient:6 | 130, 131, 134 |
| NS/AubinLions:140, :95, :104, :41 | 119, 121, 139, 124. See item 182 for :118 |
| K3Lock:110 | 132 |
| DyadicShell:67, :59, :30 | 135, 136, 137 |
| HypothesisU:45 | 138 |
| Phase:24; Physics/AubinLions:41; Enstrophy:25; CFMVortex:28 | 140, 141, 142/144, 143 |
| HolographicDemonstration:42, :38, :22 | 152. The exponential envelope at :22 is the correct leading exponent; the polynomial prefactor is omitted, which is acceptable for an upper envelope only |
| PhaseTransition:26 | 153 |
| ContinuedFraction:117 | 147, 148 (Tier L is NEEDS_HUMAN) |
| QSeries/EtaQuotient:68, :106 | 150 SOUND, 149 |
| ModularTransform:34 | 161 |
| evo_gate:16 | 154 |
| SusyBreaking:89, :96 | 159; :96 is UNSOUND for the interpretive labels, while the arithmetic k = -183/2, E0 = 425/6 and c_eff(0) = -823/2310 is SOUND |
| Ono74:35 | 184 |
| Ono70 (2b), (2c) | 191 |

### Summary of this pass

- **Verdicts overturned:**
  - 166 becomes UNSOUND: the Bauer series is not `Summable`, so the Prop reads 0 = 2/pi.
  - 92 becomes UNSOUND: the Sturm conditional is circular.
- **Reasoning corrected:** 120. Under Mathlib junk integrals the Aubin-Lions principle is trivially true, not false. Both readings leave the theorem empty.
- **Gaps resolved:**
  - The Ono71 2e-5 gap was a quadrature artifact; the closed form agrees to 20 digits.
  - The Ono70 (1) o(log n) reading is correct (Hardy-Littlewood 1922).
  - The Ono70 (2) squarefree reading is forced by the values.
  - The Ono76 (6) alternating sign pattern is forced by the value.
- **Confirmed false:** Ono75 (7), literal reading. The RHS is the first Zuckerman term.
- **Still NEEDS_HUMAN:** Ono70 (3) (which error exponent was claimed), S12 54000 (items 94 and 211), typo04 and typo14, Tier L (148), the eigenvalue certificates (158), and soundness of the Bool modularity proxy (181).
- **R4 additions needed:** Hardy-Littlewood 1922, Landau 1908, Zuckerman 1939, Sturm 1987, Dirichlet 1849 (or a textbook, for example Apostol Thm 3.3), and Berndt Notebooks I, II and III.

## Resolutions by proof (2026-11-29, after the second pass)

These items are now settled by Lean proofs, not by review. Each proof uses only
`[propext, Classical.choice, Quot.sound]` (`#print axioms`), with no hypotheses.

- **Ono67 (a), (c), (d)** (`ramanujan67_*_proof`): PROVED for the stated formal
  readings (Abel sum; zeta(-1), zeta(-3)). Open interpretive question only:
  whether these regularizations are Ramanujan's meaning.
- **Ono70 (2)(b), (2)(c)** (`ono70_item2b_sum_sq_proof`, `ono70_item2c_sum_fourth_proof`):
  PROVED unconditionally under the squarefree reading (item 190). The Dirichlet
  hypotheses of the conditional theorems are discharged by Euler products in the
  same file.
- **Ono75 (7)** (items 171, 194): the literal nearest-integer reading is REFUTED by
  `ono75_item7_nearest_integer_literal_false` (failure at n = 36: coefficient 504886,
  expression < 504885.5). The asymptotic meaning is still a T2 question.
- **Ono73 (3)** (item 180): statement repaired to a partial-sum limit. Not proved;
  status returns to OPEN candidate (no longer false as encoded).
- **Ono67 header "two items"** (item 188): fixed; the header now lists three proved items.

## Library R3 cleanup (2026-11-29)

- **#74 `bps_micro_macro_match_conditional`**: REMOVED (circular; `saddlePointEntropy`
  and `macroscopicEntropy` are the same expression). Explanatory note left in
  `Asymptotics/BPSEntropy.lean`.
- **#110 `act2_projection_consistency`**: REMOVED (reflexive conjunct plus one
  `mul_nonneg`). The ansatz holds by the definition of `DualScaleFunctor`.
- **#111 `act1_tdual_asymptotics`**: REMOVED (definitional unfolding plus structure fields).
- **#113 `act3_macroscopic_enstrophy_bound`**: KEPT, RELABELED as a one-step
  corollary of `h_al` with no tier weight (still referenced by
  `tools/workflows/ramanujan_horizon2_workflow.py`).
- **#119 `aubin_lions_subsequence_of_hypothesisU`** and its forwarder
  `compactness_step_is_open`: REMOVED (equivalent to the hypothesis
  `AubinLionsCompactnessPrinciple`).
- **#86 `groundStateShift`**: values UNCHANGED, documentation CORRECTED. The value is
  -(sum d r_d)/24, which is minus the leading q-exponent, so it equals -E_0 under C1.
  This sign is used the same way in Lean, in Python (`ground_state_shift =
  -leading_q_power`) and in the certificates. The defect was the name "E_0" only.
  The docstrings in all five Lean definitions, in the generator
  `src/lean/kernel_prover.py` and in the Python comments now say -E_0. The
  generated `*_E0` theorem names are kept for ledger stability, and their meaning
  is documented. Flipping the sign repository-wide (code, certificates, book)
  remains a human decision.

## Image re-read of the letters, 2026-11-29 (manuscript loop, round 1)

The eight letter photographs were compared again with the transcriptions, glyph by glyph, by AI
agents, and every changed reading was tested numerically (mpmath, 40 digits) or exactly. Details
are in the section "Image re-read (2026-11-29)" of each `transcriptions/ramanujan-ono-*.md`.
No human has confirmed these readings. Numerical agreement supports a reading; it proves nothing.
This section supersedes the earlier rows of this file where they say "illegible" or "uncertain
glyphs" for the items listed here. Rows about mathematical adjudication stay as they are.

Readings resolved (legible on the image, numerically consistent, ready for Lean candidates):

| Page | Item | Earlier reading -> image reading | Evidence |
|---|---|---|---|
| 67 | (b) | "1 - 1^1 + 1^2 - ..." -> 1 - 1! + 2! - 3! + &c = .596... | Borel sum e·E1(1) = 0.59634736...; the summation method must be stated before a candidate is written |
| 67 | (e) | extent of the finite sum -> "to n terms" means k = 0..n-1 | residual below 1.2e-41 at n = 1..5, 7 |
| 69 | remainder | P(x), e^{3 pi x} -> rho(x), e^{2 pi x} | rho(e^{2 pi k}) = -7.43, -57.25, -951.42 for k = 1, 2, 3 |
| 70/71 | III (2)-(4) | these items are on image 71, not 70 (text not moved) | (2)(b) 9/(2 pi^2) and (2)(c) 15/(2 pi^4) agree to 40 digits; the list is the first 17 n with mu(n) = -1 |
| 71 | IV (1) | "6 or b" -> the letter b | true for every b tested, so the choice rests on the glyph alone |
| 73 | (2) | (1/2)^4, Gamma(3/4)^2 in the numerator -> (1/4)^4, 2 sqrt 2/(sqrt pi Gamma(3/4)^2) | agrees to 5e-41 |
| 73 | (5), (9) | denominators 17, 27, 37 -> 1^7, 2^7, 3^7 | agree with 19 pi^7/56700 and pi^7/23040 |
| 73 | (10) | (pi/k)^3 -> (n/k)^3 | checked at n = 1, 2, 3 |
| 74 | (3) | unread -> factorial signs: sum (-1)^k x^{2k} (3k)!/(k!(2k)!)^3 = {sum x^k/(k!)^3}{sum (-x)^k/(k!)^3} | exact coefficients through x^40 |
| 74 | (6), (7) | [?] removed | agree to 40 digits |
| 75 | (2) | x^k/k!, k+8, 9/21 -> x^x/x!, x+k, k between 8/45 and 2/21 | k(x) decreasing inside (2/21, 8/45) for x = 1..1000 |
| 75 | (3) | (x/4)^5 -> (x/1!)^5, (x^2/2!)^5, ... | theta(x) is about 0.024/x |
| 75 | (4) | leading coefficient 3 -> 2 | residual 9e-13 at x = 0.5; queue item 1 and review row 72 are closed as a first-pass misreading |
| 75 | (6) | reconstruction -> 2a + 1/(a + 2/(2a + 3/(a + 4/(2a + &c)))) | agrees to 4e-62 |
| 76 | (2) | k^2 - m^2 -> alternating 1^2 - n^2, 2^2 - m^2, ... | residual 3e-40 |
| 76 | (4) | (5/x)/(1+...), 1 - 3u -> v = x^{1/5}/(1 + x/(1 + ...)), 1 - 2u + 4u^2 - 3u^3 + u^4 | residual 2e-52; item 178 is closed |
| 76 | (6) | sign pattern -> alternating signs are in the ink | residual 5e-51; NEEDS_HUMAN lifted for the sign question (item 196, review row 73) |

Legible, and numerically FALSE as written (do not formalize the literal text as true; T2 to decide
whether each is a slip in the letter, ideally against the published edition):

| Page | Item | What the ink says | What the numbers say |
|---|---|---|---|
| 70/71 | III (3) | divisor sum with the (1/2) d(n) term, as an equality | residual 0.35, 1.5, 7.8, 68 at n = 1, 1e2, 1e4, 1e6: an approximation, not an equality |
| 73 | (7) | sinh in all three denominators | differs by 2.3e-10; with cosh((2k+1) pi) - cosh(pi) it agrees to 40 digits |
| 73 | (8) | (pi/8) coth^2(5 pi/2) - 4689/11890 | equal in magnitude to 40 digits, opposite in sign |
| 75 | (7) | nearest integer | first numerical failure at n = 20; refuted in Lean with the witness n = 36 |

Lean, page 75 (`Candidates/RamanujanOno75.lean`): candidates `ono75_item2_theta_bounds`,
`ono75_item3_fifth_power_series`, `ono75_item4_lambert_square_three_terms` (weaker than the letter:
three terms only), `ono75_item6_erf_continued_fraction` are OPEN. Proved: the cases x = 1, 2, 3 of
item (2) and elementary bounds on the continued-fraction truncations. A proved special case does
not prove a candidate.

New work items: candidates for 73 (2), (4), (5), (9); 74 (1), (2), (3), (6), (7); 76 (2), (3), (4),
each with the convergence hypotheses that the letter leaves unstated.
