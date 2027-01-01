/-
Witnesses for `ShtukaTheory.Positive.Motive` of `Challenge.lean` (constantterm/gln), the structure quantified over in the
fourth property (Rosati/Weil-type positivity) of `AbelianMotives.Shtukas`.

If `Motive` had no element, that property would be vacuous. The two witnesses:

* positive, `cyclotomicMotive`: the 2-adic cyclotomic character of `Gal(ℚ̄/ℚ)`, with `O = ℤ₂`, `d = id`, `S = {2, 3}`,
  is a `Motive`;
* negative, `not_motive_of_trivial`: a `Motive` defined on all of `Gal(ℚ̄/ℚ)` is never the trivial representation.

The library defines `AlgebraicPrime.frob` with `Classical.epsilon`, so it is a Frobenius only if one exists. `frob_spec`
proves that one does, for every place of `ℚ̄` above a prime. So the Frobenius condition of `Motive` is about actual
Frobenius elements.

Not shown: that `Motive.IsPositive` has content for this motive, or anything about motives of higher rank.
-/
import GlnAudit.MotiveSlice

open Filter Topology

noncomputable section

namespace GlnAudit.Motive

open ShtukaTheory

section ultrametric

variable {F : Type*} [NormedField F] [IsUltrametricDist F]

omit [IsUltrametricDist F] in
theorem norm_eq_one_of_pow {z : F} {N : ℕ} (hN : N ≠ 0) (hz : z ^ N = 1) : ‖z‖ = 1 := by
  have h : ‖z‖ ^ N = 1 := by rw [← norm_pow, hz, norm_one]
  exact (pow_eq_one_iff_of_nonneg (norm_nonneg z) hN).1 h

theorem eq_one_of_close {u : F} {N : ℕ} (hN0 : N ≠ 0) (hN : ‖(N : F)‖ = 1) (hu : u ^ N = 1)
    (h : ‖u - 1‖ < 1) : u = 1 := by
  by_contra hne
  have hu1 := norm_eq_one_of_pow hN0 hu
  have hS : ∑ j ∈ Finset.range N, u ^ j = 0 := by
    have h0 := geom_sum_mul u N
    rw [hu, sub_self] at h0
    exact (mul_eq_zero.1 h0).resolve_right (sub_ne_zero.2 hne)
  have hle : ∀ j : ℕ, ‖u ^ j - 1‖ ≤ ‖u - 1‖ := by
    intro j
    rw [← geom_sum_mul u j, norm_mul]
    refine mul_le_of_le_one_left (norm_nonneg _) ?_
    exact IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg zero_le_one
      (fun i _ => by rw [norm_pow, hu1, one_pow])
  have hsum : ‖∑ j ∈ Finset.range N, (u ^ j - 1)‖ ≤ ‖u - 1‖ :=
    IsUltrametricDist.norm_sum_le_of_forall_le_of_nonneg (norm_nonneg _) (fun j _ => hle j)
  rw [Finset.sum_sub_distrib, hS] at hsum
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, mul_one, zero_sub, norm_neg] at hsum
  linarith

/-- Two `N`-th roots of unity with the same reduction are equal when `N` is a unit. -/
theorem eq_of_close {z w : F} {N : ℕ} (hN0 : N ≠ 0) (hN : ‖(N : F)‖ = 1) (hz : z ^ N = 1)
    (hw : w ^ N = 1) (h : ‖z - w‖ < 1) : z = w := by
  have hw1 := norm_eq_one_of_pow hN0 hw
  have hw0 : w ≠ 0 := by
    intro h0
    rw [h0, norm_zero] at hw1
    exact zero_ne_one hw1
  have hu : z * w⁻¹ = 1 := by
    refine eq_one_of_close hN0 hN ?_ ?_
    · rw [mul_pow, inv_pow, hz, hw, inv_one, mul_one]
    · have e : z * w⁻¹ - 1 = (z - w) * w⁻¹ := by
        rw [sub_mul, mul_inv_cancel₀ hw0]
      rw [e, norm_mul, norm_inv, hw1, inv_one, mul_one]
      exact h
  exact (mul_inv_eq_one₀ hw0).1 hu

theorem norm_le_one_of_integral {x : F} (hx : IsIntegral ℤ x) : ‖x‖ ≤ 1 := by
  have h := (Valuation.integer.integers (NormedField.valuation (K := F))).mem_of_integral
    (hx.tower_top (A := (NormedField.valuation (K := F)).integer))
  have h' : ‖x‖₊ ≤ 1 := h
  exact_mod_cast h'

theorem norm_map_le_one {K : Type*} [CommRing K] [Algebra ℤ K] (σ : K →+* F) {x : K} (hx : IsIntegral ℤ x) :
    ‖σ x‖ ≤ 1 :=
  norm_le_one_of_integral (hx.map_of_comp_eq (RingHom.id ℤ) σ (RingHom.ext_int _ _))

end ultrametric

section padic

variable {p : ℕ} [Fact p.Prime]

theorem norm_natCast_complex (n : ℕ) : ‖(n : ℂ_[p])‖ = ‖(n : ℚ_[p])‖ := by
  have h := norm_algebraMap' ℂ_[p] (n : ℚ_[p])
  rwa [map_natCast] at h

theorem norm_two_pow (hp : p ≠ 2) (n : ℕ) : ‖((2 ^ n : ℕ) : ℂ_[p])‖ = 1 := by
  rw [norm_natCast_complex]
  exact Padic.norm_natCast_eq_one_iff.2
    (Nat.Coprime.pow_right n ((Nat.coprime_primes Fact.out Nat.prime_two).2 hp))

/-- The ring of all algebraic integers. -/
abbrev Zbar : Subalgebra ℤ Qbar := integralClosure ℤ Qbar

/-- The prime of `ℤ̄` cut out by an embedding of `ℚ̄` in `ℂ_p`. -/
def primeOf (σ : Qbar →+* ℂ_[p]) : Ideal Zbar where
  carrier := {x | ‖σ (x : Qbar)‖ < 1}
  zero_mem' := by simp
  add_mem' := by
    intro a b ha hb
    simp only [Set.mem_ofPred_eq] at ha hb ⊢
    rw [Subalgebra.coe_add, map_add]
    exact lt_of_le_of_lt (IsUltrametricDist.norm_add_le_max _ _) (max_lt ha hb)
  smul_mem' := by
    intro c x hx
    simp only [Set.mem_ofPred_eq] at hx ⊢
    rw [smul_eq_mul, Subalgebra.coe_mul, map_mul, norm_mul]
    have hc : ‖σ (c : Qbar)‖ ≤ 1 := norm_map_le_one σ c.2
    exact lt_of_le_of_lt (mul_le_of_le_one_left (norm_nonneg _) hc) hx

theorem mem_primeOf {σ : Qbar →+* ℂ_[p]} {x : Zbar} : x ∈ primeOf σ ↔ ‖σ (x : Qbar)‖ < 1 := Iff.rfl

instance primeOf_isPrime (σ : Qbar →+* ℂ_[p]) : (primeOf σ).IsPrime := by
  refine ⟨?_, ?_⟩
  · intro h
    have h1 := (Ideal.eq_top_iff_one _).1 h
    rw [mem_primeOf, Subalgebra.coe_one, map_one, norm_one] at h1
    exact lt_irrefl _ h1
  · intro x y hxy
    by_contra hc
    rw [not_or, mem_primeOf, mem_primeOf, not_lt, not_lt] at hc
    rw [mem_primeOf, Subalgebra.coe_mul, map_mul, norm_mul] at hxy
    exact absurd hxy (not_lt.2 (one_le_mul_of_one_le_of_one_le hc.1 hc.2))

theorem natCast_mem_primeOf (σ : Qbar →+* ℂ_[p]) : ((p : ℕ) : Zbar) ∈ primeOf σ := by
  rw [mem_primeOf]
  have e : (((p : ℕ) : Zbar) : Qbar) = (p : Qbar) := by norm_cast
  rw [e, map_natCast, norm_natCast_complex]
  exact Padic.norm_p_lt_one

instance zbar_isInvariant : Algebra.IsInvariant ℤ Zbar GalQ := by
  refine ⟨fun b hb => ?_⟩
  have h1 : (b : Qbar) ∈ (⊥ : IntermediateField ℚ Qbar) :=
    (InfiniteGalois.mem_bot_iff_fixed (b : Qbar)).2 fun g => congrArg Subtype.val (hb g)
  obtain ⟨q, hq⟩ := IntermediateField.mem_bot.1 h1
  have hqi : IsIntegral ℤ q := by
    rw [← isIntegral_algebraMap_iff (B := Qbar), hq]
    exact b.2
  obtain ⟨k, hk⟩ := IsIntegrallyClosed.algebraMap_eq_of_integral hqi
  refine ⟨k, Subtype.ext ?_⟩
  rw [← hq, ← hk]
  simp

theorem stabilizer_open (x : Zbar) : IsOpen (MulAction.stabilizer GalQ x : Set GalQ) := by
  have hx : IsIntegral ℚ (x : Qbar) := IsIntegral.tower_top x.2
  have : FiniteDimensional ℚ (IntermediateField.adjoin ℚ {(x : Qbar)}) :=
    IntermediateField.adjoin.finiteDimensional hx
  refine Subgroup.isOpen_mono (H₁ := (IntermediateField.adjoin ℚ {(x : Qbar)}).fixingSubgroup) ?_
    (IntermediateField.fixingSubgroup_isOpen _)
  intro g hg
  rw [MulAction.mem_stabilizer_iff]
  exact Subtype.ext (hg ⟨(x : Qbar), IntermediateField.mem_adjoin_simple_self ℚ (x : Qbar)⟩)

/-- The `p`-power map of the residue field of `ℤ̄`, as an automorphism over the residue field of `ℤ`. -/
theorem exists_residue_frobenius (σ : Qbar →+* ℂ_[p]) :
    ∃ e : (Zbar ⧸ primeOf σ) ≃ₐ[ℤ ⧸ (primeOf σ).under ℤ] (Zbar ⧸ primeOf σ), ∀ x, e x = x ^ p := by
  have hp : p.Prime := Fact.out
  have h0 : ((p : ℕ) : Zbar ⧸ primeOf σ) = 0 := by
    rw [← map_natCast (Ideal.Quotient.mk (primeOf σ))]
    exact Ideal.Quotient.eq_zero_iff_mem.2 (natCast_mem_primeOf σ)
  have : CharP (Zbar ⧸ primeOf σ) p := (CharP.charP_iff_prime_eq_zero hp).2 h0
  let f : (Zbar ⧸ primeOf σ) →ₐ[ℤ ⧸ (primeOf σ).under ℤ] (Zbar ⧸ primeOf σ) :=
    { frobenius (Zbar ⧸ primeOf σ) p with
      commutes' := by
        intro r
        obtain ⟨k, rfl⟩ := Ideal.Quotient.mk_surjective r
        have e : Ideal.Quotient.mk ((primeOf σ).under ℤ) k = ((k : ℤ) : ℤ ⧸ (primeOf σ).under ℤ) := by
          simpa using map_intCast (Ideal.Quotient.mk ((primeOf σ).under ℤ)) k
        rw [e, map_intCast]
        exact map_intCast (frobenius (Zbar ⧸ primeOf σ) p) k }
  have hf : ∀ x, f x = x ^ p := fun x => rfl
  have hb : Function.Bijective f := by
    constructor
    · intro x y hxy
      exact frobenius_inj (Zbar ⧸ primeOf σ) p hxy
    · intro y
      obtain ⟨b, rfl⟩ := Ideal.Quotient.mk_surjective y
      obtain ⟨c, hc⟩ := IsAlgClosed.exists_pow_nat_eq (b : Qbar) hp.pos
      have hci : IsIntegral ℤ c := IsIntegral.of_pow hp.pos (by rw [hc]; exact b.2)
      refine ⟨Ideal.Quotient.mk _ ⟨c, hci⟩, ?_⟩
      rw [hf, ← map_pow]
      exact congrArg _ (Subtype.ext hc)
  exact ⟨AlgEquiv.ofBijective f hb, hf⟩

/-- Frobenius elements exist above every prime, in the full Galois group of `ℚ`. -/
theorem exists_frobenius (σ : Qbar →+* ℂ_[p]) :
    ∃ g : GalQ, ∀ x : Qbar, IsIntegral ℤ x → ‖σ (g x - x ^ p)‖ < 1 := by
  obtain ⟨e, he⟩ := exists_residue_frobenius σ
  letI : TopologicalSpace Zbar := ⊥
  have : DiscreteTopology Zbar := ⟨rfl⟩
  have : ContinuousSMul GalQ Zbar := continuousSMul_iff_stabilizer_isOpen.2 stabilizer_open
  obtain ⟨g, hg⟩ := Ideal.Quotient.stabilizerHom_surjective_of_profinite (G := GalQ)
    ((primeOf σ).under ℤ) (primeOf σ) e
  refine ⟨g.1, fun x hx => ?_⟩
  have h1 := DFunLike.congr_fun hg (Ideal.Quotient.mk (primeOf σ) ⟨x, hx⟩)
  rw [he] at h1
  have h2 : Ideal.Quotient.mk (primeOf σ) (g.1 • (⟨x, hx⟩ : Zbar)) =
      Ideal.Quotient.mk (primeOf σ) ((⟨x, hx⟩ : Zbar) ^ p) := by
    rw [map_pow]
    exact h1
  exact Ideal.Quotient.eq.1 h2

end padic

section places

theorem exists_model (v : AlgebraicPrime) (hp : v.p.Prime) :
    ∃ (_ : Fact v.p.Prime) (σ : Qbar →+* ℂ_[v.p]), ∀ x, v.abs x = ‖σ x‖ :=
  v.spec.resolve_left fun h => hp.ne_zero h.1

/-- The library's `frob` is a Frobenius element at every place above a prime. -/
theorem frob_spec (v : AlgebraicPrime) (hp : v.p.Prime) : v.IsFrob v.frob := by
  have h : ∃ g, v.IsFrob g := by
    obtain ⟨_, σ, hσ⟩ := exists_model v hp
    obtain ⟨g, hg⟩ := exists_frobenius σ
    exact ⟨g, hp, fun x hx => by rw [hσ]; exact hg x hx⟩
  exact Classical.epsilon_spec h

/-- An element acting as `x ↦ x ^ k` modulo a place of odd residue characteristic raises every root of unity of
2-power order to the power `k`. -/
theorem apply_root {v : AlgebraicPrime} (hp : v.p.Prime) (h2 : v.p ≠ 2) {g : GalQ} {k : ℕ}
    (hg : ∀ x : Qbar, IsIntegral ℤ x → v.abs (g x - x ^ k) < 1) (n : ℕ) (ζ : Qbar)
    (hζ : ζ ^ 2 ^ n = 1) : g ζ = ζ ^ k := by
  obtain ⟨_, σ, hσ⟩ := exists_model v hp
  apply σ.injective
  have hint : IsIntegral ℤ ζ := IsIntegral.of_pow (pow_pos two_pos n) (by rw [hζ]; exact isIntegral_one)
  refine eq_of_close (N := 2 ^ n) (pow_ne_zero n two_ne_zero) (norm_two_pow h2 n) ?_ ?_ ?_
  · rw [← map_pow, ← map_pow, hζ, map_one, map_one]
  · rw [← map_pow, ← pow_mul, mul_comm, pow_mul, hζ, one_pow, map_one]
  · rw [← map_sub, ← hσ]
    exact hg ζ hint

end places

section character

/-- The 2-adic cyclotomic character of `Gal(ℚ̄/ℚ)`. -/
def chi : GalQ →* ℤ_[2]ˣ := (cyclotomicCharacter Qbar 2).comp (MulSemiringAction.toRingAut GalQ Qbar)

theorem modEq_of_pow_eq {ζ : Qbar} {N : ℕ} (hN : N ≠ 0) (hζ : IsPrimitiveRoot ζ N) {a b : ℕ}
    (h : ζ ^ a = ζ ^ b) : a ≡ b [MOD N] := by
  have aux : ∀ a b : ℕ, a ≤ b → ζ ^ a = ζ ^ b → a ≡ b [MOD N] := by
    intro a b hab h
    rw [Nat.modEq_iff_dvd' hab]
    apply hζ.dvd_of_pow_eq_one
    apply mul_left_cancel₀ (pow_ne_zero a (hζ.ne_zero hN))
    rw [← pow_add, Nat.add_sub_cancel' hab, mul_one, h]
  rcases le_total a b with hab | hab
  · exact aux a b hab h
  · exact (aux b a hab h.symm).symm

theorem chi_eq {g : GalQ} {k : ℕ} (h : ∀ (n : ℕ) (ζ : Qbar), ζ ^ 2 ^ n = 1 → g ζ = ζ ^ k) :
    ((chi g : ℤ_[2]ˣ) : ℤ_[2]) = k := by
  rw [← PadicInt.ext_of_toZModPow]
  intro n
  obtain ⟨ζ, hζ⟩ := HasEnoughRootsOfUnity.exists_primitiveRoot Qbar (2 ^ n)
  have h1 := h n ζ hζ.pow_eq_one
  have h2 : g ζ = ζ ^ ((chi g : ℤ_[2]ˣ).val.toZModPow n).val :=
    cyclotomicCharacter.spec 2 (MulSemiringAction.toRingAut GalQ Qbar g) ζ hζ.pow_eq_one
  have h3 := modEq_of_pow_eq (pow_ne_zero n two_ne_zero) hζ (h2.symm.trans h1)
  rw [← ZMod.natCast_eq_natCast_iff, ZMod.natCast_zmod_val] at h3
  rw [h3, map_natCast]

theorem chi_frob (v : AlgebraicPrime) (hp : v.p.Prime) (h2 : v.p ≠ 2) :
    ((chi v.frob : ℤ_[2]ˣ) : ℤ_[2]) = v.p :=
  chi_eq (apply_root hp h2 (frob_spec v hp).2)

theorem chi_inertia (v : AlgebraicPrime) (h2 : v.p ≠ 2) {g : GalQ} (hg : v.IsInertia g) :
    ((chi g : ℤ_[2]ˣ) : ℤ_[2]) = 1 := by
  have h := chi_eq (k := 1) (apply_root hg.1 h2 (k := 1) fun x hx => by rw [pow_one]; exact hg.2 x hx)
  rw [h, Nat.cast_one]

theorem mem_mults {x : ℤ_[2]} {n : ℕ} : x ∈ mults ℤ_[2] ℤ_[2] n ↔ ((2 : ℕ) : ℤ_[2]) ^ n ∣ x := by
  constructor
  · rintro ⟨y, rfl⟩
    exact ⟨y, rfl⟩
  · rintro ⟨y, rfl⟩
    exact ⟨y, rfl⟩

theorem chi_cont (n : ℕ) :
    ∀ᶠ g in 𝓝 (1 : GalQ), ((chi g : ℤ_[2]ˣ) : ℤ_[2]) - 1 ∈ mults ℤ_[2] ℤ_[2] n := by
  have hc : Continuous fun g : GalQ => ((chi g : ℤ_[2]ˣ) : ℤ_[2]) :=
    Units.continuous_val.comp (cyclotomicCharacter.continuous 2 ℚ Qbar)
  have ht := hc.tendsto 1
  rw [map_one, Units.val_one] at ht
  have hpos : (0 : ℝ) < ((2 : ℕ) : ℝ) ^ (-(n : ℤ)) := by positivity
  filter_upwards [Metric.tendsto_nhds.1 ht _ hpos] with g hg
  rw [dist_eq_norm] at hg
  rw [mem_mults, ← Ideal.mem_span_singleton]
  exact (PadicInt.norm_le_pow_iff_mem_span_pow _ n).1 hg.le

end character

/-- The 2-adic cyclotomic character, in the library's format. -/
def cyclotomicRep : GalRep ℤ_[2] ℤ_[2] where
  G := ⊤
  ρ g := ((chi g : ℤ_[2]ˣ) : ℤ_[2])
  map_one := by rw [map_one, Units.val_one]
  map_mul := fun g _ h _ => by rw [map_mul, Units.val_mul]
  cont := fun n => (chi_cont n).mono fun g hg => ⟨Subgroup.mem_top g, hg⟩
  S := {2, 3}
  unram := fun v g hv hg => ⟨Subgroup.mem_top g, chi_inertia v (fun h => hv (by simp [h])) hg⟩
  two := by simp
  three := by simp

theorem ne_two_of_notMem {v : AlgebraicPrime} (hv : v.p ∉ cyclotomicRep.S) : v.p ≠ 2 :=
  fun h => hv (by rw [h]; exact cyclotomicRep.two)

theorem cyclotomicRep_isFrame : cyclotomicRep.IsFrame 0 fun _ => 1 where
  mem := fun _ => Subgroup.mem_top _
  span := by
    intro x _
    have hpos : 0 < Module.finrank ℤ_[2] ℤ_[2] := by rw [Module.finrank_self]; exact one_pos
    have h1 : (1 : ℤ_[2]) ∈ Submodule.span ℤ_[2]
        (Set.range fun _ : Fin (Module.finrank ℤ_[2] ℤ_[2]) => cyclotomicRep.ρ 1) :=
      Submodule.subset_span ⟨⟨0, hpos⟩, cyclotomicRep.map_one⟩
    have h2 := Submodule.smul_mem _ x h1
    rwa [smul_eq_mul, mul_one] at h2

theorem cyclotomicRep_small (I : Index) :
    Shtuka.Small (fun _ : I => cyclotomicRep) (LinearMap.id : ℤ_[2] →ₗ[ℤ_[2]] ℤ_[2]) where
  comm := fun x y => congrArg _ (mul_comm x y)
  nondeg := fun x h => by
    have h1 := h 1
    rwa [mul_one] at h1
  free := inferInstance
  finite := inferInstance
  nontrivial := inferInstance
  degree := ⟨1, Eventually.of_forall fun _ => (Subgroup.index_top (G := GalQ)).le⟩
  frame := ⟨0, Eventually.of_forall fun _ => ⟨_, cyclotomicRep_isFrame⟩⟩
  ramified := ⟨1, by
    filter_upwards [I.tendsto.eventually_ge_atTop |Galois.logSum cyclotomicRep.S|] with i hi
    rw [pow_one]
    exact hi⟩
  traces := ⟨1, Eventually.of_forall fun _ v hp _ hv _ => by
    refine ⟨1, v.p, one_ne_zero, ?_, ?_, ?_⟩
    · rw [abs_one, pow_one]
      exact_mod_cast hp.one_le
    · rw [pow_one, Nat.abs_cast]
    · rw [Int.cast_one, one_mul, Int.cast_natCast]
      exact chi_frob v hp (ne_two_of_notMem hv)⟩

/-- **Positive witness.** The 2-adic cyclotomic character is a `Motive` of the library. -/
def cyclotomicMotive : ShtukaTheory.Positive.Motive where
  O := ℤ_[2]
  V := cyclotomicRep
  tr := LinearMap.id
  small := cyclotomicRep_small
  character := ⟨1, Algebra.ofId ℤ_[2] (Matrix (Fin 1) (Fin 1) ℚ_[2]), fun x => by
    rw [Algebra.ofId_apply, Matrix.trace_fin_one, Matrix.algebraMap_matrix_apply, ite_eq_left rfl]
    rfl⟩
  d := LinearMap.id
  d_d := fun _ => rfl
  d_mul := fun x y => mul_comm x y
  tr_d := fun _ => rfl
  scalar := fun g _ => ⟨cyclotomicRep.ρ g * cyclotomicRep.ρ g, by rw [smul_eq_mul, mul_one]; rfl⟩
  frob := fun v hp hv _ => by
    have h := chi_frob v hp (ne_two_of_notMem hv)
    change ((chi v.frob : ℤ_[2]ˣ) : ℤ_[2]) * ((chi v.frob : ℤ_[2]ˣ) : ℤ_[2]) = _
    rw [h, sq]
  traces := ⟨1, fun v hp _ hv _ => ⟨v.p, by
    rw [Int.cast_natCast]
    exact chi_frob v hp (ne_two_of_notMem hv), by simp⟩⟩

theorem nonempty_motive : Nonempty ShtukaTheory.Positive.Motive := ⟨cyclotomicMotive⟩

/-- The structure `Index` is inhabited: a non-principal ultrafilter on `ℕ`, with size `i + 1`. -/
def natIndex : Index where
  carrier := ℕ
  𝒰 := hyperfilter ℕ
  U i := (i : ℝ) + 1
  one_le i := by
    have h : (0 : ℝ) ≤ i := Nat.cast_nonneg i
    linarith
  tendsto := by
    have h : Tendsto (fun i : ℕ => (i : ℝ) + 1) atTop atTop :=
      tendsto_atTop_add_const_right _ _ tendsto_natCast_atTop_atTop
    exact h.mono_left Nat.hyperfilter_le_atTop

/-- There is a place of `ℚ̄` above every prime. -/
theorem exists_place (p : ℕ) (hp : p.Prime) : ∃ v : AlgebraicPrime, v.p = p := by
  have : Fact p.Prime := ⟨hp⟩
  letI : Algebra ℚ ℂ_[p] := DivisionRing.toRatAlgebra
  let σ : Qbar →+* ℂ_[p] := (IsAlgClosed.lift : Qbar →ₐ[ℚ] ℂ_[p]).toRingHom
  exact ⟨⟨p, (NormedField.toAbsoluteValue ℂ_[p]).comp σ.injective, .inr ⟨⟨hp⟩, σ, fun _ => rfl⟩⟩, rfl⟩

/-- **Negative witness.** A `Motive` defined on the whole Galois group is not the trivial representation: the
Frobenius condition would read `1 = p²`. -/
theorem not_motive_of_trivial (m : ShtukaTheory.Positive.Motive) (hG : m.V.G = ⊤)
    (h : ∀ g, m.V.ρ g = 1) : False := by
  obtain ⟨p, hpS, hp⟩ := (Nat.infinite_setOfPred_prime.sdiff m.V.S.finite_toSet).nonempty.imp
    fun p hp => And.intro (fun hs : p ∈ m.V.S => hp.2 hs) hp.1
  obtain ⟨v, rfl⟩ := exists_place p hp
  have hd : m.d 1 = 1 := by
    have h1 := m.d_mul (m.d 1) 1
    rw [mul_one, m.d_d, mul_one] at h1
    exact h1.symm
  have hF := m.frob v hp hpS (by rw [hG]; exact Subgroup.mem_top _)
  rw [h, hd, mul_one] at hF
  have := (m.small natIndex).free
  have := (m.small natIndex).nontrivial
  have h3 : ((v.p : ℤ_[2]) ^ 2 - 1) • (1 : m.O) = 0 := by
    rw [sub_smul, one_smul, Algebra.smul_def, mul_one, map_pow, map_natCast, ← hF, sub_self]
  rcases smul_eq_zero.1 h3 with h4 | h4
  · have h5 : ((v.p ^ 2 : ℕ) : ℤ_[2]) = ((1 : ℕ) : ℤ_[2]) := by
      push_cast
      exact sub_eq_zero.1 h4
    have h6 : v.p ^ 2 = 1 := Nat.cast_injective h5
    have h7 := hp.two_le
    nlinarith
  · exact one_ne_zero h4

end GlnAudit.Motive
