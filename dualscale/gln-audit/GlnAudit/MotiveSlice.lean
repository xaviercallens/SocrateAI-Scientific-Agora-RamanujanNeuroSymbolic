/-
Copyright (c) 2026 the anonymous author of constantterm/gln. Licensed under the Apache License 2.0
(see LICENSE-gln in this directory).

Third extract of `Challenge.lean` of https://github.com/constantterm/gln, commit
9924a353b78b2920c20fdf585ae0e302d6206451: the structure `ShtukaTheory.Positive.Motive`, behind the fourth property
of `AbelianMotives.Shtukas` (theorem `shtukas_definition`), and the declarations it is built on. Copied lines:
    27602, 27604, 27608-27612, 27632, 27634, 27636, 27708, 27732-27737, 27741, 27757, 27775-27782,
  27784-27791, 27796, 28226-28228, 28240-28249, 28257-28259, 28292-28300, 28596-28611, 28613.

Changes made by SocrateAI Lab (Apache-2.0, section 4(b)): the declarations of several file blocks are put in one
block, with the `open`, `variable` and option lines they need; the `attribute [-instance]` lines are dropped (they
name instances outside this extract); nothing that the structure does not use is copied. The declarations
themselves are the challenge's, character for character. None of them contains `sorry`.
-/
import Mathlib

set_option autoImplicit false
set_option maxSynthPendingDepth 3
set_option maxHeartbeats 4000000
set_option synthInstance.maxHeartbeats 400000
set_option linter.all false

noncomputable section

namespace ShtukaTheory

open Filter Topology MeasureTheory

abbrev Qbar := AlgebraicClosure ℚ

abbrev GalQ := Gal(AlgebraicClosure ℚ/ℚ)

@[ext] structure AlgebraicPrime where
  p : ℕ
  abs : AbsoluteValue Qbar ℝ
  spec : (p = 0 ∧ ∃ σ : Qbar →+* ℂ, ∀ x, abs x = ‖σ x‖) ∨
    ∃ (_ : Fact p.Prime) (σ : Qbar →+* ℂ_[p]), ∀ x, abs x = ‖σ x‖

namespace AlgebraicPrime

def IsFrob (v : AlgebraicPrime) (σ : GalQ) : Prop := v.p.Prime ∧ ∀ x : Qbar, IsIntegral ℤ x → v.abs (σ x - x ^ v.p) < 1

def IsInertia (v : AlgebraicPrime) (σ : GalQ) : Prop := v.p.Prime ∧ ∀ x : Qbar, IsIntegral ℤ x → v.abs (σ x - x) < 1

def frob (v : AlgebraicPrime) : GalQ := Classical.epsilon v.IsFrob

end AlgebraicPrime

namespace Galois

open Real

def logSum (S : Finset ℕ) : ℝ := ∑ p ∈ S, log p

end Galois

structure Index where
  carrier : Type
  𝒰 : Ultrafilter carrier
  U : carrier → ℝ
  one_le (i) : 1 ≤ U i
  tendsto : Tendsto U 𝒰 atTop

namespace Index

instance instCoeSortType : CoeSort Index Type := ⟨carrier⟩

variable (I : Index)

def Poly (m : I → ℝ) : Prop := ∃ k : ℕ, ∀ᶠ i in I.𝒰, |m i| ≤ I.U i ^ k

end Index

class Adic (R : Type) [CommRing R] where
  L : ℕ
  one_lt : 1 < L
  squarefree : Squarefree L
  toZMod (n : ℕ) : R →+* ZMod (L ^ n)
  toZMod_eq_zero (n x) : toZMod n x = 0 ↔ (L : R) ^ n ∣ x
  complete : IsAdicComplete (Ideal.span {(L : R)}) R
  regular {m : ℤ} {x : R} : m ≠ 0 → (m : R) * x = 0 → x = 0

instance instAdicPadicInt (ℓ : ℕ) [h : Fact ℓ.Prime] : Adic ℤ_[ℓ] where
  L := ℓ
  one_lt := h.out.one_lt
  squarefree := h.out.squarefree
  toZMod := PadicInt.toZModPow
  toZMod_eq_zero n x := by rw [← RingHom.mem_ker, PadicInt.ker_toZModPow, Ideal.mem_span_singleton]
  complete := PadicInt.maximalIdeal_eq_span_p (p := ℓ) ▸ inferInstance
  regular hm e := (mul_eq_zero.1 e).resolve_left (Int.cast_ne_zero.2 hm)

section

variable (R : Type) [CommRing R] [Adic R] (M : Type) [AddCommGroup M] [Module R M]

def mults (n : ℕ) : Submodule R M := LinearMap.range ((Adic.L R : R) ^ n • LinearMap.id : M →ₗ[R] M)

end

section Algebra

variable {R O : Type} [CommRing R] [Ring O] [Algebra R O]

structure IsTrace (tr : O →ₗ[R] R) : Prop where
  comm (x y) : tr (x * y) = tr (y * x)
  nondeg (x) : (∀ y, tr (x * y) = 0) → x = 0

end Algebra

structure GalRep (R O : Type) [CommRing R] [Adic R] [Ring O] [Algebra R O] where
  G : Subgroup GalQ
  ρ : GalQ → O
  map_one : ρ 1 = 1
  map_mul : ∀ g ∈ G, ∀ h ∈ G, ρ (g * h) = ρ g * ρ h
  cont (n : ℕ) : ∀ᶠ g in 𝓝 1, g ∈ G ∧ ρ g - 1 ∈ mults R O n
  S : Finset ℕ
  unram (v : AlgebraicPrime) (σ : GalQ) : v.p ∉ S → v.IsInertia σ → σ ∈ G ∧ ρ σ = 1
  two : 2 ∈ S
  three : 3 ∈ S

namespace GalRep

variable {R O : Type} [CommRing R] [Adic R] [Ring O] [Algebra R O] (V : GalRep R O)

structure IsFrame (e : ℕ) (g : Fin (Module.finrank R O) → GalQ) : Prop where
  mem (j) : g j ∈ V.G
  span : mults R O e ≤ .span R (.range fun j => V.ρ (g j))

end GalRep

namespace Shtuka

variable {I : Index} {R O : Type} [CommRing R] [Adic R] [Ring O] [Algebra R O] (V : I → GalRep R O)

structure Small (tr : O →ₗ[R] R) : Prop extends IsTrace tr where
  free : Module.Free R O
  finite : Module.Finite R O
  nontrivial : Nontrivial O
  degree : ∃ C : ℕ, ∀ᶠ i in I.𝒰, (V i).G.index ≤ C
  frame : ∃ e, ∀ᶠ i in I.𝒰, ∃ g, (V i).IsFrame e g
  ramified : I.Poly fun i => Galois.logSum (V i).S
  traces : ∃ C : ℕ, ∀ᶠ i in I.𝒰, ∀ v : AlgebraicPrime, v.p.Prime → C ≤ v.p → v.p ∉ (V i).S → v.frob ∈ (V i).G →
    ∃ m u : ℤ, m ≠ 0 ∧ |m| ≤ v.p ^ C ∧ |u| ≤ v.p ^ C ∧ m * tr ((V i).ρ v.frob) = u

end Shtuka

namespace Positive

structure Motive where
  O : Type
  [ring : Ring O]
  [algebra : Algebra ℤ_[2] O]
  V : GalRep ℤ_[2] O
  tr : O →ₗ[ℤ_[2]] ℤ_[2]
  small (I : Index) : Shtuka.Small (fun _ : I => V) tr
  character : ∃ (n : ℕ) (ι : O →ₐ[ℤ_[2]] Matrix (Fin n) (Fin n) ℚ_[2]), ∀ x, (ι x).trace = tr x
  d : O →ₗ[ℤ_[2]] O
  d_d (x) : d (d x) = x
  d_mul (x y) : d (x * y) = d y * d x
  tr_d (x) : tr (d x) = tr x
  scalar : ∀ g ∈ V.G, ∃ c : ℤ_[2], V.ρ g * d (V.ρ g) = c • 1
  frob (v : AlgebraicPrime) : v.p.Prime → v.p ∉ V.S → v.frob ∈ V.G → V.ρ v.frob * d (V.ρ v.frob) = (v.p : O) ^ 2
  traces : ∃ C : ℝ, ∀ v : AlgebraicPrime, v.p.Prime → C ≤ v.p → v.p ∉ V.S → v.frob ∈ V.G →
    ∃ u : ℤ, tr (V.ρ v.frob) = u ∧ |(u : ℝ)| ≤ C * v.p

attribute [instance] Motive.ring Motive.algebra

end Positive

end ShtukaTheory

end
