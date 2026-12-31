/-
Copyright (c) 2026 the anonymous author of constantterm/gln. Licensed under the Apache License 2.0
(see LICENSE-gln in this directory).

Extract of `Challenge.lean` of https://github.com/constantterm/gln, commit
9924a353b78b2920c20fdf585ae0e302d6206451 (parent 2e2c0bfdd88e, the commit checked by A. V. Sutherland),
lines 3905-3976: namespace `RamanujanSelberg`, from the matrices to the definition `Sat`.

Changes made by SocrateAI Lab (Apache-2.0, section 4(b)):
  * the file options and `open` lines of `Challenge.lean` (its preamble and the head of the section
    that holds this namespace) are copied above the extract;
  * `blk_mul`, stated without proof in the challenge, is proved here;
  * the definitions after `Sat` (`IsUOperatorEigenfunction` and the infinite places) are left out.
Nothing else is changed: the definitions below are the challenge's, character for character.
-/
import Mathlib

set_option autoImplicit false
set_option maxSynthPendingDepth 3
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 400000
set_option linter.all false

open NumberField IsDedekindDomain MeasureTheory Matrix Complex Filter
open NumberField.InfinitePlace.Completion
open scoped ContDiff Classical

noncomputable section

namespace RamanujanSelberg

section matrices

variable {A B : Type} [CommRing A] [CommRing B] {n : ℕ}

def emb (ι : A →ₙ+* B) : GL (Fin n) A →* GL (Fin n) B := Units.map
  { toFun := fun g : Matrix (Fin n) (Fin n) A => (1 + (g - 1).map ι : Matrix (Fin n) (Fin n) B)
    map_one' := by simp
    map_mul' := fun g h => by
      have : g * h - 1 = (g - 1) + (h - 1) + (g - 1) * (h - 1) := by noncomm_ring
      rw [this, Matrix.map_add _ (map_add ι), Matrix.map_add _ (map_add ι), Matrix.map_mul]; noncomm_ring }

abbrev Blk (n i : ℕ) : Type := {p : Fin n × Fin n // p.1.val < i ∧ i ≤ p.2.val}

def blk {i : ℕ} (x : Blk n i → A) : Matrix (Fin n) (Fin n) A :=
  of fun a b => if h : a.val < i ∧ i ≤ b.val then x ⟨(a, b), h⟩ else 0

-- MODIFICATION (SocrateAI Lab) : dans `Challenge.lean`, ce lemme est énoncé sans preuve (la preuve est
-- dans la solution). Ici il est démontré, pour que les témoins ne dépendent d'aucun trou.
theorem blk_mul {i : ℕ} (x y : Blk n i → A) : blk x * blk y = 0 := by
  ext a c
  simp only [blk, Matrix.mul_apply, Matrix.of_apply, Matrix.zero_apply]
  refine Finset.sum_eq_zero fun b _ => ?_
  by_cases h1 : a.val < i ∧ i ≤ b.val
  · by_cases h2 : b.val < i ∧ i ≤ c.val
    · exact absurd h2.1 (Nat.not_lt.2 h1.2)
    · simp [h2]
  · simp [h1]

def uni {i : ℕ} (x : Blk n i → A) : GL (Fin n) A :=
  ⟨1 + blk x, 1 - blk x, by simp [add_mul, mul_sub, blk_mul], by simp [mul_add, sub_mul, blk_mul]⟩

def blockScalarDiagonal (i : ℕ) (t : Aˣ) : GL (Fin n) A :=
  ⟨diagonal fun a => if a.val < i then t else 1, diagonal fun a => if a.val < i then ↑t⁻¹ else 1,
    by rw [diagonal_mul_diagonal, ← diagonal_one]; congr; ext a; split_ifs <;> simp,
    by rw [diagonal_mul_diagonal, ← diagonal_one]; congr; ext a; split_ifs <;> simp⟩

end matrices

variable (F : Type) [Field F] [NumberField F]

abbrev Ad := AdeleRing (𝓞 F) F

abbrev Pl := HeightOneSpectrum (𝓞 F)

abbrev G (n : ℕ) := GL (Fin n) (Ad F)

instance instMeasurableSpaceForallBlkAd (n i : ℕ) : MeasurableSpace (Blk n i → Ad F) := borel _

variable {F} {n : ℕ}

structure IsCuspForm (φ : G F n → ℂ) : Prop where
  cont : Continuous φ
  inv : ∀ (γ : GL (Fin n) F) g, φ (GeneralLinearGroup.map (algebraMap F (Ad F)) γ * g) = φ g
  cen : ∀ z : (Ad F)ˣ, ∃ c : ℂ, ∀ g, φ (blockScalarDiagonal n z * g) = c * φ g
  bdd : ∃ C, ∀ g, ‖φ g‖ ≤ C
  cusp : ∀ i, 0 < i → i < n → ∀ (μ : Measure (Blk n i → Ad F)) [μ.IsAddHaarMeasure] (D : Set (Blk n i → Ad F)),
    IsAddFundamentalDomain (AddSubgroup.pi Set.univ fun _ : Blk n i => AdeleRing.principalSubgroup (𝓞 F) F) D μ →
    ∀ g, ∫ x in D, φ (uni x * g) ∂μ = 0
  ne : φ ≠ 0

section finite

variable (v : Pl F)

def q : ℝ := Ideal.absNorm v.asIdeal

def Unif (ϖ : (v.adicCompletion F)ˣ) : Prop := Valued.v ϖ.val = WithZero.exp (-1 : ℤ)

def finitePlaceEmbedding : GL (Fin n) (v.adicCompletion F) →* G F n := emb
  { toFun := fun x => (0, RestrictedProduct.single (fun w : Pl F => w.adicCompletionIntegers F) v x)
    map_zero' := Prod.ext rfl (RestrictedProduct.single_zero ..)
    map_add' := fun x y => Prod.ext (add_zero _).symm (RestrictedProduct.single_add ..)
    map_mul' := fun x y => Prod.ext (mul_zero _).symm (by
      refine Eq.trans ?_ (RestrictedProduct.single_mul ..); rw [RestrictedProduct.single_eq_same]) }

def KO (n : ℕ) : Subgroup (GL (Fin n) (v.adicCompletion F)) :=
  (GeneralLinearGroup.map (v.adicCompletionIntegers F).subtype).range

def hecke (t : GL (Fin n) (v.adicCompletion F)) (φ : G F n → ℂ) (g : G F n) : ℂ :=
  ∑ᶠ h ∈ MulAction.orbit (KO v n) (t : _ ⧸ KO v n), φ (g * finitePlaceEmbedding v h.out)

def Sat (φ : G F n → ℂ) (a : Multiset ℂ) : Prop := a.card = n ∧ (∀ k ∈ KO v n, ∀ g, φ (g * finitePlaceEmbedding v k) = φ g) ∧
  ∀ ϖ, Unif v ϖ → ∀ i ≤ n, ∀ g, hecke v (blockScalarDiagonal i ϖ) φ g = √(q v) ^ (i * (n - i)) * a.esymm i * φ g

end finite

end RamanujanSelberg

end
