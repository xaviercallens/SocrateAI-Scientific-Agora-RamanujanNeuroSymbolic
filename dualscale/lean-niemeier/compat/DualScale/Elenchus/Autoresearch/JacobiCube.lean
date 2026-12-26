import DualScale.Elenchus.LostNotebook.RogersRamanujan
import Mathlib.Combinatorics.Enumerative.Pentagonal.PowerSeries

/-!
# Jacobi's cube identity in `ℤ⟦q⟧` (formalisation of a classical theorem; nothing new)

`jacobi_cube : (pentagonalSeries ℤ)^3 = jacobiCube`, i.e. `(∏_{m≥1}(1-q^m))^3 = ∑_{m≥0} (-1)^m (2m+1) q^{m(m+1)/2}`.
No `sorry`, no axiom, no `native_decide`; kernel axioms: propext, Classical.choice, Quot.sound.

Route (derivative of the finite Jacobi triple product at `z = 1`, without analysis):
1. `qb_thm` (from `RogersRamanujan.lean`) in the ring `ℤ⟦q⟧[Y]` with `b = q`, `u = -(1+Y) q^N`, `N = n+1`.
   The left side has the factor `(q^0 - z) = -Y`; coefficients of `Y^0`, `Y^1` give
   `finite_first_order`; with the exponent identity `exp_eq` this is `finite_identity`:
   `∑_{j=-N}^{N} (-1)^j j q^{j(j+1)/2} [2N, N+j]_q = (q;q)_N (q;q)_{N-1}`.
2. Limit via congruences mod `X^{m+1}` (`term_cong`, `window_sum`, `key_cong`): `Pinf² = Binf · J`
   with `J = jacobiCube`, `Binf Pinf = 1`; pairing `j ↔ -1-j` (`pairing`).
3. `Pinf 1 = pentagonalSeries ℤ` (`Pinf_eq_pentagonalSeries`, Mathlib's pentagonal theorem).
-/

open Finset PowerSeries
open DualScale.Elenchus.LostNotebook.RogersRamanujan

namespace DualScale.Elenchus.Autoresearch.JacobiCube

section PartA
variable {R S : Type*} [CommRing R] [CommRing S]

lemma gb_map (f : R →+* S) (b : R) : ∀ n k : ℕ, f (gb b n k) = gb (f b) n k
  | 0, 0 => by simp
  | 0, k + 1 => by simp
  | n + 1, 0 => by simp
  | n + 1, k + 1 => by
      rw [gb_succ_succ, gb_succ_succ, map_add, map_mul, map_pow, gb_map f b n k,
        gb_map f b n (k + 1)]

lemma prod_pow_Tri (b : R) : ∀ N : ℕ, ∏ m ∈ range N, b ^ m = b ^ Tri N
  | 0 => by simp [Tri]
  | N + 1 => by rw [prod_range_succ, prod_pow_Tri b N, ← pow_add]; rfl

/-- `∏_{m<N} (-(z b^N) + b^m) = b^{T(N)} ∏_{i<N} (1 - z b^{i+1})`. -/
lemma blockA (b z : R) (N : ℕ) :
    ∏ m ∈ range N, (-(z * b ^ N) + b ^ m) = b ^ Tri N * ∏ i ∈ range N, (1 - z * b ^ (i + 1)) := by
  rw [← prod_pow_Tri, ← prod_range_reflect (fun i => 1 - z * b ^ (i + 1)) N,
    ← prod_mul_distrib]
  refine prod_congr rfl fun m hm => ?_
  have hm := mem_range.mp hm
  obtain ⟨d, rfl⟩ : ∃ d, N = m + (d + 1) := ⟨N - m - 1, by omega⟩
  have e : m + (d + 1) - 1 - m = d := by omega
  rw [e]
  ring

lemma blockB (b z : R) (N : ℕ) :
    ∏ i ∈ range N, (-(z * b ^ N) + b ^ (N + i)) = (b ^ N) ^ N * ∏ i ∈ range N, (b ^ i - z) := by
  have h : ∀ i ∈ range N, (-(z * b ^ N) + b ^ (N + i)) = b ^ N * (b ^ i - z) := by
    intro i _; ring
  rw [prod_congr rfl h, prod_mul_distrib, prod_const, card_range]

end PartA

section PartB

/-- The `q`-binomial theorem in `ℤ⟦q⟧[Y]` with `z = 1 + Y`, `u = -z q^N`, `N = n + 1`, expanded
to first order in `Y`.  This gives the first-order (derivative at `z = 1`) form of the finite
Jacobi triple product.  Output: the two linear relations among the numbers
`a_k = (-1)^k q^{T(2N-k) + N k} [2N, k]`. -/
lemma finite_first_order (n : ℕ) :
    (∑ k ∈ range (2 * (n + 1) + 1),
        (-1 : ℤ⟦X⟧) ^ k * X ^ (Tri (2 * (n + 1) - k) + (n + 1) * k) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k = 0) ∧
    (∑ k ∈ range (2 * (n + 1) + 1),
        (-1 : ℤ⟦X⟧) ^ k * X ^ (Tri (2 * (n + 1) - k) + (n + 1) * k) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k * (k : ℤ⟦X⟧)
      = -(X ^ (Tri (n + 1) + (n + 1) * (n + 1)) * (-1) ^ n *
          ((∏ i ∈ range (n + 1), (1 - (X : ℤ⟦X⟧) ^ (i + 1))) * ∏ i ∈ range n, (1 - (X : ℤ⟦X⟧) ^ (i + 1))))) := by
  set q : ℤ⟦X⟧ := X with hq
  set b : Polynomial (ℤ⟦X⟧) := Polynomial.C q with hb
  set z : Polynomial (ℤ⟦X⟧) := 1 + Polynomial.X with hz
  have hQB := qb_thm b (-(z * b ^ (n + 1))) (2 * (n + 1))
  -- left side
  have hL : ∏ m ∈ range (2 * (n + 1)), (-(z * b ^ (n + 1)) + b ^ m)
      = Polynomial.X * (-(b ^ Tri (n + 1) * (∏ i ∈ range (n + 1), (1 - z * b ^ (i + 1)))
          * ((b ^ (n + 1)) ^ (n + 1) * ∏ i ∈ range n, (b ^ (i + 1) - z)))) := by
    rw [two_mul (n + 1), prod_range_add, blockA, blockB, prod_range_succ' (fun i => b ^ i - z) n]
    have : b ^ 0 - z = -Polynomial.X := by rw [hz]; ring
    simp only [this]
    ring
  -- right side
  have hR : ∑ k ∈ range (2 * (n + 1) + 1), b ^ Tri (2 * (n + 1) - k) * gb b (2 * (n + 1)) k
        * (-(z * b ^ (n + 1))) ^ k
      = ∑ k ∈ range (2 * (n + 1) + 1), Polynomial.C ((-1 : ℤ⟦X⟧) ^ k *
          q ^ (Tri (2 * (n + 1) - k) + (n + 1) * k) * gb q (2 * (n + 1)) k) * (1 + Polynomial.X) ^ k := by
    refine sum_congr rfl fun k _ => ?_
    have : gb b (2 * (n + 1)) k = Polynomial.C (gb q (2 * (n + 1)) k) := by
      rw [hb]; exact (gb_map Polynomial.C q _ _).symm
    rw [this, neg_pow (z * b ^ (n + 1)) k, mul_pow z]
    simp only [hb, hz, map_mul, map_pow, map_neg, map_one]
    ring
  rw [hL, hR] at hQB
  constructor
  · have := congrArg (fun p : Polynomial ℤ⟦X⟧ => p.coeff 0) hQB
    simp only [Polynomial.coeff_X_mul_zero, Polynomial.finsetSum_coeff] at this
    simp only [Polynomial.coeff_C_mul, Polynomial.coeff_one_add_X_pow] at this
    simpa using this.symm
  · have := congrArg (fun p : Polynomial ℤ⟦X⟧ => p.coeff 1) hQB
    simp only [Polynomial.finsetSum_coeff, Polynomial.coeff_C_mul,
      Polynomial.coeff_one_add_X_pow] at this
    have h2 : (Polynomial.X * (-(b ^ Tri (n + 1) * (∏ i ∈ range (n + 1), (1 - z * b ^ (i + 1)))
          * ((b ^ (n + 1)) ^ (n + 1) * ∏ i ∈ range n, (b ^ (i + 1) - z)))) : Polynomial ℤ⟦X⟧).coeff 1
        = -(q ^ (Tri (n + 1) + (n + 1) * (n + 1)) * (-1) ^ n *
          ((∏ i ∈ range (n + 1), (1 - q ^ (i + 1))) * ∏ i ∈ range n, (1 - q ^ (i + 1)))) := by
      rw [show (1 : ℕ) = 0 + 1 from rfl, Polynomial.coeff_X_mul, Polynomial.coeff_zero_eq_eval_zero]
      simp only [Polynomial.eval_neg, Polynomial.eval_mul, Polynomial.eval_prod, Polynomial.eval_pow,
        Polynomial.eval_sub, Polynomial.eval_one, hz, hb, Polynomial.eval_add, Polynomial.eval_X,
        Polynomial.eval_C, add_zero]
      have : ∏ i ∈ range n, (q ^ (i + 1) - 1) = (-1) ^ n * ∏ i ∈ range n, (1 - q ^ (i + 1)) := by
        have e : ∏ i ∈ range n, (q ^ (i + 1) - 1) = ∏ i ∈ range n, ((-1) * (1 - q ^ (i + 1))) :=
          prod_congr rfl fun i _ => by ring
        rw [e, prod_mul_distrib, prod_const, card_range]
      rw [this, ← pow_mul]
      rw [pow_add]
      ring_nf
    rw [h2] at this
    simpa using this.symm

end PartB

section PartC

/-- The exponent `j (j+1) / 2` (a natural number for every integer `j`). -/
def ex (j : ℤ) : ℕ := (j * (j + 1) / 2).toNat

lemma two_ex (j : ℤ) : 2 * (ex j : ℤ) = j * (j + 1) := by
  have hev : (2 : ℤ) ∣ j * (j + 1) := by
    obtain ⟨r, hr⟩ := Int.even_mul_succ_self j
    exact ⟨r, by linear_combination hr⟩
  have hnn : 0 ≤ j * (j + 1) := by
    rcases le_or_gt 0 j with hj | hj
    · exact mul_nonneg hj (by omega)
    · nlinarith
  unfold ex
  rw [Int.toNat_of_nonneg (Int.ediv_nonneg hnn (by norm_num))]
  exact Int.mul_ediv_cancel' hev

lemma exp_eq (n k : ℕ) (hk : k ≤ 2 * (n + 1)) :
    Tri (2 * (n + 1) - k) + (n + 1) * k
      = (Tri (n + 1) + (n + 1) * (n + 1)) + ex ((k : ℤ) - (n + 1)) := by
  have T2 := two_mul_Tri_int (2 * (n + 1) - k)
  have T1 := two_mul_Tri_int (n + 1)
  have P := two_ex ((k : ℤ) - (n + 1))
  have hm : ((2 * (n + 1) - k : ℕ) : ℤ) = 2 * ((n : ℤ) + 1) - k := by omega
  rw [hm] at T2
  have : ((Tri (2 * (n + 1) - k) + (n + 1) * k : ℕ) : ℤ)
      = (((Tri (n + 1) + (n + 1) * (n + 1)) + ex ((k : ℤ) - (n + 1)) : ℕ) : ℤ) := by
    push_cast at T1 T2 P ⊢
    nlinarith [T1, T2, P]
  exact_mod_cast this

/-- **Finite identity** (derivative at `z = 1` of the finite Jacobi triple product):
`∑_{j=-N}^{N} (-1)^j j q^{j(j+1)/2} [2N, N+j]_q = (q;q)_N (q;q)_{N-1}`, `N = n+1`
(summed over `k = N + j`). -/
theorem finite_identity (n : ℕ) :
    ∑ k ∈ range (2 * (n + 1) + 1),
        (((k : ℤ) - (n + 1) : ℤ) : ℤ⟦X⟧) *
          (sgn ((k : ℤ) - (n + 1)) * X ^ ex ((k : ℤ) - (n + 1)) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k)
      = pp 1 (n + 1) * pp 1 n := by
  obtain ⟨h0, h1⟩ := finite_first_order n
  set c : ℕ := Tri (n + 1) + (n + 1) * (n + 1) with hc
  set S : ℤ⟦X⟧ := ∑ k ∈ range (2 * (n + 1) + 1),
        (((k : ℤ) - (n + 1) : ℤ) : ℤ⟦X⟧) *
          (sgn ((k : ℤ) - (n + 1)) * X ^ ex ((k : ℤ) - (n + 1)) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k) with hS
  have hterm : ∀ k ∈ range (2 * (n + 1) + 1),
      (-1 : ℤ⟦X⟧) ^ k * X ^ (Tri (2 * (n + 1) - k) + (n + 1) * k) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k
        * ((k : ℤ⟦X⟧) - ((n + 1 : ℕ) : ℤ⟦X⟧))
      = X ^ c * (-1) ^ (n + 1) * ((((k : ℤ) - (n + 1) : ℤ) : ℤ⟦X⟧) *
          (sgn ((k : ℤ) - (n + 1)) * X ^ ex ((k : ℤ) - (n + 1)) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k)) := by
    intro k hk
    have hk := mem_range.mp hk
    rw [exp_eq n k (by omega), neg_one_pow_eq_sgn k (n + 1) ((k : ℤ) - (n + 1)) (by push_cast; ring)]
    push_cast
    ring
  have hsum : ∑ k ∈ range (2 * (n + 1) + 1),
      (-1 : ℤ⟦X⟧) ^ k * X ^ (Tri (2 * (n + 1) - k) + (n + 1) * k) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k
        * ((k : ℤ⟦X⟧) - ((n + 1 : ℕ) : ℤ⟦X⟧)) = X ^ c * (-1) ^ (n + 1) * S := by
    rw [sum_congr rfl hterm, ← mul_sum]
  have hsum2 : ∑ k ∈ range (2 * (n + 1) + 1),
      (-1 : ℤ⟦X⟧) ^ k * X ^ (Tri (2 * (n + 1) - k) + (n + 1) * k) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k
        * ((k : ℤ⟦X⟧) - ((n + 1 : ℕ) : ℤ⟦X⟧))
      = -(X ^ c * (-1) ^ n * ((∏ i ∈ range (n + 1), (1 - (X : ℤ⟦X⟧) ^ (i + 1))) *
          ∏ i ∈ range n, (1 - (X : ℤ⟦X⟧) ^ (i + 1)))) := by
    simp only [mul_sub, sum_sub_distrib, ← sum_mul, h0, zero_mul, sub_zero]
    exact h1
  have hne : (X : ℤ⟦X⟧) ^ c * (-1) ^ (n + 1) ≠ 0 :=
    mul_ne_zero (pow_ne_zero _ X_ne_zero) (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero))
  refine mul_left_cancel₀ hne ?_
  have e := hsum.symm.trans hsum2
  rw [e]
  unfold pp
  simp only [one_mul]
  ring

end PartC

section PartD

/-- The weight `j (-1)^j q^{j(j+1)/2}` of the `j`-th term. -/
noncomputable def w (j : ℤ) : ℤ⟦X⟧ := ((j : ℤ) : ℤ⟦X⟧) * (sgn j * X ^ ex j)

lemma ex_ge (m : ℕ) (j : ℤ) (h : j < -((m : ℤ) + 1) ∨ (m : ℤ) + 1 < j) : m + 1 ≤ ex j := by
  have h2 := two_ex j
  have : (m : ℤ) + 1 ≤ ex j := by
    rcases h with h | h
    · nlinarith
    · nlinarith
  omega

lemma term_cong (m n k : ℕ) (hn : 2 * m + 2 ≤ n + 1) (hk : k < 2 * (n + 1) + 1) :
    Cg (m + 1)
      ((((k : ℤ) - (n + 1) : ℤ) : ℤ⟦X⟧) *
          (sgn ((k : ℤ) - (n + 1)) * X ^ ex ((k : ℤ) - (n + 1)) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k))
      (if (-((m : ℤ) + 1) ≤ (k : ℤ) - (n + 1) ∧ (k : ℤ) - (n + 1) ≤ (m : ℤ) + 1)
        then w ((k : ℤ) - (n + 1)) * Binf 1 else 0) := by
  split_ifs with h
  · have hg := gb_cong_B 1 le_rfl (2 * (n + 1)) k m (by omega) (by omega)
    simp only [pow_one] at hg
    have := hg.mul_left (w ((k : ℤ) - (n + 1)))
    unfold w at this ⊢
    convert this using 1
    ring
  · have hex := ex_ge m ((k : ℤ) - (n + 1)) (by omega)
    have hd : (X : ℤ⟦X⟧) ^ (m + 1) ∣ X ^ ex ((k : ℤ) - (n + 1)) := pow_dvd_pow _ hex
    refine Cg.zero_of_dvd ?_
    have : (((k : ℤ) - (n + 1) : ℤ) : ℤ⟦X⟧) *
          (sgn ((k : ℤ) - (n + 1)) * X ^ ex ((k : ℤ) - (n + 1)) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k)
        = (X ^ ex ((k : ℤ) - (n + 1))) *
          ((((k : ℤ) - (n + 1) : ℤ) : ℤ⟦X⟧) * sgn ((k : ℤ) - (n + 1)) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k) := by
      ring
    rw [this]
    exact Dvd.dvd.mul_right hd _

/-- Reindexing: the `k`-sum with the window `|k - N| ≤ m+1` is the `j`-sum over `[-(m+1), m+1]`. -/
lemma window_sum (m n : ℕ) (hn : m + 1 ≤ n + 1) :
    ∑ k ∈ range (2 * (n + 1) + 1),
      (if (-((m : ℤ) + 1) ≤ (k : ℤ) - (n + 1) ∧ (k : ℤ) - (n + 1) ≤ (m : ℤ) + 1)
        then w ((k : ℤ) - (n + 1)) * Binf 1 else 0)
    = (∑ j ∈ Finset.Icc (-((m : ℤ) + 1)) ((m : ℤ) + 1), w j) * Binf 1 := by
  rw [sum_mul, ← sum_filter]
  refine sum_nbij' (fun k : ℕ => (k : ℤ) - (n + 1)) (fun j : ℤ => (j + (n + 1)).toNat)
    ?_ ?_ ?_ ?_ ?_
  · intro k hk
    simp only [mem_filter, mem_range, Finset.mem_Icc] at hk ⊢
    omega
  · intro j hj
    simp only [mem_filter, mem_range, Finset.mem_Icc] at hj ⊢
    omega
  · intro k hk
    simp only [mem_filter, mem_range] at hk
    omega
  · intro j hj
    simp only [Finset.mem_Icc] at hj
    omega
  · intro k hk
    rfl

end PartD

section PartE

lemma sgn_neg (j : ℤ) : (sgn (-j) : ℤ⟦X⟧) = sgn j := by
  unfold sgn
  split_ifs with h1 h2 h2 <;> first | rfl | (exfalso; omega)

lemma sgn_nat (r : ℕ) : (sgn (r : ℤ) : ℤ⟦X⟧) = (-1) ^ r := by
  have := neg_one_pow_eq_sgn (R := ℤ⟦X⟧) r 0 (r : ℤ) (by simp)
  simpa using this.symm

lemma ex_neg_succ (r : ℕ) : ex (-((r : ℤ) + 1)) = ex (r : ℤ) := by
  have h : (2 : ℤ) * (ex (-((r : ℤ) + 1)) : ℤ) = 2 * (ex (r : ℤ) : ℤ) := by
    rw [two_ex, two_ex]; ring
  omega

/-- Partial sums of Jacobi's series: `∑_{r<K} (-1)^r (2r+1) q^{r(r+1)/2}`. -/
noncomputable def Jfin (K : ℕ) : ℤ⟦X⟧ :=
  ∑ r ∈ range K, (((-1 : ℤ) ^ r * (2 * (r : ℤ) + 1) : ℤ) : ℤ⟦X⟧) * X ^ ex (r : ℤ)

lemma w_zero : w 0 = 0 := by simp [w]

/-- Pairing `j ↔ -1-j`. -/
lemma pairing (K : ℕ) :
    ∑ j ∈ Finset.Icc (-(K : ℤ)) K, w j
      = Jfin K + (((-1 : ℤ) ^ K * (K : ℤ) : ℤ) : ℤ⟦X⟧) * X ^ ex (K : ℤ) := by
  induction K with
  | zero => simp [Jfin, w_zero]
  | succ K ih =>
    have hset : Finset.Icc (-((K + 1 : ℕ) : ℤ)) ((K + 1 : ℕ) : ℤ)
        = insert ((K + 1 : ℕ) : ℤ) (insert (-((K + 1 : ℕ) : ℤ)) (Finset.Icc (-(K : ℤ)) K)) := by
      ext j; simp only [Finset.mem_Icc, Finset.mem_insert]; omega
    rw [hset, sum_insert (by simp only [Finset.mem_insert, Finset.mem_Icc]; omega),
      sum_insert (by simp only [Finset.mem_Icc]; omega), ih]
    have e1 : ex (-((K + 1 : ℕ) : ℤ)) = ex (K : ℤ) := by
      have := ex_neg_succ K; push_cast; exact this
    have e2 : ex (((K + 1 : ℕ) : ℤ)) = ex (((K : ℤ) + 1)) := by push_cast; rfl
    have hJ : Jfin (K + 1) = Jfin K + (((-1 : ℤ) ^ K * (2 * (K : ℤ) + 1) : ℤ) : ℤ⟦X⟧) * X ^ ex (K : ℤ) := by
      unfold Jfin; rw [sum_range_succ]
    unfold w
    rw [sgn_neg, e1, hJ, sgn_nat (K + 1)]
    push_cast
    ring

end PartE

section PartF

/-- Jacobi's series `∑_{m ≥ 0} (-1)^m (2m+1) q^{m(m+1)/2}` in `ℤ⟦q⟧` (the coefficient of `q^n` is the
sum over the unique `m` with `m(m+1)/2 = n`).  Same definition as `H06.jacobiCube ℤ`. -/
noncomputable def jacobiCube : ℤ⟦X⟧ :=
  PowerSeries.mk fun n => ∑ m ∈ range (n + 1),
    if m * (m + 1) / 2 = n then ((-1 : ℤ) ^ m * (2 * (m : ℤ) + 1)) else 0

lemma ex_nat (r : ℕ) : ex (r : ℤ) = r * (r + 1) / 2 := by
  have h := two_ex (r : ℤ)
  have : r * (r + 1) = ex (r : ℤ) * 2 := by
    have : ((r * (r + 1) : ℕ) : ℤ) = ((ex (r : ℤ) * 2 : ℕ) : ℤ) := by push_cast; linarith
    exact_mod_cast this
  exact (Nat.div_eq_of_eq_mul_left (by norm_num) this).symm

lemma ex_ge_self (r : ℕ) : r ≤ ex (r : ℤ) := by
  have h := two_ex (r : ℤ)
  have : (r : ℤ) ≤ ex (r : ℤ) := by nlinarith
  exact_mod_cast this

lemma Jfin_cong (m : ℕ) : Cg (m + 1) (Jfin (m + 1)) jacobiCube := by
  refine Cg.of_coeff fun n hn => ?_
  have hc : ∀ c : ℤ, (c : ℤ⟦X⟧) = PowerSeries.C c := fun c => (map_intCast (PowerSeries.C (R := ℤ)) c).symm
  simp only [Jfin, jacobiCube, map_sum, coeff_mk, hc, coeff_C_mul, coeff_X_pow]
  have h2 : ∀ r ∈ range (m + 1), (((-1 : ℤ) ^ r * (2 * (r : ℤ) + 1)) *
      (if n = ex (r : ℤ) then (1 : ℤ) else 0))
      = if r * (r + 1) / 2 = n then ((-1 : ℤ) ^ r * (2 * (r : ℤ) + 1)) else 0 := by
    intro r _
    rw [ex_nat]
    by_cases h : r * (r + 1) / 2 = n
    · simp [h]
    · have : ¬ n = r * (r + 1) / 2 := fun e => h e.symm
      simp [h, this]
  rw [sum_congr rfl h2]
  refine Eq.symm (sum_subset (fun r hr => ?_) (fun r hr hr2 => ?_))
  · simp only [mem_range] at hr ⊢; omega
  · simp only [mem_range] at hr hr2
    have := ex_ge_self r
    rw [ex_nat] at this
    have : ¬ r * (r + 1) / 2 = n := by omega
    simp [this]

end PartF

section PartG

lemma tail_cong (m : ℕ) :
    Cg (m + 1) ((((-1 : ℤ) ^ (m + 1) * ((m + 1 : ℕ) : ℤ) : ℤ) : ℤ⟦X⟧) * X ^ ex ((m + 1 : ℕ) : ℤ)) 0 := by
  refine Cg.zero_of_dvd (Dvd.dvd.mul_left ?_ _)
  refine pow_dvd_pow _ ?_
  have := ex_ge_self (m + 1)
  omega

lemma window_cong (m : ℕ) :
    Cg (m + 1) (∑ j ∈ Finset.Icc (-((m : ℤ) + 1)) ((m : ℤ) + 1), w j) jacobiCube := by
  have h := pairing (m + 1)
  push_cast at h
  have h2 := tail_cong m
  push_cast at h2
  rw [h]
  have := (Jfin_cong m).add h2
  simpa using this

/-- The series identity `(q;q)_∞ ² ≡ (1/(q;q)_∞) · J` modulo `X^{m+1}`, for every `m`. -/
lemma key_cong (m : ℕ) : Cg (m + 1) (Pinf 1 * Pinf 1) (Binf 1 * jacobiCube) := by
  set n : ℕ := 2 * m + 1 with hn
  have hfin := finite_identity n
  -- right side of the finite identity
  have hP1 : Cg (m + 1) (pp 1 (n + 1)) (Pinf 1) := ((pp_cong 1 le_rfl (n + 1)).mono (by omega))
  have hP2 : Cg (m + 1) (pp 1 n) (Pinf 1) := ((pp_cong 1 le_rfl n).mono (by omega))
  have hR := hP1.mul hP2
  -- left side of the finite identity
  have hL : Cg (m + 1)
      (∑ k ∈ range (2 * (n + 1) + 1),
        (((k : ℤ) - (n + 1) : ℤ) : ℤ⟦X⟧) *
          (sgn ((k : ℤ) - (n + 1)) * X ^ ex ((k : ℤ) - (n + 1)) * gb (X : ℤ⟦X⟧) (2 * (n + 1)) k))
      ((∑ j ∈ Finset.Icc (-((m : ℤ) + 1)) ((m : ℤ) + 1), w j) * Binf 1) := by
    rw [← window_sum m n (by omega)]
    exact Cg.sum _ _ _ fun k hk => term_cong m n k (by omega) (mem_range.mp hk)
  rw [hfin] at hL
  have hJ := (window_cong m).mul_left (Binf 1)
  have := (hR.symm.trans hL).trans (by rw [mul_comm]; exact hJ)
  exact this

lemma Pinf_sq_eq : Pinf 1 * Pinf 1 = Binf 1 * jacobiCube :=
  eq_of_Cg fun m => key_cong m

/-- Jacobi's identity for `Pinf 1 = lim ∏_{i<N} (1 - q^{i+1})`. -/
theorem Pinf_cube : Pinf 1 ^ 3 = jacobiCube := by
  have h := Binf_mul_Pinf 1 le_rfl
  calc Pinf 1 ^ 3 = Pinf 1 * (Pinf 1 * Pinf 1) := by ring
    _ = Pinf 1 * (Binf 1 * jacobiCube) := by rw [Pinf_sq_eq]
    _ = (Binf 1 * Pinf 1) * jacobiCube := by ring
    _ = jacobiCube := by rw [h, one_mul]

end PartG

section PartH

lemma Pinf_eq_pentagonalSeries : Pinf 1 = PowerSeries.pentagonalSeries ℤ := by
  ext n
  have hev := PowerSeries.coeff_prod_one_sub_X_pow_eventually_eq ℤ n
  have hev2 := Filter.tendsto_finset_range.eventually hev
  obtain ⟨N, hN, hNn⟩ := (hev2.and (Filter.eventually_ge_atTop n)).exists
  have h1 := (pp_cong 1 le_rfl N).coeff_eq n (by omega)
  rw [← h1, ← hN]
  unfold pp
  simp only [one_mul]

end PartH

section Main

/-- **Jacobi's cube identity** in `ℤ⟦q⟧`, with `E = pentagonalSeries ℤ` Mathlib's Euler series
(`= ∏_{m ≥ 1} (1 - q^m)` by `PowerSeries.WithPiTopology.tprod_one_sub_X_pow`):
`E^3 = ∑_{m ≥ 0} (-1)^m (2m+1) q^{m(m+1)/2}`. -/
theorem jacobi_cube : (PowerSeries.pentagonalSeries ℤ) ^ 3 = jacobiCube := by
  rw [← Pinf_eq_pentagonalSeries]; exact Pinf_cube

open scoped PowerSeries.WithPiTopology in
/-- The same, with the infinite product `∏'_{m ≥ 1} (1 - q^m)` (product topology). -/
theorem jacobi_cube_tprod : (∏' n : ℕ, (1 - X ^ (n + 1) : ℤ⟦X⟧)) ^ 3 = jacobiCube := by
  rw [PowerSeries.WithPiTopology.tprod_one_sub_X_pow]; exact jacobi_cube

/-- Coefficientwise form: `[q^N] E^3 = ∑_{m : m(m+1)/2 = N} (-1)^m (2m+1)`. -/
theorem coeff_jacobi_cube (N : ℕ) :
    PowerSeries.coeff N ((PowerSeries.pentagonalSeries ℤ) ^ 3)
      = ∑ m ∈ (range (N + 1)).filter (fun m => m * (m + 1) / 2 = N), (-1 : ℤ) ^ m * (2 * (m : ℤ) + 1) := by
  rw [jacobi_cube, jacobiCube, coeff_mk, sum_filter]

end Main

end DualScale.Elenchus.Autoresearch.JacobiCube
