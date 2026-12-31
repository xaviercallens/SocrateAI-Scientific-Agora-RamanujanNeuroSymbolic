/-
Copyright (c) 2026 the anonymous author of constantterm/gln. Licensed under the Apache License 2.0
(see LICENSE-gln in this directory).

Second extract of `Challenge.lean` of https://github.com/constantterm/gln, commit
9924a353b78b2920c20fdf585ae0e302d6206451: the definitions behind the clause `GeneralLinearForms.Main.Laplace`
of the theorem `ramanujan_selberg` (Selberg's eigenvalue conjecture and its GL_n form). Copied lines:
  * 3988-4016   `RamanujanSelberg`, section `infinite` (smoothness, Lie derivatives, Capelli operator, `InfAt`);
  * 4098-4116   `GeneralLinearForms.SatakeSystemBackground.IsSpecialOrthogonalInvariant` (only so that the
                namespace opened by the next sections exists);
  * 4153-4180   `GeneralLinearForms.ClassicalForms`: `integralToRealGL`, `CuspFn`, `MaassFn`;
  * 4220-4241   `GeneralLinearForms.ClassicalForms`: `glLaplacian`, `LapAt`, `LapFn`;
  * 4255-4264 and 4274-4281   `GeneralLinearForms.Main`: `Laplace` (lines 4266-4272, the adelic
                `SelbergConj`, are left out: they need definitions outside this extract).

Changes made by SocrateAI Lab (Apache-2.0, section 4(b)): the file options, the `open` lines of the
preamble and the `variable` lines of the namespace `RamanujanSelberg` (lines 3935 and 3945 of the
challenge) are repeated above the first excerpt, because they do not carry over from `RamanujanSlice.lean`.
Nothing else is changed: the definitions below are the challenge's, character for character.
-/
import GlnAudit.RamanujanSlice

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

variable (F : Type) [Field F] [NumberField F]

variable {F} {n : ℕ}

section infinite

variable {𝕜 : Type} [RCLike 𝕜]

def infinitePlaceEmbedding (w : InfinitePlace F) (e : w.Completion ≃+* 𝕜) : GL (Fin n) 𝕜 →* G F n := emb
  { toFun := fun x => (Pi.single (M := fun w : InfinitePlace F => w.Completion) w (e.symm x), 0)
    map_zero' := Prod.ext (by simp; rfl) rfl
    map_add' := fun x y => Prod.ext (by rw [map_add]; exact Pi.single_add ..) (add_zero _).symm
    map_mul' := fun x y => Prod.ext (by rw [map_mul]; exact Pi.single_mul ..) (mul_zero _).symm }

variable {H : Type} [Group H] (j : GL (Fin n) 𝕜 →* H)

def SmoothAt (φ : H → ℂ) : Prop := ∀ g, ∃ Φ : (Fin n → Fin n → 𝕜) → ℂ,
  ContDiffOn ℝ ∞ Φ {x | (Matrix.of x).det ≠ 0} ∧ ∀ h, φ (g * j h) = Φ h.val

def lie (X : Matrix (Fin n) (Fin n) 𝕜) (φ : H → ℂ) (g : H) : ℂ :=
  deriv (fun t : ℝ => φ (g * j (Matrix.isUnit_exp ((t : 𝕜) • X)).unit)) 0

def elementaryLieDerivative (a b : Fin n) (φ : H → ℂ) (g : H) : ℂ :=
  (lie j (single a b 1) φ g - I * lie j (single a b RCLike.I) φ g) / Module.finrank ℝ 𝕜

def capelli (u : ℂ) (φ : H → ℂ) (g : H) : ℂ := ∑ σ : Equiv.Perm (Fin n), (σ.sign : ℤ) *
  (List.finRange n).foldr
    (fun b f x => elementaryLieDerivative j (σ b) b f x + if σ b = b then (u + ((n : ℂ) - 1) / 2 - b.val) * f x else 0) φ g

def InfAt (φ : H → ℂ) (l : Multiset ℂ) : Prop := l.card = n ∧ SmoothAt j φ ∧
  ∀ u g, capelli j u φ g = (l.map (u + ·)).prod * φ g

end infinite

end RamanujanSelberg

end

section

open NumberField IsDedekindDomain RamanujanSelberg Matrix
open scoped Classical

namespace GeneralLinearForms.SatakeSystemBackground

section

variable {F : Type} [Field F] [NumberField F] {n : ℕ}

def IsSpecialOrthogonalInvariant {H : Type} [Group H] (j : GL (Fin n) ℝ →* H) (φ : H → ℂ) : Prop :=
  ∀ o : GL (Fin n) ℝ, o.val * o.valᵀ = 1 → o.val.det = 1 → ∀ g, φ (g * j o) = φ g

end

end GeneralLinearForms.SatakeSystemBackground

end

section

open NumberField Complex RamanujanSelberg Matrix MeasureTheory
open scoped ComplexConjugate Classical MatrixGroups

noncomputable section

namespace GeneralLinearForms.ClassicalForms

open GeneralLinearForms.SatakeSystemBackground

abbrev integralToRealGL {n : ℕ} (γ : SpecialLinearGroup (Fin n) ℤ) : GL (Fin n) ℝ := SpecialLinearGroup.mapGL ℝ γ

structure CuspFn {n : ℕ} (N : ℕ) (φ : GL (Fin n) ℝ → ℂ) : Prop where
  hn : ∀ (g o : GL (Fin n) ℝ) (t : ℝ), o.val * o.valᵀ = t • 1 → φ (g * o) = φ g
  inv : ∀ γ : SpecialLinearGroup (Fin n) ℤ, (∀ a b, (N : ℤ) ∣ (γ.val - 1) a b) → ∀ g, φ (integralToRealGL γ * g) = φ g
  bdd : ∃ C, ∀ g, ‖φ g‖ ≤ C
  cusp : ∀ (σ : SpecialLinearGroup (Fin n) ℤ) i, 0 < i → i < n → ∀ g, ∫ x in Set.Icc (0 : Blk n i → ℝ) fun _ => N, φ (integralToRealGL σ * uni x * g) = 0
  ne : φ ≠ 0

def MaassFn {n : ℕ} (N : ℕ) (l : Multiset ℂ) (φ : GL (Fin n) ℝ → ℂ) : Prop := 0 < n ∧ N ≠ 0 ∧ CuspFn N φ ∧ InfAt (MonoidHom.id _) φ l

end GeneralLinearForms.ClassicalForms

end

end

section

open NumberField Complex RamanujanSelberg Matrix
open scoped Classical

noncomputable section

namespace GeneralLinearForms.ClassicalForms

open GeneralLinearForms.SatakeSystemBackground

def glLaplacian {n : ℕ} {H : Type} [Group H] (j : GL (Fin n) ℝ →* H) (φ : H → ℂ) (g : H) : ℂ := -(1 / 2) * ∑ a, ∑ b, elementaryLieDerivative j a b (elementaryLieDerivative j b a φ) g

def LapAt {n : ℕ} {H : Type} [Group H] (j : GL (Fin n) ℝ →* H) (φ : H → ℂ) (c : ℂ) : Prop := SmoothAt j φ ∧ ∀ g, glLaplacian j φ g = c * φ g

def LapFn {n : ℕ} (N : ℕ) (c : ℂ) (φ : GL (Fin n) ℝ → ℂ) : Prop := 0 < n ∧ N ≠ 0 ∧ CuspFn N φ ∧ LapAt (MonoidHom.id _) φ c

end GeneralLinearForms.ClassicalForms

end

end

section

open NumberField IsDedekindDomain Filter Topology Complex RamanujanSelberg
open scoped ComplexConjugate Classical

noncomputable section

namespace GeneralLinearForms.Main

open GeneralLinearForms.SatakeSystemBackground

def Laplace : Prop := ∀ (n N : ℕ) (φ : GL (Fin n) ℝ → ℂ), (∀ l, ClassicalForms.MaassFn N l φ → ∀ z ∈ l, z.re = 0) ∧
  ∀ c, ClassicalForms.LapFn N c φ → ∃ x : ℝ, c = x ∧ ((n : ℝ) ^ 3 - n) / 24 ≤ x

end GeneralLinearForms.Main

end

end
