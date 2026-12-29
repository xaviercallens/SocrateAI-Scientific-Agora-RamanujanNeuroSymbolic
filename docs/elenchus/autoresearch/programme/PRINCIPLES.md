# Five principles and three rules of method, made precise

Written by an AI agent on 2026-12-27. No human review. **No claim of novelty.** (A model of another family read
this document on 2026-12-28, before publication; see the end of the revision paragraphs below.)

Revised later the same day by the same agent, after four of the ten open statements of the first version (O2, O5,
O6, O10) were proved in Lean, in six new files. The paragraph on standings, the summary table, sections 3 and 4,
the rule E3, the tables at the end and "How to check" were revised for that; nothing else was changed. Where a
standing reads "A (revision)", the statement was accepted by the Lean kernel on one machine and had been read by
nobody but its producer when this paragraph was written (later readings: see the next paragraph).

Revised again on 2026-12-28 by an AI agent (Claude), at the owner's request, after O6b (revised) was proved in Lean,
after the root shells of the 23 rootful Niemeier lattices were shown in Lean to be spherical 3-designs and not
4-designs, and after a review of the open hypotheses against the literature (H84 and H85 are known). On 2026-12-27 a model of another
family (agy, Gemini) read the Lean work on E₈ and H45, verdict "accept with notes"
([../verification/thread_e8_h45/](../verification/thread_e8_h45/)). The passages changed are marked
"(2026-12-28)". Before publication the same family read this document with the journal, version 1.2
([../verification/journal_v12/](../verification/journal_v12/)); the findings on this document were corrected, marked
"(2026-12-28 note)" where a table row was completed rather than rewritten.

**How this document is organised.** One section per principle (1 to 5), each in the same four parts: the precise
form; the instances, with their standing and where they stand; what is wrong as written or has no statement; what is
open. Then the three rules of method (E1 to E3), the overview table of the pasted text corrected, and three tables of
statements: open now; closed by the revision of 2026-12-27; settled by the research journal and on 2026-12-28.

The owner pasted a text written by another AI system (author not stated) and asked for it to be structured. The text
says that what it calls a new mathematics adds no axioms: it reads objects that are usually studied apart
(Ramanujan's q-series, modular forms, Euclidean lattices, additive number theory, quantum systems) with one grammar
(descent to minimal invariants, hidden involutions, obstructions to finiteness) and one discipline of mechanised proof.
It states five mathematical principles and three epistemic ones. The same principles closed the specification reviewed
in [../../intuition/REVIEW_4.md](../../intuition/REVIEW_4.md), section 4.

This document does four things for each principle:

1. writes it as a precise statement or schema, where one can be written;
2. lists its instances in this repository, each with its standing and the file where it stands;
3. says what in the text is wrong as written, and what has no statement attached;
4. lists what is open, which feeds [PROGRAMME.md](PROGRAMME.md).

**What comes out.** Made precise, each principle is a classical fact, an elementary lemma or a reading. None is a new
theory. What this repository adds is narrower: the instances are checked (Lean kernel, exact or certified
computation), the failures are kept with what replaced them ([../CORRECTIONS.md](../CORRECTIONS.md)), and the open
parts are written as statements. The clearest instance of the first principle, the formula behind H87 and H88, has a
classical transformation as its main term (section 1.2).

**Standing.** A = proved in Lean, B = certified or exact computation, L = literature (read, or classical and
cited), C = conjecture, X = uncontrolled exploration, R = no statement attached (vocabulary), W = wrong as written (a
corrected form is given). The new Lean statements of this document are in
[Principles.lean](../../../../dualscale/lean/DualScale/Elenchus/Autoresearch/Principles.lean): 14 restatements of
theorems proved elsewhere (the kernel checks that the statement quoted is the one proved) and 16 new short theorems,
among them four mutants proved false. The statements of the revision are in six other files of that folder:
`SymmetricInvolution.lean`, `CatalanInvolution.lean`, `OddDetermination.lean` and `OddDeterminationChecks.lean`
(section 3), `OddDescent.lean` and `A2Design.lean` (section 4). Below, their names carry the file name in front.
What was run on them is in [../open_items/README.md](../open_items/README.md) and
[../open_items/RESULTS.md](../open_items/RESULTS.md).

## Summary

| Principle | Precise form | A (Lean) | B (computation) | L | Open | W or R |
|---|---|---|---|---|---|---|
| 1. Descent to the minimal level | (a) three conjugates with zero trace give a recurrence with no middle term; (b) `τ ↦ -1/τ` acts on a vector of q-series by an involutive matrix | H62 for every k on q-expansions; `e2_of_products`; I08 and I09 matrices; the constants of P1 are the second row of the I09 matrix | H87, H88 | M₂(SL₂(ℤ)) = 0; Zwegers, Proposition 4.13 | correction term of P1 | "e₂ = 0 because M₂ = 0" (W: two steps); "isogeny projected to level 1" (R) |
| 2. Threshold and saturation | (a) sign of `24h − 65520/691`; (b) a subset carrying the whole positive mass is everything; (c) where the zeros of a charged lattice sum are | threshold, its analytic shadow at s = 9, a real zero for h ≥ 4; the saturation lemma; 3 mutants | uniqueness (H81), absence for h ≤ 3 (H78), a zero off the line for Z⁶ (H83) | mass formula (H74); classification | mass formula and `AtMost 24` in Lean | "one Euler product aligns its zeros" (W); "dyadic crystal 4A₂" (R) |
| 3. Involution and ideal of anomalies | the law ⟺ an involution; even coefficients determined by odd ones; ideal generated by d₃, d₅, … | both directions; the affine branch; degrees 2 to 8; the ideal with its cofactors to degree 8; every involution linearised by `u − φ(u)`; since the revision: every degree, with integer polynomials, when 2 is not a zero divisor; the odd coefficients are free; the Catalan involution; (2026-12-28 note) the Genocchi coefficient for every n ≥ 2 (O3) | the tower to degree 18; Genocchi coefficients to n = 9 | dependence over a field (Schreiber) | a closed formula for the polynomials | Möbius gauge (W: exact for the affine branch only); "resurgent Ward identity", "FZZT brane" (R) |
| 4. Inert prime and breaking of scale | squares of norms are 0, 1, 9 mod 16 for odd c; descent for at most 7 terms; breaks at 8 | residues for every odd c; the c = 2 mutant; descent for every odd c (c = 1 in the first version, every odd c since the revision) and its failure for c = 2; its failure at 8; 137; three families; 79 needs exactly 19 for c ≥ 11; since the revision, the moments of degree 1 to 4 of the roots of A₂ᵏ; version 1.1, the roots of A₂ᵏ as spherical designs; since 2026-12-28, the roots of E₈ are a 7-design and not an 8-design, the root shell of each rootful Niemeier lattice is a 3-design and not a 4-design | no other exception up to 10⁹ | g(4) = 19; 2 inert for d ≡ 3 mod 8; the criterion for spherical designs | the seven-squares hypothesis | "Kempner bound" (W: attribution); "A₂¹² ↪ Λ₂₄" (W); "same mechanism explains glue vectors" (R) |
| 5. Analytic part plus finite certificate | a statement = one explicit hypothesis + a finite check | the reduction of H76; the analytic bounds and sign checks of H71 | the sieve to 10⁹; H84, H85 on (0, 1) | Poisson summation for the hexagonal lattice; H84 and H85 themselves (2026-12-28: Faulhuber, Shafkulovska, Zlotnikov 2023; Faulhuber, Petersen 2026, a preprint) | an explicit M₇ | "reduced to a finite threshold" (W: the threshold is the open part) |
| E1. Kernel against analytic interfaces | algebra in Lean, analysis as explicit hypotheses | no `sorry` outside comments, no custom axiom, no `native_decide`, in either Lean package | Python certificates | | | "Arb / Veridials" (W: not used) |
| E2. Failures turned into boundaries | a refuted statement is kept with its counterexample and its replacement | the controls listed in section E2 | 23 rows of CORRECTIONS (19 for rounds 1 to 8) | | | "every constant is shown necessary" (W) |
| E3. Producer ≠ verifier, mutants | a check must reject nearby false statements, and its hypotheses must be satisfiable | 4 new mutants proved false in `Principles.lean`, 6 older ones; instances showing the hypotheses are satisfiable; since the revision, the text's own example mutant proved false with the Catalan involution, and the other changed statements listed under E3 | controls of every experiment | | (2026-12-28) the journal, which reports rounds 6 to 8 and the six files of the revision, was read by a model of another family in versions 0.1 to 1.2, but its reports do not say that each Lean file was read line by line; `leanchecker --fresh` | "solid only if 100 % of mutants die" (W as a criterion) |

## 1. Descent to the minimal level

The text: an object of higher level (Γ₀(2) in H62, the cubic characters of the A₂ torus in I08, the modulus of degree 9
in H65) projects its algebraic skeleton on the ring generated by Q = E₄ and R = E₆, under a small finite group
(S₃ ≅ SL₂(ℤ)/Γ(2), or S: τ ↦ −1/τ); empty spaces of modular forms force zeros.

### 1.1 Three conjugates with zero trace

**Precise form.** Let f₁, f₂, f₃ be elements of a commutative ring and Xᵢ = −fⱼfₖ. Then
e₂(X) = (f₁f₂f₃)(f₁ + f₂ + f₃). So if the trace f₁ + f₂ + f₃ vanishes, e₂(X) = 0, and the power sums
Gₖ = X₁ᵏ + X₂ᵏ + X₃ᵏ satisfy G_{k+3} = e₁(X) G_{k+2} + e₃(X) Gₖ, with no term in G_{k+1}.

For Ramanujan's level-2 quantities the fᵢ are three weight-2 forms permuted by S₃ ≅ SL₂(ℤ)/Γ(2); their trace is a
weight-2 form of level 1, hence zero since M₂(SL₂(ℤ)) = 0 (classical; equivalently, the three 2-division values of ℘
have sum zero). Then e₁(X) = 3Q and e₃(X) = −4R², and the recurrence is G_{k+3} = 3Q G_{k+2} − 4R² Gₖ.

| Instance | Standing | Where |
|---|---|---|
| e₂(−bc, −ac, −ab) = abc(a + b + c), any commutative ring | A (new) | `e2_of_products` |
| Newton's recurrence with e₂ = 0, every k | A (new) | `newton_of_e2_zero` |
| the level-2 trace is zero for the parametrisation, and e₂ = (f₁f₂f₃)·trace | A | `level_two_trace_zero`, `level_two_e2_from_trace`; `ThreeTierChecks.lean` |
| G_{k+3} = 3Q G_{k+2} − (2R)² Gₖ for the parametrised quantities | A | `level_two_recurrence` (= `G_rec`) |
| H62 on q-expansions, every k and n, with E₄, E₆ as power series | A | `dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean`: `trace_identity`, `G_succ`, `h62_i`, `h62_ii`, control `neg_ctrl_i` |
| M₂(SL₂(ℤ)) = 0 as the reason | L | classical; used by no Lean proof here |

**Wrong as written.** "La trace en poids 2 s'annule (e₂ = 0)" merges two quantities. The weight-2 trace is e₁(f),
which vanishes. e₂(X) has weight 8, and M₈(SL₂(ℤ)) is not zero (it contains E₄²); e₂(X) vanishes because it equals
e₃(f)·e₁(f). In the q-expansion proof of `LevelTwoTrace.lean` the vanishing comes from the cubic
E₆X³ − 3E₄X² + 4 = 0, which has no linear term (`roots_vieta`).

### 1.2 The involution τ ↦ −1/τ on a vector of q-series

**Precise form.** Under τ ↦ −1/τ a vector of q-series is sent to a constant matrix times itself, plus, for mock theta
functions, a correction given by a Mordell integral. The matrix squares to the identity (up to a sign or a scalar).

| Instance | Standing | Where |
|---|---|---|
| I09: the matrix (2/√5)·[[−sin π/5, sin 2π/5], [sin 2π/5, sin π/5]] squares to 1 | A | `lee_yang_involution` (= `leeYangS_mul_self`) |
| P1: the main term of the formula for ψ₁(e^(−t)) is the transformation of the fifth-order functions | L (read) | Zwegers' thesis, Proposition 4.13; [PROGRAMME.md](PROGRAMME.md), P1 |
| the two constants of that main term, √(2/(5 − √5)) and √(2/(5 − √5))·(√5 − 1)/2, are the second row of the I09 matrix | A (new) | `mordell_main_term_row` |
| the tail of H87 and H88: M(t) − ψ₁(e^(−t)) = c₀ + c₁t + … + c₇t⁷ + r(t) with \|r(t)\| ≤ 2\|c₈\|t⁸, where Σ c_k t^k = e^(11t/60) Σ g_k (t/60)^k / k! and Σ g_k y^(2k)/(2k)! = cosh(3y)/(2cosh(10y) − 1) = cosh(3y)cosh(5y)/cosh(15y) | B at the eight points t = 1/(10·2^j), j = 6, …, 13 (H88); the kernel identity and c₀, …, c₈ in Lean | `results/H88.json`; `H88Checks.lean` |
| P1: ψ₁(e^(−t)) = M(t)[φ₀(−p²) + ((√5 − 1)/2) p^(−4/5) φ₁(−p²)] − e^(11t/60) J(t), with p = e^(−π²/t) and J the integral of e^(−x²) against that kernel, an integral of Mordell's type | X (8 points, largest difference 9.1·10⁻¹²⁵) | [PROGRAMME.md](PROGRAMME.md), P1; [explore_mordell5_output.txt](explore_mordell5_output.txt) |
| I08: M = [[1, 2], [1, −1]] has M² = 3 and multiplies \|a\|² + 2\|c\|² by 3, so M/√3 is an involution preserving that form | A | `cubic_matrix`; the factor 1/3 of the candidate is a killed mutant, `cubic_matrix_third_mutant` |
| I08: a(q) = a(q³) + 2c(q³), b(q) = a(q³) − c(q³) for the cubic theta functions | L | classical (the Borweins); checked by the exact filters, [../../intuition/FILTERS_RUN.md](../../intuition/FILTERS_RUN.md) |
| H65: the two identities of page 52 (degree 9) in every field of characteristic 0; the ink's 4^(1/3) is false | A | `H65.lean`, `ink_reading_ne` |
| S₃ ≅ SL₂(ℤ)/Γ(2) | L | classical |

So in this repository the principle has one instance that is not elementary: the formula of P1. Its main term is
classical (read in Zwegers' thesis). Its correction term is very probably classical too, but it was not compared
with Watson (1937) or Gordon and McIntosh (2003), which were not read. What the repository adds is the
identification, after the fact, of the constants of that main term with a row of a matrix already proved
involutive.

**No statement attached (R).** "Isogénies de degré 9 projetées au niveau 1" (H65 is a modular equation of degree 9;
nothing about isogenies is stated or proved here). "Caractères cubiques du tore A₂" as a structure (I08 proves the
matrix facts only).

**Classical, not formalised.** Every shell of an even unimodular lattice of rank 24 is a spherical 2-design because
S₁₄(SL₂(ℤ)) = 0 (and a 3-design by symmetry); this is a step of Venkov's proof of the classification
(Venkov 1978, not opened here). (2026-12-28) For the shell of norm 2 of the 23 rootful Niemeier lattices the
conclusion is now in Lean by another route, without modular forms: the root sum is 2h times the form because all
components have one Coxeter number h, so the unit roots are a 3-design, and not a 4-design
(lean-niemeier `RootDesignSpherical.lean`, `niemeier_isSphericalDesign_iff`; see section 4). The analytic step,
for every shell, is still not formalised.

## 2. A rational threshold, and closure by a total mass

### 2.1 The threshold h* = 2730/691

**Precise form.** The theta series of a Niemeier lattice with Coxeter number h is E₁₂ + (24h − 65520/691)Δ, and
24h − 65520/691 = 24(691h − 2730)/691 is positive exactly when h ≥ 4. Its zeta function is
(65520/691) ζ(s)ζ(s − 11) + (24h − 65520/691) L(Δ, s).

| Instance | Standing | Where |
|---|---|---|
| 24(691h − 2730)/691 > 0 ⟺ h ≥ 4; 3 < 2730/691 < 4 | A | `threshold` (= `cusp_coefficient_pos_iff`), `threshold_between`; `ThreeTierChecks2.lean` |
| the threshold is neither 3 nor 5 | A (new, 2 mutants) | `threshold_three_mutant`, `threshold_five_mutant` |
| the sign of the zeta function at s = 9 is that of 24h − 65520/691 | A | lean-niemeier `RealZeros.lean`: `zExt_nine_pos`, `zExt_nine_neg` |
| a real zero in (9, 12) for each of the 21 lattices with h ≥ 4, in (9, 10), (10, 11) or (11, 12) according to h | A | `niemeier_real_zero`, `niemeier_real_zero_interval` |
| exactly one real zero in (9, 12) for each of the 16 distinct Coxeter numbers h ≥ 4 | B | H81 |
| no real zero in (0, 12) for the Leech lattice, A₁²⁴, A₂¹² (h = 0, 2, 3) | B | H78 |

**Why 2730/691: the threshold is the Siegel mean (added 2026-12-29).** h* = 2730/691 = −1/B₁₂.
Weight each Niemeier lattice by 1/|Aut N| (Conway–Sloane table, with |G₂(A₇²D₅²)| = 4 as in H74). Then three exact
identities hold (`check_691_siegel.py`; standing L + exact computation, not in Lean):
- Σ 1/|Aut N| is exactly the Minkowski–Siegel mass (|B₁₂|/24)·Π_{j≤11}|B₂ⱼ|/(4j);
- the weighted mean of h is exactly 2730/691;
- the weighted mean of the cusp coefficient 24h − 65520/691 is exactly 0.

This is Siegel–Weil: the weighted mean of Θ_N is E₁₂, which has no Δ term. So "h ≥ 4", "positive Δ
coefficient" and "a real zero in (9, 12)" all mean "more roots than the genus average 65520/691 ≈ 94.8". A₃⁸ (h = 4)
is the lattice nearest the mean and carries 42.6 % of the mass. H74 recorded "mean of h = 2730/691" without this
link.

Consequences:
- **What 691 forces.** Because 65520/691 is not an integer, the genus cannot have a single root count: it must
  have lattices on both sides of the threshold (Leech, A₁²⁴, A₂¹² below; 21 above). In ranks 8 and 16 the same
  mean is 240 and 480.
- **Physics reading (classical).** Θ_N/Δ = J + 24(h + 1), and 24(h + 1) is the dimension of the weight-one space
  (massless gauge bosons) of the lattice CFT. Its Siegel mean is 24 + 65520/691 = 24(1 + h*). The script checks
  this for E₈³ (744) and Leech (24).

**A "hard and soft" reading (the owner's intuition, 2026-12-29; an interpretation).** In
Θ_N = E₁₂ + (24h − 65520/691)Δ:
- E₁₂ is the soft genus average, the same for every lattice;
- the Δ term is the hard deviation that comes from the roots.

The Siegel identity above says that hard and soft balance exactly on average. On the triangular lattice, a hard gas
(hard hexagons) and a soft one (the Gaussian on A₂) meet only at the critical limit (H167, `discard`).

The text says "unicité d'un zéro réel sur (9, 12) pour les 21 réseaux h ≥ 4". That is H81: certified, not in Lean.
21 lattices share 16 distinct Coxeter numbers; H77 was refuted for saying 19.

### 2.2 Closure by saturation

**Precise form.** If a finite set carries positive weights and a subset already carries the whole sum, the subset is
the whole set. With the weights 1/|Aut N| and the Minkowski–Siegel mass, this is the last step of a proof that a list
of lattices is complete.

| Instance | Standing | Where |
|---|---|---|
| the lemma on finite sets | A | `saturation` (= `eq_of_weights_saturated`) |
| without positive weights it fails | A (new, mutant) | `saturation_without_positivity_mutant` |
| Σ 1/\|Aut N\| over the 24 Niemeier lattices equals the mass | L | H74 (`known`) |
| the 24 classes and their automorphism groups; completeness of the list | not in Lean | lean-niemeier `Complete.lean` states `AtMost 24` as a hypothesis, not discharged |

The lemma carries none of the content. The text's description of the logic is right; the content (the mass formula
and the groups) is classical and not formalised here.

### 2.3 Where the zeros of a charged lattice sum lie

**Precise form.** With φ(L) = sup Re ρ − d/2 over the zeros ρ of the (charged) Epstein zeta function of a lattice of
rank d ([../../intuition/CANDIDATES.md](../../intuition/CANDIDATES.md)): when that function is one elementary factor
whose zeros lie on Re s = d/2, times L-functions whose zeros lie to the left of d/2, φ = 0, with no Riemann hypothesis.
When it is a sum of two such products, nothing keeps the zeros on Re s = d/2.

| Instance | Standing | Where |
|---|---|---|
| I02: −3(1 − 3^(1−s)) ζ(s) L(s, χ₋₃); zeros of the factor on Re s = 1 = d/2, those of ζL in 0 < Re s < 1, so φ = 0 | L (classical zero-free line) for the conclusion; the decomposition is classed "one product" by the exact filters | candidate I02; [../../intuition/FILTERS_RUN.md](../../intuition/FILTERS_RUN.md) |
| I03: Z⁶ with alternating charges, a sum of two products; one zero with Re s > 3 | B, given Jacobi's six-square formula (L, stated as a `Prop` in `IntuitionOpen.lean`) | H83 |

**Wrong as written.** "Un unique produit eulérien aligne ses zéros sur la droite critique": as a general statement it
is the Riemann hypothesis for that function. What holds for I01 and I02 is weaker and unconditional: the zeros of
largest real part are those of an elementary factor and lie on Re s = d/2, which is the edge of the strip of ζ and L,
not their critical line. **No statement attached (R):** "frustration par interférence minimale", "cristal dyadique 4A₂".

## 3. The involution of H61 and the ideal of anomalies

Notation of this repository: D(u) = 1 + d₁u + d₂u² + … in S⟦x⟧⟦u⟧ and φ(u) = −u/D(u). The text writes
D = 1 − Σ yₖuᵏ, so yₖ = −dₖ.

**Precise form.** (a) D(u)·D(φ(u)) = 1 if and only if φ ∘ φ = id. (b) The coefficient of u^(2m) in the law is
2d₂ₘ plus a polynomial in d₁, …, d₂ₘ₋₁. So when 2 is not a zero divisor the law fixes every even coefficient from the
odd ones, and there are polynomials E₂ₘ with integer coefficients such that d₂ₘ = E₂ₘ(d₁, d₃, …, d₂ₘ₋₁). (c) The
affine D = 1 + d₁u satisfies the law for every d₁, so E₂ₘ(d₁, 0, …, 0) = 0: E₂ₘ lies in the ideal generated by d₃,
d₅, …, and none of its monomials is a pure power of d₁. (d) The odd coefficients are free: over every commutative
ring, every sequence d₁, d₃, d₅, … is the sequence of odd coefficients of a solution of the law.

The first version of this document said "rational coefficients" in (b), had no (d), and left integrality as a
conjecture (O2). Integrality follows from (d). For every power series A there is exactly one series
D = 1 + u·A(−u²/D), and it satisfies the law, because v = −u/D then solves u + v + uv·A(uv) = 0, a relation that is
symmetric in u and v. Changing the coefficient aₘ of A changes D first in degree 2m + 1, by (−1)ᵐ times the change.
So over ℤ[x₀, x₁, …] the series A can be chosen one coefficient at a time, with no division, so that the odd
coefficients of D are x₀, x₁, …; the even coefficients of that universal solution are the polynomials, and by (b)
every solution over a ring where 2 is not a zero divisor is its image. In Lean the polynomial for d₂ₙ is `E n`, in
the variables x₀ = d₁, x₁ = d₃, …

| Instance | Standing | Where |
|---|---|---|
| (a), both directions, over any commutative ring | A | `law_iff_involution` (= `law_involution`, `involution_law`) |
| the affine branch | A | `affine` (= `affine_branch`) |
| d₂ = 0, d₄ = −d₁d₃, d₆ = −d₃² − 2d₁d₅ + d₁³d₃, d₈ = −3d₃d₅ − 3d₁d₇ + 6d₁²d₃² + 5d₁³d₅ − 3d₁⁵d₃ | A | `coeff_tower`; for Ramanujan's series, `rogersRamanujan_coeff_tower` |
| (c) to degree 8, with the cofactors of d₃, d₅, d₇ | A (new) | `anomaly_ideal` |
| the tower to degree 18, integral, no pure power of d₁ | B (exact) | [involution_tower_output.txt](involution_tower_output.txt) |
| (b) in every degree: two solutions with the same d₁, d₃, …, d₂ₙ₋₁ have the same d₂ₙ, when 2 is not a zero divisor | A (revision); over a field of characteristic 0 also in Schreiber 2024 (L) | `OddDetermination.even_coeff_determined`, `eq_of_odd_coeffs` |
| the hypothesis on 2 is needed: over ℤ/4 the series 1 and 1 + 2u² both satisfy the law | A (revision, control) | `OddDeterminationChecks.two_torsion_counterexample` |
| (d): for every A, one D = 1 + u·A(−u²/D), which satisfies the law; a change of A in degree m changes D first in degree 2m + 1, by (−1)ᵐ times the change; every sequence of odd coefficients occurs, over every commutative ring | A (revision) | `SymmetricInvolution.family`, `family_unique`; `OddDetermination.perturb`, `exists_law_with_odd_coeffs` |
| integrality in every degree: polynomials Eₙ in ℤ[x₀, …, xₙ₋₁] with d₂ₙ = Eₙ(d₁, d₃, …, d₂ₙ₋₁) for every solution over every commutative ring where 2 is not a zero divisor; no other family of polynomials does this; E₁, …, E₄ are the polynomials of `coeff_tower` | A (revision) | `OddDeterminationChecks.O2`, `E_mem_supported`, `E_unique`, `E_low`; `OddDetermination.even_coeff_eq_eval₂` |
| (c) in every degree: for n ≥ 1, Eₙ is in the ideal generated by x₁, x₂, … and has no monomial that is a pure power of x₀, so d₂ₙ is in the ideal generated by d₃, d₅, …; the ideal generated by x₂, x₃, … is too small (E₂ = −x₀x₁) | A (revision) | `OddDetermination.E_mem_span`, `even_coeff_mem_span`; `OddDeterminationChecks.E_coeff_pure_power`, `E_two_not_mem_span_two` |
| both, for Ramanujan's series: a D with coefficients in ℤ⟦x⟧ and constant coefficient 1 that solves the equation of H61 | A (revision) | `OddDeterminationChecks.rogersRamanujan_even_coeffs` |
| a solution with d₃ = d₅ = … = 0 is affine, when 2 is not a zero divisor | A (revision) | `OddDeterminationChecks.affine_of_odd_coeffs_zero` |
| the coefficient of d₁^(2n−3)d₃ in d₂ₙ is the Genocchi number G₂ₙ₋₂ | B for n ≤ 9; a written proof for every n, read by nobody; (2026-12-28 note) since version 1.0 of the journal, A for every n ≥ 2 (`GenocchiCoefficient.genocchi_coeff`, O3 below) | P2b; the round-8 article |
| every formal involution is linearised by u − φ(u): (u − φ) ∘ φ = −(u − φ) | A (new) | `involution_linearised`, `law_linearised` |
| a solution that is not affine: with C = 1 + t·C² the series of the Catalan numbers, v = −u·C(u³) solves the symmetric relation u + v + u²v² = 0, so it is an involution, and D = 1/C(u³) = 1 − u³ − u⁶ − 2u⁹ − 5u¹² − … satisfies the law, with d₁ = d₂ = d₄ = d₅ = 0, d₃ = d₆ = −1, d₉ = −2, d₁₂ = −5 | A (revision), over every commutative ring; in the first version B (exact, modulo u³⁰) | `CatalanInvolution.cat_eq`, `catalan_relation`, `catalan_involution`, `Dcat_mul_cat3`, `catalan_law`, `catUnit_law`, `catalan_coeffs`; [catalan_involution.py](catalan_involution.py), [catalan_involution_output.txt](catalan_involution_output.txt) |

Not proved: a closed formula for the polynomials Eₙ (the Genocchi statement of the table is one family of their
coefficients), and any comparison of them with Schreiber 2024.

**Wrong as written.** "La jauge de Möbius 1/z = 1/u − y₁/2 linéarise l'involution". For the affine branch,
1/φ(u) = −1/u + y₁, so 1/z(φ(u)) = −1/z(u): exact. For a general D,
1/z(φ(u)) + 1/z(u) = y₂u + y₃u² + … = y₃u² + …, which is not zero unless D is affine. The change of variable that
linearises every involution tangent to −id is z = (u − φ(u))/2 (classical averaging; the identity is in Lean above).

**No statement attached (R).** "Identité de Ward résurgente", "brane sonde FZZT", "étalon anti-ULP", "la tour paire de
Ramanujan (p. 57)" as a unification. H61 is the law for the formal zero of the Rogers–Ramanujan function (Lean,
`H61Full.lean`); its link with the Euler expansion of that zero is not proved.

## 4. An inert prime, a descent, and where it breaks

**Precise form.** (a) For odd c, the square of a value of x² + xy + cy² is 0, 1 or 9 modulo 16 (for c = (d + 1)/4 with
d ≡ 3 mod 8 this reflects that 2 is inert in ℚ(√−d)). (b) A sum of at most 7 such squares that is divisible by 16 has
all its terms divisible by 16, so the count for 16n equals the count for n. (c) With 8 terms the descent can fail,
since 7·1 + 9 ≡ 0 mod 16.

| Instance | Standing | Where |
|---|---|---|
| (a) for every odd c | A | `inert_residues` (= `norm_sq_mod_sixteen`) |
| c = 2 (discriminant −7, where 2 splits) gives the residue 4 | A (killed mutant) | `even_c_mutant` (= `even_c_control`) |
| (b) for c = 1 (Loeschian numbers), and for 16ʲn | A | `descent` (= `sixteen_mul_iff`), `pow_sixteen_mul_iff` |
| (c): the descent fails for 8 terms, at n = 137 | A (new, mutant) | `descent_eight_mutant` |
| 137 needs 9 squares of Loeschian numbers; 16·137 = 2192 = 43² + 13² + 9² + 9² + 3² + 1 + 1 + 1 is a sum of 8 and not of 7 | A | `scar_137`, `eight_2192`, `family_137` |
| the numbers of the three families 16ʲm (m ≡ 8 mod 16), 16ʲ·121, 16ʲ·137 are not sums of 7 | A | `family_mod_sixteen`, `family_121`, `family_137` |
| no other number needs 8 or more, n ≤ 10⁹ | B (exact sieve, Rust) | [../../../../dualscale/rust/elenchus_checks/README.md](../../../../dualscale/rust/elenchus_checks/README.md) |
| c ≥ 11: 79 is a sum of 19 such squares and of no fewer | A (new) | `seventy_nine_exactly` |
| c ≥ 11: every n is a sum of at most 19 (every fourth power is the square of a value, a² = a² + a·0 + c·0) | L | g(4) = 19 |
| (b) for every odd c, and for 16ʲn; its first half (all the terms are divisible by 16) already when the sum is divisible by 8 | A (revision) | `OddDescent.terms_divisible`, `descent_odd_c`, `descent_odd_c_pow` |
| (b) fails for c = 2: 496 = 16·31 is a sum of 4 squares of values of x² + xy + 2y², and 31 is not | A (revision, mutant) | `OddDescent.four_496`, `not_four_31`, `even_c_mutant` |

So for every c ≥ 11, in particular c = 11, 17, 41 (discriminants −43, −67, −163), the least k such that every n
is a sum of k squares of values of x² + xy + cy² is exactly 19, given the theorem g(4) = 19.

**Wrong as written.** "La borne de Kempner g(4) = 19": the theorem g(4) = 19 is attributed to Balasubramanian,
Deshouillers and Dress (1986; numerical part in Deshouillers and Dress 1993). Kempner's name goes with another
statement, that infinitely many numbers (16ⁿ·31) need 16 fourth powers. "A₂¹² ↪ Λ₂₄": Λ₂₄ usually denotes the Leech
lattice, which has no vector of norm 2 and contains no A₂ at its own scale. What is true and classical: the Niemeier
lattice with root system A₂¹² is A₂¹² plus glue vectors (ternary Golay code), and E₈ contains A₂⁴ with glue.

**A precise form of the glue-vector remark.** When k ≥ 2, the roots of the orthogonal sum A₂ᵏ form a spherical
3-design (a 2-design whose odd moments vanish, since the set is symmetric) but not a 4-design: the six roots of one A₂
are the vertices of a regular hexagon, so Σ (x·α)⁴ over all the roots is a multiple of Σᵢ |xᵢ|⁴ (xᵢ the projections
on the k planes), not of |x|⁴. The 240 roots of E₈, a lattice that contains A₂⁴ with index 9 (the glue), form a
7-design (classical; since 2026-12-28 in Lean, below). Degrees 2 and 4 for A₂² and A₂⁴, and 2, 4, 6 for E₈, were
first checked here in floating point.

Since the revision the moments of the roots of A₂ᵏ are in Lean, exactly and over any commutative ring
(`A2Design.lean`). The definition of a spherical design is too since version 1.1 of the research journal
(`SphericalDesign.lean`, `A2SphericalDesign.lean`, open item O6b). (2026-12-28) The statement on E₈ is too
(`SphericalDesignSeven.lean`, `E8SphericalDesign.lean`), and so is the root shell of every rootful Niemeier lattice
(lean-niemeier `RootDesign.lean`, `RootDesignSpherical.lean`).

| Instance | Standing | Where |
|---|---|---|
| for x in the span of the 6k roots: Σ (x·α) = Σ (x·α)³ = 0, Σ (x·α)² = 6\|x\|², Σ (x·α)⁴ = 9 Σᵢ \|xᵢ\|⁴ | A (revision) | `A2Design.moment_one`, `moment_three`, `moment_two`, `moment_four` |
| for k = 1, Σ (x·α)⁴ = 9\|x\|⁴ | A (revision, control) | `A2Design.moment_four_rank_one` |
| for k ≥ 2 no constant C gives Σ (x·α)⁴ = C\|x\|⁴ on the span, over a ring where 72 ≠ 0; and two vectors of the span with the same norm have different fourth moments, over a ring where 216 ≠ 0 (in the proof \|x\|² = 8 for both, and the moments are 360 and 576) | A (revision) | `A2Design.not_four_design`, `moment_four_not_radial` |
| a finite set X = −X on a sphere of ℝᵈ, of vectors of norm \|α\|², is a 3-design exactly when Σ (x·α)² = (\|X\|·\|α\|²/d)·\|x\|² for every x, and a 5-design exactly when moreover Σ (x·α)⁴ = (3\|X\|·\|α\|⁴/(d(d + 2)))·\|x\|⁴ | L; for unit vectors also A (version 1.1 of the journal: `SphericalDesign.isSphericalDesign_three_iff_of_symmetric`, `isSphericalDesign_five_iff_of_symmetric`) | Venkov 2001, théorème 3.2, as quoted by Nossek 2013 (Theorem 2.2, with the constants of its Lemma 3.1); the definition goes back to Delsarte, Goethals and Seidel 1977. Bibliography keys `Venkov2001`, `Nossek2013`, `DelsarteGoethalsSeidel1977`; only Nossek 2013 was read |
| for k ≥ 1 the roots of A₂ᵏ are a 3-design, and for k ≥ 2 not a 4-design | A (version 1.1 of the journal: `A2SphericalDesign.isSphericalDesign_three_unitRoots`, `not_isSphericalDesign_four_unitRoots`, `unitRoots_three_not_four`); before it, the rows above and two steps written and not formalised | 3-design: the criterion with d = 2k, \|X\| = 6k, \|α\|² = 2 asks for the constant 6, which is `moment_two`. Not a 4-design: for a 4-design the average of (x·α)⁴ over X equals its average over the sphere, which depends on \|x\| only, and `moment_four_not_radial` contradicts that |
| (2026-12-28) a finite non-empty set X = −X of unit vectors of ℝᵈ is a 7-design exactly when, for every a, Σ (x·a)² = (\|X\|/d)·\|a\|², Σ (x·a)⁴ = (3\|X\|/(d(d + 2)))·\|a\|⁴ and Σ (x·a)⁶ = (15\|X\|/(d(d + 2)(d + 4)))·\|a\|⁶ | A | `SphericalDesign.isSphericalDesign_seven_iff_of_symmetric` (`SphericalDesignSeven.lean`); the constants of the sphere are computed without an integral |
| (2026-12-28) the 240 roots of E₈, divided by √2, are a 7-design and not an 8-design; they are a t-design exactly when t ≤ 7. In doubled coordinates (v = 2x), the 240 vectors generate the lattice of E₈, and eight of them have Gram matrix 4 times the Cartan matrix of E₈ (determinant 4⁸); halving the coordinates, which gives the Cartan matrix and determinant 1, is a reading in words, not a statement of the file | A | `E8SphericalDesign.isSphericalDesign_unitRoots_iff`, `unitRoots_seven_not_eight`, `latticeE8_eq_closure_rootsDoubled`, `gram_simpleRoots`, `det_gram_simpleRoots`. Formalised before elsewhere (google-deepmind/formal-papers-2022, cslib-frontier), with other definitions: an independent formalisation |
| (2026-12-28) for each of the 23 rootful Niemeier lattices, the unit roots are a t-design exactly when t ≤ 3; the root sum is a multiple of the form exactly when all components have one Coxeter number | A | lean-niemeier `RootDesignSpherical.niemeier_isSphericalDesign_iff`, `RootDesign.rootSum_sumRootLattice_iff`; `tau_to_root_design` states the chain from τ mod 691 in one theorem (a conjunction, not a derivation) |

That the inertia of 2 "explains" any of this is a reading with no statement (R), as are "gaz bosonique
biharmonique z = 4 sur T²_ω", "raie sombre E = 137" and "cicatrice infrarouge".

## 5. An analytic part reduced to one hypothesis and a finite check

**Precise form.** A global statement is proved from one explicit hypothesis, which carries the analysis, and a finite
check.

| Instance | Standing | Where |
|---|---|---|
| H76: if every M > M₇ outside the classes 0, 8 mod 16 is a sum of 7 squares of Loeschian numbers, and the n ≤ max(M₇ + 1, 2192) other than 137 are sums of 8, then every n ≠ 137 is a sum of 8 | A | `reduction` (= `eight_suffice_of_seven_eventually`) |
| the seven-squares hypothesis for 137 < n ≤ 10⁹ | B (Rust, exact) | `OUTPUT.jsonl` of the crate |
| H71: a real zero in a unit interval for each h ≥ 4, from bounds proved in Lean (ζ(k) for integers k ≥ 3; L(Δ, s) from Hecke's bound on τ(n)) and the signs at 9, 10, 11 and near the pole at 12 | A | lean-niemeier `RealZeros.lean`, `RealZeroIntervals.lean` |
| H84, H85: two inequalities on all of (0, 1), the tails p → 0 and p → 1 controlled by Poisson summation, the middle by intervals | B, given the Poisson formula for the hexagonal lattice (L; taken as known by the certificate, not stated in Lean; the inequalities themselves are `Prop`s in `IntuitionOpen.lean`); (2026-12-28) L: both are in the literature, H84 by Faulhuber, Shafkulovska and Zlotnikov (arXiv:2306.16266, Theorem 1.1); H85 in its weak form from the universal optimality of the hexagonal lattice, on which Faulhuber and Petersen (arXiv:2611.06278, a preprint) build; its strict form for every p rests on a statement of that preprint whose proof was not read. The computation is an independent check, not a new result | H84, H85; `../open_hypotheses_review/` |

**Wrong as written.** "Réduit la conjecture … à un seuil fini M₇": the existence of an explicit M₇ is the open part.
The sieve shows the hypothesis for 137 < n ≤ 10⁹ and says nothing beyond. No analytic argument is proposed here.

## The three rules of method

**E1. Kernel against analytic interfaces.** What the repository does: algebra, combinatorics and arithmetic in Lean;
analytic inputs as explicit hypotheses (`reduction`, `AtMost 24`, the `Prop`s of `IntuitionOpen.lean`). Every Lean
file of `dualscale/lean` is audited for custom axioms (`dualscale/ci/audit_lean.py`). The audit also reports 22 "open
targets (sorry)": each of them is a header comment saying that the file has no `sorry`. A search with the comments
removed finds no `sorry`, `admit` or `native_decide` in either Lean package. **Wrong as
written:** "déchargée par Arb / Veridials". No such tool was used. The
certificates are Python programs with rational and interval arithmetic; the Rust re-computation has an exact part
and floating or multiprecision parts without error bounds.

**E2. Failures kept as boundaries.** What the repository does: [../REGISTER.md](../REGISTER.md) (88 hypotheses when this was written; 143 on 2026-12-28) and
[../CORRECTIONS.md](../CORRECTIONS.md) (19 rows then, 8 replaced by a new statement; 23 on 2026-12-28). The text's examples, checked:

| Example | What is true |
|---|---|
| H64 refuted at 137 gave H76 | yes (CORRECTIONS) |
| H63 refuted at M = 5 | yes: L₁(q, 5) = Φ₅Φ₆, cofactor 1; replaced by H75 for 6 ≤ M ≤ 24 (B). "Le dernier palier avant l'émergence des zéros de H61" has no statement (R) |
| the factor c/(3η²) of I08 | killed in Lean (`cubic_matrix_third_mutant`) |
| ℚ(√−7), c = 2 | killed in Lean (`even_c_mutant`) |

**Wrong as written:** "prouvant que chaque constante et hypothèse du théorème positif est nécessaire". Each control shows
that one change makes the statement false. Nothing shows that every hypothesis is needed.

**E3. Producer and verifier apart; mutants.** What exists: a second model family read the round-5 material
(`verification/round5/`); nobody read rounds 6 to 8, nor the six files of the revision, when this was written (since
then: the readings of the journal, versions 0.1 to 1.2, and of the Lean work of 27 December). The workflow
`lean-autoresearch` builds the modules named in its variable `MODULES`, the index `Principles.lean` and the six
files of the revision among them, compares the axioms of their theorems and lemmas with committed ledgers
(`ROUND5_AXIOMS.txt`, `ROUND8_AXIOMS.txt` and, for the six files, `OPEN_ITEMS_AXIOMS.txt`; eight ledgers on
2026-12-28, listed under "Settled on 2026-12-28") and replays the modules
with `leanchecker`, without `--fresh` (Mathlib is not replayed); `leanchecker --fresh` has never been run. The six
files entered the workflow with the commit that added them; before that commit they were built and replayed on
one machine only. Every experiment carries controls that must fail, and all do.

In Lean, "killing a mutant" should mean proving the changed statement false. That a proof script fails on a changed
statement shows little: for a sound checker it is automatic when the change is false, and it can happen when the change
is true. The other half of the test is that the hypotheses can be met, otherwise every mutant would follow from them.
What the repository has:

- mutants proved false: the four new ones of `Principles.lean` (`threshold_three_mutant`, `threshold_five_mutant`,
  `saturation_without_positivity_mutant`, `descent_eight_mutant`) and six older ones (`neg_ctrl_i`, `even_c_control`,
  `cubicMThird_not_preserves_one_two`, `g_recurrence_control`, `ink_reading_ne`, `neg_ctrl_card_coxeterNumber`);
  since the revision also `CatalanInvolution.d6_mutant` and `d6_mutant_direct` (the text's own example, below),
  `OddDescent.even_c_mutant` (the descent for c = 2), `OddDeterminationChecks.two_torsion_counterexample` (the even
  coefficients determined without the hypothesis on 2), `truncation_not_law` (the truncation 1 − u³ as a solution),
  `E_two_not_mem_span_two` (a smaller ideal), `E_zero_not_mem_span` (the ideal for n = 0) and
  `A2Design.not_four_design` (the identity of k = 1, for k ≥ 2);
- hypotheses met: the law of H61 by the affine branch (`affine`), by Ramanujan's series
  (`rogersRamanujan_coeff_tower`) and, since the revision, by the Catalan series (`CatalanInvolution.catUnit_law`)
  and by a solution with any prescribed odd coefficients (`OddDetermination.exists_law_with_odd_coeffs`);
  `seventy_nine_exactly` has both halves. Not known to be met: the first hypothesis of `reduction` (section 5), so
  that theorem stays conditional.

[../open_items/RESULTS.md](../open_items/RESULTS.md) also lists changed statements on which the unchanged proof
scripts of the six files fail. By the remark above this shows little: only that each proof uses the part that was
changed. Why each changed statement is false is argued there, one by one, with a Lean refutation where the list
above has one.

The text's first example, "drop the term y₃² of y₆", says d₆ = −2d₁d₅ + d₁³d₃ for every D satisfying the law. It is
false: the Catalan involution of section 3 has d₁ = d₅ = 0 and d₆ = −1. In the first version that was an exact
computation modulo u³⁰ (`catalan_involution.py`; its controls, the mutant and the law for the truncation
D = 1 − u³, fail as they must). Since the revision it is in Lean: `CatalanInvolution.d6_mutant` proves the negation
of the changed statement for D in ℤ⟦x⟧⟦u⟧, from `coeff_tower` and the Catalan series; `d6_mutant_direct` proves it
over every non-trivial commutative ring, from the coefficients of that series; and
`OddDeterminationChecks.truncation_not_law` proves that 1 − u³ does not satisfy the law.

**Wrong as a criterion:** "réputé solide seulement si 100 % des mutants meurent". A finite set of killed mutants tests
the test; it proves nothing about the mutants not written.

## The text's overview table, corrected

| Principle | What is proved here | Where it stops |
|---|---|---|
| Descent | e₂(X) = e₃(f)·e₁(f), and the recurrence G_{k+3} = 3Q G_{k+2} − 4R² Gₖ on q-expansions (A); the I08, I09 matrices (A); the P1 constants (A) | the modular reason is cited, not formalised; the correction term of P1 is not compared with its sources |
| Threshold and saturation | sign of 24h − 65520/691 and of the zeta function at 9 (A); a real zero for h ≥ 4 (A); the saturation lemma (A) | uniqueness and absence are certified computations; the mass formula and the classification are not in Lean |
| Involution and ideal | law ⟺ involution (A); degrees 2 to 8 and the ideal to degree 8 (A); linearisation (A); since the revision, every degree with integer polynomials and the ideal, when 2 is not a zero divisor (A), and the Catalan involution (A) | no closed formula for the polynomials; no physics statement (Genocchi in every degree: in Lean since version 1.0 of the journal) |
| Inertia and breaking | residues for every odd c (A); descent for every odd c and its failure at 8 terms (A); 137 and the families (A); 79 needs 19 for c ≥ 11 (A); since the revision, the moments of the roots of A₂ᵏ (A) | the seven-squares hypothesis beyond 10⁹; on glue vectors, since version 1.1 of the journal, the design strengths of A₂ᵏ in Lean (O6b), and since 2026-12-28 those of E₈ and of the root shells of the Niemeier lattices |
| Reduction to a finite check | the reduction of H76 (A); H71's analytic bounds (A) | the hypothesis of the reduction is open |

## Open, as statements

| Id | Statement | Kind of work |
|---|---|---|
| O1 (revised) | The relation without integral that remains once the correction term of P1 is identified with the integral term of the Gordon–McIntosh law: q^(11/60)[ψ₁(q) − q³M(q⁴, q¹⁰)] in terms of φ₀, φ₁ and McIntosh's N at the dual base (see below) | a proof, or a source; read Gordon–McIntosh 2003 and Watson 1937 |
| O4 | An explicit M₇ for the seven-squares hypothesis | analytic number theory; open here (P3a) |
| O7 | Uniqueness of the real zero (H81) and its absence for h ≤ 3 (H78) | Lean, needs monotonicity bounds |
| O8 | The mass formula and `AtMost 24` | out of reach today |
| O9 | Jacobi's six squares; Poisson summation for the hexagonal lattice | Mathlib (P4) |

## Closed by the revision of 2026-12-27

The four statements below were open in the first version; their numbers are kept. They were proved by the agent
that wrote this document, with Lean v4.34.0-rc2 and the Mathlib of the package, and, when this was written, read by nobody else: the runs
are in [../open_items/RESULTS.md](../open_items/RESULTS.md). The proofs were written after a second pasted text
proposed Lean code for the same four statements. That code did not compile as given, except its part on O6;
[../open_items/README.md](../open_items/README.md) says what was taken from it.

| Id | Statement of the first version | What Lean proves | What is left |
|---|---|---|---|
| O2 | The even coefficients of the tower of H61 are integer polynomials in the odd ones, in every degree; hence the ideal of anomalies over ℤ | `OddDeterminationChecks.O2`: polynomials Eₙ in ℤ[x₀, …, xₙ₋₁], in the ideal generated by x₁, x₂, … when n ≥ 1, with d₂ₙ = Eₙ(d₁, d₃, …) for every solution of the law over every commutative ring where 2 is not a zero divisor; `E_low`: E₁ to E₄ are the polynomials of `coeff_tower` | a closed formula for the Eₙ; the Genocchi statement (O3) |
| O5 | The descent of section 4 (b) for every odd c | `OddDescent.descent_odd_c`, with the definition `IsSumOfNormSq` of `Principles.lean` | nothing |
| O6 | The roots of A₂ᵏ, k ≥ 2, are not a 4-design | `A2Design.moment_four`, `not_four_design`, `moment_four_not_radial`: the fourth moment is 9 Σᵢ \|xᵢ\|⁴ and, for k ≥ 2, it is not a function of \|x\| | the definition of a spherical design was not in Lean then: O6b, settled for A₂ᵏ by version 1.1 of the journal (below) |
| O10 | The Catalan involution in Lean: C = 1 + tC² from the recursion of the Catalan numbers; v = −uC(u³) solves u + v + u²v² = 0; w = φ(φ(u)) and u both solve the relation with φ(u), and their difference times the unit 1 + φ(u)²(w + u) is zero, so w = u; then d₃ = −1, and `coeff_tower` kills the mutant | `CatalanInvolution.cat_eq`, `catalan_relation`, `catalan_involution`, `catalan_law`, `catalan_coeffs`, `d6_mutant` | nothing. The involution is proved from the uniqueness of the solution of a symmetric relation (`SymmetricInvolution.SymEq.involution`), not by the argument of the first version |

## Settled or narrowed by version 1 of the research journal (2026-12-27)

| Id | What is done | Where | What is left |
|---|---|---|---|
| O3 | For n ≥ 2 the coefficient of x₀^(2n−3) x₁ in Eₙ (of d₁^(2n−3) d₃ in d₂ₙ) is the Genocchi number G₂ₙ₋₂ = 2(1 − 2^(2n−2)) B₂ₙ₋₂; the generating function 2t/(eᵗ + 1) is proved | `GenocchiCoefficient.genocchi_coeff`, `genocchiSeries_mul`; index `PrinciplesOpenItems.principle3_O3` | a closed formula for the other coefficients of Eₙ |
| O1 | The correction integral of P1 is the integral term of the Gordon–McIntosh law for M(q^r, q) at r = 2/5, α = 10t (law read in McIntosh 2012, Section 4; a written change of variables); both formulas hold in 100-digit interval arithmetic at five new points | [o1_mordell/](o1_mordell/) | the relation without integral (O1 revised, above) |

| O6b | A spherical design is defined in Lean (`SphericalDesign.IsSphericalDesign`: unit vectors, not empty, and every polynomial function of degree ≤ t has the average it has on the unit sphere, for Mathlib's surface measure). For k ≥ 2 the 6k roots of A₂ᵏ, divided by √2, are a 3-design and not a 4-design in the space of dimension 2k they span; for every k and t they are a t-design exactly when k = 1 and t ≤ 5, or k ≥ 2 and t ≤ 3 (version 1.1) | `SphericalDesign.lean`, `A2SphericalDesign.lean` (`unitRoots_three_not_four`, `isSphericalDesign_unitRoots_classification`); index `PrinciplesOpenItems.principle4_O6b`, `principle4_O6b_four_iff`, `principle4_O6b_classification`; checks in [../open_item_o6b/](../open_item_o6b/) | the statement on E₈ (O6b revised): settled on 2026-12-28, below |

## Settled on 2026-12-28

| Id | What is done | Where | What is left |
|---|---|---|---|
| O6b (revised) | The 240 roots of E₈, divided by √2, are a spherical 7-design and not an 8-design, with the definition of `SphericalDesign.lean`; the criterion for strength 7 of a set X = −X is proved on the way. Formalised before in other Lean projects with other definitions; no novelty claim | `SphericalDesignSeven.lean`, `E8SphericalDesign.lean`; ledger `E8_SPHERICAL_DESIGN_AXIOMS.txt` (`dualscale/ci/e8_spherical_design_audit.py`); checks in [../open_item_o6b_e8/](../open_item_o6b_e8/); index `PrinciplesOpenItems.principle4_O6b_E8`, `principle4_O6b_E8_iff` (added 2026-12-28) | — |

The same day, outside the list of open statements: the root shells of the 23 rootful Niemeier lattices
(section 4; [../thread_tau_designs/](../thread_tau_designs/)) and H45 for every m
([../hypothesis_h45/](../hypothesis_h45/)). The axioms of the two new modules of `dualscale/lean` and of
`H45Complete.lean` are in two more ledgers, `E8_SPHERICAL_DESIGN_AXIOMS.txt` and `H45_COMPLETE_AXIOMS.txt`, which
the workflow `lean-autoresearch` checks since that day; those of lean-niemeier in `ROOT_DESIGN_AXIOMS.txt`.

The index `PrinciplesOpenItems.lean` restates O2, O3, O5, O6, O6b, O6b revised (on E₈, since 2026-12-28) and O10; its axioms and those of
`GenocchiCoefficient.lean` are in a fourth ledger, `JOURNAL_V1_AXIOMS.txt` (`dualscale/ci/journal_v1_audit.py`).
The axioms of `SphericalDesign.lean` and `A2SphericalDesign.lean` are in a fifth, `SPHERICAL_DESIGN_AXIOMS.txt`
(`dualscale/ci/spherical_design_audit.py`). The 20 theorems and lemmas of round 9 in `Round9Kernels.lean` are in a sixth,
`ROUND9_KERNELS_AXIOMS.txt`; with the two of 2026-12-28 the workflow checks eight ledgers.

## How to check

```
cd dualscale/lean && lake build DualScale.Elenchus.Autoresearch.Principles && cd ../..
cd dualscale/lean && for m in SymmetricInvolution CatalanInvolution OddDetermination OddDeterminationChecks OddDescent A2Design; do lake build DualScale.Elenchus.Autoresearch.$m || break; done; cd ../..
python3 dualscale/ci/open_items_audit.py --check
python3 dualscale/ci/audit_lean.py --root dualscale/lean/DualScale
python3 docs/elenchus/autoresearch/programme/catalan_involution.py
```

The build prints the axioms of the 30 statements of the index (`propext`, `Classical.choice`, `Quot.sound` at most).
It was compiled on one machine on 2026-12-27 (exit code 0, no warning). The workflow `lean-autoresearch` builds it
and compares the axioms of its 30 statements with `ROUND8_AXIOMS.txt`. The statements of `dualscale/lean-niemeier`
are compiled by the workflow `lean-niemeier`.

The six files of the revision were built with the second command and replayed with `leanchecker` on one machine on
2026-12-27 ([../open_items/RESULTS.md](../open_items/RESULTS.md)). `OpenItemsAudit.lean`, written by
`dualscale/ci/open_items_audit.py`, prints the axioms of every theorem and lemma of the six files, and
`OPEN_ITEMS_AXIOMS.txt` is what Lean printed for it. The commit that adds the files also adds them to the workflow
`lean-autoresearch`; it has since run on GitHub's hosted runners (see `../paper_principles/ci_run.json`).
