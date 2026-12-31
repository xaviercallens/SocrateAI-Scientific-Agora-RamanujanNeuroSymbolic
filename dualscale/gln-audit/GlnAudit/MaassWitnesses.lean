/-
Witnesses for the definitions behind the clause `GeneralLinearForms.Main.Laplace` of the theorem
`ramanujan_selberg` of `Challenge.lean` (constantterm/gln): `CuspFn`, `MaassFn`, `InfAt`, `LapFn`.

`Laplace` says: for every Maass cusp function `φ` on `GL_n(ℝ)` of level `N`, the spectral parameters are
purely imaginary, and its Laplace eigenvalue is at least `(n³ - n)/24` (for `n = 2` this is Selberg's 1/4).
The question here is not whether `Laplace` is true, but whether its definitions sort functions the way their
names say, so that the clause is neither empty nor trivial.

* Rank 1 (where `(n³ - n)/24 = 0`): the constant function 1 is a Maass cusp function of every level, its
  parameter is exactly `{0}`, its eigenvalue is 0, and every cusp function of rank 1 is constant. So the rank-1
  instance of `Laplace` is inhabited and pins the expected values.
* Rank n ≥ 2: the constant function 1 is not a cusp function (its constant term along the first unipotent
  block is the volume `N^k` of the box, not 0), hence not a Maass or Laplace cusp function.
* A reading note made checkable: `CuspFn` asks for invariance under the full orthogonal group `O(n)` on the
  right, reflections included. For `n = 2` this keeps only the even Maass forms (`f(-z̄) = f(z)`); the odd
  ones are outside the classical clause (the adelic clause `SelbergConj` uses `SO(n)` instead).

Nothing here bears on rank n ≥ 2 positively: no Maass cusp form of rank 2 is constructed (none is known in
closed form), so these witnesses do not show that `Laplace` has content in rank 2.
-/
import GlnAudit.MaassSlice

open MeasureTheory Matrix

namespace GlnAudit.Maass

open RamanujanSelberg GeneralLinearForms.ClassicalForms

section lie

variable {n : ℕ} {𝕜 : Type} [RCLike 𝕜] {H : Type} [Group H] (j : GL (Fin n) 𝕜 →* H)

theorem lie_const (X : Matrix (Fin n) (Fin n) 𝕜) (c : ℂ) (g : H) : lie j X (fun _ => c) g = 0 := by
  simp [lie]

theorem elementaryLieDerivative_const (a b : Fin n) (c : ℂ) (g : H) :
    elementaryLieDerivative j a b (fun _ => c) g = 0 := by
  simp [elementaryLieDerivative, lie_const]

theorem elementaryLieDerivative_const_fun (a b : Fin n) (c : ℂ) :
    elementaryLieDerivative j a b (fun _ => c) = fun _ => 0 :=
  funext (elementaryLieDerivative_const j a b c)

end lie

/-- In rank 1 the Capelli operator multiplies a constant by `u`. -/
theorem capelli_one_const {𝕜 : Type} [RCLike 𝕜] {H : Type} [Group H] (j : GL (Fin 1) 𝕜 →* H) (u c : ℂ)
    (g : H) : capelli j u (fun _ => c) g = u * c := by
  unfold capelli
  rw [Fintype.sum_subsingleton _ (1 : Equiv.Perm (Fin 1))]
  rw [show List.finRange 1 = [0] by decide]
  simp [elementaryLieDerivative_const]

/-- Rank 1, positive: the constant function 1 is a cusp function of every level (the cuspidality clause is
empty in rank 1, as for Hecke characters). -/
theorem cuspFn_one_const (N : ℕ) : CuspFn N (fun _ : GL (Fin 1) ℝ => (1 : ℂ)) where
  hn := fun _ _ _ _ => rfl
  inv := fun _ _ _ => rfl
  bdd := ⟨1, fun _ => by simp⟩
  cusp := fun _ _ _ h1 _ => absurd h1 (by omega)
  ne := fun h => by
    have h1 := congrFun h 1
    simp at h1

/-- Rank 1: every cusp function is constant (`O(1)` times the scalars is all of `GL_1(ℝ)`). -/
theorem cuspFn_one_eq_const {N : ℕ} {φ : GL (Fin 1) ℝ → ℂ} (h : CuspFn N φ) (g : GL (Fin 1) ℝ) :
    φ g = φ 1 := by
  have key := h.hn 1 g ((g.val 0 0) ^ 2) (by
    ext i k
    fin_cases i
    fin_cases k
    simp [Matrix.mul_apply, sq])
  simpa using key

/-- Rank 1, positive: the constant function 1 has infinitesimal character `{0}`. -/
theorem infAt_one_const (c : ℂ) : InfAt (MonoidHom.id (GL (Fin 1) ℝ)) (fun _ => c) {0} := by
  refine ⟨by simp, fun _ => ⟨fun _ => c, contDiffOn_const, fun _ => rfl⟩, fun u g => ?_⟩
  rw [capelli_one_const]
  simp

theorem maassFn_one_const {N : ℕ} (hN : N ≠ 0) : MaassFn N {0} (fun _ : GL (Fin 1) ℝ => (1 : ℂ)) :=
  ⟨Nat.one_pos, hN, cuspFn_one_const N, infAt_one_const 1⟩

/-- Rank 1: `MaassFn` pins the parameter of the constant function: it is `{0}` and nothing else. -/
theorem maassFn_one_const_iff {N : ℕ} (hN : N ≠ 0) (l : Multiset ℂ) :
    MaassFn N l (fun _ : GL (Fin 1) ℝ => (1 : ℂ)) ↔ l = {0} := by
  constructor
  · rintro ⟨-, -, -, hcard, -, hcap⟩
    obtain ⟨z, rfl⟩ := Multiset.card_eq_one.1 hcard
    have h := hcap 0 1
    rw [capelli_one_const] at h
    have hz : z = 0 := by
      simp at h
      first
        | exact h.symm
        | exact h
    rw [hz]
  · rintro rfl
    exact maassFn_one_const hN

/-- Rank 1, positive: the constant function 1 is a Laplace cusp function with eigenvalue 0, the bound
`(1³ - 1)/24 = 0` of `Laplace`. -/
theorem lapFn_one_const {N : ℕ} (hN : N ≠ 0) : LapFn N 0 (fun _ : GL (Fin 1) ℝ => (1 : ℂ)) := by
  refine ⟨Nat.one_pos, hN, cuspFn_one_const N,
    ⟨fun _ => ⟨fun _ => 1, contDiffOn_const, fun _ => rfl⟩, fun g => ?_⟩⟩
  simp [glLaplacian, elementaryLieDerivative_const_fun, elementaryLieDerivative_const]

/-- Rank n ≥ 2, negative: the constant function 1 is not a cusp function. Its integral over the box of the
first unipotent block is the volume of the box, which is positive. -/
theorem not_cuspFn_const {n : ℕ} (hn : 2 ≤ n) {N : ℕ} (hN : N ≠ 0) :
    ¬ CuspFn N (fun _ : GL (Fin n) ℝ => (1 : ℂ)) := by
  intro h
  have h1 := h.cusp 1 1 Nat.one_pos (by omega) 1
  have hvol : (volume (Set.Icc (0 : Blk n 1 → ℝ) (fun _ => (N : ℝ)))).toReal ≠ 0 := by
    rw [Real.volume_Icc_pi_toReal (fun _ => by positivity)]
    refine (Finset.prod_pos fun _ _ => ?_).ne'
    simp only [Pi.zero_apply, sub_zero]
    exact_mod_cast Nat.pos_of_ne_zero hN
  apply hvol
  have h2 : ∫ _x in Set.Icc (0 : Blk n 1 → ℝ) (fun _ => (N : ℝ)), (1 : ℂ) = 0 := h1
  rw [setIntegral_const] at h2
  have h3 := congrArg Complex.re h2
  simpa [Measure.real] using h3

theorem not_maassFn_const {n : ℕ} (hn : 2 ≤ n) (N : ℕ) (l : Multiset ℂ) :
    ¬ MaassFn N l (fun _ : GL (Fin n) ℝ => (1 : ℂ)) :=
  fun h => not_cuspFn_const hn h.2.1 h.2.2.1

theorem not_lapFn_const {n : ℕ} (hn : 2 ≤ n) (N : ℕ) (c : ℂ) :
    ¬ LapFn N c (fun _ : GL (Fin n) ℝ => (1 : ℂ)) :=
  fun h => not_cuspFn_const hn h.2.1 h.2.2.1

/-- Reading note: `CuspFn` forces invariance under every orthogonal matrix on the right, reflections
included. For `n = 2` this is the evenness `f(-z̄) = f(z)` of a Maass form on the upper half-plane. -/
theorem cuspFn_orthogonal_invariant {n N : ℕ} {φ : GL (Fin n) ℝ → ℂ} (h : CuspFn N φ) (o : GL (Fin n) ℝ)
    (ho : o.val * o.valᵀ = 1) (g : GL (Fin n) ℝ) : φ (g * o) = φ g :=
  h.hn g o 1 (by rw [ho, one_smul])

end GlnAudit.Maass
