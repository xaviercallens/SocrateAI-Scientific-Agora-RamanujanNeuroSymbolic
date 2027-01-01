/-
Copyright (c) 2026 the anonymous author of constantterm/gln. Licensed under the Apache License 2.0
(see LICENSE-gln in this directory).

Fourth extract of `Challenge.lean` of https://github.com/constantterm/gln, commit
9924a353b78b2920c20fdf585ae0e302d6206451: the declarations used by `ShtukaTheory.Positive.Motive.Fixed` beyond
`MotiveSlice.lean`, except the field `vec` and what it needs (`HeightedPlaceSystem` and its fibres).
Copied lines: 27747, 27749, 27759, 27628 (statement), 27630, 28478-28480, 28482.

Changes made by SocrateAI Lab (Apache-2.0, section 4(b)): the declarations are put in one file with the `open` and
`variable` lines they need. `exists_over` is a `sorry` in `Challenge.lean`; its statement is copied and a proof is
supplied here, because `base` and `Spot.frob` are defined from it.
-/
import GlnAudit.MotiveWitnesses

set_option autoImplicit false
set_option linter.all false

noncomputable section

namespace ShtukaTheory

open Filter Topology

namespace Index

variable (I : Index)

def SizeLE (m : I → ℝ) (a : ℝ) : Prop := ∀ b > a, ∀ᶠ i in I.𝒰, |m i| ≤ Real.exp (b * I.U i)

abbrev Negligible (m : I → ℝ) : Prop := I.SizeLE m 0

def Modulus (n : I → ℕ) : Prop := ∃ C : ℝ, ∀ᶠ i in I.𝒰, (n i : ℝ) ≤ C * I.U i

end Index

namespace AlgebraicPrime

theorem exists_over (p : ℕ) : ∃ v : AlgebraicPrime, v.p = if p.Prime then p else 0 := by
  by_cases hp : p.Prime
  · obtain ⟨v, hv⟩ := GlnAudit.Motive.exists_place p hp
    exact ⟨v, by rw [hv]; simp [hp]⟩
  · let σ : Qbar →+* ℂ := (IsAlgClosed.lift : Qbar →ₐ[ℚ] ℂ).toRingHom
    exact ⟨⟨0, (NormedField.toAbsoluteValue ℂ).comp σ.injective, .inl ⟨rfl, σ, fun _ => rfl⟩⟩, by simp [hp]⟩

def base (p : ℕ) : AlgebraicPrime := (exists_over p).choose

end AlgebraicPrime

@[ext] structure Spot where
  p : ℕ
  g : GalQ

def Spot.frob (v : Spot) : GalQ := v.g * (AlgebraicPrime.base v.p).frob * v.g⁻¹

end ShtukaTheory

end
