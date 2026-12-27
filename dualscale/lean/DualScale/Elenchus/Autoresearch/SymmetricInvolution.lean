/-
# Symmetric relations give involutions; a family of solutions of the law of H61

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. No novelty claim: that the solution
`v(u)` of a symmetric relation `F(u, v) = 0` is an involution is classical.

The law of H61 is `D(u) · D(-u / D(u)) = 1` for a power series `D = 1 + O(u)`. `H61Coefficients.lean` proves
that it holds exactly when `φ(u) = -u / D(u)` is its own inverse under substitution, and gives the affine
solutions `D = 1 - y u`. This file gives many more solutions, over every commutative ring `R`.

For a power series `A`, call *symmetric relation* the equation `t + w + t w A(t w) = 0`; it does not change
when `t` and `w` are exchanged.

What the kernel checks:
  * `SymEq.involution`: if `v` solves `X + v + X v A(X v) = 0` then `v(v(X)) = X`. Proof: substituting
    `X ↦ v` shows that `v(v(X))` solves the relation with `t = v`; by symmetry `X` solves it too; and the
    relation with a given `t = O(X)` has at most one solution, because it is a fixed-point equation for a map
    that gains one power of `X` (`SymEq.unique`);
  * `exists_unique_symEq`: for every `A` the relation has exactly one solution `v`;
  * `law_iff_involution`: the law holds exactly when `-X / D` is an involution, over every `R` (the two
    proofs of `H61Coefficients.lean`, whose ring was `S⟦x⟧`);
  * `family`, `family_unique`: for every `A` there is exactly one unit `D = 1 + O(X)` with
    `D = 1 + X A(-X² / D)`, and it satisfies the law. With `A = y` constant this is the affine solution
    `D = 1 + y X`; `CatalanInvolution.lean` treats `A = X`.

The tools are three facts about congruences modulo `X ^ n` in `R⟦X⟧`: substitution respects them
(`subst_sub_subst_dvd`), a map that gains one power of `X` has exactly one fixed point (`fixed_unique`,
`fixed_exists`), and two series congruent modulo every power of `X` are equal.

What is NOT in this file: that every solution of the law belongs to the family when `2` is not a zero divisor,
and the integrality of the even coefficients. Those are in `OddDetermination.lean`.
-/
import Mathlib.Tactic
import Mathlib.RingTheory.PowerSeries.Substitution
import Mathlib.RingTheory.PowerSeries.Inverse

namespace DualScale.Elenchus.Autoresearch.SymmetricInvolution

open PowerSeries

variable {R : Type*} [CommRing R]

/-! ## Substitution as a ring endomorphism -/

/-- The substitution `f ↦ f(a)` as a ring endomorphism of `R⟦X⟧`. -/
noncomputable def substHom {a : R⟦X⟧} (ha : HasSubst a) : R⟦X⟧ →+* R⟦X⟧ where
  toFun f := f.subst a
  map_one' := by
    have h := map_one (substAlgHom (R := R) ha)
    rwa [coe_substAlgHom] at h
  map_mul' := subst_mul ha
  map_zero' := by
    have h := map_zero (substAlgHom (R := R) ha)
    rwa [coe_substAlgHom] at h
  map_add' := subst_add ha

theorem substHom_apply {a : R⟦X⟧} (ha : HasSubst a) (f : R⟦X⟧) : substHom ha f = f.subst a := rfl

theorem substHom_X {a : R⟦X⟧} (ha : HasSubst a) : substHom ha X = a := by
  rw [substHom_apply]
  exact subst_X ha

theorem substHom_C {a : R⟦X⟧} (ha : HasSubst a) (r : R) : substHom ha (C r) = C r := by
  rw [substHom_apply]
  exact subst_C r

/-- In `R⟦X⟧`, `X` is not a zero divisor. -/
theorem eq_zero_of_X_mul_eq_zero (f : R⟦X⟧) (h : X * f = 0) : f = 0 :=
  X_mul_cancel (by rw [h, mul_zero])

/-! ## Congruences modulo a power of `X` -/

/-- Two series congruent modulo every power of `X` are equal. -/
theorem eq_of_forall_X_pow_dvd_sub {f g : R⟦X⟧} (h : ∀ n, X ^ n ∣ f - g) : f = g := by
  ext n
  have hn := X_pow_dvd_iff.mp (h (n + 1)) n (Nat.lt_succ_self n)
  rw [map_sub, sub_eq_zero] at hn
  exact hn

/-- **Substitution respects congruences**: if `b₁ ≡ b₂` modulo `X ^ N` then `f(b₁) ≡ f(b₂)` modulo `X ^ N`. -/
theorem subst_sub_subst_dvd {N : ℕ} {b₁ b₂ : R⟦X⟧} (h₁ : constantCoeff b₁ = 0)
    (h₂ : constantCoeff b₂ = 0) (h : X ^ N ∣ b₁ - b₂) (f : R⟦X⟧) :
    X ^ N ∣ f.subst b₁ - f.subst b₂ := by
  rw [X_pow_dvd_iff]
  intro m hm
  rw [map_sub, coeff_subst' (HasSubst.of_constantCoeff_zero' h₁),
    coeff_subst' (HasSubst.of_constantCoeff_zero' h₂), sub_eq_zero]
  refine finsum_congr fun d => ?_
  have hd : X ^ N ∣ b₁ ^ d - b₂ ^ d := dvd_trans h (sub_dvd_pow_sub_pow b₁ b₂ d)
  have hc := X_pow_dvd_iff.mp hd m hm
  rw [map_sub, sub_eq_zero] at hc
  rw [hc]

/-- A sequence whose consecutive terms agree modulo `X ^ n` has a limit. -/
theorem exists_limit (s : ℕ → R⟦X⟧) (hs : ∀ n, X ^ n ∣ s (n + 1) - s n) :
    ∃ f : R⟦X⟧, ∀ n, X ^ n ∣ f - s n := by
  have hs' : ∀ n k, X ^ n ∣ s (n + k) - s n := by
    intro n k
    induction k with
    | zero => simp
    | succ k ih =>
      have h1 : X ^ n ∣ s (n + k + 1) - s (n + k) :=
        dvd_trans (pow_dvd_pow X (Nat.le_add_right n k)) (hs (n + k))
      have h2 := dvd_add h1 ih
      rw [sub_add_sub_cancel] at h2
      exact h2
  refine ⟨PowerSeries.mk fun m => coeff m (s (m + 1)), fun n => ?_⟩
  rw [X_pow_dvd_iff]
  intro m hm
  obtain ⟨k, rfl⟩ : ∃ k, n = m + 1 + k := ⟨n - (m + 1), by omega⟩
  have h := X_pow_dvd_iff.mp (hs' (m + 1) k) m (Nat.lt_succ_self m)
  rw [map_sub, sub_eq_zero] at h
  rw [map_sub, coeff_mk, sub_eq_zero]
  exact h.symm

/-! ## Maps that gain one power of `X` -/

/-- `T` gains one power of `X`: congruent arguments modulo `X ^ n` have images congruent modulo
`X ^ (n + 1)`. -/
def Contracts (T : R⟦X⟧ → R⟦X⟧) : Prop :=
  ∀ (n : ℕ) (f g : R⟦X⟧), X ^ n ∣ f - g → X ^ (n + 1) ∣ T f - T g

/-- Such a map has at most one fixed point. -/
theorem fixed_unique (T : R⟦X⟧ → R⟦X⟧) (hT : Contracts T) {f g : R⟦X⟧} (hf : T f = f) (hg : T g = g) :
    f = g := by
  refine eq_of_forall_X_pow_dvd_sub fun n => ?_
  induction n with
  | zero => simp
  | succ n ih =>
    have h := hT n f g ih
    rwa [hf, hg] at h

/-- The iterates of `T`, from zero. -/
noncomputable def iter (T : R⟦X⟧ → R⟦X⟧) : ℕ → R⟦X⟧
  | 0 => 0
  | n + 1 => T (iter T n)

/-- Such a map has a fixed point: the limit of its iterates. -/
theorem fixed_exists (T : R⟦X⟧ → R⟦X⟧) (hT : Contracts T) : ∃ f, T f = f := by
  have hs : ∀ n, X ^ n ∣ iter T (n + 1) - iter T n := by
    intro n
    induction n with
    | zero => simp
    | succ n ih => exact hT n _ _ ih
  obtain ⟨f, hf⟩ := exists_limit (iter T) hs
  refine ⟨f, eq_of_forall_X_pow_dvd_sub fun n => ?_⟩
  have h1 : X ^ (n + 1) ∣ T f - iter T (n + 1) := hT n f _ (hf n)
  have h3 : X ^ (n + 1) ∣ T f - f := by
    have h := dvd_sub h1 (hf (n + 1))
    rwa [sub_sub_sub_cancel_right] at h
  exact dvd_trans (pow_dvd_pow X (Nat.le_succ n)) h3

/-! ## The symmetric relation -/

/-- The symmetric relation `t + w + t w A(t w) = 0`. -/
def SymEq (A t w : R⟦X⟧) : Prop := t + w + t * w * A.subst (t * w) = 0

/-- The relation is symmetric. -/
theorem SymEq.symm {A t w : R⟦X⟧} (h : SymEq A t w) : SymEq A w t := by
  unfold SymEq at h ⊢
  rw [mul_comm w t, add_comm w t]
  exact h

/-- For `t = O(X)`, the relation is the fixed-point equation of a map that gains one power of `X`. -/
theorem contracts_sym (A : R⟦X⟧) {t : R⟦X⟧} (ht : constantCoeff t = 0) :
    Contracts (fun w : R⟦X⟧ => -t - t * w * A.subst (t * w)) := by
  intro n f g h
  obtain ⟨t₁, rfl⟩ : X ∣ t := X_dvd_iff.mpr ht
  have hc : ∀ w : R⟦X⟧, constantCoeff (X * t₁ * w) = 0 := fun w => by simp
  have hq : X ^ n ∣ X * t₁ * f - X * t₁ * g := by
    rw [← mul_sub]
    exact dvd_mul_of_dvd_right h _
  have hprod := dvd_mul_sub_mul h (subst_sub_subst_dvd (hc f) (hc g) hq A)
  show X ^ (n + 1) ∣ (-(X * t₁) - X * t₁ * f * A.subst (X * t₁ * f))
    - (-(X * t₁) - X * t₁ * g * A.subst (X * t₁ * g))
  have e : (-(X * t₁) - X * t₁ * f * A.subst (X * t₁ * f))
      - (-(X * t₁) - X * t₁ * g * A.subst (X * t₁ * g))
      = X * (f * A.subst (X * t₁ * f) - g * A.subst (X * t₁ * g)) * (-t₁) := by ring
  rw [e, pow_succ']
  exact dvd_mul_of_dvd_left (mul_dvd_mul_left X hprod) _

/-- For `t = O(X)` the relation has at most one solution `w`. -/
theorem SymEq.unique {A t w₁ w₂ : R⟦X⟧} (ht : constantCoeff t = 0) (h₁ : SymEq A t w₁)
    (h₂ : SymEq A t w₂) : w₁ = w₂ := by
  unfold SymEq at h₁ h₂
  refine fixed_unique _ (contracts_sym A ht) ?_ ?_
  · show -t - t * w₁ * A.subst (t * w₁) = w₁
    linear_combination (-1 : R⟦X⟧) * h₁
  · show -t - t * w₂ * A.subst (t * w₂) = w₂
    linear_combination (-1 : R⟦X⟧) * h₂

/-- A solution of the relation with `t = X` has no constant term. -/
theorem SymEq.constantCoeff_eq_zero {A v : R⟦X⟧} (h : SymEq A X v) : constantCoeff v = 0 := by
  have h' := congrArg constantCoeff h
  simpa using h'

/-- Substituting `X ↦ v` in the relation between `X` and `v`. -/
theorem SymEq.subst_self {A v : R⟦X⟧} (hv : constantCoeff v = 0) (h : SymEq A X v) :
    SymEq A v (v.subst v) := by
  have ha : HasSubst v := HasSubst.of_constantCoeff_zero' hv
  have hXv : HasSubst (X * v) := HasSubst.of_constantCoeff_zero' (by simp)
  unfold SymEq at h ⊢
  have h' := congrArg (substHom ha) h
  rw [map_add, map_add, map_mul, map_mul, substHom_X, map_zero] at h'
  have hc : substHom ha (A.subst (X * v)) = A.subst (v * v.subst v) := by
    rw [substHom_apply, subst_comp_subst_apply hXv ha, ← substHom_apply ha (X * v), map_mul,
      substHom_X, substHom_apply]
  rw [hc] at h'
  exact h'

/-- **A solution of a symmetric relation is an involution**: `v(v(X)) = X`. -/
theorem SymEq.involution {A v : R⟦X⟧} (h : SymEq A X v) : v.subst v = X :=
  SymEq.unique h.constantCoeff_eq_zero (h.subst_self h.constantCoeff_eq_zero) h.symm

/-- For every `A` the symmetric relation has exactly one solution. -/
theorem exists_unique_symEq (A : R⟦X⟧) : ∃! v : R⟦X⟧, SymEq A X v := by
  have hX : constantCoeff (X : R⟦X⟧) = 0 := constantCoeff_X
  obtain ⟨v, hv⟩ := fixed_exists _ (contracts_sym A hX)
  have hsol : SymEq A X v := by
    unfold SymEq
    have hv' : -X - X * v * A.subst (X * v) = v := hv
    linear_combination (-1 : R⟦X⟧) * hv'
  exact ⟨v, hsol, fun w hw => SymEq.unique hX hw hsol⟩

/-! ## The law of H61, over any commutative ring -/

/-- If `φ = -X W` is its own inverse and `D W = 1`, then `D(u) D(φ(u)) = 1`. -/
theorem law_of_involution {D W : R⟦X⟧} (hDW : D * W = 1) (hinv : (-X * W).subst (-X * W) = X) :
    D * D.subst (-X * W) = 1 := by
  have ha : HasSubst (-X * W) := HasSubst.of_constantCoeff_zero' (by simp)
  have h1 : substHom ha D * substHom ha W = 1 := by rw [← map_mul, hDW, map_one]
  have h4 : substHom ha (-X * W) = X := hinv
  rw [map_mul, map_neg, substHom_X] at h4
  have hE : W * substHom ha W = 1 := by
    have hz : X * (W * substHom ha W - 1) = 0 := by linear_combination h4
    exact sub_eq_zero.mp (eq_zero_of_X_mul_eq_zero _ hz)
  show D * substHom ha D = 1
  linear_combination (-(D * substHom ha D)) * hE + (substHom ha D * substHom ha W) * hDW + h1

/-- Conversely, the law makes `φ = -X W` its own inverse. -/
theorem involution_of_law {D W : R⟦X⟧} (hDW : D * W = 1) (law : D * D.subst (-X * W) = 1) :
    (-X * W).subst (-X * W) = X := by
  have ha : HasSubst (-X * W) := HasSubst.of_constantCoeff_zero' (by simp)
  have h1 : substHom ha D * substHom ha W = 1 := by rw [← map_mul, hDW, map_one]
  have h2 : D * substHom ha D = 1 := law
  have h3 : substHom ha W = D := by linear_combination D * h1 - substHom ha W * h2
  show substHom ha (-X * W) = X
  rw [map_mul, map_neg, substHom_X, h3]
  linear_combination X * hDW

/-- The law of H61 for a unit `D` of `R⟦X⟧`: `D(u) · D(-u / D(u)) = 1`. For `R = S⟦x⟧` this is, word for
word, the hypothesis of `H61Coefficients.coeff_tower`. -/
def Law (D : R⟦X⟧ˣ) : Prop :=
  (D : R⟦X⟧) * (D : R⟦X⟧).subst (-X * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)) = 1

/-- The law holds exactly when `-X / D` is an involution. -/
theorem law_iff_involution (D : R⟦X⟧ˣ) :
    Law D ↔ (-X * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)).subst (-X * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)) = X :=
  ⟨involution_of_law (Units.mul_inv D), law_of_involution (Units.mul_inv D)⟩

/-- The unit with value `D` and inverse `W`. -/
noncomputable def unitOf {D W : R⟦X⟧} (h : D * W = 1) : R⟦X⟧ˣ :=
  ⟨D, W, h, by rw [mul_comm]; exact h⟩

theorem unitOf_val {D W : R⟦X⟧} (h : D * W = 1) : ((unitOf h : R⟦X⟧ˣ) : R⟦X⟧) = D := rfl

theorem unitOf_inv {D W : R⟦X⟧} (h : D * W = 1) : (((unitOf h)⁻¹ : R⟦X⟧ˣ) : R⟦X⟧) = W := rfl

/-! ## The family `D = 1 + X A(-X² / D)` -/

/-- The fixed-point equation of the family, written for `W = 1 / D`: `W = 1 - X W A(-X² W)`. -/
def IsFix (A W : R⟦X⟧) : Prop := W = 1 - X * W * A.subst (-X ^ 2 * W)

/-- The equation of the family is the fixed-point equation of a map that gains one power of `X`. -/
theorem contracts_fix (A : R⟦X⟧) :
    Contracts (fun W : R⟦X⟧ => 1 - X * W * A.subst (-X ^ 2 * W)) := by
  intro n f g h
  have hc : ∀ w : R⟦X⟧, constantCoeff (-X ^ 2 * w) = 0 := fun w => by simp
  have hq : X ^ n ∣ -X ^ 2 * f - -X ^ 2 * g := by
    rw [← mul_sub]
    exact dvd_mul_of_dvd_right h _
  have hprod := dvd_mul_sub_mul h (subst_sub_subst_dvd (hc f) (hc g) hq A)
  show X ^ (n + 1) ∣ (1 - X * f * A.subst (-X ^ 2 * f)) - (1 - X * g * A.subst (-X ^ 2 * g))
  have e : (1 - X * f * A.subst (-X ^ 2 * f)) - (1 - X * g * A.subst (-X ^ 2 * g))
      = X * (f * A.subst (-X ^ 2 * f) - g * A.subst (-X ^ 2 * g)) * (-1) := by ring
  rw [e, pow_succ']
  exact dvd_mul_of_dvd_left (mul_dvd_mul_left X hprod) _

/-- For every `A` the equation of the family has a solution. -/
theorem exists_isFix (A : R⟦X⟧) : ∃ W, IsFix A W := by
  obtain ⟨W, hW⟩ := fixed_exists _ (contracts_fix A)
  exact ⟨W, hW.symm⟩

/-- The solution is unique. -/
theorem IsFix.unique {A W W' : R⟦X⟧} (h : IsFix A W) (h' : IsFix A W') : W = W' :=
  fixed_unique _ (contracts_fix A) h.symm h'.symm

/-- `W` is the inverse of `D = 1 + X A(-X² W)`. -/
theorem IsFix.mul_eq_one {A W : R⟦X⟧} (h : IsFix A W) : (1 + X * A.subst (-X ^ 2 * W)) * W = 1 := by
  unfold IsFix at h
  linear_combination h

/-- `W = 1 + O(X)`. -/
theorem IsFix.constantCoeff {A W : R⟦X⟧} (h : IsFix A W) : constantCoeff W = 1 := by
  unfold IsFix at h
  have h' := congrArg PowerSeries.constantCoeff h
  simpa using h'

/-- `v = -X W` solves the symmetric relation of `A`. -/
theorem IsFix.symEq {A W : R⟦X⟧} (h : IsFix A W) : SymEq A X (-X * W) := by
  unfold IsFix at h
  unfold SymEq
  have e : X * (-X * W) = -X ^ 2 * W := by ring
  rw [e]
  linear_combination (-X : R⟦X⟧) * h

/-- So `-X W` is an involution. -/
theorem IsFix.involution {A W : R⟦X⟧} (h : IsFix A W) : (-X * W).subst (-X * W) = X :=
  h.symEq.involution

/-- And `D = 1 + X A(-X² W)` satisfies the law. -/
theorem IsFix.law {A W : R⟦X⟧} (h : IsFix A W) :
    (1 + X * A.subst (-X ^ 2 * W)) * (1 + X * A.subst (-X ^ 2 * W)).subst (-X * W) = 1 :=
  law_of_involution h.mul_eq_one h.involution

/-- **The family.** For every power series `A`, over every commutative ring, there is a unit `D = 1 + O(X)`
with `D = 1 + X A(-X² / D)`, and it satisfies the law of H61. -/
theorem family (A : R⟦X⟧) :
    ∃ D : R⟦X⟧ˣ, constantCoeff (D : R⟦X⟧) = 1 ∧ Law D ∧
      (D : R⟦X⟧) = 1 + X * A.subst (-X ^ 2 * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)) := by
  obtain ⟨W, hW⟩ := exists_isFix A
  refine ⟨unitOf hW.mul_eq_one, ?_, hW.law, rfl⟩
  show constantCoeff (1 + X * A.subst (-X ^ 2 * W)) = 1
  simp

/-- The member of the family attached to `A` is unique. -/
theorem family_unique (A : R⟦X⟧) (D D' : R⟦X⟧ˣ)
    (h : (D : R⟦X⟧) = 1 + X * A.subst (-X ^ 2 * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)))
    (h' : (D' : R⟦X⟧) = 1 + X * A.subst (-X ^ 2 * ((D'⁻¹ : R⟦X⟧ˣ) : R⟦X⟧))) : D = D' := by
  have fix : ∀ E : R⟦X⟧ˣ, (E : R⟦X⟧) = 1 + X * A.subst (-X ^ 2 * ((E⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)) →
      IsFix A ((E⁻¹ : R⟦X⟧ˣ) : R⟦X⟧) := by
    intro E hE
    unfold IsFix
    have hEW : (E : R⟦X⟧) * ((E⁻¹ : R⟦X⟧ˣ) : R⟦X⟧) = 1 := Units.mul_inv E
    linear_combination (-((E⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)) * hE + hEW
  have hW : ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧) = ((D'⁻¹ : R⟦X⟧ˣ) : R⟦X⟧) := (fix D h).unique (fix D' h')
  have hinv : D⁻¹ = D'⁻¹ := Units.ext hW
  exact inv_injective hinv

/-- The affine solutions are the members with `A` constant: `A = y` gives `D = 1 + y X`. -/
theorem family_const (y : R) (D : R⟦X⟧ˣ)
    (h : (D : R⟦X⟧) = 1 + X * (C y : R⟦X⟧).subst (-X ^ 2 * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧))) :
    (D : R⟦X⟧) = 1 + C y * X := by
  have hs : HasSubst (-X ^ 2 * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)) := HasSubst.of_constantCoeff_zero' (by simp)
  rw [← substHom_apply hs, substHom_C] at h
  rw [h]
  ring

end DualScale.Elenchus.Autoresearch.SymmetricInvolution

section AxiomCheck
open DualScale.Elenchus.Autoresearch.SymmetricInvolution
#print axioms eq_of_forall_X_pow_dvd_sub
#print axioms subst_sub_subst_dvd
#print axioms exists_limit
#print axioms fixed_unique
#print axioms fixed_exists
#print axioms SymEq.symm
#print axioms contracts_sym
#print axioms SymEq.unique
#print axioms SymEq.subst_self
#print axioms SymEq.involution
#print axioms exists_unique_symEq
#print axioms law_of_involution
#print axioms involution_of_law
#print axioms law_iff_involution
#print axioms contracts_fix
#print axioms exists_isFix
#print axioms IsFix.unique
#print axioms IsFix.mul_eq_one
#print axioms IsFix.symEq
#print axioms IsFix.involution
#print axioms IsFix.law
#print axioms family
#print axioms family_unique
#print axioms family_const
end AxiomCheck
