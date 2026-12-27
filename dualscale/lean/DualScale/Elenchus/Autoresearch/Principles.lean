/-
# The five principles: an index checked by the kernel

Companion of `docs/elenchus/autoresearch/programme/PRINCIPLES.md`. That document takes a pasted text on
"five mathematical principles" and says, for each principle, which precise statements stand behind it and
what their standing is. This file collects, one section per principle, the statements of that document that
are proved in this Lake package.

* A theorem whose proof is one existing theorem is a **restatement**: the kernel checks that the statement
  written here is the one proved elsewhere.
* A theorem marked **New** was written for this index.
* A theorem whose name ends in `_mutant` proves that a changed statement is **false**: the change is a mutant
  of a proved statement, and the mutant is killed in the kernel.

Statements proved in the other Lake package (`dualscale/lean-niemeier`: the level-2 trace identities of H62
on q-expansions, the real zeros of H71) are cited in the document, not restated here: one package does not
import the other.

No unfinished proof, no `axiom`, no `native_decide`. Nothing here is a novelty claim; most of it is elementary.
-/
import DualScale.Elenchus.Autoresearch.H61Coefficients
import DualScale.Elenchus.Autoresearch.ThreeTierChecks
import DualScale.Elenchus.Autoresearch.ThreeTierChecks2
import DualScale.Elenchus.Autoresearch.IntuitionChecks

namespace DualScale.Elenchus.Autoresearch.Principles

open DualScale.Elenchus.Autoresearch

/-! ## Principle 1. Three conjugates whose trace vanishes

The text says that a term of the recurrence of H62 disappears "because `dim M₂(SL₂(ℤ)) = 0`". The precise
form: for three quantities `f₁, f₂, f₃` and their products `Xᵢ = -fⱼ fₖ`, the second symmetric function of
the `Xᵢ` is `(f₁ f₂ f₃)(f₁ + f₂ + f₃)`. So it vanishes when the trace `f₁ + f₂ + f₃` vanishes, and then
Newton's recurrence for the power sums of the `Xᵢ` has no term in `p_{k+1}`. For Ramanujan's level-2
quantities the trace is a weight-2 form of level 1, which is zero; here that vanishing is an identity of the
parametrisation, and no modular form occurs in the statements. -/

section One

variable {K : Type*} [CommRing K]

/-- **New.** `e₂(-bc, -ac, -ab) = abc (a + b + c)`. -/
theorem e2_of_products (a b c : K) :
    (-(b * c)) * (-(a * c)) + (-(a * c)) * (-(a * b)) + (-(a * b)) * (-(b * c)) =
      a * b * c * (a + b + c) := by
  ring

/-- **New.** Newton's recurrence for three elements with `e₂ = 0`: the term in `p_{k+1}` is absent. -/
theorem newton_of_e2_zero (a b c : K) (h : a * b + b * c + c * a = 0) (k : ℕ) :
    a ^ (k + 3) + b ^ (k + 3) + c ^ (k + 3) =
      (a + b + c) * (a ^ (k + 2) + b ^ (k + 2) + c ^ (k + 2)) + a * b * c * (a ^ k + b ^ k + c ^ k) := by
  linear_combination (-(a ^ (k + 1) + b ^ (k + 1) + c ^ (k + 1))) * h

/-- **New.** At level 2, `e₂` of the three products is the product of the `f` times their trace. -/
theorem level_two_e2_from_trace (z2 x : K) :
    ThreeTierChecks.XInf z2 x * ThreeTierChecks.XZero z2 x +
        ThreeTierChecks.XZero z2 x * ThreeTierChecks.XOne z2 x +
        ThreeTierChecks.XOne z2 x * ThreeTierChecks.XInf z2 x =
      ThreeTierChecks.fInf z2 x * ThreeTierChecks.fZero z2 x * ThreeTierChecks.fOne z2 x *
        (ThreeTierChecks.fInf z2 x + ThreeTierChecks.fZero z2 x + ThreeTierChecks.fOne z2 x) := by
  simp only [ThreeTierChecks.XInf, ThreeTierChecks.XZero, ThreeTierChecks.XOne]
  ring

/-- The trace vanishes for the parametrisation (restatement). -/
theorem level_two_trace_zero (z2 x : K) :
    ThreeTierChecks.fInf z2 x + ThreeTierChecks.fZero z2 x + ThreeTierChecks.fOne z2 x = 0 :=
  ThreeTierChecks.f_sum_zero z2 x

/-- The recurrence of H62 for the parametrised quantities, every `k` (restatement). -/
theorem level_two_recurrence (z2 x : K) (k : ℕ) :
    ThreeTierChecks.G z2 x (k + 3) =
      3 * ThreeTierChecks.Qp z2 x * ThreeTierChecks.G z2 x (k + 2) -
        ThreeTierChecks.twoRp z2 x ^ 2 * ThreeTierChecks.G z2 x k :=
  ThreeTierChecks.G_rec z2 x k

end One

section OneMatrices

open Real

/-- I08 (restatement): `M² = 3` and `M` multiplies the form `|a|² + 2|c|²` by 3; so `M / √3` is an
involution that preserves that form. -/
theorem cubic_matrix :
    IntuitionChecks.cubicM * IntuitionChecks.cubicM = 3 • (1 : Matrix (Fin 2) (Fin 2) ℚ) ∧
      IntuitionChecks.cubicM.transpose * Matrix.diagonal ![1, 2] * IntuitionChecks.cubicM =
        3 • Matrix.diagonal ![1, 2] :=
  ⟨IntuitionChecks.cubicM_mul_self, IntuitionChecks.cubicM_preserves_one_two⟩

/-- I08, the factor `1/3` written in the candidate (restatement of a killed mutant). -/
theorem cubic_matrix_third_mutant :
    IntuitionChecks.cubicMThird.transpose * Matrix.diagonal ![1, 2] * IntuitionChecks.cubicMThird ≠
      3 • Matrix.diagonal ![1, 2] :=
  IntuitionChecks.cubicMThird_not_preserves_one_two

/-- I09 (restatement): the Lee–Yang matrix squares to the identity. -/
theorem lee_yang_involution : IntuitionChecks.leeYangS * IntuitionChecks.leeYangS = 1 :=
  IntuitionChecks.leeYangS_mul_self

/-- **New.** The two constants of the main term of P1 (`programme/PROGRAMME.md`), the formula for `ψ₁`
whose main term is the transformation `τ ↦ -1/τ` of the fifth-order functions, are the entries of the second
row of the I09 matrix: `(2/√5) sin(2π/5) = √(2/(5-√5))` and `(2/√5) sin(π/5) = √(2/(5-√5)) · (√5-1)/2`. -/
theorem mordell_main_term_row :
    2 / √5 * sin (2 * π / 5) = √(2 / (5 - √5)) ∧
      2 / √5 * sin (π / 5) = √(2 / (5 - √5)) * ((√5 - 1) / 2) := by
  have hc := IntuitionChecks.lee_yang_constant
  refine ⟨hc.symm, ?_⟩
  rw [hc]
  have h2 : sin (2 * π / 5) = 2 * sin (π / 5) * cos (π / 5) := by
    rw [show 2 * π / 5 = 2 * (π / 5) by ring, Real.sin_two_mul]
  rw [h2, Real.cos_pi_div_five]
  have h5 : (√5) ^ 2 = 5 := Real.sq_sqrt (by norm_num)
  linear_combination (-(2 / √5 * sin (π / 5)) / 4) * h5

end OneMatrices

/-! ## Principle 2. A rational threshold, and closure by a total mass -/

section Two

/-- H71, arithmetic part (restatement): the coefficient `24 h - 65520/691` of `Δ` in the theta series of a
Niemeier lattice with Coxeter number `h` is positive exactly from `h = 4` on. -/
theorem threshold (h : ℕ) : (0 : ℚ) < 24 * (691 * (h : ℚ) - 2730) / 691 ↔ 4 ≤ h :=
  ThreeTierChecks2.cusp_coefficient_pos_iff h

/-- **New.** Mutant killed: the threshold is not `3`. -/
theorem threshold_three_mutant :
    ¬ ∀ h : ℕ, ((0 : ℚ) < 24 * (691 * (h : ℚ) - 2730) / 691 ↔ 3 ≤ h) := by
  intro hall
  have hpos := (hall 3).mpr le_rfl
  have hneg := ThreeTierChecks2.cusp_coefficient_neg 3 le_rfl
  linarith

/-- **New.** Mutant killed: the threshold is not `5`. -/
theorem threshold_five_mutant :
    ¬ ∀ h : ℕ, ((0 : ℚ) < 24 * (691 * (h : ℚ) - 2730) / 691 ↔ 5 ≤ h) := by
  intro hall
  have h4 := (hall 4).mp ((threshold 4).mpr le_rfl)
  omega

/-- H74, last step (restatement): a subset that carries the whole positive mass is the whole set. -/
theorem saturation {ι : Type*} [DecidableEq ι] (all known : Finset ι) (hsub : known ⊆ all)
    (w : ι → ℚ) (hpos : ∀ i ∈ all, 0 < w i) (hsum : ∑ i ∈ known, w i = ∑ i ∈ all, w i) :
    all = known :=
  ThreeTierChecks.eq_of_weights_saturated all known hsub w hpos hsum

/-- **New.** Mutant killed: without positive weights the conclusion fails. -/
theorem saturation_without_positivity_mutant :
    ¬ ∀ (all known : Finset ℕ) (w : ℕ → ℚ), known ⊆ all →
      ∑ i ∈ known, w i = ∑ i ∈ all, w i → all = known := by
  intro hall
  have h := hall {0, 1} {0} (fun _ => 0) (by decide) (by simp)
  exact absurd h (by decide)

end Two

/-! ## Principle 3. The involution of H61 and the ideal of anomalies -/

section Three

variable {S : Type*} [CommRing S]

open PowerSeries H61Full

local notation "𝔅" => PowerSeries (PowerSeries S)

/-- H61 (restatement, both directions): the law `D(u) D(-u/D(u)) = 1` holds exactly when
`φ(u) = -u/D(u)` is an involution. -/
theorem law_iff_involution (D : 𝔅ˣ) :
    (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1 ↔
      (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = X :=
  ⟨H61Coefficients.law_involution D, H61Coefficients.involution_law D⟩

/-- The affine branch (restatement): `D = 1 - y u` satisfies the law. -/
theorem affine (D : 𝔅ˣ) (y : PowerSeries S) (hD : (D : 𝔅) = 1 - C y * X) :
    (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1 :=
  H61Coefficients.affine_branch D y hD

/-- **New.** Every formal involution is linearised by `u - φ(u)`: if `φ ∘ φ = X` then
`(X - φ) ∘ φ = -(X - φ)`. When `φ'(0) = -1` and `2` is invertible, `z = (u - φ(u))/2` is tangent to the
identity and conjugates `φ` to `z ↦ -z`. (The Möbius change `1/z = 1/u - y₁/2` of the pasted text does this
exactly for the affine branch only.) -/
theorem involution_linearised {a : 𝔅} (ha : HasSubst a) (hinv : a.subst a = X) :
    (X - a).subst a = -(X - a) := by
  have h : substEndo ha (X - a) = -(X - a) := by
    rw [map_sub, substEndo_X, substEndo_apply, hinv]
    ring
  exact h

/-- **New.** The same for the law of H61: `u + u/D(u)` changes sign under `φ`. -/
theorem law_linearised (D : 𝔅ˣ)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1) :
    (X - -X * ((D⁻¹ : 𝔅ˣ) : 𝔅)).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) =
      -(X - -X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) :=
  involution_linearised (HasSubst.of_constantCoeff_zero' (by simp))
    (H61Coefficients.law_involution D law)

/-- **New.** The ideal of anomalies to degree 8. Write `dₖ` for the coefficient of `uᵏ` in `D`. When the law
holds and `2` is not a zero divisor, each even coefficient up to degree 8 is a combination of `d₃, d₅, d₇`,
with the cofactors written here. So no pure power of `d₁` occurs, as the affine branch requires. -/
theorem anomaly_ideal (h2 : ∀ r : PowerSeries S, 2 * r = 0 → r = 0) (D : 𝔅ˣ)
    (h0 : constantCoeff (D : 𝔅) = 1)
    (law : (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1) :
    coeff 2 (D : 𝔅) = 0 ∧
    coeff 4 (D : 𝔅) = (-coeff 1 (D : 𝔅)) * coeff 3 (D : 𝔅) ∧
    coeff 6 (D : 𝔅) = (coeff 1 (D : 𝔅) ^ 3 - coeff 3 (D : 𝔅)) * coeff 3 (D : 𝔅) +
      (-2 * coeff 1 (D : 𝔅)) * coeff 5 (D : 𝔅) ∧
    coeff 8 (D : 𝔅) = (6 * coeff 1 (D : 𝔅) ^ 2 * coeff 3 (D : 𝔅) - 3 * coeff 5 (D : 𝔅) -
        3 * coeff 1 (D : 𝔅) ^ 5) * coeff 3 (D : 𝔅) +
      (5 * coeff 1 (D : 𝔅) ^ 3) * coeff 5 (D : 𝔅) + (-3 * coeff 1 (D : 𝔅)) * coeff 7 (D : 𝔅) := by
  obtain ⟨e2, e4, e6, e8⟩ := H61Coefficients.coeff_tower h2 D h0 law
  refine ⟨e2, ?_, ?_, ?_⟩
  · linear_combination e4
  · linear_combination e6
  · linear_combination e8

end Three

/-! ## Principle 4. An inert prime, a descent, and where it breaks -/

section Four

/-- The residues (restatement): for odd `c`, a squared value of `a² + ab + cb²` is 0, 1 or 9 modulo 16. -/
theorem inert_residues {c : ℤ} (hc : c % 2 = 1) (a b : ℤ) :
    (a ^ 2 + a * b + c * b ^ 2) ^ 2 % 16 = 0 ∨ (a ^ 2 + a * b + c * b ^ 2) ^ 2 % 16 = 1 ∨
      (a ^ 2 + a * b + c * b ^ 2) ^ 2 % 16 = 9 :=
  ThreeTierChecks.norm_sq_mod_sixteen hc a b

/-- Mutant killed (restatement): with `c = 2` (discriminant `-7`, where `2` splits) the residue 4 occurs. -/
theorem even_c_mutant :
    ¬ ∀ a b : ℤ, (a ^ 2 + a * b + 2 * b ^ 2) ^ 2 % 16 = 0 ∨ (a ^ 2 + a * b + 2 * b ^ 2) ^ 2 % 16 = 1 ∨
      (a ^ 2 + a * b + 2 * b ^ 2) ^ 2 % 16 = 9 :=
  ThreeTierChecks2.even_c_control

/-- The descent for at most seven terms (restatement, H76, `c = 1`). -/
theorem descent {k n : ℕ} (hk : k ≤ 7) :
    H76.IsSumOfLoeschSq k (16 * n) ↔ H76.IsSumOfLoeschSq k n :=
  H76.sixteen_mul_iff hk

/-- **New.** Mutant killed: the descent fails for eight terms, at `n = 137`. -/
theorem descent_eight_mutant :
    ¬ ∀ n : ℕ, (H76.IsSumOfLoeschSq 8 (16 * n) ↔ H76.IsSumOfLoeschSq 8 n) := by
  intro h
  have h2192 : H76.IsSumOfLoeschSq 8 (16 * 137) := by
    simpa using H76.eight_2192
  exact H76.not_eight_137 ((h 137).mp h2192)

/-- The exceptional number (restatement): 137 needs nine squares of Loeschian numbers. -/
theorem scar_137 : ¬ H76.IsSumOfLoeschSq 8 137 ∧ H76.IsSumOfLoeschSq 9 137 :=
  ⟨H76.not_eight_137, H76.nine_137⟩

/-- `n` is a sum of `k` squares of values of `a² + ab + cb²` (zero allowed as a term). -/
def IsSumOfNormSq (c : ℤ) (k : ℕ) (n : ℤ) : Prop :=
  ∃ l : List ℤ, l.length = k ∧ (∀ x ∈ l, ∃ a b : ℤ, x = a ^ 2 + a * b + c * b ^ 2) ∧
    (l.map (· ^ 2)).sum = n

/-- In a list of non-negative integers, each element is at most the sum. -/
theorem le_sum_of_nonneg (l : List ℤ) (hl : ∀ y ∈ l, 0 ≤ y) {x : ℤ} (hx : x ∈ l) : x ≤ l.sum := by
  induction l with
  | nil => simp at hx
  | cons y L ih =>
    rw [List.sum_cons]
    have hy : 0 ≤ y := hl y (by simp)
    have hL : ∀ z ∈ L, 0 ≤ z := fun z hz => hl z (by simp [hz])
    have hsum : 0 ≤ L.sum := List.sum_nonneg hL
    rcases List.mem_cons.mp hx with rfl | hx'
    · linarith
    · have := ih hL hx'
      linarith

/-- A list with entries in `{0, 1, 16}` has `p` ones and `q` sixteens with `p + q` at most its length. -/
theorem count_ones_sixteens (L : List ℤ) (hL : ∀ y ∈ L, y = 0 ∨ y = 1 ∨ y = 16) :
    ∃ p q : ℕ, p + q ≤ L.length ∧ (p : ℤ) + 16 * q = L.sum := by
  induction L with
  | nil => exact ⟨0, 0, by simp, by simp⟩
  | cons y L ih =>
    obtain ⟨p, q, hpq, hs⟩ := ih (fun z hz => hL z (by simp [hz]))
    rcases hL y (by simp) with rfl | rfl | rfl
    · exact ⟨p, q, by simp only [List.length_cons]; omega, by rw [List.sum_cons, ← hs]; ring⟩
    · exact ⟨p + 1, q, by simp only [List.length_cons]; omega, by rw [List.sum_cons, ← hs]; push_cast; ring⟩
    · exact ⟨p, q + 1, by simp only [List.length_cons]; omega, by rw [List.sum_cons, ← hs]; push_cast; ring⟩

/-- **New.** For `c ≥ 11`, 79 is not a sum of 18 or fewer squares of values of `a² + ab + cb²`. -/
theorem seventy_nine_lower {c : ℤ} (hc : 11 ≤ c) {k : ℕ} (hk : k ≤ 18) : ¬ IsSumOfNormSq c k 79 := by
  rintro ⟨l, hlen, hl, hsum⟩
  have hnn : ∀ z ∈ l.map (· ^ 2), (0 : ℤ) ≤ z := by
    intro z hz
    obtain ⟨w, -, rfl⟩ := List.mem_map.mp hz
    exact sq_nonneg w
  have hsq : ∀ y ∈ l.map (· ^ 2), y = 0 ∨ y = 1 ∨ y = 16 := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := List.mem_map.mp hy
    have hmem : x ^ 2 ∈ l.map (· ^ 2) := List.mem_map.mpr ⟨x, hx, rfl⟩
    have hle : x ^ 2 ≤ 79 := by
      have := le_sum_of_nonneg _ hnn hmem
      rwa [hsum] at this
    have hx9 : x < 9 := by nlinarith
    obtain ⟨a, b, hab⟩ := hl x hx
    have hlt : a ^ 2 + a * b + c * b ^ 2 < 9 := by rw [← hab]; exact hx9
    have hb : b = 0 := ThreeTierChecks2.small_norms hc hlt
    subst hb
    have hxa : x = a ^ 2 := by rw [hab]; ring
    have ha9 : a ^ 2 < 9 := by rw [← hxa]; exact hx9
    have hlo : -2 ≤ a := by nlinarith
    have hhi : a ≤ 2 := by nlinarith
    show x ^ 2 = 0 ∨ x ^ 2 = 1 ∨ x ^ 2 = 16
    rw [hxa]
    interval_cases a <;> norm_num
  obtain ⟨p, q, hpq, hs⟩ := count_ones_sixteens _ hsq
  rw [hsum] at hs
  have h19 : 19 ≤ p + q := ThreeTierChecks2.seventy_nine p q (by omega)
  rw [List.length_map, hlen] at hpq
  omega

/-- **New.** For every `c`, 79 is a sum of 19 such squares: `4 · 4² + 15 · 1²`. -/
theorem seventy_nine_upper (c : ℤ) : IsSumOfNormSq c 19 79 := by
  refine ⟨[4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], rfl, ?_, by norm_num⟩
  have h : ∀ x ∈ ([4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1] : List ℤ),
      x = 4 ∨ x = 1 := by decide
  intro x hx
  rcases h x hx with rfl | rfl
  · exact ⟨2, 0, by ring⟩
  · exact ⟨1, 0, by ring⟩

/-- **New.** For `c ≥ 11`, 79 needs exactly 19 squares of values of `a² + ab + cb²`. With `c = 11, 17, 41`
these are the norm forms of discriminant `-43, -67, -163`. -/
theorem seventy_nine_exactly {c : ℤ} (hc : 11 ≤ c) :
    IsSumOfNormSq c 19 79 ∧ ∀ k ≤ 18, ¬ IsSumOfNormSq c k 79 :=
  ⟨seventy_nine_upper c, fun _ hk => seventy_nine_lower hc hk⟩

end Four

/-! ## Principle 5. An analytic statement reduced to one hypothesis and a finite check -/

/-- H76 (restatement): if every `M > M7` outside the classes 0 and 8 modulo 16 is a sum of 7 squares of
Loeschian numbers, and the finitely many `n ≤ max (M7 + 1) 2192` other than 137 are sums of 8, then every
`n ≠ 137` is a sum of 8. The first hypothesis is open. -/
theorem reduction (M7 : ℕ)
    (h_seven : ∀ M, M7 < M → M % 16 ≠ 0 → M % 16 ≠ 8 → H76.IsSumOfLoeschSq 7 M)
    (h_base : ∀ n, n ≤ max (M7 + 1) 2192 → n ≠ 137 → H76.IsSumOfLoeschSq 8 n) :
    ∀ n, n ≠ 137 → H76.IsSumOfLoeschSq 8 n :=
  ThreeTierChecks.eight_suffice_of_seven_eventually M7 h_seven h_base

end DualScale.Elenchus.Autoresearch.Principles

section AxiomCheck
open DualScale.Elenchus.Autoresearch.Principles
#print axioms e2_of_products
#print axioms newton_of_e2_zero
#print axioms level_two_e2_from_trace
#print axioms level_two_trace_zero
#print axioms level_two_recurrence
#print axioms cubic_matrix
#print axioms cubic_matrix_third_mutant
#print axioms lee_yang_involution
#print axioms mordell_main_term_row
#print axioms threshold
#print axioms threshold_three_mutant
#print axioms threshold_five_mutant
#print axioms saturation
#print axioms saturation_without_positivity_mutant
#print axioms law_iff_involution
#print axioms affine
#print axioms involution_linearised
#print axioms law_linearised
#print axioms anomaly_ideal
#print axioms inert_residues
#print axioms even_c_mutant
#print axioms descent
#print axioms descent_eight_mutant
#print axioms scar_137
#print axioms le_sum_of_nonneg
#print axioms count_ones_sixteens
#print axioms seventy_nine_lower
#print axioms seventy_nine_upper
#print axioms seventy_nine_exactly
#print axioms reduction
end AxiomCheck
