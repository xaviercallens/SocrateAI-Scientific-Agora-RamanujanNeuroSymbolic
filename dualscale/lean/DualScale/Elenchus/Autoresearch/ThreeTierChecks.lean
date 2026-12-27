/-
# What holds of a pasted "three-tier" specification (H62, H74, H76)

Written 2026-12-26 by an AI agent. No human review. No novelty is claimed: every statement here is
elementary algebra or arithmetic.

A Lean specification written by another AI system was pasted by the owner.  Compiled as given it
fails (see `docs/elenchus/intuition/REVIEW_3.md`), and one of its theorems contains an unfinished
proof.  This file keeps the parts that are sound, not already in the repository, and not empty,
with proofs written again:

* H62, the algebra of the "modular reading" (part 4 of `deep/H62.md`): for three quantities
  `f_inf + f_0 + f_1 = 0` the products `X_i = -f_j f_k` have elementary symmetric functions
  `3 Q`, `0`, `-(2R)^2`, and their power sums satisfy `G_(k+3) = 3 Q G_(k+2) - (2R)^2 G_k`.
  These are polynomial identities in two variables.  That `f_i`, `Q`, `2R` are modular forms of
  level 2 and 1 is **not** proved here: nothing in this file is a statement about modular forms.
* H76: for every odd `c`, an even value of `a^2 + ab + c b^2` is divisible by 4, and the square of
  any value is 0, 1 or 9 modulo 16.  And a conditional reduction of the converse of H76: **if**
  every `M > M7` with `M` not 0 or 8 modulo 16 is a sum of 7 squares of Loeschian numbers, and the
  statement holds up to `max (M7 + 1) 2192`, then every `n ≠ 137` is a sum of 8.  The hypothesis on
  7 squares is open; it is not the conclusion in disguise (it concerns 7 squares and excludes two
  classes), and it is consistent with the exact computation of H76 up to `4 * 10^7` for `M7 = 137`.
* H74: a lemma on finite sets (if a subset already carries the whole sum of positive weights, it
  is everything).  It discharges nothing: the classes, the orders of their automorphism groups and
  the mass formula are not in Lean, and the hypothesis `AtMost 24` of the repository is untouched.

Left out, with the reason:
* the structure of analytic hypotheses for H71 (its field of strict monotonicity is the conclusion
  of the uniqueness theorem in disguise; the functions are arbitrary, not `riemannZeta`);
* the "direct" theorem on `y_2, y_4, y_6` of H61 (its hypotheses are the conclusions multiplied by
  -2, and the one of degree 4 has a wrong sign; the true coefficients are in `REVIEW_3.md`);
* the theorems on `(a, c)` for I08 (already in `IntuitionChecks.lean` as matrix statements).
-/
import Mathlib
import DualScale.Elenchus.Autoresearch.H76

namespace DualScale.Elenchus.Autoresearch.ThreeTierChecks

/-! ## H62: the algebra of three quantities with sum zero -/

section Trace

variable {K : Type*} [CommRing K]

def fInf (z2 x : K) : K := -(z2 * (2 - x))
def fZero (z2 x : K) : K := z2 * (1 - 2 * x)
def fOne (z2 x : K) : K := z2 * (1 + x)

/-- `z^4 (1 - x + x^2)`: Ramanujan's parametrisation of `Q` (the identification is not proved here). -/
def Qp (z2 x : K) : K := z2 ^ 2 * (1 - x + x ^ 2)

/-- `z^6 (1 + x)(1 - 2x)(2 - x)`: Ramanujan's parametrisation of `2R` (not proved here). -/
def twoRp (z2 x : K) : K := z2 ^ 3 * (1 + x) * (1 - 2 * x) * (2 - x)

def XInf (z2 x : K) : K := -(fZero z2 x * fOne z2 x)
def XZero (z2 x : K) : K := -(fInf z2 x * fOne z2 x)
def XOne (z2 x : K) : K := -(fInf z2 x * fZero z2 x)

/-- Power sums of the three products. -/
def G (z2 x : K) (k : ℕ) : K := XInf z2 x ^ k + XZero z2 x ^ k + XOne z2 x ^ k

theorem f_sum_zero (z2 x : K) : fInf z2 x + fZero z2 x + fOne z2 x = 0 := by
  simp only [fInf, fZero, fOne]; ring

theorem f_prod (z2 x : K) : fInf z2 x * fZero z2 x * fOne z2 x = -twoRp z2 x := by
  simp only [fInf, fZero, fOne, twoRp]; ring

theorem X_e1 (z2 x : K) : XInf z2 x + XZero z2 x + XOne z2 x = 3 * Qp z2 x := by
  simp only [XInf, XZero, XOne, fInf, fZero, fOne, Qp]; ring

theorem X_e2 (z2 x : K) :
    XInf z2 x * XZero z2 x + XZero z2 x * XOne z2 x + XOne z2 x * XInf z2 x = 0 := by
  simp only [XInf, XZero, XOne, fInf, fZero, fOne]; ring

theorem X_e3 (z2 x : K) : XInf z2 x * XZero z2 x * XOne z2 x = -(twoRp z2 x ^ 2) := by
  simp only [XInf, XZero, XOne, fInf, fZero, fOne, twoRp]; ring

theorem cubic_XInf (z2 x : K) :
    XInf z2 x ^ 3 = 3 * Qp z2 x * XInf z2 x ^ 2 - twoRp z2 x ^ 2 := by
  simp only [XInf, fZero, fOne, Qp, twoRp]; ring

theorem cubic_XZero (z2 x : K) :
    XZero z2 x ^ 3 = 3 * Qp z2 x * XZero z2 x ^ 2 - twoRp z2 x ^ 2 := by
  simp only [XZero, fInf, fOne, Qp, twoRp]; ring

theorem cubic_XOne (z2 x : K) :
    XOne z2 x ^ 3 = 3 * Qp z2 x * XOne z2 x ^ 2 - twoRp z2 x ^ 2 := by
  simp only [XOne, fInf, fZero, Qp, twoRp]; ring

theorem G_zero (z2 x : K) : G z2 x 0 = 3 := by simp only [G]; ring

theorem G_one (z2 x : K) : G z2 x 1 = 3 * Qp z2 x := by
  simp only [G, pow_one]; exact X_e1 z2 x

theorem G_two (z2 x : K) : G z2 x 2 = 9 * Qp z2 x ^ 2 := by
  simp only [G, XInf, XZero, XOne, fInf, fZero, fOne, Qp]; ring

/-- The recurrence of H62, for the parametrised quantities and every `k`. -/
theorem G_rec (z2 x : K) (k : ℕ) :
    G z2 x (k + 3) = 3 * Qp z2 x * G z2 x (k + 2) - twoRp z2 x ^ 2 * G z2 x k := by
  simp only [G]
  linear_combination XInf z2 x ^ k * cubic_XInf z2 x + XZero z2 x ^ k * cubic_XZero z2 x
    + XOne z2 x ^ k * cubic_XOne z2 x

end Trace

/-! ## H76: the dyadic obstruction for every odd `c`, and a conditional reduction -/

/-- For odd `c`, an even value of `a^2 + ab + c b^2` is divisible by 4. -/
theorem four_dvd_of_even {c a b : ℤ} (hc : c % 2 = 1) (h : (a ^ 2 + a * b + c * b ^ 2) % 2 = 0) :
    (a ^ 2 + a * b + c * b ^ 2) % 4 = 0 := by
  obtain ⟨c', rfl⟩ : ∃ c', c = 2 * c' + 1 := ⟨c / 2, by omega⟩
  obtain ⟨a', ha⟩ : ∃ a', a = 2 * a' + a % 2 := ⟨a / 2, by omega⟩
  obtain ⟨b', hb⟩ : ∃ b', b = 2 * b' + b % 2 := ⟨b / 2, by omega⟩
  rcases Int.emod_two_eq_zero_or_one a with ra | ra <;>
    rcases Int.emod_two_eq_zero_or_one b with rb | rb <;>
    rw [ra] at ha <;> rw [rb] at hb <;> subst ha <;> subst hb
  · have e : (2 * a' + 0) ^ 2 + (2 * a' + 0) * (2 * b' + 0) + (2 * c' + 1) * (2 * b' + 0) ^ 2
        = 4 * (a' ^ 2 + a' * b' + (2 * c' + 1) * b' ^ 2) := by ring
    rw [e]; omega
  · have e : (2 * a' + 0) ^ 2 + (2 * a' + 0) * (2 * b' + 1) + (2 * c' + 1) * (2 * b' + 1) ^ 2
        = 2 * (2 * a' ^ 2 + a' * (2 * b' + 1) + c' * (2 * b' + 1) ^ 2 + 2 * b' ^ 2 + 2 * b') + 1 := by
      ring
    rw [e] at h; omega
  · have e : (2 * a' + 1) ^ 2 + (2 * a' + 1) * (2 * b' + 0) + (2 * c' + 1) * (2 * b' + 0) ^ 2
        = 2 * (2 * a' ^ 2 + 2 * a' + 2 * a' * b' + b' + 2 * (2 * c' + 1) * b' ^ 2) + 1 := by ring
    rw [e] at h; omega
  · have e : (2 * a' + 1) ^ 2 + (2 * a' + 1) * (2 * b' + 1) + (2 * c' + 1) * (2 * b' + 1) ^ 2
        = 2 * (2 * a' ^ 2 + 2 * a' + 2 * a' * b' + a' + b' + c' * (2 * b' + 1) ^ 2
          + 2 * b' ^ 2 + 2 * b' + 1) + 1 := by ring
    rw [e] at h; omega

/-- An integer that is odd or divisible by 4 has square 0, 1 or 9 modulo 16. -/
theorem sq_mod_sixteen {n : ℤ} (h : n % 2 = 0 → n % 4 = 0) :
    n ^ 2 % 16 = 0 ∨ n ^ 2 % 16 = 1 ∨ n ^ 2 % 16 = 9 := by
  have h8 : n % 8 = 0 ∨ n % 8 = 4 ∨ n % 8 = 1 ∨ n % 8 = 3 ∨ n % 8 = 5 ∨ n % 8 = 7 := by
    by_cases h2 : n % 2 = 0
    · have := h h2; omega
    · omega
  obtain ⟨q, hq⟩ : ∃ q, n = 8 * q + n % 8 := ⟨n / 8, by omega⟩
  rcases h8 with r | r | r | r | r | r <;> rw [r] at hq <;> subst hq
  · left
    have e : (8 * q + 0) ^ 2 = 16 * (4 * q ^ 2) := by ring
    rw [e]; omega
  · left
    have e : (8 * q + 4) ^ 2 = 16 * (4 * q ^ 2 + 4 * q + 1) := by ring
    rw [e]; omega
  · right; left
    have e : (8 * q + 1) ^ 2 = 16 * (4 * q ^ 2 + q) + 1 := by ring
    rw [e]; omega
  · right; right
    have e : (8 * q + 3) ^ 2 = 16 * (4 * q ^ 2 + 3 * q) + 9 := by ring
    rw [e]; omega
  · right; right
    have e : (8 * q + 5) ^ 2 = 16 * (4 * q ^ 2 + 5 * q + 1) + 9 := by ring
    rw [e]; omega
  · right; left
    have e : (8 * q + 7) ^ 2 = 16 * (4 * q ^ 2 + 7 * q + 3) + 1 := by ring
    rw [e]; omega

/-- For every odd `c`, the square of a value of `a^2 + ab + c b^2` is 0, 1 or 9 modulo 16; the
residue 4 does not occur.  (`c = (d + 1) / 4` for the norm form of discriminant `-d`, `d ≡ 3 mod 8`.) -/
theorem norm_sq_mod_sixteen {c : ℤ} (hc : c % 2 = 1) (a b : ℤ) :
    (a ^ 2 + a * b + c * b ^ 2) ^ 2 % 16 = 0 ∨ (a ^ 2 + a * b + c * b ^ 2) ^ 2 % 16 = 1 ∨
      (a ^ 2 + a * b + c * b ^ 2) ^ 2 % 16 = 9 :=
  sq_mod_sixteen (four_dvd_of_even hc)

open H76 in
/-- A sum of 7 for `n` gives a sum of 8 for `n + 1`. -/
theorem eight_of_seven_add_one {n : ℕ} (h : IsSumOfLoeschSq 7 n) : IsSumOfLoeschSq 8 (n + 1) := by
  obtain ⟨l, hlen, hl, hsum⟩ := h
  refine ⟨l ++ [1], by simp [hlen], ?_, by simp [hsum]⟩
  intro x hx
  rcases List.mem_append.mp hx with hx | hx
  · exact hl x hx
  · rw [List.mem_singleton.mp hx]; exact isLoeschian_one

open H76 in
/-- **Conditional.** If every `M > M7` that is not 0 or 8 modulo 16 is a sum of 7 squares of
Loeschian numbers, and every `n ≤ max (M7 + 1) 2192` other than 137 is a sum of 8, then every
`n ≠ 137` is a sum of 8.  The first hypothesis is open. -/
theorem eight_suffice_of_seven_eventually (M7 : ℕ)
    (h_seven : ∀ M, M7 < M → M % 16 ≠ 0 → M % 16 ≠ 8 → IsSumOfLoeschSq 7 M)
    (h_base : ∀ n, n ≤ max (M7 + 1) 2192 → n ≠ 137 → IsSumOfLoeschSq 8 n) :
    ∀ n, n ≠ 137 → IsSumOfLoeschSq 8 n := by
  intro n
  induction n using Nat.strong_induction_on with
  | h n ih =>
    intro hne
    by_cases hle : n ≤ max (M7 + 1) 2192
    · exact h_base n hle hne
    · have hgt : max (M7 + 1) 2192 < n := not_le.mp hle
      have hM : M7 + 1 < n := lt_of_le_of_lt (le_max_left _ _) hgt
      have h2192 : 2192 < n := lt_of_le_of_lt (le_max_right _ _) hgt
      by_cases h16 : n % 16 = 0
      · have hEq : n = 16 * (n / 16) := by omega
        by_cases hq : n / 16 = 137
        · have : n = 2192 := by omega
          omega
        · rw [hEq]
          exact (ih (n / 16) (by omega) hq).mul_sixteen
      · by_cases h8 : n % 16 = 8
        · have h7 := h_seven (n - 1) (by omega) (by omega) (by omega)
          have := eight_of_seven_add_one h7
          rwa [Nat.sub_add_cancel (by omega)] at this
        · exact (h_seven n (by omega) h16 h8).mono (by norm_num)

/-! ## H74: a lemma on finite sets -/

/-- If a subset already carries the whole sum of positive weights, it is the whole set.  This is
the last step of a completeness proof by a mass formula; it contains none of its content. -/
theorem eq_of_weights_saturated {ι : Type*} [DecidableEq ι] (all known : Finset ι)
    (hsub : known ⊆ all) (w : ι → ℚ) (hpos : ∀ i ∈ all, 0 < w i)
    (hsum : ∑ i ∈ known, w i = ∑ i ∈ all, w i) : all = known := by
  by_contra hne
  obtain ⟨x, hx, hxk⟩ := Finset.exists_of_ssubset
    (ssubset_iff_subset_ne.mpr ⟨hsub, fun h => hne h.symm⟩)
  have hsplit : ∑ i ∈ all, w i = ∑ i ∈ known, w i + ∑ i ∈ all \ known, w i := by
    rw [← Finset.sum_union Finset.disjoint_sdiff, Finset.union_sdiff_of_subset hsub]
  have hzero : ∑ i ∈ all \ known, w i = 0 := by linarith
  have hx0 : w x = 0 :=
    (Finset.sum_eq_zero_iff_of_nonneg fun i hi => (hpos i (Finset.mem_sdiff.mp hi).1).le).mp hzero x
      (Finset.mem_sdiff.mpr ⟨hx, hxk⟩)
  exact (hpos x hx).ne' hx0

end DualScale.Elenchus.Autoresearch.ThreeTierChecks

/-! ## Axioms -/

#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.f_sum_zero
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.f_prod
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.X_e1
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.X_e2
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.X_e3
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.cubic_XInf
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.cubic_XZero
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.cubic_XOne
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.G_zero
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.G_one
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.G_two
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.G_rec
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.four_dvd_of_even
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.sq_mod_sixteen
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.norm_sq_mod_sixteen
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.eight_of_seven_add_one
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.eight_suffice_of_seven_eventually
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.eq_of_weights_saturated
