/-
Does the positivity clause `ShtukaTheory.Positive.Motive.IsPositive` of constantterm/gln say anything for the 2-adic
cyclotomic motive?

The clause is: if `Motive.Fixed W v x q`, then `0 ≤ q i` eventually. Here `q` is an integer that agrees 2-adically with
`tr (d x * x)`; for the cyclotomic motive this is `x * x`. But `-7` is a square in `ℤ₂`. So with `x = √-7` and
`q = -7`, every hypothesis of `Motive.Fixed` holds except one, `vec` (the shortness of `x` on the fibres of `W`), while
the conclusion fails.

Hence, for this motive:
* `neg_seven_fixedExceptVec`: without `vec`, the positivity clause is false;
* `sqrt_neg_seven_not_vec`: any notion of shortness for which the clause is true must reject `√-7`, at every spot above a
  prime different from 2 and 3.

So the clause is not a formal consequence of its arithmetic hypotheses. Not shown: that some nonzero `x` satisfies
`vec`, so the clause could still hold only because `vec` is too strong. `Motive.Fixed` itself is not extracted, because
`vec` needs the whole `HeightedPlaceSystem`; `FixedExceptVec` copies its other fields.
-/
import GlnAudit.PositivitySlice

open Filter Topology

noncomputable section

namespace GlnAudit.Motive

open ShtukaTheory

/-- The fields of `ShtukaTheory.Positive.Motive.Fixed` (lines 28615-28623 of `Challenge.lean`) other than `vec`. -/
structure FixedExceptVec (m : ShtukaTheory.Positive.Motive) {I : Index} (v : Spot) (x : I → m.O) (q : I → ℤ) : Prop where
  prime : v.p.Prime
  notMem : v.p ∉ m.V.S
  degOne : v.frob ∈ m.V.G
  commute : ∀ᶠ i in I.𝒰, Commute (m.V.ρ v.frob) (x i)
  negligible : I.Negligible fun i => q i
  norm (n : I → ℕ) : I.Modulus n → ∀ᶠ i in I.𝒰, m.tr (m.d (x i) * x i) - q i ∈ mults ℤ_[2] ℤ_[2] (n i)

/-- `-7` is a square in `ℤ₂` (Hensel's lemma for `X² + 7` at `1`). -/
theorem exists_sqrt_neg_seven : ∃ s : ℤ_[2], s * s = -7 := by
  have e1 : Polynomial.aeval (1 : ℤ_[2]) (Polynomial.X ^ 2 + 7 : Polynomial ℤ_[2]) = ((2 : ℕ) : ℤ_[2]) ^ 3 := by
    simp
    norm_num
  have e2 : Polynomial.aeval (1 : ℤ_[2]) (Polynomial.derivative (Polynomial.X ^ 2 + 7 : Polynomial ℤ_[2])) =
      ((2 : ℕ) : ℤ_[2]) := by
    simp
    norm_num
  have hn : ‖Polynomial.aeval (1 : ℤ_[2]) (Polynomial.X ^ 2 + 7 : Polynomial ℤ_[2])‖ <
      ‖Polynomial.aeval (1 : ℤ_[2]) (Polynomial.derivative (Polynomial.X ^ 2 + 7 : Polynomial ℤ_[2]))‖ ^ 2 := by
    rw [e1, e2, norm_pow, PadicInt.norm_p]
    norm_num
  obtain ⟨z, hz, -⟩ := hensels_lemma hn
  refine ⟨z, ?_⟩
  have h : z ^ 2 + 7 = 0 := by simpa using hz
  linear_combination h

/-- All the hypotheses of `Motive.Fixed` except `vec` hold for `x = √-7`, `q = -7`. -/
theorem fixedExceptVec_of_sqrt (I : Index) (v : Spot) (hp : v.p.Prime) (hv : v.p ∉ cyclotomicMotive.V.S)
    {s : ℤ_[2]} (hs : s * s = -7) :
    FixedExceptVec cyclotomicMotive (I := I) v (fun _ => s) (fun _ => -7) where
  prime := hp
  notMem := hv
  degOne := Subgroup.mem_top _
  commute := Eventually.of_forall fun _ => mul_comm (G := ℤ_[2]) _ _
  negligible := by
    intro b hb
    have h := (Real.tendsto_exp_atTop.comp (I.tendsto.const_mul_atTop hb)).eventually_ge_atTop 7
    filter_upwards [h] with i hi
    have h7 : |(((-7 : ℤ)) : ℝ)| = 7 := by norm_num
    rw [h7]
    exact hi
  norm := fun n _ => Eventually.of_forall fun i => by
    have h : s * s - ((-7 : ℤ) : ℤ_[2]) = 0 := by rw [hs]; norm_num
    change s * s - ((-7 : ℤ) : ℤ_[2]) ∈ mults ℤ_[2] ℤ_[2] (n i)
    rw [h]
    exact Submodule.zero_mem _

/-- **The clause is false without `vec`**, for every index. -/
theorem neg_seven_fixedExceptVec (I : Index) :
    ∃ (v : Spot) (x : I → cyclotomicMotive.O) (q : I → ℤ),
      FixedExceptVec cyclotomicMotive v x q ∧ ¬ ∀ᶠ i in I.𝒰, 0 ≤ q i := by
  obtain ⟨s, hs⟩ := exists_sqrt_neg_seven
  have h5 : (5 : ℕ) ∉ ({2, 3} : Finset ℕ) := by decide
  refine ⟨⟨5, 1⟩, fun _ => s, fun _ => -7, fixedExceptVec_of_sqrt I ⟨5, 1⟩ (by norm_num) h5 hs, fun h => ?_⟩
  obtain ⟨_, hi⟩ := h.exists
  norm_num at hi

/-- **Any shortness condition that makes the clause true rejects `√-7`.** -/
theorem sqrt_neg_seven_not_vec (Vec : ∀ I : Index, Spot → (I → cyclotomicMotive.O) → Prop)
    (hpos : ∀ (I : Index) (v : Spot) (x : I → cyclotomicMotive.O) (q : I → ℤ),
      FixedExceptVec cyclotomicMotive v x q → Vec I v x → ∀ᶠ i in I.𝒰, 0 ≤ q i)
    (I : Index) (v : Spot) (hp : v.p.Prime) (hv : v.p ∉ cyclotomicMotive.V.S) {s : ℤ_[2]} (hs : s * s = -7) :
    ¬ Vec I v fun _ => s := by
  intro h
  obtain ⟨_, hi⟩ := (hpos I v _ _ (fixedExceptVec_of_sqrt I v hp hv hs) h).exists
  norm_num at hi

end GlnAudit.Motive
