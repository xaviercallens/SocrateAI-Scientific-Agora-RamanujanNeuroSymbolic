import Mathlib.Tactic
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.RingTheory.PowerSeries.PiTopology
import Mathlib.RingTheory.PowerSeries.NoZeroDivisors
import Mathlib.Combinatorics.Enumerative.Partition.Glaisher

/-!
# The Rogers–Ramanujan identities, in `ℤ⟦q⟧`

## Statements (proved below, no `sorry`, no axiom, no `native_decide`)

In the ring of formal power series `ℤ⟦X⟧` (`X = q`) with the product (`q`-adic) topology:

* `rogers_ramanujan_one` (RR1):
  `∑_{n ≥ 0} q^{n²} / ((1-q)(1-q²)...(1-qⁿ))  =  ∏_{k ≥ 0} 1 / ((1-q^{5k+1})(1-q^{5k+4}))`;
* `rogers_ramanujan_two` (RR2):
  `∑_{n ≥ 0} q^{n²+n} / ((1-q)(1-q²)...(1-qⁿ)) =  ∏_{k ≥ 0} 1 / ((1-q^{5k+2})(1-q^{5k+3}))`.

Faithfulness of the objects.
* `geo m` is the geometric series `1 + q^m + q^{2m} + ...`; `one_sub_X_pow_mul_geo` proves
  `(1 - q^m) * geo m = 1`. `qInvPoch n = ∏_{i<n} geo (i+1)` is `1/((1-q)...(1-qⁿ))`
  (`qInvPoch_mul`).
* The left side is a summable family in the product topology of `ℤ⟦X⟧` (`HasSum`): the term of
  index `n` is `q^{n²} * qInvPoch n`, of order `n²`, so each coefficient of `q^m` is a finite sum
  over `n² ≤ m`. The sum is the series `Sinf a` (`a = 0` for RR1, `a = 1` for RR2).
* The right side is the limit (`Filter.Tendsto`, product topology, i.e. coefficientwise
  eventually constant) of the finite products `rr1Partial N = ∏_{k<N} geo(5k+1) geo(5k+4)`,
  `rr2Partial N = ∏_{k<N} geo(5k+2) geo(5k+3)`; the limit series is `RR1prod`, `RR2prod`.
* `rogers_ramanujan_one_tsum`, `rogers_ramanujan_two_tsum`: the same statements with `∑'`.

## Route (b): Schur / Andrews finite identity + Jacobi triple product, all from `q`-binomials

The proof is the classical one (Schur 1917, Andrews 1970: a polynomial identity which implies
the Rogers–Ramanujan identities), written so that every step is a finite identity in a
commutative ring, followed by one coefficientwise passage to the limit.

1. `gb b n k` : Gaussian binomial `[n,k]_b` by the first Pascal rule; `gb_pas2` (second Pascal
   rule), `gb_symm`, `gb_eq_zero`, `gb_self`.
2. `qb_thm` : the `q`-binomial theorem `∏_{m<N} (u + b^m) = ∑_k b^{T(N-k)} [N,k] u^k`
   (homogeneous form, no inverses; `Tri i = i(i-1)/2`).
3. Schur's polynomials `L0 b M = ∑_k b^{k²} [M-k,k]` and `L1 b M = ∑_{k<M} b^{k²+k} [M-1-k,k]`
   satisfy `X_{M+2} = X_{M+1} + b^{M+1} X_M` (`L0_rec`, `L1_rec`, by the second Pascal rule).
4. The Andrews sums `Fa b a M = ∑_j (-1)^j b^{e_a(j)} [M, ⌊(M-a-5j)/2⌋]`, with
   `e_0(j) = j(5j+1)/2`, `e_1(j) = j(5j+3)/2` (`pexp (3+a) j`), satisfy the same recurrence
   (`Fa_rec`). The proof: for each `j`, `ρ_j = t_{M+2}(j) - t_{M+1}(j) - b^{M+1} t_M(j)` is a
   single monomial times one binomial (`rho_even`, `rho_odd`: two Pascal steps), and
   `ρ_j = ρ_{j+1}` when `M + 2 - a - j` is odd (`rho_pair`); the signs `(-1)^j` then cancel in
   pairs (`sum_rho_zero`, `Finset.sum_involution` with `j ↔ j ± 1`).
   With the initial values (`Fa_zero`, `Fa_one`) this gives the **polynomial identities**
   `L0_eq_Fa` : `∑_k q^{k²} [M-k,k] = ∑_j (-1)^j q^{j(5j+1)/2} [M, ⌊(M-5j)/2⌋]` and
   `L1_eq_Fa` : `∑_{k<M} q^{k²+k} [M-1-k,k] = ∑_j (-1)^j q^{j(5j+3)/2} [M, ⌊(M-1-5j)/2⌋]`.
5. `jtp_fin` : finite Jacobi triple product for the modulus 5, from `qb_thm` with `b = x^5`,
   `u = -x^{t+5(n+1)}` (`jtp_blockA/B/C` split the product of `2n+2` factors):
   `∏_{i<n+2}(1-x^{5i+t}) ∏_{k<n}(1-x^{5k+5-t}) = ∑_j (-1)^j x^{5j(j-1)/2+tj} [2n+2, n+j]_{x^5}`.
6. Passage to the limit in `ℤ⟦X⟧` (congruences `Cg N f g : X^N ∣ f - g`, no analysis):
   `gb_cong` (`[n,k]_{X^d} ≡ 1/(q^d;q^d)_k` modulo `X^{d(n-k+1)}`), `gb_cong_B`
   (`[n,k] ≡ 1/(q^d;q^d)_∞` modulo `X^{m+1}` when `m ≤ k` and `m + k ≤ n`), `sum_trunc`,
   `L0_cong`, `L1_cong`, `Fa_cong`, `jtp_cong`; the limits are taken with `stlim`.
   Series identities: `Sinf0_eq : Sinf 0 = Ainf 0 * Binf 1` and `Sinf1_eq` (Schur–Andrews),
   `Ainf_mul_Binf5` (Jacobi triple product at modulus 5: `Ainf a = P_{3+a} P_{2-a} P_5`),
   `Pinf1_eq` (`(q;q)_∞ = P_1 P_2 P_3 P_4 P_5` with `P_s = ∏_k (1 - q^{5k+s})`), then
   `Sinf0_mul : Sinf 0 * (P_1 P_4) = 1` and `Sinf1_mul : Sinf 1 * (P_2 P_3) = 1`.
7. `Sinf0_eq_RR1prod`, `Sinf1_eq_RR2prod` (cancel `P_1 P_4`, resp. `P_2 P_3`, in the domain
   `ℤ⟦X⟧`), then `rogers_ramanujan_one/two`.
8. Partition counts: `coeff_RR1prod`, `coeff_RR2prod` identify the coefficients of the products
   with `#Nat.Partition.restricted N (· % 5 ∈ {1,4})` (resp. `{2,3}`), by Mathlib's product
   formula `Nat.Partition.hasProd_powerSeriesMk_card_restricted` and `hasSum_geo`;
   `coeff_qInvPoch` : the coefficients of `qInvPoch k` count partitions into parts `≤ k`;
   `card_mod5_eq_sum_card_le`, `card_mod5_eq_sum_card_le_two` as described above.

## What is NOT claimed

* Nothing here is new: this is the classical proof, only formalised. The mathematics is due to
  Rogers (1894), Ramanujan (1913), Schur (1917), Andrews (1970).
* The classical combinatorial corollary (the number of partitions of `N` into parts differing by
  at least 2 equals the number of partitions of `N` into parts congruent to 1 or 4 mod 5) is NOT
  proved. What is proved (Mathlib `Nat.Partition`, `card_mod5_eq_sum_card_le`) is the form
  `#{partitions of N into parts ≡ ±1 mod 5} = ∑_{k² ≤ N} #{partitions of N-k² into parts ≤ k}`;
  the bijection between the right side and partitions with parts differing by at least 2 (the
  `k` parts `a_1 > ... > a_k`, gaps `a_i - a_{i+1} - 2` read as multiplicities of the part `k-i+1`)
  is not formalised. Likewise for RR2 (`card_mod5_eq_sum_card_le_two`, parts ≡ ±2 mod 5).
* The statements are about formal power series; no analytic statement (|q| < 1) is proved.
-/
section Part1
open Finset

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

section
variable {R : Type*} [CommRing R]

/-- Gaussian binomial `[n, k]` with base `b`, by the first Pascal rule. -/
def gb (b : R) : ℕ → ℕ → R
  | 0, 0 => 1
  | 0, _ + 1 => 0
  | _ + 1, 0 => 1
  | n + 1, k + 1 => gb b n k + b ^ (k + 1) * gb b n (k + 1)

@[simp] lemma gb_zero_zero (b : R) : gb b 0 0 = 1 := rfl
@[simp] lemma gb_zero_succ (b : R) (k : ℕ) : gb b 0 (k + 1) = 0 := rfl
@[simp] lemma gb_succ_zero (b : R) (n : ℕ) : gb b (n + 1) 0 = 1 := rfl
lemma gb_succ_succ (b : R) (n k : ℕ) :
    gb b (n + 1) (k + 1) = gb b n k + b ^ (k + 1) * gb b n (k + 1) := rfl

lemma gb_n_zero (b : R) (n : ℕ) : gb b n 0 = 1 := by cases n <;> rfl

lemma gb_eq_zero (b : R) : ∀ n k : ℕ, n < k → gb b n k = 0
  | 0, k + 1, _ => rfl
  | n + 1, k + 1, h => by
      rw [gb_succ_succ, gb_eq_zero b n k (by omega), gb_eq_zero b n (k + 1) (by omega)]
      simp

lemma gb_self (b : R) : ∀ n : ℕ, gb b n n = 1
  | 0 => rfl
  | n + 1 => by
      rw [gb_succ_succ, gb_self b n, gb_eq_zero b n (n + 1) (by omega)]; simp

/-- Second Pascal rule. -/
lemma gb_pas2 (b : R) : ∀ n k : ℕ,
    gb b (n + 1) (k + 1) = gb b n (k + 1) + b ^ (n - k) * gb b n k
  | 0, 0 => by simp [gb_succ_succ]
  | 0, k + 1 => by simp [gb_succ_succ]
  | n + 1, 0 => by
      have h1 := gb_succ_succ b n 0
      have h2 := gb_pas2 b n 0
      rw [gb_succ_succ b (n + 1) 0]
      simp only [gb_succ_zero, gb_n_zero, Nat.sub_zero, mul_one, zero_add, pow_one] at *
      linear_combination b * h2 - h1
  | n + 1, k + 1 => by
      by_cases hk : k + 1 ≤ n
      · obtain ⟨d, rfl⟩ : ∃ d, n = k + 1 + d := ⟨n - (k + 1), by omega⟩
        have IH1 := gb_pas2 b (k + 1 + d) k
        have IH2 := gb_pas2 b (k + 1 + d) (k + 1)
        have def1 := gb_succ_succ b (k + 1 + d) k
        have def2 := gb_succ_succ b (k + 1 + d) (k + 1)
        have e1 : k + 1 + d - k = d + 1 := by omega
        have e2 : k + 1 + d - (k + 1) = d := by omega
        have e3 : k + 1 + d + 1 - (k + 1) = d + 1 := by omega
        rw [e1] at IH1
        rw [e2] at IH2
        rw [e3, gb_succ_succ b (k + 1 + d + 1) (k + 1)]
        linear_combination IH1 + b ^ (k + 2) * IH2 - def2 - b ^ (d + 1) * def1
      · by_cases hk2 : k = n
        · subst hk2
          simp [gb_self, gb_eq_zero]
        · have : n < k := by omega
          rw [gb_eq_zero b (n + 1 + 1) (k + 1 + 1) (by omega), gb_eq_zero b (n + 1) (k + 1 + 1) (by omega),
            gb_eq_zero b (n + 1) (k + 1) (by omega)]
          simp

lemma gb_symm (b : R) : ∀ n k : ℕ, k ≤ n → gb b n k = gb b n (n - k)
  | 0, 0, _ => rfl
  | n + 1, 0, _ => by simp [gb_self]
  | n + 1, k + 1, h => by
      by_cases hk : k = n
      · subst hk; simp [gb_self]
      · obtain ⟨m, hm⟩ : ∃ m, n - k = m + 1 := ⟨n - k - 1, by omega⟩
        have e : n + 1 - (k + 1) = m + 1 := by omega
        rw [e, gb_pas2, gb_succ_succ, hm, gb_symm b n k (by omega), gb_symm b n (k + 1) (by omega)]
        have e2 : n - (k + 1) = m := by omega
        rw [e2, hm]


end
end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part1

section Part2
open Finset

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

section
variable {R : Type*} [CommRing R]

/-- Triangular numbers `Tri i = i (i - 1) / 2`, defined by recursion. -/
def Tri : ℕ → ℕ
  | 0 => 0
  | i + 1 => Tri i + i

lemma two_mul_Tri_int (i : ℕ) : 2 * (Tri i : ℤ) = i * (i - 1) := by
  induction i with
  | zero => simp [Tri]
  | succ i ih => simp only [Tri]; push_cast; linear_combination ih

/-- The `q`-binomial theorem (homogeneous form, no inverses):
`∏_{m<N} (u + b^m) = ∑_k b^{T(N-k)} [N,k] u^k`. -/
lemma qb_thm (b u : R) : ∀ N : ℕ, ∏ m ∈ range N, (u + b ^ m)
    = ∑ k ∈ range (N + 1), b ^ Tri (N - k) * gb b N k * u ^ k
  | 0 => by simp [Tri]
  | N + 1 => by
      rw [prod_range_succ, qb_thm b u N, sum_range_succ' _ (N + 1)]
      have h1 : ∑ k ∈ range (N + 1), b ^ Tri (N + 1 - (k + 1)) * gb b (N + 1) (k + 1) * u ^ (k + 1)
          = ∑ k ∈ range (N + 1), b ^ Tri (N - k) * gb b N k * u ^ (k + 1)
            + ∑ k ∈ range (N + 1), b ^ (Tri (N - k) + (k + 1)) * gb b N (k + 1) * u ^ (k + 1) := by
        rw [← sum_add_distrib]
        refine sum_congr rfl fun k _ => ?_
        rw [Nat.add_sub_add_right, gb_succ_succ]; ring
      have h2 : b ^ N * ∑ k ∈ range (N + 1), b ^ Tri (N - k) * gb b N k * u ^ k
          = ∑ k ∈ range (N + 1), b ^ (Tri (N - k) + (k + 1)) * gb b N (k + 1) * u ^ (k + 1)
            + b ^ Tri (N + 1 - 0) * gb b (N + 1) 0 * u ^ 0 := by
        rw [sum_range_succ' (fun k => b ^ Tri (N - k) * gb b N k * u ^ k) N,
          sum_range_succ (fun k => b ^ (Tri (N - k) + (k + 1)) * gb b N (k + 1) * u ^ (k + 1)) N,
          gb_eq_zero b N (N + 1) (by omega), mul_add, Finset.mul_sum]
        have : ∑ k ∈ range N, b ^ N * (b ^ Tri (N - (k + 1)) * gb b N (k + 1) * u ^ (k + 1))
            = ∑ k ∈ range N, b ^ (Tri (N - k) + (k + 1)) * gb b N (k + 1) * u ^ (k + 1) := by
          refine sum_congr rfl fun k hk => ?_
          have hk := mem_range.mp hk
          obtain ⟨d, hd⟩ : ∃ d, N - k = d + 1 := ⟨N - k - 1, by omega⟩
          have hd2 : N - (k + 1) = d := by omega
          rw [hd, hd2]
          simp only [Tri]
          have : N = d + 1 + k := by omega
          subst this
          ring
        rw [this]
        simp [Tri, gb_n_zero, pow_add]
        ring
      have h3 : (∑ k ∈ range (N + 1), b ^ Tri (N - k) * gb b N k * u ^ k) * u
          = ∑ k ∈ range (N + 1), b ^ Tri (N - k) * gb b N k * u ^ (k + 1) := by
        rw [Finset.sum_mul]; exact sum_congr rfl fun k _ => by ring
      rw [h1]
      linear_combination h3 + h2

end
end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part2

section Part3
open Finset

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

section
variable {R : Type*} [CommRing R]

/-- Schur's polynomials `D_M = ∑_k b^{k²} [M-k, k]`. -/
def L0 (b : R) (M : ℕ) : R := ∑ k ∈ range (M + 1), b ^ (k * k) * gb b (M - k) k

/-- The second family `E_M = ∑_{k<M} b^{k²+k} [M-1-k, k]` (`E_0 = 0`, `E_M = D'_{M-1}`). -/
def L1 (b : R) (M : ℕ) : R := ∑ k ∈ range M, b ^ (k * k + k) * gb b (M - 1 - k) k

lemma L0_rec (b : R) (M : ℕ) : L0 b (M + 2) = L0 b (M + 1) + b ^ (M + 1) * L0 b M := by
  have key : ∀ l ∈ range (M + 1), b ^ ((l + 1) * (l + 1)) * gb b (M + 2 - (l + 1)) (l + 1)
      = b ^ ((l + 1) * (l + 1)) * gb b (M + 1 - (l + 1)) (l + 1)
        + b ^ (M + 1) * (b ^ (l * l) * gb b (M - l) l) := by
    intro l hl
    have hl := mem_range.mp hl
    obtain ⟨d, rfl⟩ : ∃ d, M = l + d := ⟨M - l, by omega⟩
    have e1 : l + d + 2 - (l + 1) = d + 1 := by omega
    have e2 : l + d + 1 - (l + 1) = d := by omega
    have e3 : l + d - l = d := by omega
    rw [e1, e2, e3, gb_pas2]
    by_cases hld : l ≤ d
    · obtain ⟨e, rfl⟩ : ∃ e, d = l + e := ⟨d - l, by omega⟩
      have h4 : l + e - l = e := by omega
      rw [h4, mul_add]
      congr 1
      have h5 : (l + 1) * (l + 1) + e = l + (l + e) + 1 + l * l := by ring
      rw [← mul_assoc, ← mul_assoc, ← pow_add, ← pow_add, h5]
    · rw [gb_eq_zero b d l (by omega)]
      simp
  unfold L0
  have hA : ∑ k ∈ range (M + 2 + 1), b ^ (k * k) * gb b (M + 2 - k) k
      = ∑ l ∈ range (M + 1), b ^ ((l + 1) * (l + 1)) * gb b (M + 2 - (l + 1)) (l + 1) + 1 := by
    rw [sum_range_succ' (fun k => b ^ (k * k) * gb b (M + 2 - k) k) (M + 2),
      sum_range_succ (fun l => b ^ ((l + 1) * (l + 1)) * gb b (M + 2 - (l + 1)) (l + 1)) (M + 1)]
    have h0 : M + 2 - (M + 1 + 1) = 0 := by omega
    rw [h0, gb_eq_zero b 0 (M + 1 + 1) (by omega)]
    simp
  have hB : ∑ k ∈ range (M + 1 + 1), b ^ (k * k) * gb b (M + 1 - k) k
      = ∑ l ∈ range (M + 1), b ^ ((l + 1) * (l + 1)) * gb b (M + 1 - (l + 1)) (l + 1) + 1 := by
    rw [sum_range_succ' (fun k => b ^ (k * k) * gb b (M + 1 - k) k) (M + 1)]
    simp
  rw [hA, hB, sum_congr rfl key, sum_add_distrib, ← Finset.mul_sum]
  ring

lemma L1_rec (b : R) (M : ℕ) : L1 b (M + 2) = L1 b (M + 1) + b ^ (M + 1) * L1 b M := by
  have key : ∀ l ∈ range M, b ^ ((l + 1) * (l + 1) + (l + 1)) * gb b (M + 2 - 1 - (l + 1)) (l + 1)
      = b ^ ((l + 1) * (l + 1) + (l + 1)) * gb b (M + 1 - 1 - (l + 1)) (l + 1)
        + b ^ (M + 1) * (b ^ (l * l + l) * gb b (M - 1 - l) l) := by
    intro l hl
    have hl := mem_range.mp hl
    obtain ⟨d, rfl⟩ : ∃ d, M = l + 1 + d := ⟨M - (l + 1), by omega⟩
    have e1 : l + 1 + d + 2 - 1 - (l + 1) = d + 1 := by omega
    have e2 : l + 1 + d + 1 - 1 - (l + 1) = d := by omega
    have e3 : l + 1 + d - 1 - l = d := by omega
    rw [e1, e2, e3, gb_pas2]
    by_cases hld : l ≤ d
    · obtain ⟨e, rfl⟩ : ∃ e, d = l + e := ⟨d - l, by omega⟩
      have h4 : l + e - l = e := by omega
      rw [h4, mul_add]
      congr 1
      have h5 : (l + 1) * (l + 1) + (l + 1) + e = l + 1 + (l + e) + 1 + (l * l + l) := by ring
      rw [← mul_assoc, ← mul_assoc, ← pow_add, ← pow_add, h5]
    · rw [gb_eq_zero b d l (by omega)]
      simp
  unfold L1
  have hA : ∑ k ∈ range (M + 2), b ^ (k * k + k) * gb b (M + 2 - 1 - k) k
      = ∑ l ∈ range M, b ^ ((l + 1) * (l + 1) + (l + 1)) * gb b (M + 2 - 1 - (l + 1)) (l + 1) + 1 := by
    rw [sum_range_succ' (fun k => b ^ (k * k + k) * gb b (M + 2 - 1 - k) k) (M + 1),
      sum_range_succ (fun l => b ^ ((l + 1) * (l + 1) + (l + 1)) * gb b (M + 2 - 1 - (l + 1)) (l + 1)) M]
    have h0 : M + 2 - 1 - (M + 1) = 0 := by omega
    rw [h0, gb_eq_zero b 0 (M + 1) (by omega)]
    simp
  have hB : ∑ k ∈ range (M + 1), b ^ (k * k + k) * gb b (M + 1 - 1 - k) k
      = ∑ l ∈ range M, b ^ ((l + 1) * (l + 1) + (l + 1)) * gb b (M + 1 - 1 - (l + 1)) (l + 1) + 1 := by
    rw [sum_range_succ' (fun k => b ^ (k * k + k) * gb b (M + 1 - 1 - k) k) M]
    simp [gb_n_zero]
  rw [hA, hB, sum_congr rfl key, sum_add_distrib, ← Finset.mul_sum]
  ring

end
end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part3

section Part4
open Finset

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

/-- The exponent `5 j (j-1) / 2 + t j` (a natural number for `t ≤ 5`). For `t = 3`, `4` this is
`j (5j+1)/2` and `j (5j+3)/2`. -/
def pexp (t : ℕ) (j : ℤ) : ℕ := ((5 * j * (j - 1) + 2 * t * j) / 2).toNat

lemma two_pexp (t : ℕ) (ht : t ≤ 5) (j : ℤ) :
    (2 * (pexp t j : ℤ)) = 5 * j * (j - 1) + 2 * t * j := by
  have hev : (2 : ℤ) ∣ 5 * j * (j - 1) + 2 * t * j := by
    have h := Int.even_mul_pred_self j
    obtain ⟨r, hr⟩ := h
    exact ⟨5 * r + t * j, by linear_combination 5 * hr⟩
  have hnn : 0 ≤ 5 * j * (j - 1) + 2 * t * j := by
    have ht' : (t : ℤ) ≤ 5 := by exact_mod_cast ht
    have ht0 : (0 : ℤ) ≤ t := by positivity
    rcases le_or_gt 0 j with hj | hj
    · have h0 : 0 ≤ j * (j - 1) := by
        rcases (show j = 0 ∨ 1 ≤ j by omega) with h | h
        · simp [h]
        · nlinarith
      nlinarith [mul_nonneg ht0 hj]
    · nlinarith
  unfold pexp
  rw [Int.toNat_of_nonneg (Int.ediv_nonneg hnn (by norm_num))]
  exact Int.mul_ediv_cancel' hev

lemma pexp_succ (t : ℕ) (ht : t ≤ 5) (j : ℤ) :
    (pexp t (j + 1) : ℤ) = pexp t j + 5 * j + t := by
  have h1 := two_pexp t ht j
  have h2 := two_pexp t ht (j + 1)
  nlinarith [h1, h2]

section
variable {R : Type*} [CommRing R]

/-- Sign `(-1)^j`. -/
def sgn (j : ℤ) : R := if j % 2 = 0 then 1 else -1

lemma sgn_succ (j : ℤ) : (sgn (j + 1) : R) = - sgn j := by
  unfold sgn
  by_cases h : j % 2 = 0
  · have : ¬ (j + 1) % 2 = 0 := by omega
    simp [h, this]
  · have : (j + 1) % 2 = 0 := by omega
    simp [h, this]

/-- Gaussian binomial with integer lower index, `0` for negative index. -/
def gz (b : R) (n : ℕ) (c : ℤ) : R := if 0 ≤ c then gb b n c.toNat else 0

lemma gz_neg (b : R) (n : ℕ) (c : ℤ) (h : c < 0) : gz b n c = 0 := by simp [gz, not_le.mpr h]

lemma gz_big (b : R) (n : ℕ) (c : ℤ) (h : (n : ℤ) < c) : gz b n c = 0 := by
  unfold gz
  split_ifs with h0
  · exact gb_eq_zero b n _ (by omega)
  · rfl

lemma gz_pas1 (b : R) (m : ℕ) (c : ℤ) :
    gz b (m + 1) c = gz b m (c - 1) + b ^ c.toNat * gz b m c := by
  rcases lt_trichotomy c 0 with h | h | h
  · rw [gz_neg _ _ _ h, gz_neg _ _ _ (by omega), gz_neg _ _ _ h]; simp
  · subst h
    simp [gz, gb_n_zero]
  · obtain ⟨k, rfl⟩ : ∃ k : ℕ, c = (k : ℤ) + 1 := ⟨c.toNat - 1, by omega⟩
    have e1 : ((k : ℤ) + 1 - 1) = (k : ℤ) := by ring
    simp only [gz, e1]
    have e2 : ((k : ℤ) + 1).toNat = k + 1 := by omega
    have hpos : (0 : ℤ) ≤ (k : ℤ) + 1 := by omega
    simp [e2, gb_succ_succ, hpos]

/-- Second Pascal rule with integer index. -/
lemma gz_pas2 (b : R) (m : ℕ) (c : ℤ) :
    gz b (m + 1) c = gz b m c + b ^ ((m : ℤ) + 1 - c).toNat * gz b m (c - 1) := by
  rcases lt_trichotomy c 0 with h | h | h
  · rw [gz_neg _ _ _ h, gz_neg _ _ _ h, gz_neg _ _ _ (by omega)]; simp
  · subst h
    simp [gz, gb_n_zero]
  · obtain ⟨k, rfl⟩ : ∃ k : ℕ, c = (k : ℤ) + 1 := ⟨c.toNat - 1, by omega⟩
    have e1 : ((k : ℤ) + 1 - 1) = (k : ℤ) := by ring
    have e2 : ((k : ℤ) + 1).toNat = k + 1 := by omega
    have e3 : ((m : ℤ) + 1 - ((k : ℤ) + 1)).toNat = m - k := by omega
    simp only [gz, e1, e3]
    have hpos : (0 : ℤ) ≤ (k : ℤ) + 1 := by omega
    simp [e2, gb_pas2, hpos]

/-- Second Pascal rule multiplied by `b^c`: no exponent subtraction. -/
lemma gz_pas2c (b : R) (m : ℕ) (c : ℤ) :
    b ^ c.toNat * gz b (m + 1) c = b ^ c.toNat * gz b m c + b ^ (m + 1) * gz b m (c - 1) := by
  rcases lt_trichotomy c 0 with h | h | h
  · rw [gz_neg _ _ _ h, gz_neg _ _ _ h, gz_neg _ _ _ (by omega)]; simp
  · subst h
    simp [gz, gb_n_zero]
  · by_cases hc : c ≤ (m : ℤ) + 1
    · rw [gz_pas2 b m c, mul_add, ← mul_assoc, ← pow_add]
      congr 3
      omega
    · rw [gz_big b (m + 1) c (by omega), gz_big b m c (by omega), gz_big b m (c - 1) (by omega)]
      simp

end
end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part4

section Part5
open Finset

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

section
variable {R : Type*} [CommRing R]

/-- Term `b^{e_a(j)} [n, ⌊(n - a - 5j)/2⌋]` of the Schur–Andrews sums. -/
def tt (b : R) (a n : ℕ) (j : ℤ) : R :=
  b ^ pexp (3 + a) j * gz b n (((n : ℤ) - a - 5 * j) / 2)

/-- `∑_j (-1)^j b^{e_a(j)} [M, ⌊(M - a - 5j)/2⌋]` over `|j| ≤ K`. -/
noncomputable def FS (b : R) (a M : ℕ) (K : ℤ) : R := ∑ j ∈ Finset.Icc (-K) K, sgn j * tt b a M j

/-- Schur–Andrews sum (a = 0 for the first, a = 1 for the second Rogers–Ramanujan identity). -/
noncomputable def Fa (b : R) (a M : ℕ) : R := FS b a M ((M : ℤ) + 2)

lemma tt_eq_zero (b : R) (a M : ℕ) (j : ℤ) (h : (M : ℤ) + 2 ≤ j ∨ j ≤ -((M : ℤ) + 2)) (ha : a ≤ 1) :
    tt b a M j = 0 := by
  unfold tt
  rcases h with h | h
  · rw [gz_neg _ _ _ (by omega)]; simp
  · rw [gz_big _ _ _ (by omega)]; simp

lemma FS_eq (b : R) (a M : ℕ) (ha : a ≤ 1) (K : ℤ) (hK : (M : ℤ) + 2 ≤ K) :
    Fa b a M = FS b a M K := by
  unfold Fa FS
  apply Finset.sum_subset
  · intro j hj
    simp only [Finset.mem_Icc] at hj ⊢
    omega
  · intro j hj hj2
    simp only [Finset.mem_Icc, not_and_or, not_le] at hj hj2
    rw [tt_eq_zero b a M j (by omega) ha]; simp

/-- ρ_j = t_{M+2}(j) - t_{M+1}(j) - b^{M+1} t_M(j). -/
def rho (b : R) (a M : ℕ) (j : ℤ) : R :=
  tt b a (M + 2) j - tt b a (M + 1) j - b ^ (M + 1) * tt b a M j

lemma rho_even (b : R) (a M : ℕ) (j c : ℤ) (hc : (M : ℤ) + 2 - a - 5 * j = 2 * c) :
    rho b a M j = b ^ pexp (3 + a) j * (b ^ c.toNat * gz b M c) := by
  unfold rho tt
  have i1 : (((M + 2 : ℕ) : ℤ) - a - 5 * j) / 2 = c := by push_cast; omega
  have i2 : (((M + 1 : ℕ) : ℤ) - a - 5 * j) / 2 = c - 1 := by push_cast; omega
  have i3 : (((M : ℕ) : ℤ) - a - 5 * j) / 2 = c - 1 := by omega
  rw [i1, i2, i3]
  have h1 := gz_pas1 b (M + 1) c
  have h2 := gz_pas2c b M c
  linear_combination b ^ pexp (3 + a) j * (h1 + h2)

lemma rho_odd (b : R) (a M : ℕ) (j c : ℤ) (hc : (M : ℤ) + 2 - a - 5 * j = 2 * c + 1) :
    rho b a M j = b ^ pexp (3 + a) j * (b ^ ((M : ℤ) + 2 - c).toNat * gz b M (c - 2)) := by
  unfold rho tt
  have i1 : (((M + 2 : ℕ) : ℤ) - a - 5 * j) / 2 = c := by push_cast; omega
  have i2 : (((M + 1 : ℕ) : ℤ) - a - 5 * j) / 2 = c := by push_cast; omega
  have i3 : (((M : ℕ) : ℤ) - a - 5 * j) / 2 = c - 1 := by omega
  rw [i1, i2, i3]
  have h1 := gz_pas2 b (M + 1) c
  have e1 : (((M + 1 : ℕ) : ℤ) + 1 - c) = (M : ℤ) + 2 - c := by push_cast; ring
  rw [e1] at h1
  have h2 := gz_pas1 b M (c - 1)
  have e2 : c - 1 - 1 = c - 2 := by ring
  rw [e2] at h2
  have hx : b ^ ((M : ℤ) + 2 - c).toNat * (b ^ (c - 1).toNat * gz b M (c - 1))
      = b ^ (M + 1) * gz b M (c - 1) := by
    by_cases hh : 0 ≤ c - 1 ∧ c - 1 ≤ (M : ℤ)
    · rw [← mul_assoc, ← pow_add]
      congr 2
      omega
    · rcases not_and_or.mp hh with h | h
      · rw [gz_neg _ _ _ (by omega)]; simp
      · rw [gz_big _ _ _ (by omega)]; simp
  linear_combination b ^ pexp (3 + a) j * (h1 + b ^ ((M : ℤ) + 2 - c).toNat * h2 + hx)

lemma rho_pair (b : R) (a M : ℕ) (ha : a ≤ 1) (j c : ℤ)
    (hc : (M : ℤ) + 2 - a - 5 * j = 2 * c + 1) :
    rho b a M j = rho b a M (j + 1) := by
  rw [rho_odd b a M j c hc, rho_even b a M (j + 1) (c - 2) (by omega)]
  by_cases hh : 0 ≤ c - 2 ∧ c - 2 ≤ (M : ℤ)
  · have hE := pexp_succ (3 + a) (by omega) j
    have : ((M : ℤ) + 2 - c).toNat + pexp (3 + a) j = (c - 2).toNat + pexp (3 + a) (j + 1) := by
      omega
    rw [mul_left_comm, mul_left_comm (b ^ pexp (3 + a) (j + 1))]
    rw [← mul_assoc, ← mul_assoc, ← pow_add, ← pow_add, this]
  · rcases not_and_or.mp hh with h | h
    · rw [gz_neg _ _ _ (by omega)]; simp
    · rw [gz_big _ _ _ (by omega)]; simp

end
end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part5

section Part6
open Finset

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

section
variable {R : Type*} [CommRing R]

/-- The pairing involution `j ↔ j ± 1` on the index set of the Schur–Andrews sum. -/
def sig (a M : ℕ) (j : ℤ) : ℤ := if ((M : ℤ) + 2 - a - j) % 2 = 1 then j + 1 else j - 1

lemma f_pair (b : R) (a M : ℕ) (ha : a ≤ 1) (j : ℤ) :
    sgn j * rho b a M j + sgn (sig a M j) * rho b a M (sig a M j) = 0 := by
  unfold sig
  split_ifs with h
  · have hp := rho_pair b a M ha j (((M : ℤ) + 2 - a - 5 * j - 1) / 2) (by omega)
    rw [sgn_succ, ← hp]; ring
  · have hp := rho_pair b a M ha (j - 1) (((M : ℤ) + 2 - a - 5 * (j - 1) - 1) / 2) (by omega)
    rw [sub_add_cancel] at hp
    have hs := sgn_succ (R := R) (j - 1)
    rw [sub_add_cancel] at hs
    rw [hs, hp]; ring

lemma rho_zero_out (b : R) (a M : ℕ) (ha : a ≤ 1) (j : ℤ)
    (h : (M : ℤ) + 4 ≤ j ∨ j ≤ -((M : ℤ) + 4)) : rho b a M j = 0 := by
  unfold rho
  rw [tt_eq_zero b a (M + 2) j (by push_cast; omega) ha, tt_eq_zero b a (M + 1) j (by push_cast; omega) ha,
    tt_eq_zero b a M j (by omega) ha]
  simp

lemma sum_rho_zero (b : R) (a M : ℕ) (ha : a ≤ 1) :
    ∑ j ∈ Finset.Icc (-((M : ℤ) + 4)) ((M : ℤ) + 4), sgn j * rho b a M j = 0 := by
  classical
  rw [← Finset.sum_filter_ne_zero]
  refine Finset.sum_involution (fun j _ => sig a M j) ?_ ?_ ?_ ?_
  · intro j _
    exact f_pair b a M ha j
  · intro j _ hne heq
    unfold sig at heq
    split_ifs at heq <;> omega
  · intro j hj
    simp only [Finset.mem_filter, Finset.mem_Icc] at hj ⊢
    obtain ⟨⟨h1, h2⟩, hne⟩ := hj
    have hj3 : -((M : ℤ) + 3) ≤ j ∧ j ≤ (M : ℤ) + 3 := by
      by_contra hcon
      apply hne
      rw [rho_zero_out b a M ha j (by omega)]; simp
    refine ⟨⟨?_, ?_⟩, ?_⟩
    · unfold sig; split_ifs <;> omega
    · unfold sig; split_ifs <;> omega
    · intro h0
      apply hne
      have := f_pair b a M ha j
      rw [h0] at this
      simpa using this
  · intro j _
    unfold sig
    split_ifs <;> omega

lemma Fa_rec (b : R) (a M : ℕ) (ha : a ≤ 1) :
    Fa b a (M + 2) = Fa b a (M + 1) + b ^ (M + 1) * Fa b a M := by
  have h := sum_rho_zero b a M ha
  have e : ∑ j ∈ Finset.Icc (-((M : ℤ) + 4)) ((M : ℤ) + 4), sgn j * rho b a M j
      = FS b a (M + 2) ((M : ℤ) + 4) - FS b a (M + 1) ((M : ℤ) + 4)
        - b ^ (M + 1) * FS b a M ((M : ℤ) + 4) := by
    unfold FS rho
    rw [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [FS_eq b a (M + 2) ha ((M : ℤ) + 4) (by push_cast; omega),
    FS_eq b a (M + 1) ha ((M : ℤ) + 4) (by push_cast; omega),
    FS_eq b a M ha ((M : ℤ) + 4) (by omega)]
  linear_combination e.symm.trans h

lemma Fa_zero (b : R) (a : ℕ) (ha : a ≤ 1) : Fa b a 0 = if a = 0 then 1 else 0 := by
  unfold Fa FS
  rw [Finset.sum_eq_single_of_mem 0 (by simp)]
  · interval_cases a
    · simp [tt, gz, pexp, sgn, gb_n_zero]
    · simp [tt, gz, pexp, sgn]
  · intro j _ hj
    unfold tt
    rcases lt_or_gt_of_ne hj with h | h
    · rw [gz_big _ _ _ (by push_cast; omega)]; simp
    · rw [gz_neg _ _ _ (by omega)]; simp

lemma Fa_one (b : R) (a : ℕ) (ha : a ≤ 1) : Fa b a 1 = 1 := by
  unfold Fa FS
  rw [Finset.sum_eq_single_of_mem 0 (by simp)]
  · interval_cases a
    · simp [tt, gz, pexp, sgn]
    · simp [tt, gz, pexp, sgn]
  · intro j _ hj
    unfold tt
    rcases lt_or_gt_of_ne hj with h | h
    · rw [gz_big _ _ _ (by push_cast; omega)]; simp
    · rw [gz_neg _ _ _ (by omega)]; simp

lemma eq_of_rec (b : R) (X Y : ℕ → R) (hX : ∀ M, X (M + 2) = X (M + 1) + b ^ (M + 1) * X M)
    (hY : ∀ M, Y (M + 2) = Y (M + 1) + b ^ (M + 1) * Y M) (h0 : X 0 = Y 0) (h1 : X 1 = Y 1) :
    ∀ M, X M = Y M := by
  have : ∀ M, X M = Y M ∧ X (M + 1) = Y (M + 1) := by
    intro M
    induction M with
    | zero => exact ⟨h0, h1⟩
    | succ M ih => exact ⟨ih.2, by rw [hX, hY, ih.1, ih.2]⟩
  exact fun M => (this M).1

/-- **Schur–Andrews polynomial identity, first form**:
`∑_k b^{k²} [M-k, k] = ∑_j (-1)^j b^{j(5j+1)/2} [M, ⌊(M-5j)/2⌋]`. -/
theorem L0_eq_Fa (b : R) (M : ℕ) : L0 b M = Fa b 0 M := by
  refine eq_of_rec b (L0 b) (Fa b 0) (L0_rec b) (fun M => Fa_rec b 0 M (by omega)) ?_ ?_ M
  · rw [Fa_zero b 0 (by omega)]; simp [L0]
  · rw [Fa_one b 0 (by omega)]; simp [L0, sum_range_succ]

/-- **Schur–Andrews polynomial identity, second form**:
`∑_{k<M} b^{k²+k} [M-1-k, k] = ∑_j (-1)^j b^{j(5j+3)/2} [M, ⌊(M-1-5j)/2⌋]`. -/
theorem L1_eq_Fa (b : R) (M : ℕ) : L1 b M = Fa b 1 M := by
  refine eq_of_rec b (L1 b) (Fa b 1) (L1_rec b) (fun M => Fa_rec b 1 M (by omega)) ?_ ?_ M
  · rw [Fa_zero b 1 (by omega)]; simp [L1]
  · rw [Fa_one b 1 (by omega)]; simp [L1]

end
end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part6

section Part7
open Finset

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

section
variable {R : Type*} [CommRing R]

lemma neg_one_pow_eq_sgn (k m : ℕ) (j : ℤ) (h : (k : ℤ) = j + m) :
    (-1 : R) ^ k = sgn j * (-1) ^ m := by
  rw [neg_one_pow_eq_pow_mod_two (n := k), neg_one_pow_eq_pow_mod_two (n := m)]
  unfold sgn
  rcases Nat.mod_two_eq_zero_or_one k with hk | hk <;> rcases Nat.mod_two_eq_zero_or_one m with hm | hm <;>
    split_ifs with hj <;> simp [hk, hm] <;> omega

lemma prod_pow_five_range (x : R) (n : ℕ) : ∏ m ∈ range n, x ^ (5 * m) = x ^ (5 * Tri n) := by
  induction n with
  | zero => simp [Tri]
  | succ n ih => rw [prod_range_succ, ih, ← pow_add]; simp only [Tri]; ring_nf

/-- First block of the product `∏_{m<2n'} (u + b^m)` with `u = -x^{t+5n'}`, `b = x^5`. -/
lemma jtp_blockA (x : R) (t n' : ℕ) :
    ∏ m ∈ range n', (-(x ^ (t + 5 * n')) + (x ^ 5) ^ m)
      = x ^ (5 * Tri n') * ∏ i ∈ range n', (1 - x ^ (5 * (i + 1) + t)) := by
  rw [← prod_pow_five_range, ← prod_range_reflect (fun i => 1 - x ^ (5 * (i + 1) + t)) n',
    ← prod_mul_distrib]
  refine prod_congr rfl fun m hm => ?_
  have hm := mem_range.mp hm
  obtain ⟨d, rfl⟩ : ∃ d, n' = m + (d + 1) := ⟨n' - m - 1, by omega⟩
  have e : m + (d + 1) - 1 - m = d := by omega
  rw [e]
  ring

lemma jtp_blockB (x : R) (t n' : ℕ) :
    ∏ i ∈ range n', (-(x ^ (t + 5 * n')) + (x ^ 5) ^ (n' + i))
      = (x ^ (5 * n')) ^ n' * ∏ i ∈ range n', (x ^ (5 * i) - x ^ t) := by
  have h : ∀ i ∈ range n', (-(x ^ (t + 5 * n')) + (x ^ 5) ^ (n' + i))
      = x ^ (5 * n') * (x ^ (5 * i) - x ^ t) := by intro i _; ring
  rw [prod_congr rfl h, prod_mul_distrib, prod_const, card_range]

lemma jtp_blockC (x : R) (t n : ℕ) (ht : t ≤ 4) :
    ∏ i ∈ range (n + 1), (x ^ (5 * i) - x ^ t)
      = (1 - x ^ t) * ((-(x ^ t)) ^ n * ∏ k ∈ range n, (1 - x ^ (5 * k + (5 - t)))) := by
  rw [prod_range_succ']
  have : ∏ k ∈ range n, (x ^ (5 * (k + 1)) - x ^ t)
      = ∏ k ∈ range n, ((-(x ^ t)) * (1 - x ^ (5 * k + (5 - t)))) := by
    refine prod_congr rfl fun k _ => ?_
    have h : 5 * (k + 1) = t + (5 * k + (5 - t)) := by omega
    rw [h, pow_add]; ring
  rw [this, prod_mul_distrib, prod_const, card_range]
  simp
  ring

end
end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part7

section Part8
open Finset

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

section
variable {R : Type*} [CommRing R] [IsDomain R]

omit [IsDomain R] in
lemma gz_natCast (b : R) (n k : ℕ) : gz b n (k : ℤ) = gb b n k := by simp [gz]

/-- **Finite Jacobi triple product** (for the modulus 5), from the `q`-binomial theorem:
`∏_{i<n+2} (1 - x^{5i+t}) ∏_{k<n} (1 - x^{5k+5-t}) = ∑_j (-1)^j x^{5j(j-1)/2 + t j} [2n+2, n+j]_{x^5}`,
for `1 ≤ t ≤ 4`. -/
theorem jtp_fin (x : R) (hx : x ≠ 0) (t n : ℕ) (ht1 : 1 ≤ t) (ht4 : t ≤ 4) :
    (∏ i ∈ range (n + 2), (1 - x ^ (5 * i + t))) * (∏ k ∈ range n, (1 - x ^ (5 * k + (5 - t))))
      = ∑ j ∈ Finset.Icc (-((n : ℤ) + 2)) ((n : ℤ) + 2),
          sgn j * x ^ pexp t j * gz (x ^ 5) (2 * (n + 1)) ((n : ℤ) + j) := by
  obtain ⟨Cm, hCm⟩ : ∃ Cm : ℕ, Cm = 5 * Tri (n + 1) + 5 * ((n + 1) * (n + 1)) + t * n := ⟨_, rfl⟩
  have hQB := qb_thm (x ^ 5) (-(x ^ (t + 5 * (n + 1)))) (2 * (n + 1))
  have hL : ∏ m ∈ range (2 * (n + 1)), (-(x ^ (t + 5 * (n + 1))) + (x ^ 5) ^ m)
      = ((-1) ^ n * x ^ Cm) * ((∏ i ∈ range (n + 2), (1 - x ^ (5 * i + t)))
          * ∏ k ∈ range n, (1 - x ^ (5 * k + (5 - t)))) := by
    rw [two_mul (n + 1), prod_range_add, jtp_blockA, jtp_blockB, jtp_blockC x t n ht4,
      show n + 2 = (n + 1) + 1 from rfl, prod_range_succ' (fun i => 1 - x ^ (5 * i + t)) (n + 1)]
    rw [neg_pow (x ^ t) n, hCm]
    simp only [mul_zero, zero_add]
    ring
  have hR : ∑ k ∈ range (2 * (n + 1) + 1), (x ^ 5) ^ Tri (2 * (n + 1) - k)
        * gb (x ^ 5) (2 * (n + 1)) k * (-(x ^ (t + 5 * (n + 1)))) ^ k
      = ((-1) ^ n * x ^ Cm) * ∑ j ∈ Finset.Icc (-((n : ℤ) + 2)) ((n : ℤ) + 2),
          sgn j * x ^ pexp t j * gz (x ^ 5) (2 * (n + 1)) ((n : ℤ) + j) := by
    rw [Finset.mul_sum]
    have hinj : Set.InjOn (fun k : ℕ => (k : ℤ) - n) (range (2 * (n + 1) + 1) : Finset ℕ) := by
      intro a _ b _ h
      simp only at h
      omega
    have h1 : ∑ k ∈ range (2 * (n + 1) + 1), (x ^ 5) ^ Tri (2 * (n + 1) - k)
          * gb (x ^ 5) (2 * (n + 1)) k * (-(x ^ (t + 5 * (n + 1)))) ^ k
        = ∑ k ∈ range (2 * (n + 1) + 1), ((-1) ^ n * x ^ Cm) *
          (sgn ((k : ℤ) - n) * x ^ pexp t ((k : ℤ) - n) * gz (x ^ 5) (2 * (n + 1)) ((n : ℤ) + ((k : ℤ) - n))) := by
      refine sum_congr rfl fun k hk => ?_
      have hk := mem_range.mp hk
      have e1 : (n : ℤ) + ((k : ℤ) - n) = (k : ℤ) := by ring
      rw [e1, gz_natCast]
      have T2 := two_mul_Tri_int (2 * (n + 1) - k)
      have T1 := two_mul_Tri_int (n + 1)
      have P := two_pexp t (by omega) ((k : ℤ) - n)
      have hm : ((2 * (n + 1) - k : ℕ) : ℤ) = 2 * ((n : ℤ) + 1) - k := by omega
      rw [hm] at T2
      have hexp : 5 * Tri (2 * (n + 1) - k) + (t + 5 * (n + 1)) * k = Cm + pexp t ((k : ℤ) - n) := by
        have : ((5 * Tri (2 * (n + 1) - k) + (t + 5 * (n + 1)) * k : ℕ) : ℤ)
            = ((Cm + pexp t ((k : ℤ) - n) : ℕ) : ℤ) := by
          rw [hCm]
          push_cast at T1 ⊢
          nlinarith [T1, T2, P]
        exact_mod_cast this
      have hneg := neg_one_pow_eq_sgn (R := R) k n ((k : ℤ) - n) (by ring)
      have hx1 : x ^ (5 * Tri (2 * (n + 1) - k)) * x ^ ((t + 5 * (n + 1)) * k)
          = x ^ Cm * x ^ pexp t ((k : ℤ) - n) := by
        rw [← pow_add, ← pow_add, hexp]
      rw [neg_pow, hneg, ← pow_mul, ← pow_mul]
      linear_combination (gb (x ^ 5) (2 * (n + 1)) k * (sgn ((k : ℤ) - n) * (-1) ^ n)) * hx1
    rw [h1, ← Finset.sum_image (f := fun j : ℤ => ((-1) ^ n * x ^ Cm) *
      (sgn j * x ^ pexp t j * gz (x ^ 5) (2 * (n + 1)) ((n : ℤ) + j))) (g := fun k : ℕ => (k : ℤ) - n) hinj]
    apply Finset.sum_subset
    · intro j hj
      simp only [Finset.mem_image, Finset.mem_range] at hj
      obtain ⟨k, hk, rfl⟩ := hj
      simp only [Finset.mem_Icc]
      omega
    · intro j hj hj2
      simp only [Finset.mem_image, Finset.mem_range, not_exists, not_and] at hj2
      rcases lt_or_ge ((n : ℤ) + j) 0 with h | h
      · rw [gz_neg _ _ _ h]; simp
      · have : (2 * (n + 1) : ℤ) < (n : ℤ) + j := by
          by_contra hcon
          have := hj2 ((n : ℤ) + j).toNat (by omega)
          omega
        rw [gz_big _ _ _ (by push_cast; omega)]; simp
  rw [hL, hR] at hQB
  have hne : ((-1 : R) ^ n * x ^ Cm) ≠ 0 :=
    mul_ne_zero (pow_ne_zero _ (neg_ne_zero.mpr one_ne_zero)) (pow_ne_zero _ hx)
  exact mul_left_cancel₀ hne hQB

end
end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part8

section Part9
open Finset PowerSeries

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

/-! ## Congruences modulo `X^N` in `ℤ⟦X⟧` -/

/-- `f ≡ g (mod X^N)`: the coefficients of `f` and `g` agree in degrees `< N`. -/
def Cg (N : ℕ) (f g : ℤ⟦X⟧) : Prop := (X : ℤ⟦X⟧) ^ N ∣ f - g

namespace Cg
variable {N M : ℕ} {f g h f' g' : ℤ⟦X⟧}

lemma refl (N : ℕ) (f : ℤ⟦X⟧) : Cg N f f := by simp [Cg]
lemma symm (h : Cg N f g) : Cg N g f := by
  unfold Cg at *; have := dvd_neg.mpr h; simpa using this
lemma trans (h1 : Cg N f g) (h2 : Cg N g h) : Cg N f h := by
  unfold Cg at *; have := dvd_add h1 h2; simpa using this
lemma mono (hNM : N ≤ M) (h : Cg M f g) : Cg N f g :=
  (pow_dvd_pow _ hNM).trans h
lemma add (h1 : Cg N f g) (h2 : Cg N f' g') : Cg N (f + f') (g + g') := by
  unfold Cg at *; have := dvd_add h1 h2; convert this using 1; ring
lemma sub (h1 : Cg N f g) (h2 : Cg N f' g') : Cg N (f - f') (g - g') := by
  unfold Cg at *; have := dvd_sub h1 h2; convert this using 1; ring
lemma mul_left (c : ℤ⟦X⟧) (h : Cg N f g) : Cg N (c * f) (c * g) := by
  unfold Cg at *; have := Dvd.dvd.mul_left h c; convert this using 1; ring
lemma mul (h1 : Cg N f g) (h2 : Cg N f' g') : Cg N (f * f') (g * g') := by
  unfold Cg at *
  have := dvd_add (Dvd.dvd.mul_right h1 f') (Dvd.dvd.mul_left h2 g)
  convert this using 1; ring
lemma X_pow_mul (c : ℕ) (h : Cg N f g) : Cg (N + c) (X ^ c * f) (X ^ c * g) := by
  unfold Cg at *
  have := mul_dvd_mul (dvd_refl ((X : ℤ⟦X⟧) ^ c)) h
  convert this using 1 <;> ring
lemma coeff_eq (h : Cg N f g) (m : ℕ) (hm : m < N) : coeff m f = coeff m g := by
  unfold Cg at h
  rw [X_pow_dvd_iff] at h
  have := h m hm
  rw [map_sub] at this
  linarith
lemma of_coeff (h : ∀ m < N, coeff m f = coeff m g) : Cg N f g := by
  unfold Cg
  rw [X_pow_dvd_iff]
  intro m hm
  rw [map_sub, h m hm]; simp
end Cg

lemma eq_of_Cg {f g : ℤ⟦X⟧} (h : ∀ N, Cg (N + 1) f g) : f = g := by
  ext m
  exact (h m).coeff_eq m (by omega)

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part9

section Part10
open Finset PowerSeries

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

/-- The geometric series `1 + X^m + X^{2m} + ...` (the inverse of `1 - X^m`). -/
noncomputable def geo (m : ℕ) : ℤ⟦X⟧ := PowerSeries.mk fun n => if m ∣ n then 1 else 0

lemma coeff_one_sub_X_pow_mul' (k n : ℕ) (f : ℤ⟦X⟧) :
    coeff n ((1 - X ^ k) * f) = coeff n f - if k ≤ n then coeff (n - k) f else 0 := by
  rw [sub_mul, one_mul, map_sub, coeff_X_pow_mul']

lemma one_sub_X_pow_mul_geo (k : ℕ) (hk : 1 ≤ k) : (1 - X ^ k) * geo k = 1 := by
  ext n
  rw [coeff_one_sub_X_pow_mul', coeff_one]
  simp only [geo, coeff_mk]
  by_cases hn : n = 0
  · subst hn
    have : ¬ k ≤ 0 := by omega
    simp [this]
  · by_cases hkn : k ≤ n
    · have : k ∣ n - k ↔ k ∣ n := Nat.dvd_sub_iff_left hkn (dvd_refl k)
      simp [hkn, hn, this]
    · have : ¬ k ∣ n := fun h => hkn (Nat.le_of_dvd (Nat.pos_of_ne_zero hn) h)
      simp [hkn, hn, this]

/-- `∏_{i ≤ N} 1/(1 - X^{d i})`. -/
noncomputable def ginv (d N : ℕ) : ℤ⟦X⟧ := ∏ i ∈ range N, geo (d * (i + 1))

/-- `∏_{i ≤ N} (1 - X^{d i})`. -/
noncomputable def pp (d N : ℕ) : ℤ⟦X⟧ := ∏ i ∈ range N, (1 - X ^ (d * (i + 1)))

lemma ginv_mul_pp (d : ℕ) (hd : 1 ≤ d) (N : ℕ) : ginv d N * pp d N = 1 := by
  unfold ginv pp
  rw [← prod_mul_distrib]
  refine prod_eq_one fun i _ => ?_
  rw [mul_comm]
  exact one_sub_X_pow_mul_geo _ (by nlinarith)

lemma ginv_key (d : ℕ) (hd : 1 ≤ d) (k : ℕ) :
    ginv d (k + 1) = ginv d k + X ^ (d * (k + 1)) * ginv d (k + 1) := by
  have h := one_sub_X_pow_mul_geo (d * (k + 1)) (by nlinarith)
  have e : ginv d (k + 1) = ginv d k * geo (d * (k + 1)) := by unfold ginv; rw [prod_range_succ]
  rw [e]
  linear_combination (ginv d k) * h

lemma ginv_stab (d : ℕ) (hd : 1 ≤ d) (N : ℕ) : Cg (N + 1) (ginv d (N + 1)) (ginv d N) := by
  unfold Cg
  have : ginv d (N + 1) - ginv d N = X ^ (d * (N + 1)) * ginv d (N + 1) := by
    linear_combination ginv_key d hd N
  rw [this]
  exact Dvd.dvd.mul_right (pow_dvd_pow _ (by nlinarith)) _

lemma pp_stab (d : ℕ) (hd : 1 ≤ d) (N : ℕ) : Cg (N + 1) (pp d (N + 1)) (pp d N) := by
  unfold Cg pp
  rw [prod_range_succ]
  have : (∏ i ∈ range N, (1 - X ^ (d * (i + 1)))) * (1 - X ^ (d * (N + 1)))
      - ∏ i ∈ range N, (1 - (X : ℤ⟦X⟧) ^ (d * (i + 1)))
      = (-(∏ i ∈ range N, (1 - (X : ℤ⟦X⟧) ^ (d * (i + 1))))) * X ^ (d * (N + 1)) := by ring
  rw [this]
  exact Dvd.dvd.mul_left (pow_dvd_pow _ (by nlinarith)) _

/-- The limit of a sequence stable modulo `X^{N+1}`. -/
noncomputable def stlim (f : ℕ → ℤ⟦X⟧) : ℤ⟦X⟧ := PowerSeries.mk fun m => coeff m (f m)

lemma stlim_cong (f : ℕ → ℤ⟦X⟧) (h : ∀ N, Cg (N + 1) (f (N + 1)) (f N)) :
    ∀ N, Cg (N + 1) (f N) (stlim f) := by
  have h1 : ∀ N N', N ≤ N' → Cg (N + 1) (f N') (f N) := by
    intro N N' hN
    induction N', hN using Nat.le_induction with
    | base => exact Cg.refl _ _
    | succ N' hN' ih => exact ((h N').mono (by omega)).trans ih
  intro N
  refine Cg.of_coeff fun m hm => ?_
  rw [stlim, coeff_mk]
  exact (h1 m N (by omega)).coeff_eq m (by omega)

/-- `1/(q;q)_∞` in base `X^d`. -/
noncomputable def Binf (d : ℕ) : ℤ⟦X⟧ := stlim (ginv d)
/-- `(q;q)_∞` in base `X^d`. -/
noncomputable def Pinf (d : ℕ) : ℤ⟦X⟧ := stlim (pp d)

lemma ginv_cong (d : ℕ) (hd : 1 ≤ d) (N : ℕ) : Cg (N + 1) (ginv d N) (Binf d) :=
  stlim_cong (ginv d) (ginv_stab d hd) N

lemma pp_cong (d : ℕ) (hd : 1 ≤ d) (N : ℕ) : Cg (N + 1) (pp d N) (Pinf d) :=
  stlim_cong (pp d) (pp_stab d hd) N

lemma Binf_mul_Pinf (d : ℕ) (hd : 1 ≤ d) : Binf d * Pinf d = 1 := by
  refine eq_of_Cg fun N => ?_
  have h := ((ginv_cong d hd N).mul (pp_cong d hd N)).symm
  rw [ginv_mul_pp d hd N] at h
  exact h

/-- Gaussian binomials `[n,k]_{X^d}` agree with `1/(q;q)_k` up to degree `d (n-k)`. -/
lemma gb_cong (d : ℕ) (hd : 1 ≤ d) : ∀ n k : ℕ, k ≤ n + 1 →
    Cg (d * (n + 1 - k)) (gb ((X : ℤ⟦X⟧) ^ d) n k) (ginv d k)
  | 0, 0, _ => by simp [ginv, Cg]
  | 0, 1, _ => by simp [Cg]
  | n + 1, 0, _ => by simp [ginv, Cg]
  | n + 1, k + 1, hk => by
      by_cases h2 : k + 1 ≤ n + 1
      · have IH1 := gb_cong d hd n k (by omega)
        have IH2 := gb_cong d hd n (k + 1) h2
        have IH2' := IH2.X_pow_mul (d * (k + 1))
        have hM : n + 1 + 1 - (k + 1) = n + 1 - k := by omega
        rw [hM, gb_succ_succ]
        have key := ginv_key d hd k
        have e : (X ^ d : ℤ⟦X⟧) ^ (k + 1) = X ^ (d * (k + 1)) := by rw [← pow_mul]
        rw [e]
        have hle : d * (n + 1 - k) ≤ d * (n + 1 - (k + 1)) + d * (k + 1) := by
          rw [← mul_add]; exact Nat.mul_le_mul_left _ (by omega)
        conv_rhs => rw [key]
        exact IH1.add (IH2'.mono hle)
      · have : k = n + 1 := by omega
        subst this
        simp [Cg]

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part10

section Part11
open Finset PowerSeries

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

lemma Cg.sum {N : ℕ} {ι : Type*} (s : Finset ι) (f g : ι → ℤ⟦X⟧) (h : ∀ i ∈ s, Cg N (f i) (g i)) :
    Cg N (∑ i ∈ s, f i) (∑ i ∈ s, g i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [Cg.refl]
  | insert a s ha ih =>
    rw [sum_insert ha, sum_insert ha]
    exact (h a (mem_insert_self a s)).add (ih fun i hi => h i (mem_insert_of_mem hi))

lemma Cg.prod {N : ℕ} {ι : Type*} (s : Finset ι) (f g : ι → ℤ⟦X⟧) (h : ∀ i ∈ s, Cg N (f i) (g i)) :
    Cg N (∏ i ∈ s, f i) (∏ i ∈ s, g i) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [Cg.refl]
  | insert a s ha ih =>
    rw [prod_insert ha, prod_insert ha]
    exact (h a (mem_insert_self a s)).mul (ih fun i hi => h i (mem_insert_of_mem hi))

lemma Cg.zero_of_dvd {N : ℕ} {f : ℤ⟦X⟧} (h : (X : ℤ⟦X⟧) ^ N ∣ f) : Cg N f 0 := by
  unfold Cg; simpa using h

open scoped PowerSeries.WithPiTopology in
/-- A sequence that is congruent to `L` modulo `X^{N+1}` at stage `N` converges to `L` in the
product topology. -/
lemma tendsto_of_cong (f : ℕ → ℤ⟦X⟧) (L : ℤ⟦X⟧) (h : ∀ N, Cg (N + 1) (f N) L) :
    Filter.Tendsto f Filter.atTop (nhds L) := by
  rw [PowerSeries.WithPiTopology.tendsto_iff_coeff_tendsto]
  intro d
  refine tendsto_const_nhds.congr' ?_
  filter_upwards [Filter.eventually_ge_atTop d] with N hN
  exact ((h N).coeff_eq d (by omega)).symm

/-- `[n,k]_{X^d}` agrees with `1/(q;q)_∞` (base `X^d`) in degrees `≤ m` as soon as `m ≤ k` and `m ≤ n - k`. -/
lemma gb_cong_B (d : ℕ) (hd : 1 ≤ d) (n k m : ℕ) (h1 : m ≤ k) (h2 : m + k ≤ n) :
    Cg (m + 1) (gb ((X : ℤ⟦X⟧) ^ d) n k) (Binf d) := by
  have a1 := gb_cong d hd n k (by omega)
  have a2 := ginv_cong d hd k
  refine (Cg.trans (a1.mono ?_) (a2.mono (by omega)))
  have : m + 1 ≤ n + 1 - k := by omega
  calc m + 1 ≤ n + 1 - k := this
    _ = 1 * (n + 1 - k) := by ring
    _ ≤ d * (n + 1 - k) := Nat.mul_le_mul_right _ hd

lemma pexp_ge (t : ℕ) (ht1 : 1 ≤ t) (ht4 : t ≤ 4) (j : ℤ) : j.natAbs ≤ pexp t j := by
  have h := two_pexp t (by omega) j
  have ht' : (1 : ℤ) ≤ t := by exact_mod_cast ht1
  have ht4' : (t : ℤ) ≤ 4 := by exact_mod_cast ht4
  rcases le_or_gt 0 j with hj | hj
  · rcases (show j = 0 ∨ 1 ≤ j by omega) with h0 | h0
    · subst h0; omega
    · have : (j : ℤ) ≤ pexp t j := by nlinarith
      omega
  · have : -j ≤ (pexp t j : ℤ) := by nlinarith
    omega

/-- Truncating a signed pentagonal-type sum: the terms with `|j| > m` vanish modulo `X^{m+1}`. -/
lemma sum_trunc (t : ℕ) (ht1 : 1 ≤ t) (ht4 : t ≤ 4) (Y : ℤ → ℤ⟦X⟧) (m : ℕ) (K : ℕ) (hK : m ≤ K) :
    Cg (m + 1)
      (∑ j ∈ Finset.Icc (-(K : ℤ)) K, sgn j * X ^ pexp t j * Y j)
      (∑ j ∈ Finset.Icc (-(m : ℤ)) m, sgn j * X ^ pexp t j * Y j) := by
  have hsub : Finset.Icc (-(m : ℤ)) m ⊆ Finset.Icc (-(K : ℤ)) K := by
    intro j hj
    simp only [Finset.mem_Icc] at hj ⊢
    omega
  have := Finset.sum_sdiff hsub (f := fun j => sgn j * (X : ℤ⟦X⟧) ^ pexp t j * Y j)
  unfold Cg
  have e : (∑ j ∈ Finset.Icc (-(K : ℤ)) K, sgn j * (X : ℤ⟦X⟧) ^ pexp t j * Y j)
      - ∑ j ∈ Finset.Icc (-(m : ℤ)) m, sgn j * X ^ pexp t j * Y j
      = ∑ j ∈ Finset.Icc (-(K : ℤ)) K \ Finset.Icc (-(m : ℤ)) m, sgn j * X ^ pexp t j * Y j := by
    rw [← this]; ring
  rw [e]
  refine Finset.dvd_sum fun j hj => ?_
  simp only [Finset.mem_sdiff, Finset.mem_Icc, not_and_or, not_le] at hj
  have hge := pexp_ge t ht1 ht4 j
  have hm : m + 1 ≤ pexp t j := by omega
  have : (X : ℤ⟦X⟧) ^ (m + 1) ∣ (X : ℤ⟦X⟧) ^ pexp t j := pow_dvd_pow _ hm
  exact Dvd.dvd.mul_right (Dvd.dvd.mul_left this _) _

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part11

section Part12
open Finset PowerSeries

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

/-- `∑_{|j| ≤ K} (-1)^j X^{pexp (3+a) j}`: partial sums of `∑_j (-1)^j q^{j(5j+1+2a)/2}`. -/
noncomputable def Afin (a K : ℕ) : ℤ⟦X⟧ :=
  ∑ j ∈ Finset.Icc (-(K : ℤ)) K, sgn j * X ^ pexp (3 + a) j

lemma Afin_stab (a : ℕ) (ha : a ≤ 1) (K : ℕ) : Cg (K + 1) (Afin a (K + 1)) (Afin a K) := by
  have := sum_trunc (3 + a) (by omega) (by omega) (fun _ => 1) K (K + 1) (by omega)
  simpa [Afin] using this

noncomputable def Ainf (a : ℕ) : ℤ⟦X⟧ := stlim (Afin a)

lemma Afin_cong (a : ℕ) (ha : a ≤ 1) (N : ℕ) : Cg (N + 1) (Afin a N) (Ainf a) :=
  stlim_cong (Afin a) (Afin_stab a ha) N

/-- `∑_{k<N} X^{k²+ak} / (q;q)_k`. -/
noncomputable def SL (a N : ℕ) : ℤ⟦X⟧ := ∑ k ∈ range N, X ^ (k * k + a * k) * ginv 1 k

lemma SL_stab (a : ℕ) (N : ℕ) : Cg (N + 1) (SL a (N + 1 + 1)) (SL a (N + 1)) := by
  unfold SL Cg
  rw [sum_range_succ _ (N + 1)]
  have : ∑ k ∈ range (N + 1), (X : ℤ⟦X⟧) ^ (k * k + a * k) * ginv 1 k
      + X ^ ((N + 1) * (N + 1) + a * (N + 1)) * ginv 1 (N + 1)
      - ∑ k ∈ range (N + 1), (X : ℤ⟦X⟧) ^ (k * k + a * k) * ginv 1 k
      = X ^ ((N + 1) * (N + 1) + a * (N + 1)) * ginv 1 (N + 1) := by ring
  rw [this]
  refine Dvd.dvd.mul_right (pow_dvd_pow _ ?_) _
  nlinarith

/-- The series `∑_{k ≥ 0} q^{k²+ak}/(q;q)_k`. -/
noncomputable def Sinf (a : ℕ) : ℤ⟦X⟧ := stlim (fun N => SL a (N + 1))

lemma SL_cong (a m N : ℕ) (hN : m + 1 ≤ N) : Cg (m + 1) (SL a N) (Sinf a) := by
  obtain ⟨N', rfl⟩ : ∃ N', N = N' + 1 := ⟨N - 1, by omega⟩
  exact (stlim_cong (fun N => SL a (N + 1)) (SL_stab a) N').mono hN

lemma gb_cong1 (n k : ℕ) (hk : k ≤ n + 1) :
    Cg (n + 1 - k) (gb (X : ℤ⟦X⟧) n k) (ginv 1 k) := by
  have := gb_cong 1 le_rfl n k hk
  simpa using this

/-- Left side of the first identity, in degrees `≤ m`, for `n ≥ 3m`. -/
lemma L0_cong (m n : ℕ) (hn : 3 * m ≤ n) : Cg (m + 1) (L0 (X : ℤ⟦X⟧) n) (Sinf 0) := by
  have h1 : Cg (m + 1) (L0 (X : ℤ⟦X⟧) n) (SL 0 (n + 1)) := by
    unfold L0 SL
    refine Cg.sum _ _ _ fun k hk => ?_
    have hk := mem_range.mp hk
    by_cases hkm : k ≤ m
    · have := gb_cong1 (n - k) k (by omega)
      have h2 : Cg (m + 1) (gb (X : ℤ⟦X⟧) (n - k) k) (ginv 1 k) := this.mono (by omega)
      simpa using h2.mul_left (X ^ (k * k))
    · have hd : (X : ℤ⟦X⟧) ^ (m + 1) ∣ X ^ (k * k) := pow_dvd_pow _ (by nlinarith)
      exact (Cg.zero_of_dvd (Dvd.dvd.mul_right hd _)).trans
        (Cg.zero_of_dvd (by simpa using Dvd.dvd.mul_right hd (ginv 1 k))).symm
  exact h1.trans (SL_cong 0 m (n + 1) (by omega))

lemma L1_cong (m n : ℕ) (hn : 3 * m + 1 ≤ n) : Cg (m + 1) (L1 (X : ℤ⟦X⟧) n) (Sinf 1) := by
  have h1 : Cg (m + 1) (L1 (X : ℤ⟦X⟧) n) (SL 1 n) := by
    unfold L1 SL
    refine Cg.sum _ _ _ fun k hk => ?_
    have hk := mem_range.mp hk
    by_cases hkm : k ≤ m
    · have := gb_cong1 (n - 1 - k) k (by omega)
      have h2 : Cg (m + 1) (gb (X : ℤ⟦X⟧) (n - 1 - k) k) (ginv 1 k) := this.mono (by omega)
      simpa using h2.mul_left (X ^ (k * k + k))
    · have hd : (X : ℤ⟦X⟧) ^ (m + 1) ∣ X ^ (k * k + k) := pow_dvd_pow _ (by nlinarith)
      exact (Cg.zero_of_dvd (Dvd.dvd.mul_right hd _)).trans
        (Cg.zero_of_dvd (by simpa using Dvd.dvd.mul_right hd (ginv 1 k))).symm
  exact h1.trans (SL_cong 1 m n (by omega))

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part12

section Part13
open Finset PowerSeries

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

/-- Right side of the Schur–Andrews identity, in degrees `≤ m`, for `n ≥ 7m + 4`:
it is `(∑_j (-1)^j q^{e_a(j)}) · 1/(q;q)_∞`. -/
lemma Fa_cong (a : ℕ) (ha : a ≤ 1) (m n : ℕ) (hn : 7 * m + 4 ≤ n) :
    Cg (m + 1) (Fa (X : ℤ⟦X⟧) a n) (Ainf a * Binf 1) := by
  have e : Fa (X : ℤ⟦X⟧) a n = ∑ j ∈ Finset.Icc (-((n + 2 : ℕ) : ℤ)) ((n + 2 : ℕ) : ℤ),
      sgn j * X ^ pexp (3 + a) j * gz (X : ℤ⟦X⟧) n (((n : ℤ) - a - 5 * j) / 2) := by
    unfold Fa FS tt
    push_cast
    exact sum_congr rfl fun j _ => by ring
  rw [e]
  have s1 := sum_trunc (3 + a) (by omega) (by omega)
    (fun j => gz (X : ℤ⟦X⟧) n (((n : ℤ) - a - 5 * j) / 2)) m (n + 2) (by omega)
  have s2 : Cg (m + 1)
      (∑ j ∈ Finset.Icc (-(m : ℤ)) m, sgn j * X ^ pexp (3 + a) j
        * gz (X : ℤ⟦X⟧) n (((n : ℤ) - a - 5 * j) / 2))
      (∑ j ∈ Finset.Icc (-(m : ℤ)) m, sgn j * X ^ pexp (3 + a) j * Binf 1) := by
    refine Cg.sum _ _ _ fun j hj => ?_
    simp only [Finset.mem_Icc] at hj
    have hc : 0 ≤ ((n : ℤ) - a - 5 * j) / 2 := by omega
    have := gb_cong_B 1 le_rfl n (((n : ℤ) - a - 5 * j) / 2).toNat m (by omega) (by omega)
    simp only [pow_one] at this
    have h3 : gz (X : ℤ⟦X⟧) n (((n : ℤ) - a - 5 * j) / 2) = gb X n (((n : ℤ) - a - 5 * j) / 2).toNat := by
      simp [gz, hc]
    rw [h3]
    exact this.mul_left _
  have s3 : (∑ j ∈ Finset.Icc (-(m : ℤ)) m, sgn j * (X : ℤ⟦X⟧) ^ pexp (3 + a) j * Binf 1)
      = Afin a m * Binf 1 := by
    unfold Afin; rw [Finset.sum_mul]
  rw [s3] at s2
  exact (s1.trans s2).trans ((Afin_cong a ha m).mul (Cg.refl _ _))

/-- The finite triple-product sum, in degrees `≤ m`, for `n ≥ 2m`. -/
lemma jtp_cong (a : ℕ) (ha : a ≤ 1) (m n : ℕ) (hn : 2 * m ≤ n) :
    Cg (m + 1)
      (∑ j ∈ Finset.Icc (-((n : ℤ) + 2)) ((n : ℤ) + 2),
        sgn j * X ^ pexp (3 + a) j * gz ((X : ℤ⟦X⟧) ^ 5) (2 * (n + 1)) ((n : ℤ) + j))
      (Ainf a * Binf 5) := by
  have s1 := sum_trunc (3 + a) (by omega) (by omega)
    (fun j => gz ((X : ℤ⟦X⟧) ^ 5) (2 * (n + 1)) ((n : ℤ) + j)) m (n + 2) (by omega)
  have s2 : Cg (m + 1)
      (∑ j ∈ Finset.Icc (-(m : ℤ)) m, sgn j * X ^ pexp (3 + a) j
        * gz ((X : ℤ⟦X⟧) ^ 5) (2 * (n + 1)) ((n : ℤ) + j))
      (∑ j ∈ Finset.Icc (-(m : ℤ)) m, sgn j * X ^ pexp (3 + a) j * Binf 5) := by
    refine Cg.sum _ _ _ fun j hj => ?_
    simp only [Finset.mem_Icc] at hj
    have hc : 0 ≤ (n : ℤ) + j := by omega
    have := gb_cong_B 5 (by norm_num) (2 * (n + 1)) ((n : ℤ) + j).toNat m (by omega) (by omega)
    have h3 : gz ((X : ℤ⟦X⟧) ^ 5) (2 * (n + 1)) ((n : ℤ) + j)
        = gb ((X : ℤ⟦X⟧) ^ 5) (2 * (n + 1)) ((n : ℤ) + j).toNat := by
      simp [gz, hc]
    rw [h3]
    exact this.mul_left _
  have s3 : (∑ j ∈ Finset.Icc (-(m : ℤ)) m, sgn j * (X : ℤ⟦X⟧) ^ pexp (3 + a) j * Binf 5)
      = Afin a m * Binf 5 := by
    unfold Afin; rw [Finset.sum_mul]
  rw [s3] at s2
  exact (s1.trans s2).trans ((Afin_cong a ha m).mul (Cg.refl _ _))

/-- `∏_{i<N} (1 - X^{5i+s})`. -/
noncomputable def Ps (s N : ℕ) : ℤ⟦X⟧ := ∏ i ∈ range N, (1 - X ^ (5 * i + s))

/-- `∏_{i<N} 1/(1 - X^{5i+s})`. -/
noncomputable def Qs (s N : ℕ) : ℤ⟦X⟧ := ∏ i ∈ range N, geo (5 * i + s)

lemma Ps_stab (s : ℕ) (hs : 1 ≤ s) (N : ℕ) : Cg (N + 1) (Ps s (N + 1)) (Ps s N) := by
  unfold Cg Ps
  rw [prod_range_succ]
  have : (∏ i ∈ range N, (1 - X ^ (5 * i + s))) * (1 - X ^ (5 * N + s))
      - ∏ i ∈ range N, (1 - (X : ℤ⟦X⟧) ^ (5 * i + s))
      = (-(∏ i ∈ range N, (1 - (X : ℤ⟦X⟧) ^ (5 * i + s)))) * X ^ (5 * N + s) := by ring
  rw [this]
  exact Dvd.dvd.mul_left (pow_dvd_pow _ (by omega)) _

lemma Qs_stab (s : ℕ) (hs : 1 ≤ s) (N : ℕ) : Cg (N + 1) (Qs s (N + 1)) (Qs s N) := by
  unfold Cg Qs
  rw [prod_range_succ]
  have h := one_sub_X_pow_mul_geo (5 * N + s) (by omega)
  have : (∏ i ∈ range N, geo (5 * i + s)) * geo (5 * N + s) - ∏ i ∈ range N, geo (5 * i + s)
      = (∏ i ∈ range N, geo (5 * i + s)) * (X ^ (5 * N + s) * geo (5 * N + s)) := by
    linear_combination (∏ i ∈ range N, geo (5 * i + s)) * h
  rw [this]
  exact Dvd.dvd.mul_left (Dvd.dvd.mul_right (pow_dvd_pow _ (by omega)) _) _

noncomputable def PsInf (s : ℕ) : ℤ⟦X⟧ := stlim (Ps s)
noncomputable def QsInf (s : ℕ) : ℤ⟦X⟧ := stlim (Qs s)

lemma Ps_cong (s : ℕ) (hs : 1 ≤ s) (N : ℕ) : Cg (N + 1) (Ps s N) (PsInf s) :=
  stlim_cong (Ps s) (Ps_stab s hs) N
lemma Qs_cong (s : ℕ) (hs : 1 ≤ s) (N : ℕ) : Cg (N + 1) (Qs s N) (QsInf s) :=
  stlim_cong (Qs s) (Qs_stab s hs) N

lemma Qs_mul_Ps (s : ℕ) (hs : 1 ≤ s) (N : ℕ) : Qs s N * Ps s N = 1 := by
  unfold Qs Ps
  rw [← prod_mul_distrib]
  refine prod_eq_one fun i _ => ?_
  rw [mul_comm]
  exact one_sub_X_pow_mul_geo _ (by omega)

lemma QsInf_mul_PsInf (s : ℕ) (hs : 1 ≤ s) : QsInf s * PsInf s = 1 := by
  refine eq_of_Cg fun N => ?_
  have h := ((Qs_cong s hs N).mul (Ps_cong s hs N)).symm
  rw [Qs_mul_Ps s hs N] at h
  exact h

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part13

section Part14
open Finset PowerSeries

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

/-- First identity at the level of series: `∑_k q^{k²}/(q;q)_k = (∑_j (-1)^j q^{j(5j+1)/2}) / (q;q)_∞`. -/
lemma Sinf0_eq : Sinf 0 = Ainf 0 * Binf 1 := by
  refine eq_of_Cg fun m => ?_
  have h1 := L0_cong m (7 * m + 4) (by omega)
  rw [L0_eq_Fa] at h1
  exact h1.symm.trans (Fa_cong 0 (by omega) m (7 * m + 4) le_rfl)

/-- Second identity at the level of series. -/
lemma Sinf1_eq : Sinf 1 = Ainf 1 * Binf 1 := by
  refine eq_of_Cg fun m => ?_
  have h1 := L1_cong m (7 * m + 4) (by omega)
  rw [L1_eq_Fa] at h1
  exact h1.symm.trans (Fa_cong 1 (by omega) m (7 * m + 4) le_rfl)

/-- Jacobi triple product for the modulus 5 (the two cases needed): `A_a / ...`. -/
lemma Ainf_mul_Binf5 (a : ℕ) (ha : a ≤ 1) :
    PsInf (3 + a) * PsInf (5 - (3 + a)) = Ainf a * Binf 5 := by
  refine eq_of_Cg fun m => ?_
  have h1 := jtp_fin (X : ℤ⟦X⟧) PowerSeries.X_ne_zero (3 + a) (2 * m) (by omega) (by omega)
  have h2 := jtp_cong a ha m (2 * m) le_rfl
  rw [← h1] at h2
  have h3 : Cg (m + 1) (Ps (3 + a) (2 * m + 2) * Ps (5 - (3 + a)) (2 * m))
      (PsInf (3 + a) * PsInf (5 - (3 + a))) :=
    ((Ps_cong (3 + a) (by omega) (2 * m + 2)).mono (by omega)).mul
      ((Ps_cong (5 - (3 + a)) (by omega) (2 * m)).mono (by omega))
  exact h3.symm.trans h2

lemma PsInf5_eq : PsInf 5 = Pinf 5 := by
  unfold PsInf Pinf Ps pp
  congr 1

lemma pp1_eq (N : ℕ) : pp 1 (5 * N) = Ps 1 N * Ps 2 N * Ps 3 N * Ps 4 N * Ps 5 N := by
  induction N with
  | zero => simp [pp, Ps]
  | succ N ih =>
    have e : 5 * (N + 1) = 5 * N + 5 := by ring
    rw [e]
    unfold pp at ih ⊢
    rw [prod_range_add, ih]
    simp only [Ps, prod_range_succ, prod_range_zero, one_mul]
    ring_nf

lemma Pinf1_eq : Pinf 1 = PsInf 1 * PsInf 2 * PsInf 3 * PsInf 4 * PsInf 5 := by
  refine eq_of_Cg fun N => ?_
  have h1 := (pp_cong 1 le_rfl (5 * N)).mono (show N + 1 ≤ 5 * N + 1 by omega)
  rw [pp1_eq] at h1
  have h2 : Cg (N + 1) (Ps 1 N * Ps 2 N * Ps 3 N * Ps 4 N * Ps 5 N)
      (PsInf 1 * PsInf 2 * PsInf 3 * PsInf 4 * PsInf 5) :=
    ((((Ps_cong 1 le_rfl N).mul (Ps_cong 2 (by omega) N)).mul (Ps_cong 3 (by omega) N)).mul
      (Ps_cong 4 (by omega) N)).mul (Ps_cong 5 (by omega) N)
  exact h1.symm.trans h2

lemma B1_P : Binf 1 * (PsInf 1 * PsInf 2 * PsInf 3 * PsInf 4 * PsInf 5) = 1 := by
  rw [← Pinf1_eq]; exact Binf_mul_Pinf 1 le_rfl

lemma B5_P5 : Binf 5 * PsInf 5 = 1 := by
  rw [PsInf5_eq]; exact Binf_mul_Pinf 5 (by norm_num)

/-- `Ainf a = P_t P_{5-t} P_5` (Jacobi triple product at modulus 5). -/
lemma Ainf_eq (a : ℕ) (ha : a ≤ 1) : Ainf a = PsInf (3 + a) * PsInf (5 - (3 + a)) * PsInf 5 := by
  have h := Ainf_mul_Binf5 a ha
  calc Ainf a = Ainf a * (Binf 5 * PsInf 5) := by rw [B5_P5, mul_one]
    _ = (Ainf a * Binf 5) * PsInf 5 := by ring
    _ = _ := by rw [← h]

/-- **Rogers–Ramanujan, first identity, as an identity of power series with the right side
written as `(1/(1-q^1)(1-q^4)) ...`**: `∑ q^{k²}/(q;q)_k` times `(q;q^5)_∞ (q^4;q^5)_∞` is `1`. -/
lemma Sinf0_mul : Sinf 0 * (PsInf 1 * PsInf 4) = 1 := by
  rw [Sinf0_eq, Ainf_eq 0 (by omega)]
  have h := B1_P
  simp only [Nat.add_zero, show 5 - 3 = 2 from rfl]
  linear_combination h

lemma Sinf1_mul : Sinf 1 * (PsInf 2 * PsInf 3) = 1 := by
  rw [Sinf1_eq, Ainf_eq 1 (by omega)]
  have h := B1_P
  simp only [show 3 + 1 = 4 from rfl, show 5 - 4 = 1 from rfl]
  linear_combination h

/-- The infinite product `∏_{k≥0} 1/((1-q^{5k+1})(1-q^{5k+4}))` as a series. -/
noncomputable def RR1prod : ℤ⟦X⟧ := QsInf 1 * QsInf 4
/-- The infinite product `∏_{k≥0} 1/((1-q^{5k+2})(1-q^{5k+3}))` as a series. -/
noncomputable def RR2prod : ℤ⟦X⟧ := QsInf 2 * QsInf 3

lemma RR1prod_mul : RR1prod * (PsInf 1 * PsInf 4) = 1 := by
  unfold RR1prod
  have h1 := QsInf_mul_PsInf 1 le_rfl
  have h4 := QsInf_mul_PsInf 4 (by omega)
  linear_combination (PsInf 4 * QsInf 4) * h1 + h4

lemma RR2prod_mul : RR2prod * (PsInf 2 * PsInf 3) = 1 := by
  unfold RR2prod
  have h2 := QsInf_mul_PsInf 2 (by omega)
  have h3 := QsInf_mul_PsInf 3 (by omega)
  linear_combination (PsInf 3 * QsInf 3) * h2 + h3

/-- **Rogers–Ramanujan identity 1** in `ℤ⟦X⟧`: the series `∑ q^{k²}/(q;q)_k` equals the infinite
product `∏ 1/((1-q^{5k+1})(1-q^{5k+4}))`. -/
theorem Sinf0_eq_RR1prod : Sinf 0 = RR1prod := by
  have h := Sinf0_mul.trans RR1prod_mul.symm
  exact mul_right_cancel₀ (right_ne_zero_of_mul_eq_one Sinf0_mul) h

theorem Sinf1_eq_RR2prod : Sinf 1 = RR2prod := by
  have h := Sinf1_mul.trans RR2prod_mul.symm
  exact mul_right_cancel₀ (right_ne_zero_of_mul_eq_one Sinf1_mul) h

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part14

section Part15
open Finset PowerSeries

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

/-- `1/((1-q)(1-q^2)...(1-q^n))` as a power series. -/
noncomputable def qInvPoch (n : ℕ) : ℤ⟦X⟧ := ∏ i ∈ range n, geo (i + 1)

lemma qInvPoch_eq (n : ℕ) : qInvPoch n = ginv 1 n := by
  unfold qInvPoch ginv; simp

/-- `qInvPoch n` is the inverse of `(1-q)(1-q^2)...(1-q^n)`. -/
theorem qInvPoch_mul (n : ℕ) : qInvPoch n * ∏ i ∈ range n, (1 - (X : ℤ⟦X⟧) ^ (i + 1)) = 1 := by
  have := ginv_mul_pp 1 le_rfl n
  rw [← qInvPoch_eq] at this
  simpa [pp] using this

/-- Partial products `∏_{k<N} 1/((1-q^{5k+1})(1-q^{5k+4}))`. -/
noncomputable def rr1Partial (N : ℕ) : ℤ⟦X⟧ := ∏ k ∈ range N, (geo (5 * k + 1) * geo (5 * k + 4))

/-- Partial products `∏_{k<N} 1/((1-q^{5k+2})(1-q^{5k+3}))`. -/
noncomputable def rr2Partial (N : ℕ) : ℤ⟦X⟧ := ∏ k ∈ range N, (geo (5 * k + 2) * geo (5 * k + 3))

lemma rr1Partial_cong (N : ℕ) : Cg (N + 1) (rr1Partial N) RR1prod := by
  unfold rr1Partial RR1prod
  rw [prod_mul_distrib]
  exact (Qs_cong 1 le_rfl N).mul (Qs_cong 4 (by omega) N)

lemma rr2Partial_cong (N : ℕ) : Cg (N + 1) (rr2Partial N) RR2prod := by
  unfold rr2Partial RR2prod
  rw [prod_mul_distrib]
  exact (Qs_cong 2 (by omega) N).mul (Qs_cong 3 (by omega) N)

open scoped PowerSeries.WithPiTopology in
theorem tendsto_rr1Partial : Filter.Tendsto rr1Partial Filter.atTop (nhds RR1prod) :=
  tendsto_of_cong _ _ rr1Partial_cong

open scoped PowerSeries.WithPiTopology in
theorem tendsto_rr2Partial : Filter.Tendsto rr2Partial Filter.atTop (nhds RR2prod) :=
  tendsto_of_cong _ _ rr2Partial_cong

open scoped PowerSeries.WithPiTopology in
/-- The family `k ↦ q^{k²+ak}/(q;q)_k` is summable in the product topology, with sum `Sinf a`. -/
theorem hasSum_Sinf (a : ℕ) :
    HasSum (fun k : ℕ => (X : ℤ⟦X⟧) ^ (k * k + a * k) * qInvPoch k) (Sinf a) := by
  refine (PowerSeries.WithPiTopology.hasSum_iff_hasSum_coeff ℤ).mpr fun d => ?_
  have h0 : ∀ k ∉ range (d + 1), coeff d ((X : ℤ⟦X⟧) ^ (k * k + a * k) * qInvPoch k) = 0 := by
    intro k hk
    have hk' : d + 1 ≤ k := by simpa using hk
    rw [coeff_X_pow_mul']
    have : ¬ (k * k + a * k ≤ d) := by nlinarith
    simp [this]
  have this : HasSum (fun k : ℕ => coeff d ((X : ℤ⟦X⟧) ^ (k * k + a * k) * qInvPoch k))
      (∑ k ∈ range (d + 1), coeff d ((X : ℤ⟦X⟧) ^ (k * k + a * k) * qInvPoch k)) :=
    hasSum_sum_of_ne_finset_zero h0
  have e : (∑ k ∈ range (d + 1), coeff d ((X : ℤ⟦X⟧) ^ (k * k + a * k) * qInvPoch k))
      = coeff d (Sinf a) := by
    have h := (SL_cong a d (d + 1) le_rfl).coeff_eq d (by omega)
    rw [← h]
    unfold SL
    rw [map_sum]
    refine sum_congr rfl fun k _ => ?_
    rw [qInvPoch_eq]
  rw [← e]
  exact this

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part15

section Part16
open Finset PowerSeries

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

open scoped PowerSeries.WithPiTopology in
/-- **Rogers–Ramanujan identity 1.** In `ℤ⟦q⟧` with the `q`-adic (product) topology,
`∑_{n ≥ 0} q^{n²}/((1-q)...(1-q^n)) = ∏_{k ≥ 0} 1/((1-q^{5k+1})(1-q^{5k+4}))`:
the family on the left is summable with sum `RR1prod`, and the finite products on the right
converge to the same series. -/
theorem rogers_ramanujan_one :
    HasSum (fun n : ℕ => (X : ℤ⟦X⟧) ^ (n ^ 2) * qInvPoch n) RR1prod ∧
      Filter.Tendsto rr1Partial Filter.atTop (nhds RR1prod) := by
  refine ⟨?_, tendsto_rr1Partial⟩
  have := hasSum_Sinf 0
  rw [Sinf0_eq_RR1prod] at this
  simpa [pow_two] using this

open scoped PowerSeries.WithPiTopology in
/-- **Rogers–Ramanujan identity 2.**
`∑_{n ≥ 0} q^{n²+n}/((1-q)...(1-q^n)) = ∏_{k ≥ 0} 1/((1-q^{5k+2})(1-q^{5k+3}))`. -/
theorem rogers_ramanujan_two :
    HasSum (fun n : ℕ => (X : ℤ⟦X⟧) ^ (n ^ 2 + n) * qInvPoch n) RR2prod ∧
      Filter.Tendsto rr2Partial Filter.atTop (nhds RR2prod) := by
  refine ⟨?_, tendsto_rr2Partial⟩
  have := hasSum_Sinf 1
  rw [Sinf1_eq_RR2prod] at this
  simpa [pow_two] using this

open scoped PowerSeries.WithPiTopology in
theorem rogers_ramanujan_one_tsum :
    ∑' n : ℕ, (X : ℤ⟦X⟧) ^ (n ^ 2) * qInvPoch n = RR1prod :=
  (rogers_ramanujan_one.1).tsum_eq

open scoped PowerSeries.WithPiTopology in
theorem rogers_ramanujan_two_tsum :
    ∑' n : ℕ, (X : ℤ⟦X⟧) ^ (n ^ 2 + n) * qInvPoch n = RR2prod :=
  (rogers_ramanujan_two.1).tsum_eq


end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part16

section Part17
open Finset PowerSeries

open scoped PowerSeries.WithPiTopology

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

/-- `∑_j X^{mj} = geo m` in the product topology (`m ≥ 1`). -/
lemma hasSum_geo (m : ℕ) (hm : 1 ≤ m) :
    HasSum (fun j : ℕ => (X : ℤ⟦X⟧) ^ (m * j)) (geo m) := by
  refine (PowerSeries.WithPiTopology.hasSum_iff_hasSum_coeff ℤ).mpr fun n => ?_
  have h0 : ∀ j ∉ range (n + 1), coeff n ((X : ℤ⟦X⟧) ^ (m * j)) = 0 := by
    intro j hj
    have : n + 1 ≤ j := by simpa using hj
    rw [coeff_X_pow]
    have : n ≠ m * j := by nlinarith
    simp [this]
  have this : HasSum (fun j : ℕ => coeff n ((X : ℤ⟦X⟧) ^ (m * j)))
      (∑ j ∈ range (n + 1), coeff n ((X : ℤ⟦X⟧) ^ (m * j))) := hasSum_sum_of_ne_finset_zero h0
  have e : (∑ j ∈ range (n + 1), coeff n ((X : ℤ⟦X⟧) ^ (m * j))) = coeff n (geo m) := by
    simp only [coeff_X_pow, geo, coeff_mk]
    by_cases hd : m ∣ n
    · obtain ⟨j0, rfl⟩ := hd
      simp only [dvd_mul_right, ite_true]
      rw [sum_eq_single j0]
      · simp
      · intro j _ hj
        have : m * j0 ≠ m * j := fun h => hj (Nat.eq_of_mul_eq_mul_left (by omega) h).symm
        simp [this]
      · intro h
        exfalso; apply h
        rw [mem_range]
        nlinarith
    · simp only [hd, ite_false]
      refine sum_eq_zero fun j _ => ?_
      have : n ≠ m * j := fun h => hd ⟨j, h⟩
      simp [this]
  rw [← e]
  exact this


/-- Mathlib's product formula for restricted partitions, with the geometric series `geo`. -/
lemma hasProd_restricted (p : ℕ → Prop) [DecidablePred p] :
    HasProd (fun i : ℕ => if p (i + 1) then geo (i + 1) else (1 : ℤ⟦X⟧))
      (PowerSeries.mk fun n => (#(Nat.Partition.restricted n p) : ℤ)) := by
  have h := Nat.Partition.hasProd_powerSeriesMk_card_restricted ℤ p
  have e : (fun i : ℕ => if p (i + 1) then geo (i + 1) else (1 : ℤ⟦X⟧))
      = fun i : ℕ => if p (i + 1) then ∑' j : ℕ, (X : ℤ⟦X⟧) ^ ((i + 1) * j) else 1 := by
    funext i
    split_ifs
    · exact ((hasSum_geo (i + 1) (by omega)).tsum_eq).symm
    · rfl
  rw [e]
  exact h

lemma blk14 (N : ℕ) :
    ∏ s ∈ range 5, (if (5 * N + s + 1) % 5 = 1 ∨ (5 * N + s + 1) % 5 = 4 then geo (5 * N + s + 1)
      else (1 : ℤ⟦X⟧)) = geo (5 * N + 1) * geo (5 * N + 4) := by
  simp only [prod_range_succ, prod_range_zero, one_mul]
  have a0 : (5 * N + 0 + 1) % 5 = 1 := by omega
  have a1 : (5 * N + 1 + 1) % 5 = 2 := by omega
  have a2 : (5 * N + 2 + 1) % 5 = 3 := by omega
  have a3 : (5 * N + 3 + 1) % 5 = 4 := by omega
  have a4 : (5 * N + 4 + 1) % 5 = 0 := by omega
  rw [a0, a1, a2, a3, a4]
  simp

lemma blk23 (N : ℕ) :
    ∏ s ∈ range 5, (if (5 * N + s + 1) % 5 = 2 ∨ (5 * N + s + 1) % 5 = 3 then geo (5 * N + s + 1)
      else (1 : ℤ⟦X⟧)) = geo (5 * N + 2) * geo (5 * N + 3) := by
  simp only [prod_range_succ, prod_range_zero, one_mul]
  have a0 : (5 * N + 0 + 1) % 5 = 1 := by omega
  have a1 : (5 * N + 1 + 1) % 5 = 2 := by omega
  have a2 : (5 * N + 2 + 1) % 5 = 3 := by omega
  have a3 : (5 * N + 3 + 1) % 5 = 4 := by omega
  have a4 : (5 * N + 4 + 1) % 5 = 0 := by omega
  rw [a0, a1, a2, a3, a4]
  simp

lemma prod14 (N : ℕ) :
    ∏ i ∈ range (5 * N), (if (i + 1) % 5 = 1 ∨ (i + 1) % 5 = 4 then geo (i + 1) else (1 : ℤ⟦X⟧))
      = rr1Partial N := by
  induction N with
  | zero => simp [rr1Partial]
  | succ N ih =>
    have e : 5 * (N + 1) = 5 * N + 5 := by ring
    rw [e, prod_range_add, ih, blk14 N]
    simp [rr1Partial, prod_range_succ]

lemma prod23 (N : ℕ) :
    ∏ i ∈ range (5 * N), (if (i + 1) % 5 = 2 ∨ (i + 1) % 5 = 3 then geo (i + 1) else (1 : ℤ⟦X⟧))
      = rr2Partial N := by
  induction N with
  | zero => simp [rr2Partial]
  | succ N ih =>
    have e : 5 * (N + 1) = 5 * N + 5 := by ring
    rw [e, prod_range_add, ih, blk23 N]
    simp [rr2Partial, prod_range_succ]

/-- The coefficient of `q^N` in the product `∏ 1/((1-q^{5k+1})(1-q^{5k+4}))` is the number of
partitions of `N` into parts congruent to `1` or `4` modulo `5` (Mathlib's `Nat.Partition`). -/
theorem coeff_RR1prod (N : ℕ) :
    coeff N RR1prod
      = (#(Nat.Partition.restricted N (fun m => m % 5 = 1 ∨ m % 5 = 4)) : ℤ) := by
  have h := (hasProd_restricted (fun m => m % 5 = 1 ∨ m % 5 = 4)).tendsto_prod_nat
  have h5 := h.comp (Filter.tendsto_atTop_atTop.mpr fun b => ⟨b, fun a ha => by omega⟩ :
    Filter.Tendsto (fun N : ℕ => 5 * N) Filter.atTop Filter.atTop)
  have h6 : Filter.Tendsto rr1Partial Filter.atTop
      (nhds (PowerSeries.mk fun n => (#(Nat.Partition.restricted n
        (fun m => m % 5 = 1 ∨ m % 5 = 4)) : ℤ))) := by
    refine h5.congr fun N => ?_
    simp only [Function.comp]
    exact prod14 N
  have := tendsto_nhds_unique tendsto_rr1Partial h6
  rw [this, coeff_mk]

theorem coeff_RR2prod (N : ℕ) :
    coeff N RR2prod
      = (#(Nat.Partition.restricted N (fun m => m % 5 = 2 ∨ m % 5 = 3)) : ℤ) := by
  have h := (hasProd_restricted (fun m => m % 5 = 2 ∨ m % 5 = 3)).tendsto_prod_nat
  have h5 := h.comp (Filter.tendsto_atTop_atTop.mpr fun b => ⟨b, fun a ha => by omega⟩ :
    Filter.Tendsto (fun N : ℕ => 5 * N) Filter.atTop Filter.atTop)
  have h6 : Filter.Tendsto rr2Partial Filter.atTop
      (nhds (PowerSeries.mk fun n => (#(Nat.Partition.restricted n
        (fun m => m % 5 = 2 ∨ m % 5 = 3)) : ℤ))) := by
    refine h5.congr fun N => ?_
    simp only [Function.comp]
    exact prod23 N
  have := tendsto_nhds_unique tendsto_rr2Partial h6
  rw [this, coeff_mk]

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part17

section Part18
open Finset PowerSeries

open scoped PowerSeries.WithPiTopology

namespace DualScale.Elenchus.LostNotebook.RogersRamanujan

lemma prod_le (k N : ℕ) (hN : k ≤ N) :
    ∏ i ∈ range N, (if i + 1 ≤ k then geo (i + 1) else (1 : ℤ⟦X⟧)) = qInvPoch k := by
  induction N, hN using Nat.le_induction with
  | base =>
    unfold qInvPoch
    exact prod_congr rfl fun i hi => by
      have := mem_range.mp hi
      simp [show i + 1 ≤ k by omega]
  | succ N hN ih =>
    rw [prod_range_succ, ih]
    simp [show ¬ (N + 1 ≤ k) by omega]

/-- The coefficient of `q^m` in `1/((1-q)...(1-q^k))` is the number of partitions of `m` into
parts of size at most `k`. -/
theorem coeff_qInvPoch (k m : ℕ) :
    coeff m (qInvPoch k) = (#(Nat.Partition.restricted m (fun j => j ≤ k)) : ℤ) := by
  have h := (hasProd_restricted (fun j => j ≤ k)).tendsto_prod_nat
  have h2 : Filter.Tendsto (fun _ : ℕ => qInvPoch k) Filter.atTop
      (nhds (PowerSeries.mk fun n => (#(Nat.Partition.restricted n (fun j => j ≤ k)) : ℤ))) := by
    refine h.congr' ?_
    filter_upwards [Filter.eventually_ge_atTop k] with N hN
    exact prod_le k N hN
  have := tendsto_nhds_unique tendsto_const_nhds h2
  rw [this, coeff_mk]

lemma coeff_Sinf (a N : ℕ) :
    coeff N (Sinf a) = ∑ k ∈ range (N + 1),
      if k * k + a * k ≤ N then coeff (N - (k * k + a * k)) (qInvPoch k) else 0 := by
  rw [← (SL_cong a N (N + 1) le_rfl).coeff_eq N (by omega)]
  unfold SL
  rw [map_sum]
  refine sum_congr rfl fun k _ => ?_
  rw [coeff_X_pow_mul', qInvPoch_eq]

/-- **Partition form of RR1 (Mathlib `Nat.Partition`).** The number of partitions of `N` into
parts congruent to `1` or `4` modulo `5` equals `∑_{k, k² ≤ N}` (number of partitions of
`N - k²` into parts of size at most `k`). The classical bijection between the latter and the
partitions of `N` into parts differing by at least 2 (Durfee-type "gap" encoding, `k` = number of
parts) is NOT formalised here. -/
theorem card_mod5_eq_sum_card_le (N : ℕ) :
    #(Nat.Partition.restricted N (fun m => m % 5 = 1 ∨ m % 5 = 4))
      = ∑ k ∈ range (N + 1),
          if k * k ≤ N then #(Nat.Partition.restricted (N - k * k) (fun j => j ≤ k)) else 0 := by
  have h := (coeff_RR1prod N).symm
  rw [← Sinf0_eq_RR1prod, coeff_Sinf] at h
  apply Nat.cast_injective (R := ℤ)
  rw [h]
  push_cast
  refine sum_congr rfl fun k _ => ?_
  simp only [zero_mul, add_zero]
  split_ifs
  · rw [coeff_qInvPoch]
  · rfl

/-- **Partition form of RR2 (Mathlib `Nat.Partition`).** The number of partitions of `N` into
parts congruent to `2` or `3` modulo `5` equals `∑_{k, k²+k ≤ N}` (number of partitions of
`N - k² - k` into parts of size at most `k`). -/
theorem card_mod5_eq_sum_card_le_two (N : ℕ) :
    #(Nat.Partition.restricted N (fun m => m % 5 = 2 ∨ m % 5 = 3))
      = ∑ k ∈ range (N + 1),
          if k * k + k ≤ N then #(Nat.Partition.restricted (N - (k * k + k)) (fun j => j ≤ k))
          else 0 := by
  have h := (coeff_RR2prod N).symm
  rw [← Sinf1_eq_RR2prod, coeff_Sinf] at h
  apply Nat.cast_injective (R := ℤ)
  rw [h]
  push_cast
  refine sum_congr rfl fun k _ => ?_
  simp only [one_mul]
  split_ifs
  · rw [coeff_qInvPoch]
  · rfl

end DualScale.Elenchus.LostNotebook.RogersRamanujan

end Part18
