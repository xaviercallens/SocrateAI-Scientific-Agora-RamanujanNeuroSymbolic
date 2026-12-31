/-
Positive and negative witnesses for two definitions of `Challenge.lean` (constantterm/gln):
`RamanujanSelberg.IsCuspForm` and `RamanujanSelberg.Sat`, in rank n = 1.

The question: is either definition empty, or trivial? A definition that nothing satisfies makes every
statement "for every cusp form, ..." true with no content. A definition that everything satisfies sorts
nothing. The witnesses below show, in rank 1 only:
  * that a cusp form in the sense of the challenge exists (the constant function 1);
  * that the zero function is not one;
  * that `Sat` pins the Satake parameter: for the constant function 1 the parameter is 1 and nothing else.
In rank 1 these are the expected answers (Hecke characters count as cuspidal by convention, and the
trivial character has parameter 1 at every finite place). They say nothing about rank n ≥ 2, where the
content of Ramanujan–Selberg lies: see README.md.
-/
import GlnAudit.RamanujanSlice

open NumberField IsDedekindDomain MeasureTheory Matrix

namespace GlnAudit

open RamanujanSelberg

variable {F : Type} [Field F] [NumberField F]

/-- Positive witness: the constant function 1 on `GL₁(𝔸_F)` is a cusp form in the sense of the challenge.
The cuspidality clause is empty in rank 1 (no `i` with `0 < i < 1`), as in the usual convention. -/
theorem isCuspForm_one : IsCuspForm (F := F) (n := 1) (fun _ => (1 : ℂ)) where
  cont := continuous_const
  inv := fun _ _ => rfl
  cen := fun _ => ⟨1, fun _ => (one_mul (1 : ℂ)).symm⟩
  bdd := ⟨1, fun _ => by simp⟩
  cusp := fun i h0 h1 => absurd h1 (by omega)
  ne := fun h => by
    have h1 := congrFun h 1
    simp at h1

/-- Negative witness: the zero function is a cusp form in no rank. -/
theorem not_isCuspForm_zero (n : ℕ) : ¬ IsCuspForm (F := F) (n := n) (fun _ => (0 : ℂ)) :=
  fun h => h.ne rfl

/-- `GL₁` is commutative. -/
theorem gl_one_comm {R : Type} [CommRing R] (a b : GL (Fin 1) R) : a * b = b * a := by
  ext i j
  fin_cases i
  fin_cases j
  simp [Matrix.mul_apply, mul_comm]

/-- In rank 1, the orbit of `KO v 1` on a coset `t · KO v 1` is that coset alone. -/
theorem orbit_KO_one (v : Pl F) (t : GL (Fin 1) (v.adicCompletion F)) :
    MulAction.orbit (KO v 1) (t : _ ⧸ KO v 1) = {(t : _ ⧸ KO v 1)} := by
  refine Set.eq_singleton_iff_unique_mem.2 ⟨MulAction.mem_orbit_self _, ?_⟩
  rintro y ⟨k, rfl⟩
  change ((k : GL (Fin 1) (v.adicCompletion F)) * t : _ ⧸ KO v 1) = t
  rw [QuotientGroup.eq, gl_one_comm (k : GL (Fin 1) (v.adicCompletion F)) t, _root_.mul_inv_rev,
    mul_assoc, inv_mul_cancel, mul_one]
  exact (KO v 1).inv_mem k.2

/-- In rank 1, the Hecke operator sends the constant function 1 to itself. -/
theorem hecke_one (v : Pl F) (t : GL (Fin 1) (v.adicCompletion F)) (g : G F 1) :
    hecke v t (fun _ => (1 : ℂ)) g = 1 := by
  simp only [hecke, orbit_KO_one, finsum_mem_singleton]

/-- `Sat` pins the parameter: in rank 1, the constant function 1 has Satake parameter `α` at a finite
place `v` if and only if `α = 1`. The forward direction is the negative witness (`α = 2` is refused), the
backward direction the positive one. -/
theorem sat_one_iff (v : Pl F) (α : ℂ) : Sat v (n := 1) (fun _ : G F 1 => (1 : ℂ)) {α} ↔ α = 1 := by
  -- A uniformizer exists at every finite place.
  obtain ⟨ϖ, hϖ⟩ : ∃ ϖ : (v.adicCompletion F)ˣ, Unif v ϖ := by
    obtain ⟨x, hx⟩ := v.valuation_exists_uniformizer F
    have hv : Valued.v (x : v.adicCompletion F) = WithZero.exp (-1 : ℤ) := by
      rw [IsDedekindDomain.HeightOneSpectrum.valuedAdicCompletion_eq_valuation']
      simpa using hx
    have hne : (x : v.adicCompletion F) ≠ 0 := by
      intro h0
      rw [h0, map_zero] at hv
      exact WithZero.zero_ne_coe hv
    exact ⟨Units.mk0 _ hne, by simpa [Unif] using hv⟩
  constructor
  · rintro ⟨-, -, h⟩
    have h1 := h ϖ hϖ 1 le_rfl 1
    rw [hecke_one] at h1
    simpa [Multiset.esymm, Multiset.powersetCard_one] using h1.symm
  · rintro rfl
    refine ⟨rfl, fun _ _ _ => rfl, fun ϖ _ i hi g => ?_⟩
    rw [hecke_one]
    interval_cases i <;> simp [Multiset.esymm, Multiset.powersetCard_one]

/-- Explicit negative witness: the parameter 2 is refused. -/
theorem not_sat_two (v : Pl F) : ¬ Sat v (n := 1) (fun _ : G F 1 => (1 : ℂ)) {2} := by
  rw [sat_one_iff]
  norm_num

end GlnAudit
