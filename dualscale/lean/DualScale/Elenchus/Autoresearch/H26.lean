import Mathlib

/-!
# H26 (deep test): the signed Rogers-Ramanujan sum is not a product with bounded exponents

Source: docs/elenchus/autoresearch/hypotheses/H26.md, deep/H26.md.

Let `S(q) = sum_{k>=0} (-1)^k q^(k^2) / (q;q)_k` (this is OEIS A039924, a known function; the
sign-changed form is in Fine's book, eq. (26.11)).

## Mathematical argument (hand proof, the Lean file proves its two analytic cores)
Suppose `S(q) = prod_{n>=1} (1-q^n)^(-c_n)` as formal power series with integer `c_n`, bounded
(in particular eventually periodic). A bounded exponent sequence makes the product converge to
a strictly positive number for every real `q` in `(0,1)`. But `S(3/5) < 0`. So the analytic
equality at `q = 3/5` fails.

## What is proved here (no unfinished proofs, no added axiom beyond propext, Classical.choice, Quot.sound)
* `limit_neg`: if the partial sums of `sum (-1)^k t_k`, `t_k = (3/5)^(k^2) / prod_{i<=k}(1-(3/5)^i)`,
  converge to `l`, then `l < 0` (an exact alternating-series bound: l <= 1 - t1 + t2 - t3 + t4 < 0).
* `tprod_pos_of_bounded`: for `|c_n| <= C`, `prod' n, (1-(3/5)^(n+1))^(-c_n)` is `> 0`
  (via `Real.rexp_tsum_eq_tprod` and a summability bound on the logs).
* `no_bounded_product`: for bounded `c`, the analytic identity "partial sums of S(3/5) converge to
  `prod' n, (1-(3/5)^(n+1))^(-c n)`" is impossible. This is stated with that identity as an explicit
  hypothesis `h` (it is used: it is the whole content), see below.
* `no_periodic_product`: same for eventually periodic `c` (they are bounded).

## What is NOT proved
* The passage from the formal power-series identity `S = prod (1-q^n)^(-c_n)` to the analytic
  identity at `q = 3/5` (hypothesis `h`). It is standard (bounded exponents give an analytic product on
  |q|<1 with the same Taylor series, and `S` is analytic there) but is not formalised here, so the
  Lean theorem is conditional on `h`, not on the formal statement itself.
* The sign-twisted sum S1 (`q^(k^2+k)`): the analogous certificate `S1(4/5) < 0` is checked in Python
  only (experiments/round2/h26_r2_deep.py), not in Lean.
* Anything about unbounded exponents: the true exponents of S grow like (1/0.5761..)^n, so this
  argument does not rule out products with geometrically growing exponents (those are not
  "infinite products" in the sense of the statement; they are the Euler transform, which always exists).
-/

namespace DualScale.Elenchus.Autoresearch.H26

open Finset Filter Topology

/-- `t k = q^(k^2) / (q;q)_k` at `q = 3/5`. -/
noncomputable def t (k : ℕ) : ℝ :=
  (3 / 5 : ℝ) ^ (k * k) / ∏ i ∈ range k, (1 - (3 / 5 : ℝ) ^ (i + 1))

lemma den_pos (k : ℕ) : 0 < ∏ i ∈ range k, (1 - (3 / 5 : ℝ) ^ (i + 1)) := by
  apply Finset.prod_pos
  intro i _
  have : (3 / 5 : ℝ) ^ (i + 1) ≤ 3 / 5 := by
    calc (3 / 5 : ℝ) ^ (i + 1) ≤ (3 / 5) ^ 1 :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      _ = 3 / 5 := by norm_num
  linarith

lemma t_pos (k : ℕ) : 0 < t k := by
  unfold t; exact div_pos (pow_pos (by norm_num) _) (den_pos k)

lemma t_succ (k : ℕ) :
    t (k + 1) = t k * ((3 / 5 : ℝ) ^ (2 * k + 1) / (1 - (3 / 5 : ℝ) ^ (k + 1))) := by
  have hd := den_pos k
  have hf : 0 < 1 - (3 / 5 : ℝ) ^ (k + 1) := by
    have : (3 / 5 : ℝ) ^ (k + 1) ≤ 3 / 5 := by
      calc (3 / 5 : ℝ) ^ (k + 1) ≤ (3 / 5) ^ 1 :=
            pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
        _ = 3 / 5 := by norm_num
    linarith
  unfold t
  rw [Finset.prod_range_succ, show (k + 1) * (k + 1) = k * k + (2 * k + 1) by ring, pow_add]
  field_simp

lemma ratio_le_half (k : ℕ) (hk : 1 ≤ k) :
    (3 / 5 : ℝ) ^ (2 * k + 1) / (1 - (3 / 5 : ℝ) ^ (k + 1)) ≤ 1 / 2 := by
  have hx0 : 0 < (3 / 5 : ℝ) ^ k := pow_pos (by norm_num) _
  have hx : (3 / 5 : ℝ) ^ k ≤ 3 / 5 := by
    calc (3 / 5 : ℝ) ^ k ≤ (3 / 5) ^ 1 := pow_le_pow_of_le_one (by norm_num) (by norm_num) hk
      _ = 3 / 5 := by norm_num
  have e1 : (3 / 5 : ℝ) ^ (2 * k + 1) = 3 / 5 * ((3 / 5 : ℝ) ^ k) ^ 2 := by
    rw [pow_succ, pow_mul']; ring
  have e2 : (3 / 5 : ℝ) ^ (k + 1) = (3 / 5 : ℝ) ^ k * (3 / 5) := by rw [pow_succ]
  rw [e1, e2]
  have hpos : 0 < 1 - (3 / 5 : ℝ) ^ k * (3 / 5) := by nlinarith
  rw [div_le_iff₀ hpos]
  nlinarith

lemma t_anti : Antitone (fun i : ℕ => t (i + 3)) := by
  apply antitone_nat_of_succ_le
  intro i
  show t (i + 3 + 1) ≤ t (i + 3)
  rw [t_succ]
  have h := ratio_le_half (i + 3) (by omega)
  have := t_pos (i + 3)
  nlinarith

lemma t_tendsto : Tendsto (fun i : ℕ => t (i + 3)) atTop (𝓝 0) := by
  have hb : ∀ i : ℕ, t (i + 3) ≤ t 3 * (1 / 2) ^ i := by
    intro i
    induction i with
    | zero => simp
    | succ n ih =>
      have h1 : t (n + 1 + 3) = t (n + 3 + 1) := rfl
      rw [h1, t_succ]
      have h := ratio_le_half (n + 3) (by omega)
      have hp := t_pos (n + 3)
      calc t (n + 3) * ((3 / 5 : ℝ) ^ (2 * (n + 3) + 1) / (1 - (3 / 5 : ℝ) ^ (n + 3 + 1)))
          ≤ t (n + 3) * (1 / 2) := by gcongr
        _ ≤ t 3 * (1 / 2) ^ n * (1 / 2) := by gcongr
        _ = t 3 * (1 / 2) ^ (n + 1) := by ring
  have hg : Tendsto (fun i : ℕ => t 3 * (1 / 2 : ℝ) ^ i) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0 : ℝ) ≤ 1 / 2)
      (by norm_num)).const_mul (t 3)
  exact squeeze_zero (fun i => (t_pos _).le) hb hg

/-- The partial sums of the signed series. -/
noncomputable def s (n : ℕ) : ℝ := ∑ i ∈ range n, (-1) ^ i * t i

lemma t_vals : t 1 = 3 / 2 ∧ t 2 = 81 / 160 := by
  constructor <;> (simp [t, Finset.prod_range_succ]; norm_num)

lemma bound_val : 1 - t 1 + t 2 - t 3 + t 4 < 0 := by
  have h3 : t 3 = (3 / 5 : ℝ) ^ 9 / ((1 - 3 / 5) * (1 - (3 / 5) ^ 2) * (1 - (3 / 5) ^ 3)) := by
    simp [t, Finset.prod_range_succ]
  have h4 : t 4 = (3 / 5 : ℝ) ^ 16 /
      ((1 - 3 / 5) * (1 - (3 / 5) ^ 2) * (1 - (3 / 5) ^ 3) * (1 - (3 / 5) ^ 4)) := by
    simp [t, Finset.prod_range_succ]
  rw [t_vals.1, t_vals.2, h3, h4]
  norm_num

/-- Core analytic fact: any limit of the partial sums of `S(3/5)` is negative. -/
theorem limit_neg (l : ℝ) (h : Tendsto s atTop (𝓝 l)) : l < 0 := by
  obtain ⟨L, hL⟩ := t_anti.tendsto_alternating_series_of_tendsto_zero t_tendsto
  have hs : ∀ n, s (n + 3) = s 3 - ∑ i ∈ range n, (-1) ^ i * t (i + 3) := by
    intro n
    unfold s
    rw [add_comm n 3, Finset.sum_range_add, sub_eq_add_neg, ← Finset.sum_neg_distrib]
    congr 1
    apply Finset.sum_congr rfl
    intro i _
    rw [pow_add, add_comm 3 i]
    have : ((-1 : ℝ) ^ 3) = -1 := by norm_num
    rw [this]; ring
  have hlim : Tendsto (fun n => s (n + 3)) atTop (𝓝 (s 3 - L)) :=
    (tendsto_const_nhds.sub hL).congr (fun n => (hs n).symm)
  have hl : l = s 3 - L := tendsto_nhds_unique (h.comp (tendsto_add_atTop_nat 3)) hlim
  have hLb := t_anti.alternating_series_le_tendsto hL 1
  have t0 : t 0 = 1 := by simp [t]
  have s3 : s 3 = 1 - t 1 + t 2 := by
    simp only [s, Finset.sum_range_succ, Finset.sum_range_zero]
    rw [t0]; norm_num; ring
  have h0 : t 3 - t 4 ≤ L := by
    simp only [show 2 * 1 = 2 from rfl, Finset.sum_range_succ, Finset.sum_range_zero] at hLb
    norm_num at hLb
    linarith
  have := bound_val
  rw [hl, s3]
  linarith

/-- the factor `1 - (3/5)^(n+1)` lies in `[2/5, 1)`. -/
lemma fac_bounds (n : ℕ) : 2 / 5 ≤ 1 - (3 / 5 : ℝ) ^ (n + 1) ∧ 1 - (3 / 5 : ℝ) ^ (n + 1) < 1 := by
  have h1 : (3 / 5 : ℝ) ^ (n + 1) ≤ 3 / 5 := by
    calc (3 / 5 : ℝ) ^ (n + 1) ≤ (3 / 5) ^ 1 :=
          pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega)
      _ = 3 / 5 := by norm_num
  have h2 : 0 < (3 / 5 : ℝ) ^ (n + 1) := pow_pos (by norm_num) _
  constructor <;> linarith

lemma abs_log_fac_le (n : ℕ) :
    |Real.log (1 - (3 / 5 : ℝ) ^ (n + 1))| ≤ 5 / 2 * (3 / 5 : ℝ) ^ (n + 1) := by
  obtain ⟨hlo, hhi⟩ := fac_bounds n
  have hx : 0 < (3 / 5 : ℝ) ^ (n + 1) := pow_pos (by norm_num) _
  set x := (3 / 5 : ℝ) ^ (n + 1) with hxdef
  have hy : 0 < 1 - x := by linarith
  have hle : Real.log (1 - x) ≤ 0 := Real.log_nonpos hy.le hhi.le
  have hge := Real.one_sub_inv_le_log_of_pos hy
  rw [abs_of_nonpos hle]
  have : (1 - x)⁻¹ - 1 ≤ 5 / 2 * x := by
    rw [inv_eq_one_div, sub_le_iff_le_add, div_le_iff₀ hy]
    nlinarith
  linarith

/-- A bounded integer exponent sequence gives a strictly positive product at `q = 3/5`. -/
theorem tprod_pos_of_bounded (c : ℕ → ℤ) (C : ℝ) (hc : ∀ n, |(c n : ℝ)| ≤ C) :
    0 < ∏' n : ℕ, (1 - (3 / 5 : ℝ) ^ (n + 1)) ^ (-(c n)) := by
  set g : ℕ → ℝ := fun n => (1 - (3 / 5 : ℝ) ^ (n + 1)) ^ (-(c n)) with hg
  have hpos : ∀ n, 0 < g n := fun n => by
    have := (fac_bounds n).1
    exact zpow_pos (by linarith) _
  have hsum : Summable fun n => Real.log (g n) := by
    have hgeo : Summable fun n : ℕ => C * (5 / 2) * (3 / 5 : ℝ) ^ (n + 1) := by
      have := (summable_geometric_of_lt_one (by norm_num : (0 : ℝ) ≤ 3 / 5) (by norm_num)).mul_left
        (C * (5 / 2) * (3 / 5))
      refine this.congr (fun n => ?_)
      rw [pow_succ]; ring
    refine Summable.of_norm_bounded hgeo (fun n => ?_)
    have hl : Real.log (g n) = (-(c n : ℝ)) * Real.log (1 - (3 / 5 : ℝ) ^ (n + 1)) := by
      simp only [hg]
      rw [Real.log_zpow]; push_cast; ring
    rw [hl, Real.norm_eq_abs, abs_mul, abs_neg]
    have h1 := hc n
    have h2 := abs_log_fac_le n
    have h3 : 0 ≤ |(c n : ℝ)| := abs_nonneg _
    have hC0 : 0 ≤ C := le_trans h3 h1
    calc |(c n : ℝ)| * |Real.log (1 - (3 / 5 : ℝ) ^ (n + 1))|
        ≤ C * (5 / 2 * (3 / 5 : ℝ) ^ (n + 1)) := by gcongr
      _ = C * (5 / 2) * (3 / 5 : ℝ) ^ (n + 1) := by ring
  rw [← Real.rexp_tsum_eq_tprod hpos hsum]
  exact Real.exp_pos _

/-- If the partial sums of `S(3/5)` converged to `prod' (1-(3/5)^n)^(-c_n)` with bounded integer
exponents, we would get a contradiction. The hypothesis `h` is the analytic form of the formal
identity (see the module docstring); it is genuinely used. -/
theorem no_bounded_product (c : ℕ → ℤ) (C : ℝ) (hc : ∀ n, |(c n : ℝ)| ≤ C)
    (h : Tendsto s atTop (𝓝 (∏' n : ℕ, (1 - (3 / 5 : ℝ) ^ (n + 1)) ^ (-(c n))))) : False := by
  have h1 := limit_neg _ h
  have h2 := tprod_pos_of_bounded c C hc
  linarith

/-- Eventually periodic integer sequences are bounded. -/
lemma bounded_of_eventually_periodic (c : ℕ → ℤ) (N p : ℕ) (hp : 0 < p)
    (hper : ∀ n, N ≤ n → c (n + p) = c n) : ∃ C : ℝ, ∀ n, |(c n : ℝ)| ≤ C := by
  have key : ∀ n, ∃ m, m < N + p ∧ c n = c m := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      by_cases hn : n < N + p
      · exact ⟨n, hn, rfl⟩
      · have hn' : N ≤ n - p := by omega
        obtain ⟨m, hm, hcm⟩ := ih (n - p) (by omega)
        refine ⟨m, hm, ?_⟩
        have := hper (n - p) hn'
        rw [show n - p + p = n by omega] at this
        rw [this, hcm]
  refine ⟨∑ m ∈ range (N + p), |(c m : ℝ)|, fun n => ?_⟩
  obtain ⟨m, hm, hcm⟩ := key n
  rw [hcm]
  exact Finset.single_le_sum (f := fun m => |(c m : ℝ)|) (fun i _ => abs_nonneg _)
    (Finset.mem_range.mpr hm)

theorem no_periodic_product (c : ℕ → ℤ) (N p : ℕ) (hp : 0 < p)
    (hper : ∀ n, N ≤ n → c (n + p) = c n)
    (h : Tendsto s atTop (𝓝 (∏' n : ℕ, (1 - (3 / 5 : ℝ) ^ (n + 1)) ^ (-(c n))))) : False := by
  obtain ⟨C, hC⟩ := bounded_of_eventually_periodic c N p hp hper
  exact no_bounded_product c C hC h

end DualScale.Elenchus.Autoresearch.H26
