/-
# The Catalan involution: a solution of the law of H61 that is not affine (open item O10)

Written 2026-12-27 by an AI agent; compiled, not reviewed by a human. No novelty claim: the series is the
generating function of the Catalan numbers, and its functional equation is in Mathlib.

`docs/elenchus/autoresearch/programme/PRINCIPLES.md` (section 3 and E3) uses one solution of the law of H61 with
`d₃ ≠ 0`: the relation `u + v + u² v² = 0` is symmetric, its solution is `v = -u C(u³)` with `C` the Catalan
series, and `D = 1 / C(u³) = 1 - u³ - u⁶ - 2u⁹ - 5u¹² - …`. That was an exact computation modulo `u³⁰`
(`catalan_involution.py`). Here it is proved, over every commutative ring `R`.

What the kernel checks:
  * `cat_eq`: `C = 1 + X C²`, from the recursion of the Catalan numbers (Mathlib,
    `catalanSeries_sq_mul_X_add_one`);
  * `catalan_relation`: `v = -X C(X³)` satisfies `X + v + X² v² = 0`;
  * `catalan_involution`: `v(v(X)) = X` (by `SymmetricInvolution.SymEq.involution`, with `A = X`);
  * `catalan_law`, `catUnit_law`: `D = 1 - X³ C(X³)` is the inverse of `C(X³)` and satisfies the law;
  * `catalan_coeffs`: `d₁ = d₂ = d₄ = d₅ = 0`, `d₃ = -1`, `d₆ = -1`, `d₉ = -2`, `d₁₂ = -5`;
  * `catalan_tower`: for `R = ℤ⟦x⟧` the four relations of `coeff_tower` hold for this solution (an instance of
    that theorem with `d₃ ≠ 0`: its hypotheses can be met outside the affine branch);
  * `d6_mutant`: the changed relation "`d₆ = -2 d₁ d₅ + d₁³ d₃` for every solution of the law" (the term
    `-d₃²` dropped) is false, by `coeff_tower` and `d₃ = -1`;
  * `d6_mutant_direct`: the same from the coefficients alone, over every non-zero ring.

The proof of the involution differs from the sketch written in the document (a difference multiplied by the
unit `1 + φ(u)² (w + u)`): here `w = φ(φ(u))` and `u` are two solutions of a fixed-point equation that has only
one. The statement is the same.
-/
import Mathlib.RingTheory.PowerSeries.Catalan
import DualScale.Elenchus.Autoresearch.SymmetricInvolution
import DualScale.Elenchus.Autoresearch.H61Coefficients

namespace DualScale.Elenchus.Autoresearch.CatalanInvolution

open PowerSeries
open DualScale.Elenchus.Autoresearch.SymmetricInvolution

variable {R : Type*} [CommRing R]

/-- The generating series of the Catalan numbers, with coefficients in `R`. -/
noncomputable def cat (R : Type*) [CommRing R] : R⟦X⟧ := PowerSeries.mk fun n => (catalan n : R)

theorem coeff_cat (n : ℕ) : coeff n (cat R) = (catalan n : R) := coeff_mk n _

theorem cat_eq_map : cat R = map (Nat.castRingHom R) catalanSeries := by
  ext n
  rw [coeff_cat, coeff_map, catalanSeries_coeff]
  rfl

/-- `C = 1 + X C²`: the recursion of the Catalan numbers. -/
theorem cat_eq : cat R = 1 + X * cat R ^ 2 := by
  have h := congrArg (map (Nat.castRingHom R)) catalanSeries_sq_mul_X_add_one
  rw [map_add, map_mul, map_pow, map_one, PowerSeries.map_X, ← cat_eq_map] at h
  linear_combination (-1 : R⟦X⟧) * h

theorem hasSubst_X3 : HasSubst (X ^ 3 : R⟦X⟧) := HasSubst.X_pow (by norm_num)

/-- `C(X³)`. -/
noncomputable def cat3 (R : Type*) [CommRing R] : R⟦X⟧ := (cat R).subst (X ^ 3 : R⟦X⟧)

/-- `C(X³) = 1 + X³ C(X³)²`. -/
theorem cat3_eq : cat3 R = 1 + X ^ 3 * cat3 R ^ 2 := by
  have h := congrArg (substHom (hasSubst_X3 (R := R))) (cat_eq (R := R))
  rw [map_add, map_mul, map_pow, map_one, substHom_X] at h
  exact h

theorem coeff_cat3 (n : ℕ) : coeff n (cat3 R) = if 3 ∣ n then (catalan (n / 3) : R) else 0 := by
  unfold cat3
  rw [coeff_subst_X_pow (by norm_num) (cat R) n]
  simp [coeff_cat]

/-- The equation of the family of `SymmetricInvolution.lean` for `A = X` is `W = 1 + X³ W²`. -/
theorem isFix_cat3 : IsFix (X : R⟦X⟧) (cat3 R) := by
  unfold IsFix
  have hs : HasSubst (-X ^ 2 * cat3 R) := HasSubst.of_constantCoeff_zero' (by simp)
  rw [subst_X hs]
  linear_combination cat3_eq (R := R)

/-- `v = -X C(X³)` satisfies the symmetric relation `X + v + X² v² = 0`. -/
theorem catalan_relation : X + -X * cat3 R + X ^ 2 * (-X * cat3 R) ^ 2 = (0 : R⟦X⟧) := by
  linear_combination (-X : R⟦X⟧) * cat3_eq (R := R)

/-- **The Catalan involution**: `φ(u) = -u C(u³)` is its own inverse. -/
theorem catalan_involution : (-X * cat3 R).subst (-X * cat3 R) = X :=
  isFix_cat3.involution

/-- The Catalan solution `D = 1 - X³ C(X³)`. -/
noncomputable def Dcat (R : Type*) [CommRing R] : R⟦X⟧ := 1 - X ^ 3 * cat3 R

/-- `D = 1 / C(X³)`. -/
theorem Dcat_mul_cat3 : Dcat R * cat3 R = 1 := by
  unfold Dcat
  linear_combination cat3_eq (R := R)

/-- **The Catalan solution satisfies the law of H61.** -/
theorem catalan_law : Dcat R * (Dcat R).subst (-X * cat3 R) = 1 :=
  law_of_involution Dcat_mul_cat3 catalan_involution

/-- The Catalan solution as a unit of `R⟦X⟧`. -/
noncomputable def catUnit (R : Type*) [CommRing R] : R⟦X⟧ˣ := unitOf (Dcat_mul_cat3 (R := R))

theorem catUnit_val : ((catUnit R : R⟦X⟧ˣ) : R⟦X⟧) = Dcat R := rfl

theorem catUnit_law : Law (catUnit R) := catalan_law

theorem coeff_Dcat (n : ℕ) :
    coeff n (Dcat R) = (if n = 0 then 1 else 0) -
      if 3 ≤ n then (if 3 ∣ n - 3 then (catalan ((n - 3) / 3) : R) else 0) else 0 := by
  unfold Dcat
  rw [map_sub, coeff_one, coeff_X_pow_mul', coeff_cat3]

theorem constantCoeff_Dcat : constantCoeff (Dcat R) = 1 := by
  rw [← coeff_zero_eq_constantCoeff_apply, coeff_Dcat]
  norm_num

/-- `D = 1 - X³ - X⁶ - 2X⁹ - 5X¹² - …`. -/
theorem catalan_coeffs :
    coeff 1 (Dcat R) = 0 ∧ coeff 2 (Dcat R) = 0 ∧ coeff 3 (Dcat R) = -1 ∧ coeff 4 (Dcat R) = 0 ∧
      coeff 5 (Dcat R) = 0 ∧ coeff 6 (Dcat R) = -1 ∧ coeff 9 (Dcat R) = -2 ∧
      coeff 12 (Dcat R) = -5 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> rw [coeff_Dcat] <;>
    norm_num [catalan_zero, catalan_one, catalan_two, catalan_three]

section Tower

local notation "𝔅" => PowerSeries (PowerSeries ℤ)

/-- The Catalan solution over `ℤ⟦x⟧` satisfies the hypotheses of `coeff_tower`, hence its four relations. -/
theorem catalan_tower :
    coeff 2 (Dcat (PowerSeries ℤ)) = 0 ∧
    coeff 4 (Dcat (PowerSeries ℤ)) = -(coeff 1 (Dcat (PowerSeries ℤ)) * coeff 3 (Dcat (PowerSeries ℤ))) ∧
    coeff 6 (Dcat (PowerSeries ℤ)) =
      -(2 * (coeff 1 (Dcat (PowerSeries ℤ)) * coeff 5 (Dcat (PowerSeries ℤ)))) -
        coeff 3 (Dcat (PowerSeries ℤ)) ^ 2 +
        coeff 1 (Dcat (PowerSeries ℤ)) ^ 3 * coeff 3 (Dcat (PowerSeries ℤ)) := by
  obtain ⟨e2, e4, e6, -⟩ := H61Coefficients.coeff_tower H61Coefficients.two_mul_eq_zero_int
    (catUnit (PowerSeries ℤ)) constantCoeff_Dcat catUnit_law
  exact ⟨e2, e4, e6⟩

/-- **Mutant killed.** "Drop the term `d₃²` of `d₆`" would say `d₆ = -2 d₁ d₅ + d₁³ d₃` for every solution of
the law. With `coeff_tower` it would force `d₃² = 0`; the Catalan solution has `d₃ = -1`. -/
theorem d6_mutant :
    ¬ ∀ D : 𝔅ˣ, constantCoeff (D : 𝔅) = 1 →
      (D : 𝔅) * (D : 𝔅).subst (-X * ((D⁻¹ : 𝔅ˣ) : 𝔅)) = 1 →
      coeff 6 (D : 𝔅) =
        -(2 * (coeff 1 (D : 𝔅) * coeff 5 (D : 𝔅))) + coeff 1 (D : 𝔅) ^ 3 * coeff 3 (D : 𝔅) := by
  intro hall
  have hm := hall (catUnit (PowerSeries ℤ)) constantCoeff_Dcat catUnit_law
  obtain ⟨-, -, e6, -⟩ := H61Coefficients.coeff_tower H61Coefficients.two_mul_eq_zero_int
    (catUnit (PowerSeries ℤ)) constantCoeff_Dcat catUnit_law
  have h3 : coeff 3 ((catUnit (PowerSeries ℤ) : 𝔅ˣ) : 𝔅) = -1 :=
    (catalan_coeffs (R := PowerSeries ℤ)).2.2.1
  have hsq : coeff 3 ((catUnit (PowerSeries ℤ) : 𝔅ˣ) : 𝔅) ^ 2 = 0 := by linear_combination e6 - hm
  rw [h3] at hsq
  have h10 : (1 : PowerSeries ℤ) = 0 := by linear_combination hsq
  exact one_ne_zero h10

end Tower

/-- The same mutant, killed from the coefficients alone, over every non-zero commutative ring. -/
theorem d6_mutant_direct [Nontrivial R] :
    ¬ ∀ D : R⟦X⟧ˣ, constantCoeff (D : R⟦X⟧) = 1 → Law D →
      coeff 6 (D : R⟦X⟧) =
        -(2 * (coeff 1 (D : R⟦X⟧) * coeff 5 (D : R⟦X⟧))) + coeff 1 (D : R⟦X⟧) ^ 3 * coeff 3 (D : R⟦X⟧) := by
  intro hall
  have hm := hall (catUnit R) constantCoeff_Dcat catUnit_law
  obtain ⟨c1, -, -, -, -, c6, -, -⟩ := catalan_coeffs (R := R)
  rw [catUnit_val, c1, c6] at hm
  have h10 : (1 : R) = 0 := by linear_combination (-1 : R) * hm
  exact one_ne_zero h10

end DualScale.Elenchus.Autoresearch.CatalanInvolution

section AxiomCheck
open DualScale.Elenchus.Autoresearch.CatalanInvolution
#print axioms cat_eq
#print axioms cat3_eq
#print axioms coeff_cat3
#print axioms isFix_cat3
#print axioms catalan_relation
#print axioms catalan_involution
#print axioms Dcat_mul_cat3
#print axioms catalan_law
#print axioms catUnit_law
#print axioms coeff_Dcat
#print axioms constantCoeff_Dcat
#print axioms catalan_coeffs
#print axioms catalan_tower
#print axioms d6_mutant
#print axioms d6_mutant_direct
end AxiomCheck
