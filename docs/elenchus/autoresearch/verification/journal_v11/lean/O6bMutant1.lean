/-
V2 Mutant 1 of `PrinciplesOpenItems.lean`:
In `principle4_O6b`, weaken the hypothesis `(hk : 2 ≤ k)` to `(hk : 1 ≤ k)` (falsely asserting that even for
`k = 1`, the regular hexagon, `unitRoots k` is not a spherical 4-design). Must fail to compile.
-/
import DualScale.Elenchus.Autoresearch.OddDeterminationChecks
import DualScale.Elenchus.Autoresearch.OddDescent
import DualScale.Elenchus.Autoresearch.A2Design
import DualScale.Elenchus.Autoresearch.A2SphericalDesign
import DualScale.Elenchus.Autoresearch.CatalanInvolution
import DualScale.Elenchus.Autoresearch.GenocchiCoefficient

namespace DualScale.Elenchus.Autoresearch.PrinciplesOpenItems

open PowerSeries
open DualScale.Elenchus.Autoresearch

universe u

theorem principle3_O2 :
    ∃ E : ℕ → MvPolynomial ℕ ℤ,
      (∀ n, E n ∈ MvPolynomial.supported ℤ {m : ℕ | m < n}) ∧
      (∀ n, 1 ≤ n →
        E n ∈ Ideal.span ((MvPolynomial.X : ℕ → MvPolynomial ℕ ℤ) '' {m : ℕ | 1 ≤ m})) ∧
      ∀ (R : Type u) [CommRing R], (∀ r : R, 2 * r = 0 → r = 0) → ∀ D : R⟦X⟧ˣ,
        constantCoeff (D : R⟦X⟧) = 1 → SymmetricInvolution.Law D → ∀ n,
          coeff (2 * n) (D : R⟦X⟧)
            = MvPolynomial.eval₂Hom (Int.castRingHom R) (fun m => coeff (2 * m + 1) (D : R⟦X⟧)) (E n) :=
  OddDeterminationChecks.O2

theorem principle3_O2_two_needed :
    ∃ D D' : (ZMod 4)⟦X⟧ˣ,
      constantCoeff (D : (ZMod 4)⟦X⟧) = 1 ∧ constantCoeff (D' : (ZMod 4)⟦X⟧) = 1 ∧
      SymmetricInvolution.Law D ∧ SymmetricInvolution.Law D' ∧
      (∀ m, coeff (2 * m + 1) (D : (ZMod 4)⟦X⟧) = coeff (2 * m + 1) (D' : (ZMod 4)⟦X⟧)) ∧
      coeff 2 (D : (ZMod 4)⟦X⟧) ≠ coeff 2 (D' : (ZMod 4)⟦X⟧) :=
  OddDeterminationChecks.two_torsion_counterexample

theorem principle3_O2_odd_free {R : Type u} [CommRing R] (c : ℕ → R) :
    ∃ D : R⟦X⟧ˣ, constantCoeff (D : R⟦X⟧) = 1 ∧ SymmetricInvolution.Law D ∧
      ∀ m, coeff (2 * m + 1) (D : R⟦X⟧) = c m :=
  OddDetermination.exists_law_with_odd_coeffs c

theorem principle3_O3 (n : ℕ) (hn : 2 ≤ n) :
    ((MvPolynomial.coeff (Finsupp.single 0 (2 * n - 3) + Finsupp.single 1 1) (OddDetermination.E n) : ℤ) : ℚ)
      = GenocchiCoefficient.genocchi (2 * n - 2) :=
  GenocchiCoefficient.genocchi_coeff n hn

theorem principle3_O3_generating_function :
    GenocchiCoefficient.genocchiSeries * (PowerSeries.exp ℚ + 1) = PowerSeries.C 2 * PowerSeries.X :=
  GenocchiCoefficient.genocchiSeries_mul

theorem principle4_O5 {c : ℤ} (hc : c % 2 = 1) {k : ℕ} (hk : k ≤ 7) (n : ℤ) :
    Principles.IsSumOfNormSq c k (16 * n) ↔ Principles.IsSumOfNormSq c k n :=
  OddDescent.descent_odd_c hc hk n

theorem principle4_O6_moment_four {K : Type*} [CommRing K] {k : ℕ} (x : Fin k → Fin 3 → K)
    (hx : A2Design.InSpan x) :
    A2Design.moment 4 x = 9 * ∑ j, A2Design.dot3 (x j) (x j) ^ 2 :=
  A2Design.moment_four x hx

theorem principle4_O6 {K : Type*} [CommRing K] {k : ℕ} (hk : 2 ≤ k) (h72 : (72 : K) ≠ 0) :
    ¬ ∃ C : K, ∀ x : Fin k → Fin 3 → K, A2Design.InSpan x →
      A2Design.moment 4 x = C * A2Design.dot x x ^ 2 :=
  A2Design.not_four_design hk h72

-- MUTANT 1: changed `(hk : 2 ≤ k)` to `(hk : 1 ≤ k)`
theorem principle4_O6b {k : ℕ} (hk : 1 ≤ k) :
    SphericalDesign.IsSphericalDesign 3 (A2SphericalDesign.unitRoots k) ∧
      ¬ SphericalDesign.IsSphericalDesign 4 (A2SphericalDesign.unitRoots k) :=
  A2SphericalDesign.unitRoots_three_not_four hk

theorem principle4_O6b_four_iff (k : ℕ) :
    SphericalDesign.IsSphericalDesign 4 (A2SphericalDesign.unitRoots k) ↔ k = 1 :=
  A2SphericalDesign.isSphericalDesign_four_unitRoots_iff k

theorem principle4_O6b_classification (k t : ℕ) :
    SphericalDesign.IsSphericalDesign t (A2SphericalDesign.unitRoots k) ↔
      (k = 1 ∧ t ≤ 5) ∨ (2 ≤ k ∧ t ≤ 3) :=
  A2SphericalDesign.isSphericalDesign_unitRoots_classification k t

theorem principle3_O10 {R : Type*} [CommRing R] :
    CatalanInvolution.Dcat R * (CatalanInvolution.Dcat R).subst (-X * CatalanInvolution.cat3 R) = 1 :=
  CatalanInvolution.catalan_law

theorem principle3_O10_d6_mutant :
    ¬ ∀ D : (PowerSeries (PowerSeries ℤ))ˣ, constantCoeff (D : PowerSeries (PowerSeries ℤ)) = 1 →
      (D : PowerSeries (PowerSeries ℤ)) *
          (D : PowerSeries (PowerSeries ℤ)).subst
            (-X * ((D⁻¹ : (PowerSeries (PowerSeries ℤ))ˣ) : PowerSeries (PowerSeries ℤ))) = 1 →
      coeff 6 (D : PowerSeries (PowerSeries ℤ)) =
        -(2 * (coeff 1 (D : PowerSeries (PowerSeries ℤ)) * coeff 5 (D : PowerSeries (PowerSeries ℤ)))) +
          coeff 1 (D : PowerSeries (PowerSeries ℤ)) ^ 3 * coeff 3 (D : PowerSeries (PowerSeries ℤ)) :=
  CatalanInvolution.d6_mutant

end DualScale.Elenchus.Autoresearch.PrinciplesOpenItems
