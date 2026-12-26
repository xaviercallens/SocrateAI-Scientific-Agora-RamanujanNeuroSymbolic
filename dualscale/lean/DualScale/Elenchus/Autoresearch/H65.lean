import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-!
# H65: two rows of the table of page 52 of the lost notebook, as exact identities

Hypothesis H65 of the autoresearch loop (`docs/elenchus/autoresearch/hypotheses/H65.md`), read from
page 52 of Ramanujan's lost notebook. With `s = √5`, `g = (1 + s)/2`, `c = 2^(1/3)` and
`t = 10^(1/3)`:

* `α = ((s + 1)/(2 s)) ((c - 1)/(1 + g c))^8` satisfies `α (1 - α) = (1/5) ((c - 1)/(c² + 1))^8`;
* `β = (g^5/(5 s)) ((t - 1)/(1 + ((3 + s)/(2 s)) t))^8` satisfies
  `β (1 - β) = (1/125) ((t - 1)/(1 + t²/5))^8`;
* the other reading of the ink, with `c²` in place of `c` inside `1 + g c`, is false.

## What is proved

For any field `K` of characteristic zero and any `s c t : K` with `s² = 5`, `c³ = 2`, `t³ = 10`:

* `H65.alpha_identity`, `H65.beta_identity`: the two identities above. The denominators are
  nonzero (`H65.den_ne_zero`, `H65.sq_add_one_ne_zero`, `H65.den_t_ne_zero`,
  `H65.sq_div_add_one_ne_zero`), so no side of the statements is a division by zero.
* `H65.alpha_add_conj`, `H65.beta_add_conj`: the reason. The number `α` and its conjugate under
  `s ↦ -s` have sum 1, and their product is the right-hand side, because
  `(1 + g c)(1 - c/g) = (c - 1)(c² + 1)` (`H65.den_mul`).

For the real numbers `s = √5`, `c = 2^(1/3)`, `t = 10^(1/3)`:

* `H65.alpha_identity_real`, `H65.beta_identity_real`: the same two identities.
* `H65.ink_reading_ne`: with `c²` inside the denominator the first identity fails (the left side is
  strictly smaller than the right side).

## What is NOT proved

That `α` is the singular modulus of degree 9 attached to the row of the table, or any other
modular meaning of these numbers. The statements are identities between algebraic numbers.

## Status

Classical algebra (a norm and a trace in a quadratic extension); nothing new is claimed. No custom
axiom, no unfinished proof.
-/

namespace DualScale.Elenchus.Autoresearch.H65

section Field

variable {K : Type*} [Field K] [CharZero K]

/-! ## The field `ℚ(√5, 2^(1/3))` -/

/-- `(1 - (s-1)/2 · c)^8`, reduced with `s² = 5` and `c³ = 2`. Here `(s - 1)/2 = 1/g`. -/
theorem w_pow_eight (s c : K) (hs : s ^ 2 = 5) (hc : c ^ 3 = 2) :
    (1 - (s - 1) / 2 * c) ^ 8 =
      1233 - 560 * s + (958 - 422 * s) * c + (752 - 336 * s) * c ^ 2 := by
  have h2 : (1 - (s - 1) / 2 * c) ^ 2 = 1 + c - c * s + 3 / 2 * c ^ 2 - 1 / 2 * c ^ 2 * s := by
    linear_combination (1 / 4 * c ^ 2) * hs
  have h4 : (1 - (s - 1) / 2 * c) ^ 4 =
      17 - 8 * s + 9 * c - 5 * c * s + 9 * c ^ 2 - 3 * c ^ 2 * s := by
    have e : (1 - (s - 1) / 2 * c) ^ 4 = ((1 - (s - 1) / 2 * c) ^ 2) ^ 2 := by ring
    rw [e, h2]
    linear_combination
      (3 - 4 * s + s ^ 2 + 9 / 4 * c - 3 / 2 * c * s + 1 / 4 * c * s ^ 2) * hc +
        (2 + 1 / 2 * c + c ^ 2) * hs
  have e : (1 - (s - 1) / 2 * c) ^ 8 = ((1 - (s - 1) / 2 * c) ^ 4) ^ 2 := by ring
  rw [e, h4]
  linear_combination
    (162 - 144 * s + 30 * s ^ 2 + 81 * c - 54 * c * s + 9 * c * s ^ 2) * hc +
      (124 + 98 * c + 73 * c ^ 2) * hs

/-- `(1 + g c)^8` with `g = (1 + s)/2`, reduced. -/
theorem v_pow_eight (s c : K) (hs : s ^ 2 = 5) (hc : c ^ 3 = 2) :
    (1 + (1 + s) / 2 * c) ^ 8 =
      1233 + 560 * s + (958 + 422 * s) * c + (752 + 336 * s) * c ^ 2 := by
  have h2 : (1 + (1 + s) / 2 * c) ^ 2 = 1 + c + c * s + 3 / 2 * c ^ 2 + 1 / 2 * c ^ 2 * s := by
    linear_combination (1 / 4 * c ^ 2) * hs
  have h4 : (1 + (1 + s) / 2 * c) ^ 4 =
      17 + 8 * s + 9 * c + 5 * c * s + 9 * c ^ 2 + 3 * c ^ 2 * s := by
    have e : (1 + (1 + s) / 2 * c) ^ 4 = ((1 + (1 + s) / 2 * c) ^ 2) ^ 2 := by ring
    rw [e, h2]
    linear_combination
      (3 + 4 * s + s ^ 2 + 9 / 4 * c + 3 / 2 * c * s + 1 / 4 * c * s ^ 2) * hc +
        (2 + 1 / 2 * c + c ^ 2) * hs
  have e : (1 + (1 + s) / 2 * c) ^ 8 = ((1 + (1 + s) / 2 * c) ^ 4) ^ 2 := by ring
  rw [e, h4]
  linear_combination
    (162 + 144 * s + 30 * s ^ 2 + 81 * c + 54 * c * s + 9 * c * s ^ 2) * hc +
      (124 + 98 * c + 73 * c ^ 2) * hs

omit [CharZero K] in
/-- `(c² + 1)^8 = 673 + 536 c + 416 c²` when `c³ = 2`. -/
theorem z_pow_eight (c : K) (hc : c ^ 3 = 2) :
    (c ^ 2 + 1) ^ 8 = 673 + 536 * c + 416 * c ^ 2 := by
  have h2 : (c ^ 2 + 1) ^ 2 = 1 + 2 * c + 2 * c ^ 2 := by linear_combination c * hc
  have h4 : (c ^ 2 + 1) ^ 4 = 17 + 12 * c + 8 * c ^ 2 := by
    have e : (c ^ 2 + 1) ^ 4 = ((c ^ 2 + 1) ^ 2) ^ 2 := by ring
    rw [e, h2]
    linear_combination (8 + 4 * c) * hc
  have e : (c ^ 2 + 1) ^ 8 = ((c ^ 2 + 1) ^ 4) ^ 2 := by ring
  rw [e, h4]
  linear_combination (192 + 64 * c) * hc

/-- **The trace.** `(s+1)(1 - c/g)^8 + (s-1)(1 + g c)^8 = 2 s (c² + 1)^8`. -/
theorem trace_identity (s c : K) (hs : s ^ 2 = 5) (hc : c ^ 3 = 2) :
    (s + 1) * (1 - (s - 1) / 2 * c) ^ 8 + (s - 1) * (1 + (1 + s) / 2 * c) ^ 8 =
      2 * s * (c ^ 2 + 1) ^ 8 := by
  rw [w_pow_eight s c hs hc, v_pow_eight s c hs hc, z_pow_eight c hc]
  ring

/-- **The norm.** `(1 + g c)(1 - c/g) = (c - 1)(c² + 1)`. -/
theorem den_mul (s c : K) (hs : s ^ 2 = 5) (hc : c ^ 3 = 2) :
    (1 + (1 + s) / 2 * c) * (1 - (s - 1) / 2 * c) = (c - 1) * (c ^ 2 + 1) := by
  linear_combination (-1 : K) * hc + (-1 / 4 * c ^ 2) * hs

lemma s_ne_zero (s : K) (hs : s ^ 2 = 5) : s ≠ 0 := by
  rintro rfl
  exact (by norm_num : (5 : K) ≠ 0) (by rw [← hs]; ring)

/-- `c² + 1 ≠ 0` when `c³ = 2`. -/
theorem sq_add_one_ne_zero (c : K) (hc : c ^ 3 = 2) : c ^ 2 + 1 ≠ 0 := by
  intro h
  have h1 : c = -2 := by linear_combination (-1 : K) * hc + c * h
  have h2 : (5 : K) = 0 := by rw [h1] at h; linear_combination h
  exact (by norm_num : (5 : K) ≠ 0) h2

/-- `1 + g c ≠ 0` when `s² = 5` and `c³ = 2`. -/
theorem den_ne_zero (s c : K) (hs : s ^ 2 = 5) (hc : c ^ 3 = 2) : 1 + (1 + s) / 2 * c ≠ 0 := by
  intro h
  have hm := den_mul s c hs hc
  rw [h, zero_mul] at hm
  rcases mul_eq_zero.mp hm.symm with h1 | h1
  · have h2 : c = 1 := by linear_combination h1
    rw [h2] at hc
    norm_num at hc
  · exact sq_add_one_ne_zero c hc h1

/-- **`α + α' = 1`**, where `α'` is the conjugate of `α` under `s ↦ -s`. -/
theorem alpha_add_conj (s c : K) (hs : s ^ 2 = 5) (hc : c ^ 3 = 2) :
    (s + 1) / (2 * s) * ((1 - (s - 1) / 2 * c) / (c ^ 2 + 1)) ^ 8 +
      (s - 1) / (2 * s) * ((1 + (1 + s) / 2 * c) / (c ^ 2 + 1)) ^ 8 = 1 := by
  have hs0 : s ≠ 0 := s_ne_zero s hs
  have hz := sq_add_one_ne_zero c hc
  have ht := trace_identity s c hs hc
  have hz8 : (c ^ 2 + 1) ^ 8 ≠ 0 := pow_ne_zero 8 hz
  rw [div_pow, div_pow, div_mul_div_comm, div_mul_div_comm, ← add_div,
    div_eq_one_iff_eq (mul_ne_zero (mul_ne_zero two_ne_zero hs0) hz8)]
  linear_combination ht

/-- **H65, first row.** With `s² = 5`, `c³ = 2` and `g = (1 + s)/2`, the number
`α = ((s + 1)/(2 s)) ((c - 1)/(1 + g c))^8` satisfies `α (1 - α) = (1/5) ((c - 1)/(c² + 1))^8`. -/
theorem alpha_identity (s c : K) (hs : s ^ 2 = 5) (hc : c ^ 3 = 2) :
    (s + 1) / (2 * s) * ((c - 1) / (1 + (1 + s) / 2 * c)) ^ 8 *
        (1 - (s + 1) / (2 * s) * ((c - 1) / (1 + (1 + s) / 2 * c)) ^ 8) =
      1 / 5 * ((c - 1) / (c ^ 2 + 1)) ^ 8 := by
  have hs0 : s ≠ 0 := s_ne_zero s hs
  have hz := sq_add_one_ne_zero c hc
  have hd := den_ne_zero s c hs hc
  have hm := den_mul s c hs hc
  -- the two quotients
  have hA : (c - 1) / (1 + (1 + s) / 2 * c) = (1 - (s - 1) / 2 * c) / (c ^ 2 + 1) := by
    rw [div_eq_div_iff hd hz]
    linear_combination (-1 : K) * hm
  have hAB : (1 - (s - 1) / 2 * c) / (c ^ 2 + 1) * ((1 + (1 + s) / 2 * c) / (c ^ 2 + 1)) =
      (c - 1) / (c ^ 2 + 1) := by
    rw [div_mul_div_comm, div_eq_div_iff (mul_ne_zero hz hz) hz]
    linear_combination (c ^ 2 + 1) * hm
  have htr := alpha_add_conj s c hs hc
  rw [hA]
  set A := (1 - (s - 1) / 2 * c) / (c ^ 2 + 1) with hAdef
  set B := (1 + (1 + s) / 2 * c) / (c ^ 2 + 1) with hBdef
  have h1 : 1 - (s + 1) / (2 * s) * A ^ 8 = (s - 1) / (2 * s) * B ^ 8 := by
    linear_combination (-1 : K) * htr
  have h2s : 2 * s ≠ 0 := mul_ne_zero two_ne_zero hs0
  have hk : (s + 1) / (2 * s) * ((s - 1) / (2 * s)) = 1 / 5 := by
    rw [div_mul_div_comm, div_eq_div_iff (mul_ne_zero h2s h2s) (by norm_num)]
    linear_combination hs
  rw [h1, ← hAB]
  linear_combination (A ^ 8 * B ^ 8) * hk

/-! ## The field `ℚ(√5, 10^(1/3))`: the row marked "Conjugate" -/

/-- `(1 + ((3 s + 5)/10) t)^8`, reduced with `s² = 5` and `t³ = 10`. -/
theorem d_one_pow_eight (s t : K) (hs : s ^ 2 = 5) (ht : t ^ 3 = 10) :
    (1 + (3 * s + 5) / 10 * t) ^ 8 =
      20277 / 5 + 9072 / 5 * s + (9342 / 5 + 20898 / 25 * s) * t +
        (20304 / 25 + 9072 / 25 * s) * t ^ 2 := by
  have h2 : (1 + (3 * s + 5) / 10 * t) ^ 2 =
      1 + t + 3 / 5 * t * s + 7 / 10 * t ^ 2 + 3 / 10 * t ^ 2 * s := by
    linear_combination (9 / 100 * t ^ 2) * hs
  have h4 : (1 + (3 * s + 5) / 10 * t) ^ 4 =
      33 + 72 / 5 * s + 57 / 5 * t + 27 / 5 * t * s + 21 / 5 * t ^ 2 + 9 / 5 * t ^ 2 * s := by
    have e : (1 + (3 * s + 5) / 10 * t) ^ 4 = ((1 + (3 * s + 5) / 10 * t) ^ 2) ^ 2 := by ring
    rw [e, h2]
    linear_combination
      (7 / 5 + 36 / 25 * s + 9 / 25 * s ^ 2 + 49 / 100 * t + 21 / 50 * t * s +
          9 / 100 * t * s ^ 2) * ht +
        (18 / 5 + 9 / 10 * t + 9 / 25 * t ^ 2) * hs
  have e : (1 + (3 * s + 5) / 10 * t) ^ 8 = ((1 + (3 * s + 5) / 10 * t) ^ 4) ^ 2 := by ring
  rw [e, h4]
  linear_combination
    (2394 / 25 + 432 / 5 * s + 486 / 25 * s ^ 2 + 441 / 25 * t + 378 / 25 * t * s +
        81 / 25 * t * s ^ 2) * ht +
      (10044 / 25 + 4698 / 25 * t + 81 * t ^ 2) * hs

/-- `(1 - ((3 s - 5)/10) t)^8`, reduced: the conjugate of `d_one_pow_eight` under `s ↦ -s`. -/
theorem d_two_pow_eight (s t : K) (hs : s ^ 2 = 5) (ht : t ^ 3 = 10) :
    (1 - (3 * s - 5) / 10 * t) ^ 8 =
      20277 / 5 - 9072 / 5 * s + (9342 / 5 - 20898 / 25 * s) * t +
        (20304 / 25 - 9072 / 25 * s) * t ^ 2 := by
  have hs' : (-s) ^ 2 = 5 := by rw [neg_sq]; exact hs
  have h := d_one_pow_eight (-s) t hs' ht
  have e : 1 + (3 * -s + 5) / 10 * t = 1 - (3 * s - 5) / 10 * t := by ring
  rw [e] at h
  rw [h]
  ring

/-- `(1 + t²/5)^8 = 1593/25 + (3672/125) t + (1728/125) t²` when `t³ = 10`. -/
theorem zt_pow_eight (t : K) (ht : t ^ 3 = 10) :
    (1 + t ^ 2 / 5) ^ 8 = 1593 / 25 + 3672 / 125 * t + 1728 / 125 * t ^ 2 := by
  have h2 : (1 + t ^ 2 / 5) ^ 2 = 1 + 2 / 5 * t + 2 / 5 * t ^ 2 := by
    linear_combination (1 / 25 * t) * ht
  have h4 : (1 + t ^ 2 / 5) ^ 4 = 21 / 5 + 12 / 5 * t + 24 / 25 * t ^ 2 := by
    have e : (1 + t ^ 2 / 5) ^ 4 = ((1 + t ^ 2 / 5) ^ 2) ^ 2 := by ring
    rw [e, h2]
    linear_combination (8 / 25 + 4 / 25 * t) * ht
  have e : (1 + t ^ 2 / 5) ^ 8 = ((1 + t ^ 2 / 5) ^ 4) ^ 2 := by ring
  rw [e, h4]
  linear_combination (576 / 125 + 576 / 625 * t) * ht

/-- `g^5 = (11 + 5 s)/2` for `g = (1 + s)/2`, `s² = 5`. -/
theorem g_pow_five (s : K) (hs : s ^ 2 = 5) : ((1 + s) / 2) ^ 5 = (11 + 5 * s) / 2 := by
  linear_combination (35 / 32 + 15 / 32 * s + 5 / 32 * s ^ 2 + 1 / 32 * s ^ 3) * hs

/-- **The trace** for the second row. -/
theorem trace_identity_t (s t : K) (hs : s ^ 2 = 5) (ht : t ^ 3 = 10) :
    (11 + 5 * s) / 2 * (1 - (3 * s - 5) / 10 * t) ^ 8 -
        (11 - 5 * s) / 2 * (1 + (3 * s + 5) / 10 * t) ^ 8 =
      5 * s * (1 + t ^ 2 / 5) ^ 8 := by
  rw [d_one_pow_eight s t hs ht, d_two_pow_eight s t hs ht, zt_pow_eight t ht]
  ring

/-- **The norm** for the second row. -/
theorem den_mul_t (s t : K) (hs : s ^ 2 = 5) (ht : t ^ 3 = 10) :
    (1 + (3 * s + 5) / 10 * t) * (1 - (3 * s - 5) / 10 * t) = (t - 1) * (1 + t ^ 2 / 5) := by
  linear_combination (-1 / 5 : K) * ht + (-9 / 100 * t ^ 2) * hs

/-- `1 + t²/5 ≠ 0` when `t³ = 10`. -/
theorem sq_div_add_one_ne_zero (t : K) (ht : t ^ 3 = 10) : 1 + t ^ 2 / 5 ≠ 0 := by
  intro h
  have h1 : t = -2 := by linear_combination (-1 / 5 : K) * ht + t * h
  have h2 : (9 : K) = 0 := by rw [h1] at h; linear_combination 5 * h
  exact (by norm_num : (9 : K) ≠ 0) h2

/-- `1 + ((3 s + 5)/10) t ≠ 0` when `s² = 5` and `t³ = 10`. -/
theorem den_t_ne_zero (s t : K) (hs : s ^ 2 = 5) (ht : t ^ 3 = 10) :
    1 + (3 * s + 5) / 10 * t ≠ 0 := by
  intro h
  have hm := den_mul_t s t hs ht
  rw [h, zero_mul] at hm
  rcases mul_eq_zero.mp hm.symm with h1 | h1
  · have h2 : t = 1 := by linear_combination h1
    rw [h2] at ht
    norm_num at ht
  · exact sq_div_add_one_ne_zero t ht h1

/-- The coefficient written `(3 + √5)/(2√5)` on the page is `(3 s + 5)/10`. -/
theorem coeff_eq (s : K) (hs : s ^ 2 = 5) : (3 + s) / (2 * s) = (3 * s + 5) / 10 := by
  have hs0 : s ≠ 0 := s_ne_zero s hs
  rw [div_eq_div_iff (mul_ne_zero two_ne_zero hs0) (by norm_num)]
  linear_combination (-6 : K) * hs

/-- **`β + β' = 1`**, where `β'` is the conjugate of `β` under `s ↦ -s`. -/
theorem beta_add_conj (s t : K) (hs : s ^ 2 = 5) (ht : t ^ 3 = 10) :
    (11 + 5 * s) / 2 / (5 * s) * ((1 - (3 * s - 5) / 10 * t) / (1 + t ^ 2 / 5)) ^ 8 -
      (11 - 5 * s) / 2 / (5 * s) * ((1 + (3 * s + 5) / 10 * t) / (1 + t ^ 2 / 5)) ^ 8 = 1 := by
  have hs0 : s ≠ 0 := s_ne_zero s hs
  have hz := sq_div_add_one_ne_zero t ht
  have htr := trace_identity_t s t hs ht
  rw [div_pow, div_pow]
  have hz8 : (1 + t ^ 2 / 5) ^ 8 ≠ 0 := pow_ne_zero 8 hz
  rw [div_mul_div_comm, div_mul_div_comm, ← sub_div, div_eq_one_iff_eq (mul_ne_zero
    (mul_ne_zero (by norm_num) hs0) hz8)]
  linear_combination htr

/-- **H65, the row marked "Conjugate".** With `s² = 5`, `t³ = 10` and `g = (1 + s)/2`, the number
`β = (g^5/(5 s)) ((t - 1)/(1 + ((3 + s)/(2 s)) t))^8` satisfies
`β (1 - β) = (1/125) ((t - 1)/(1 + t²/5))^8`. -/
theorem beta_identity (s t : K) (hs : s ^ 2 = 5) (ht : t ^ 3 = 10) :
    1 / (5 * s) * ((1 + s) / 2) ^ 5 * ((t - 1) / (1 + (3 + s) / (2 * s) * t)) ^ 8 *
        (1 - 1 / (5 * s) * ((1 + s) / 2) ^ 5 * ((t - 1) / (1 + (3 + s) / (2 * s) * t)) ^ 8) =
      1 / 125 * ((t - 1) / (1 + t ^ 2 / 5)) ^ 8 := by
  have hs0 : s ≠ 0 := s_ne_zero s hs
  have hz := sq_div_add_one_ne_zero t ht
  have hd := den_t_ne_zero s t hs ht
  have hm := den_mul_t s t hs ht
  rw [coeff_eq s hs, g_pow_five s hs]
  have hA : (t - 1) / (1 + (3 * s + 5) / 10 * t) =
      (1 - (3 * s - 5) / 10 * t) / (1 + t ^ 2 / 5) := by
    rw [div_eq_div_iff hd hz]
    linear_combination (-1 : K) * hm
  have hAB : (1 - (3 * s - 5) / 10 * t) / (1 + t ^ 2 / 5) *
      ((1 + (3 * s + 5) / 10 * t) / (1 + t ^ 2 / 5)) = (t - 1) / (1 + t ^ 2 / 5) := by
    rw [div_mul_div_comm, div_eq_div_iff (mul_ne_zero hz hz) hz]
    linear_combination (1 + t ^ 2 / 5) * hm
  have htr := beta_add_conj s t hs ht
  rw [hA]
  set A := (1 - (3 * s - 5) / 10 * t) / (1 + t ^ 2 / 5) with hAdef
  set B := (1 + (3 * s + 5) / 10 * t) / (1 + t ^ 2 / 5) with hBdef
  have h1 : 1 - 1 / (5 * s) * ((11 + 5 * s) / 2) * A ^ 8 =
      -((11 - 5 * s) / 2 / (5 * s)) * B ^ 8 := by
    linear_combination (-1 : K) * htr
  have h5s : 5 * s ≠ 0 := mul_ne_zero (by norm_num) hs0
  have hk : 1 / (5 * s) * ((11 + 5 * s) / 2) * -((11 - 5 * s) / 2 / (5 * s)) = 1 / 125 := by
    have hi : 5 * s * (5 * s)⁻¹ = 1 := mul_inv_cancel₀ h5s
    rw [one_div, div_eq_mul_inv ((11 - 5 * s) / 2) (5 * s)]
    linear_combination (121 / 20 * ((5 * s)⁻¹) ^ 2) * hs +
      (1 / 125 * (5 * s * (5 * s)⁻¹ + 1)) * hi
  rw [h1, ← hAB]
  linear_combination (A ^ 8 * B ^ 8) * hk

end Field

/-! ## The real numbers of the page -/

section Real

/-- `(2^(1/3))^3 = 2` in `ℝ`. -/
theorem cbrt_two_cube : ((2 : ℝ) ^ ((1 : ℝ) / 3)) ^ 3 = 2 := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  norm_num

/-- `(10^(1/3))^3 = 10` in `ℝ`. -/
theorem cbrt_ten_cube : ((10 : ℝ) ^ ((1 : ℝ) / 3)) ^ 3 = 10 := by
  rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
  norm_num

theorem sqrt_five_sq : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)

/-- **H65, first row, in `ℝ`**: `s = √5`, `c = 2^(1/3)`. -/
theorem alpha_identity_real :
    (Real.sqrt 5 + 1) / (2 * Real.sqrt 5) *
        (((2 : ℝ) ^ ((1 : ℝ) / 3) - 1) /
          (1 + (1 + Real.sqrt 5) / 2 * (2 : ℝ) ^ ((1 : ℝ) / 3))) ^ 8 *
        (1 - (Real.sqrt 5 + 1) / (2 * Real.sqrt 5) *
          (((2 : ℝ) ^ ((1 : ℝ) / 3) - 1) /
            (1 + (1 + Real.sqrt 5) / 2 * (2 : ℝ) ^ ((1 : ℝ) / 3))) ^ 8) =
      1 / 5 * (((2 : ℝ) ^ ((1 : ℝ) / 3) - 1) / (((2 : ℝ) ^ ((1 : ℝ) / 3)) ^ 2 + 1)) ^ 8 :=
  alpha_identity _ _ sqrt_five_sq cbrt_two_cube

/-- **H65, the row marked "Conjugate", in `ℝ`**: `s = √5`, `t = 10^(1/3)`. -/
theorem beta_identity_real :
    1 / (5 * Real.sqrt 5) * ((1 + Real.sqrt 5) / 2) ^ 5 *
        (((10 : ℝ) ^ ((1 : ℝ) / 3) - 1) /
          (1 + (3 + Real.sqrt 5) / (2 * Real.sqrt 5) * (10 : ℝ) ^ ((1 : ℝ) / 3))) ^ 8 *
        (1 - 1 / (5 * Real.sqrt 5) * ((1 + Real.sqrt 5) / 2) ^ 5 *
          (((10 : ℝ) ^ ((1 : ℝ) / 3) - 1) /
            (1 + (3 + Real.sqrt 5) / (2 * Real.sqrt 5) * (10 : ℝ) ^ ((1 : ℝ) / 3))) ^ 8) =
      1 / 125 * (((10 : ℝ) ^ ((1 : ℝ) / 3) - 1) / (1 + ((10 : ℝ) ^ ((1 : ℝ) / 3)) ^ 2 / 5)) ^ 8 :=
  beta_identity _ _ sqrt_five_sq cbrt_ten_cube

/-- A real identity `α (1 - α) = N` cannot hold for a second number `α₄` with
`0 < α₄ ≤ α/2` and `α < 1/2`: the function `x (1 - x)` increases on `[0, 1/2]`. -/
lemma mul_one_sub_lt {a a4 : ℝ} (h0 : 0 < a4) (h1 : a4 ≤ a / 2) (h2 : a < 1 / 2) :
    a4 * (1 - a4) < a * (1 - a) := by
  nlinarith [mul_pos h0 h0]

/-- **The other reading of the ink is false.** With `c²` (that is, `4^(1/3)`) in place of `c`
inside the denominator `1 + g c`, the left side is strictly smaller than `(1/5) ((c-1)/(c²+1))^8`.
This is the negative control of H65. -/
theorem ink_reading_ne :
    (Real.sqrt 5 + 1) / (2 * Real.sqrt 5) *
        (((2 : ℝ) ^ ((1 : ℝ) / 3) - 1) /
          (1 + (1 + Real.sqrt 5) / 2 * ((2 : ℝ) ^ ((1 : ℝ) / 3)) ^ 2)) ^ 8 *
        (1 - (Real.sqrt 5 + 1) / (2 * Real.sqrt 5) *
          (((2 : ℝ) ^ ((1 : ℝ) / 3) - 1) /
            (1 + (1 + Real.sqrt 5) / 2 * ((2 : ℝ) ^ ((1 : ℝ) / 3)) ^ 2)) ^ 8) ≠
      1 / 5 * (((2 : ℝ) ^ ((1 : ℝ) / 3) - 1) / (((2 : ℝ) ^ ((1 : ℝ) / 3)) ^ 2 + 1)) ^ 8 := by
  rw [← alpha_identity_real]
  set s := Real.sqrt 5 with hsdef
  set c := (2 : ℝ) ^ ((1 : ℝ) / 3) with hcdef
  have hs2 : s ^ 2 = 5 := sqrt_five_sq
  have hc3 : c ^ 3 = 2 := cbrt_two_cube
  have hs0 : 0 ≤ s := Real.sqrt_nonneg 5
  have hc0 : 0 < c := Real.rpow_pos_of_pos (by norm_num) _
  -- bounds: 2 ≤ s, 5/4 < c < 13/10
  have hs2' : 2 ≤ s := by nlinarith
  have hcl : 5 / 4 < c := by
    by_contra h
    have h := not_lt.mp h
    have h3 : c ^ 3 ≤ (5 / 4) ^ 3 := pow_le_pow_left₀ hc0.le h 3
    rw [hc3] at h3
    norm_num at h3
  have hcu : c < 13 / 10 := by
    by_contra h
    have h := not_lt.mp h
    have h3 : (13 / 10 : ℝ) ^ 3 ≤ c ^ 3 := pow_le_pow_left₀ (by norm_num) h 3
    rw [hc3] at h3
    norm_num at h3
  set g := (1 + s) / 2 with hgdef
  have hg : 3 / 2 ≤ g := by rw [hgdef]; linarith
  have hk0 : 0 < (s + 1) / (2 * s) := by positivity
  have hk1 : (s + 1) / (2 * s) < 1 := by
    rw [div_lt_one (by positivity)]
    linarith
  have hd : 0 < 1 + g * c := by positivity
  have hd4 : 0 < 1 + g * c ^ 2 := by positivity
  have hnum : 0 < c - 1 := by linarith
  -- the two quotients
  have ha0 : 0 < (c - 1) / (1 + g * c) := div_pos hnum hd
  have ha4 : 0 < (c - 1) / (1 + g * c ^ 2) := div_pos hnum hd4
  have hau : (c - 1) / (1 + g * c) ≤ 3 / 10 := by
    rw [div_le_iff₀ hd]
    nlinarith [mul_pos (by linarith : (0 : ℝ) < g) hc0]
  have hratio : (c - 1) / (1 + g * c ^ 2) ≤ 10 / 11 * ((c - 1) / (1 + g * c)) := by
    have hgc : 15 / 8 ≤ g * c := by nlinarith
    have h10 : (3 / 2 : ℝ) ≤ 10 * c - 11 := by linarith
    have hprod : 15 / 8 * (3 / 2) ≤ g * c * (10 * c - 11) :=
      mul_le_mul hgc h10 (by norm_num) (by positivity)
    have key : 0 ≤ 10 * (1 + g * c ^ 2) - 11 * (1 + g * c) := by nlinarith
    rw [← mul_div_assoc, div_le_div_iff₀ hd4 hd]
    nlinarith [mul_nonneg hnum.le key]
  have hpow : ((c - 1) / (1 + g * c ^ 2)) ^ 8 ≤ 1 / 2 * ((c - 1) / (1 + g * c)) ^ 8 := by
    have h1 := pow_le_pow_left₀ ha4.le hratio 8
    rw [mul_pow] at h1
    have h2 : (10 / 11 : ℝ) ^ 8 ≤ 1 / 2 := by norm_num
    exact h1.trans (mul_le_mul_of_nonneg_right h2 (by positivity))
  have hsmall : ((c - 1) / (1 + g * c)) ^ 8 < 1 / 2 := by
    have h1 := pow_le_pow_left₀ ha0.le hau 8
    have h2 : (3 / 10 : ℝ) ^ 8 < 1 / 2 := by norm_num
    exact lt_of_le_of_lt h1 h2
  refine ne_of_lt (mul_one_sub_lt (by positivity) ?_ ?_)
  · calc (s + 1) / (2 * s) * ((c - 1) / (1 + g * c ^ 2)) ^ 8
        ≤ (s + 1) / (2 * s) * (1 / 2 * ((c - 1) / (1 + g * c)) ^ 8) :=
          mul_le_mul_of_nonneg_left hpow hk0.le
      _ = (s + 1) / (2 * s) * ((c - 1) / (1 + g * c)) ^ 8 / 2 := by ring
  · calc (s + 1) / (2 * s) * ((c - 1) / (1 + g * c)) ^ 8
        ≤ 1 * ((c - 1) / (1 + g * c)) ^ 8 :=
          mul_le_mul_of_nonneg_right hk1.le (by positivity)
      _ < 1 / 2 := by rw [one_mul]; exact hsmall

end Real

end DualScale.Elenchus.Autoresearch.H65
