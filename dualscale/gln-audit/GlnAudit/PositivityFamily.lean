/-
The `√-7` witness of `PositivityWitnesses.lean` is one member of a family.

For the 2-adic cyclotomic motive, the quantity tested by the positivity clause is `x * x`. Every integer `≡ 1 mod 8`
is a square in `ℤ₂`, so `-7, -15, -23, …` all are. For each of them, all hypotheses of `Motive.Fixed` other than `vec`
hold and the conclusion fails.

* `fixedExceptVec_of_sq`: any `x` whose square is an integer `q` satisfies every hypothesis except `vec`, with that `q`;
* `neg_square_not_vec`: a shortness condition making the clause true rejects every `x` with `x * x` a negative integer;
* `exists_neg_square_family`: such `x` exist for `q = -(7 + 8k)`, every `k`.

So, on this motive, "short" must read the sign at the real place from 2-adic data.
-/
import GlnAudit.PositivityWitnesses

open Filter Topology

noncomputable section

namespace GlnAudit.Motive

open ShtukaTheory

/-- Every integer `≡ 1 mod 8` is a square in `ℤ₂`. -/
theorem exists_sqrt_of_one_mod_eight (k : ℤ) : ∃ s : ℤ_[2], s * s = 1 + 8 * (k : ℤ_[2]) := by
  have e1 : Polynomial.aeval (1 : ℤ_[2]) (Polynomial.X ^ 2 - Polynomial.C (1 + 8 * (k : ℤ_[2]))) =
      -(((2 : ℕ) : ℤ_[2]) ^ 3 * (k : ℤ_[2])) := by
    simp
    norm_num
  have e2 : Polynomial.aeval (1 : ℤ_[2])
      (Polynomial.derivative (Polynomial.X ^ 2 - Polynomial.C (1 + 8 * (k : ℤ_[2])))) = ((2 : ℕ) : ℤ_[2]) := by
    simp
    norm_num
  have hk : ‖(k : ℤ_[2])‖ ≤ 1 := PadicInt.norm_le_one _
  have hk0 : (0 : ℝ) ≤ ‖(k : ℤ_[2])‖ := norm_nonneg _
  have hn : ‖Polynomial.aeval (1 : ℤ_[2]) (Polynomial.X ^ 2 - Polynomial.C (1 + 8 * (k : ℤ_[2])))‖ <
      ‖Polynomial.aeval (1 : ℤ_[2])
        (Polynomial.derivative (Polynomial.X ^ 2 - Polynomial.C (1 + 8 * (k : ℤ_[2]))))‖ ^ 2 := by
    rw [e1, e2, norm_neg, norm_mul, norm_pow, PadicInt.norm_p]
    norm_num
    nlinarith
  obtain ⟨z, hz, -⟩ := hensels_lemma hn
  refine ⟨z, ?_⟩
  have h : z ^ 2 - (1 + 8 * (k : ℤ_[2])) = 0 := by simpa using hz
  linear_combination h

/-- If `x * x` is an integer `q`, all the hypotheses of `Motive.Fixed` except `vec` hold for `x` and `q`. -/
theorem fixedExceptVec_of_sq (I : Index) (v : Spot) (hp : v.p.Prime) (hv : v.p ∉ cyclotomicMotive.V.S)
    {s : ℤ_[2]} {q : ℤ} (hs : s * s = (q : ℤ_[2])) :
    FixedExceptVec cyclotomicMotive (I := I) v (fun _ => s) (fun _ => q) where
  prime := hp
  notMem := hv
  degOne := Subgroup.mem_top _
  commute := Eventually.of_forall fun _ => mul_comm (G := ℤ_[2]) _ _
  negligible := by
    intro b hb
    have h := (Real.tendsto_exp_atTop.comp (I.tendsto.const_mul_atTop hb)).eventually_ge_atTop |(q : ℝ)|
    filter_upwards [h] with i hi
    exact hi
  norm := fun n _ => Eventually.of_forall fun i => by
    have h : s * s - ((q : ℤ) : ℤ_[2]) = 0 := by rw [hs, sub_self]
    change s * s - ((q : ℤ) : ℤ_[2]) ∈ mults ℤ_[2] ℤ_[2] (n i)
    rw [h]
    exact Submodule.zero_mem _

/-- A shortness condition that makes the clause true rejects every `x` whose square is a negative integer. -/
theorem neg_square_not_vec (Vec : ∀ I : Index, Spot → (I → cyclotomicMotive.O) → Prop)
    (hpos : ∀ (I : Index) (v : Spot) (x : I → cyclotomicMotive.O) (q : I → ℤ),
      FixedExceptVec cyclotomicMotive v x q → Vec I v x → ∀ᶠ i in I.𝒰, 0 ≤ q i)
    (I : Index) (v : Spot) (hp : v.p.Prime) (hv : v.p ∉ cyclotomicMotive.V.S) {s : ℤ_[2]} {q : ℤ} (hq : q < 0)
    (hs : s * s = (q : ℤ_[2])) : ¬ Vec I v fun _ => s := by
  intro h
  obtain ⟨_, hi⟩ := (hpos I v _ _ (fixedExceptVec_of_sq I v hp hv hs) h).exists
  exact absurd hi (not_le.2 hq)

/-- The family `-7, -15, -23, …` of negative integers that are squares in `ℤ₂`. -/
theorem exists_neg_square_family (k : ℕ) : ∃ s : ℤ_[2], s * s = ((-(7 + 8 * (k : ℤ)) : ℤ) : ℤ_[2]) := by
  obtain ⟨s, hs⟩ := exists_sqrt_of_one_mod_eight (-1 - (k : ℤ))
  refine ⟨s, ?_⟩
  rw [hs]
  push_cast
  ring

end GlnAudit.Motive
