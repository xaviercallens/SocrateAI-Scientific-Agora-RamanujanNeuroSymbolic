import Mathlib.Tactic
import Mathlib.RingTheory.PowerSeries.Inverse
import Mathlib.NumberTheory.ArithmeticFunction.Misc

/-!
# H17 (known in substance): sign pattern and growth of the coefficients of `1/E_k`

Statement tested (`docs/elenchus/autoresearch/hypotheses/H17.md`): write `1/E_k = ∑ c_k(n) q^n`
with `E_k = 1 + C_k ∑ σ_{k-1}(n) q^n`, `k ∈ {4,6,8,10,14}`, `C_k = 240, -504, 480, -264, -24`.
For `1 ≤ n < 700`: `c_k(n)` has sign `(-1)^n` for `k = 4, 8` and sign `+` for `k = 6, 10, 14`; and the
ratio `c_k(n+1)/c_k(n)` lies within relative `10^-9` of `-exp(π√3)` (`k = 4`) or `exp(2π)`
(`k = 6, 10, 14`) for `30 ≤ n < 699`.  A proposed "generalisation" (E_12 has a periodic sign pattern)
was refuted by the experiment at `n = 164`.
Literature: Ramanujan (Lost Notebook pp. 97-104), Hardy-Ramanujan, Berndt-Bialek-Yee, Heim-Neuhauser.
Formalisation of a known phenomenon, not a discovery.

The series is the genuine inverse in `ℚ⟦X⟧` (Mathlib `PowerSeries.inv`).  The coefficients are
computed by exact integer recursion (`Ls`, untrusted) and then CERTIFIED by the kernel: the
convolution identity `∑_j e_j L_{n-j} = [n = 0]` is checked for all `n ≤ N`, and a general lemma
(`coeff_inv_of_conv`) turns this into `coeff n E⁻¹ = L_n`.

## Tiers (range `N = 200` instead of the experiment's 700, for kernel time)

* `coeff_inv_of_conv` `[GENERAL]`: uniqueness of the inverse series coefficients (any series with
  constant term `1`).
* `sig_eq_sigma` `[GENERAL]`: the divisor-power sum used equals Mathlib's `ArithmeticFunction.sigma`.
* `H17_k4_signs`, `H17_k8_signs` `[FINITE]`, `1 ≤ n ≤ 200`: `(-1)^n c_k(n) > 0`.
* `H17_k6_signs`, `H17_k10_signs`, `H17_k14_signs` `[FINITE]`, `1 ≤ n ≤ 200`: `c_k(n) > 0`.
* `H17_k4_ratio`, `H17_k6_ratio`, `H17_k10_ratio`, `H17_k14_ratio` `[FINITE]`, `30 ≤ n < 200`:
  `|c(n+1)/c(n) - R| ≤ 10^-9 |R|` for the RATIONAL literal `R` (25 significant digits of
  `-exp(π√3)` resp. `exp(2π)`, computed with mpmath).  That the literals approximate those
  transcendental numbers is NOT proved here.
* `H17_k12_control` `[FINITE]`: for `E_12 = 1 + (65520/691) ∑ σ_11(n) q^n` the sign of `c_12(n)` follows
  `(-,-,+,+)` (period 4) for `1 ≤ n ≤ 163` and then FAILS: `c_12(164) < 0` while the pattern predicts `+`.
  This formalises the refutation of the experiment's finite "generalisation".  The scaling
  `E_12(691 q)` (integer coefficients) is used; `rescale` preserves signs of `c_n`.

## Not proved (`[NOT FORMALISED]`)

* The all-`n` sign statements and the asymptotic ratio `→ exp(2π)` (circle method with error terms; the
  proofs in the literature need modular forms and Rademacher-type estimates, far beyond Mathlib).
* Range `200 < n < 700` of the experiment; the identification of `R` with `exp(2π)`, `-exp(π√3)`.
* Any statement for general even `k`.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H17

open PowerSeries Finset

/-- `σ_m(n) = ∑_{d ∣ n} d^m`. -/
def sig (m n : ℕ) : ℕ := ∑ d ∈ n.divisors, d ^ m

theorem sig_eq_sigma (m n : ℕ) : sig m n = ArithmeticFunction.sigma m n := by
  simp [sig, ArithmeticFunction.sigma_apply]

/-- Integer coefficients of `E_k` (constant term `1`). -/
def eZ (k : ℕ) (c : ℤ) (j : ℕ) : ℤ := if j = 0 then 1 else c * (sig (k - 1) j : ℤ)

/-- The power series with integer coefficients `e j`, over `ℚ`. -/
noncomputable def Ek (e : ℕ → ℤ) : ℚ⟦X⟧ := PowerSeries.mk fun j => (e j : ℚ)

/-- Reverse-order accumulation `[c_n, …, c_0]` of the inverse series (computation only). -/
def invAcc (e : ℕ → ℤ) (N : ℕ) : ℕ → List ℤ
  | 0 => [1]
  | n + 1 => (-(List.zipWith (· * ·) ((List.range N).map fun i => e (i + 1)) (invAcc e N n)).sum)
      :: invAcc e N n

/-- The list `[c_0, …, c_N]` (untrusted computation; certified by `convCheck`). -/
def Ls (e : ℕ → ℤ) (N : ℕ) : List ℤ := (invAcc e N N).reverse

def convZ (e : ℕ → ℤ) (L : List ℤ) (n : ℕ) : ℤ :=
  ∑ j ∈ range (n + 1), e j * L.getD (n - j) 0

def convCheck (e : ℕ → ℤ) (N : ℕ) : Bool :=
  (List.range (N + 1)).all fun n =>
    decide (convZ e (Ls e N) n = if n = 0 then 1 else 0)

/-- General lemma: coefficients of the inverse are determined by the convolution identity. -/
theorem coeff_inv_of_conv (E : ℚ⟦X⟧) (hE : constantCoeff E = 1) (c : ℕ → ℚ) (N : ℕ)
    (h : ∀ n ≤ N, ∑ j ∈ range (n + 1), coeff j E * c (n - j) = if n = 0 then 1 else 0) :
    ∀ n ≤ N, coeff n E⁻¹ = c n := by
  have hne : constantCoeff E ≠ 0 := by rw [hE]; exact one_ne_zero
  have hmul : E * E⁻¹ = 1 := PowerSeries.mul_inv_cancel E hne
  have h1 : ∀ n, ∑ j ∈ range (n + 1), coeff j E * coeff (n - j) E⁻¹ = if n = 0 then 1 else 0 := by
    intro n
    have := congrArg (coeff n) hmul
    rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk, coeff_one] at this
    simpa using this
  have hc0 : coeff 0 E = 1 := by rw [← hE]; rfl
  intro n
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    intro hn
    have key : ∑ j ∈ range (n + 1), coeff j E * (coeff (n - j) E⁻¹ - c (n - j)) = 0 := by
      simp only [mul_sub, Finset.sum_sub_distrib]
      rw [h1 n, h n hn]; simp
    rw [Finset.sum_eq_single 0] at key
    · simp only [Nat.sub_zero, hc0, one_mul] at key
      linarith
    · intro j hj hj0
      have hjn : n - j < n := by
        have := Finset.mem_range.mp hj
        omega
      rw [ih (n - j) hjn (by omega)]; simp
    · intro h0; exact absurd (Finset.mem_range.mpr (by omega)) h0

theorem coeff_inv_Ls (e : ℕ → ℤ) (he : e 0 = 1) (N : ℕ) (hv : convCheck e N = true) :
    ∀ n ≤ N, coeff n (Ek e)⁻¹ = (((Ls e N).getD n 0 : ℤ) : ℚ) := by
  apply coeff_inv_of_conv (Ek e) (by simp [Ek, he]) (fun n => (((Ls e N).getD n 0 : ℤ) : ℚ)) N
  intro n hn
  unfold convCheck at hv
  rw [List.all_eq_true] at hv
  have := hv n (List.mem_range.mpr (by omega))
  simp only [decide_eq_true_eq] at this
  have hq := congrArg (fun z : ℤ => (z : ℚ)) this
  simp only [convZ] at hq
  push_cast at hq
  simpa [Ek, coeff_mk] using hq

/-! ### Concrete checks, `N = 200` -/

def N17 : ℕ := 200

theorem check4 : convCheck (eZ 4 240) N17 = true := by decide +kernel
theorem check6 : convCheck (eZ 6 (-504)) N17 = true := by decide +kernel
theorem check8 : convCheck (eZ 8 480) N17 = true := by decide +kernel
theorem check10 : convCheck (eZ 10 (-264)) N17 = true := by decide +kernel
theorem check14 : convCheck (eZ 14 (-24)) N17 = true := by decide +kernel

def signOK (s : Bool) (L : List ℤ) (N : ℕ) : Bool :=
  (List.range N).all fun i =>
    let n := i + 1
    if s && n % 2 = 1 then decide (L.getD n 0 < 0) else decide (0 < L.getD n 0)

theorem sign4 : signOK true (Ls (eZ 4 240) N17) N17 = true := by decide +kernel
theorem sign6 : signOK false (Ls (eZ 6 (-504)) N17) N17 = true := by decide +kernel
theorem sign8 : signOK true (Ls (eZ 8 480) N17) N17 = true := by decide +kernel
theorem sign10 : signOK false (Ls (eZ 10 (-264)) N17) N17 = true := by decide +kernel
theorem sign14 : signOK false (Ls (eZ 14 (-24)) N17) N17 = true := by decide +kernel

private lemma signOK_spec (s : Bool) (L : List ℤ) (N : ℕ) (h : signOK s L N = true) (n : ℕ)
    (h1 : 1 ≤ n) (h2 : n ≤ N) :
    (s = true ∧ n % 2 = 1 → L.getD n 0 < 0) ∧ (¬ (s = true ∧ n % 2 = 1) → 0 < L.getD n 0) := by
  unfold signOK at h
  rw [List.all_eq_true] at h
  have := h (n - 1) (List.mem_range.mpr (by omega))
  have e : n - 1 + 1 = n := by omega
  simp only [e] at this
  constructor
  · intro ⟨hs, ho⟩
    simpa [hs, ho] using this
  · intro hn
    by_cases hs : s = true
    · have : n % 2 ≠ 1 := fun ho => hn ⟨hs, ho⟩
      simpa [hs, this] using ‹_›
    · simp only [Bool.not_eq_true] at hs
      simpa [hs] using this

/-- Sign of `(-1)^n c_n` / `c_n`: `k = 4`, `1 ≤ n ≤ 200`. -/
theorem H17_k4_signs (n : ℕ) (h1 : 1 ≤ n) (h2 : n ≤ 200) :
    (n % 2 = 1 → coeff n (Ek (eZ 4 240))⁻¹ < 0) ∧ (n % 2 = 0 → 0 < coeff n (Ek (eZ 4 240))⁻¹) := by
  rw [coeff_inv_Ls (eZ 4 240) N17 check4 n h2]
  have := signOK_spec _ _ _ sign4 n h1 h2
  refine ⟨fun ho => ?_, fun he => ?_⟩
  · exact_mod_cast this.1 ⟨rfl, ho⟩
  · exact_mod_cast this.2 (by omega)

theorem H17_k8_signs (n : ℕ) (h1 : 1 ≤ n) (h2 : n ≤ 200) :
    (n % 2 = 1 → coeff n (Ek (eZ 8 480))⁻¹ < 0) ∧ (n % 2 = 0 → 0 < coeff n (Ek (eZ 8 480))⁻¹) := by
  rw [coeff_inv_Ls (eZ 8 480) N17 check8 n h2]
  have := signOK_spec _ _ _ sign8 n h1 h2
  refine ⟨fun ho => ?_, fun he => ?_⟩
  · exact_mod_cast this.1 ⟨rfl, ho⟩
  · exact_mod_cast this.2 (by omega)

theorem H17_k6_signs (n : ℕ) (h1 : 1 ≤ n) (h2 : n ≤ 200) : 0 < coeff n (Ek (eZ 6 (-504)))⁻¹ := by
  rw [coeff_inv_Ls (eZ 6 (-504)) N17 check6 n h2]
  have := (signOK_spec _ _ _ sign6 n h1 h2).2 (by simp)
  exact_mod_cast this

theorem H17_k10_signs (n : ℕ) (h1 : 1 ≤ n) (h2 : n ≤ 200) : 0 < coeff n (Ek (eZ 10 (-264)))⁻¹ := by
  rw [coeff_inv_Ls (eZ 10 (-264)) N17 check10 n h2]
  have := (signOK_spec _ _ _ sign10 n h1 h2).2 (by simp)
  exact_mod_cast this

theorem H17_k14_signs (n : ℕ) (h1 : 1 ≤ n) (h2 : n ≤ 200) : 0 < coeff n (Ek (eZ 14 (-24)))⁻¹ := by
  rw [coeff_inv_Ls (eZ 14 (-24)) N17 check14 n h2]
  have := (signOK_spec _ _ _ sign14 n h1 h2).2 (by simp)
  exact_mod_cast this

/-! ### Ratio enclosures against rational literals -/

/-- `exp(2π)` to 24 digits (mpmath): `535.4916555247647365030493`; we use 21 decimals. -/
def Rpos : ℚ := 535491655524764736503049 / 10 ^ 21
/-- `-exp(π√3)` to 25 digits (mpmath): `-230.7645883191458792400752`; we use 22 decimals. -/
def Rneg : ℚ := -(2307645883191458792400752 / 10 ^ 22)

def ratioOK (R : ℚ) (L : List ℤ) (lo hi : ℕ) : Bool :=
  (List.range (hi - lo)).all fun i =>
    let n := lo + i
    decide (|((L.getD (n + 1) 0 : ℤ) : ℚ) / ((L.getD n 0 : ℤ) : ℚ) - R| ≤ |R| / 10 ^ 9)

theorem ratio4 : ratioOK Rneg (Ls (eZ 4 240) N17) 30 199 = true := by decide +kernel
theorem ratio6 : ratioOK Rpos (Ls (eZ 6 (-504)) N17) 30 199 = true := by decide +kernel
theorem ratio10 : ratioOK Rpos (Ls (eZ 10 (-264)) N17) 30 199 = true := by decide +kernel
theorem ratio14 : ratioOK Rpos (Ls (eZ 14 (-24)) N17) 30 199 = true := by decide +kernel

private lemma ratioOK_spec (R : ℚ) (L : List ℤ) (lo hi : ℕ) (h : ratioOK R L lo hi = true) (n : ℕ)
    (h1 : lo ≤ n) (h2 : n < hi) :
    |((L.getD (n + 1) 0 : ℤ) : ℚ) / ((L.getD n 0 : ℤ) : ℚ) - R| ≤ |R| / 10 ^ 9 := by
  unfold ratioOK at h
  rw [List.all_eq_true] at h
  have := h (n - lo) (List.mem_range.mpr (by omega))
  have e : lo + (n - lo) = n := by omega
  simpa [e] using this

/-- `k = 4`, `30 ≤ n < 199`: `c(n+1)/c(n)` is within relative `10^-9` of the rational `Rneg ≈ -exp(π√3)`. -/
theorem H17_k4_ratio (n : ℕ) (h1 : 30 ≤ n) (h2 : n < 199) :
    |coeff (n + 1) (Ek (eZ 4 240))⁻¹ / coeff n (Ek (eZ 4 240))⁻¹ - Rneg| ≤ |Rneg| / 10 ^ 9 := by
  rw [coeff_inv_Ls (eZ 4 240) N17 check4 n (by unfold N17; omega),
    coeff_inv_Ls (eZ 4 240) N17 check4 (n + 1) (by unfold N17; omega)]
  exact ratioOK_spec _ _ _ _ ratio4 n h1 h2

theorem H17_k6_ratio (n : ℕ) (h1 : 30 ≤ n) (h2 : n < 199) :
    |coeff (n + 1) (Ek (eZ 6 (-504)))⁻¹ / coeff n (Ek (eZ 6 (-504)))⁻¹ - Rpos| ≤ |Rpos| / 10 ^ 9 := by
  rw [coeff_inv_Ls (eZ 6 (-504)) N17 check6 n (by unfold N17; omega),
    coeff_inv_Ls (eZ 6 (-504)) N17 check6 (n + 1) (by unfold N17; omega)]
  exact ratioOK_spec _ _ _ _ ratio6 n h1 h2

theorem H17_k10_ratio (n : ℕ) (h1 : 30 ≤ n) (h2 : n < 199) :
    |coeff (n + 1) (Ek (eZ 10 (-264)))⁻¹ / coeff n (Ek (eZ 10 (-264)))⁻¹ - Rpos| ≤ |Rpos| / 10 ^ 9 := by
  rw [coeff_inv_Ls (eZ 10 (-264)) N17 check10 n (by unfold N17; omega),
    coeff_inv_Ls (eZ 10 (-264)) N17 check10 (n + 1) (by unfold N17; omega)]
  exact ratioOK_spec _ _ _ _ ratio10 n h1 h2

theorem H17_k14_ratio (n : ℕ) (h1 : 30 ≤ n) (h2 : n < 199) :
    |coeff (n + 1) (Ek (eZ 14 (-24)))⁻¹ / coeff n (Ek (eZ 14 (-24)))⁻¹ - Rpos| ≤ |Rpos| / 10 ^ 9 := by
  rw [coeff_inv_Ls (eZ 14 (-24)) N17 check14 n (by unfold N17; omega),
    coeff_inv_Ls (eZ 14 (-24)) N17 check14 (n + 1) (by unfold N17; omega)]
  exact ratioOK_spec _ _ _ _ ratio14 n h1 h2

/-! ### Control: `E_12` has no persistent period-4 sign pattern -/

/-- `E_12 = 1 + (65520/691) ∑ σ_11(n) q^n` over `ℚ`. -/
noncomputable def E12 : ℚ⟦X⟧ := PowerSeries.mk fun j => if j = 0 then 1 else (65520 / 691 : ℚ) * (sig 11 j : ℚ)

/-- Integer coefficients of `E_12(691 q)`: `65520 σ_11(j) 691^(j-1)`. -/
def e12Z (j : ℕ) : ℤ := if j = 0 then 1 else 65520 * (sig 11 j : ℤ) * 691 ^ (j - 1)

theorem rescale_E12 : PowerSeries.rescale (691 : ℚ) E12 = Ek e12Z := by
  ext j
  rcases Nat.eq_zero_or_pos j with rfl | hj
  · simp [E12, Ek, e12Z]
  · have hj' : j ≠ 0 := by omega
    simp only [PowerSeries.coeff_rescale, E12, Ek, coeff_mk, e12Z, if_neg hj']
    obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
    simp [pow_succ]
    field_simp

theorem coeff_E12_inv (n : ℕ) :
    (691 : ℚ) ^ n * coeff n E12⁻¹ = coeff n (Ek e12Z)⁻¹ := by
  have h0 : constantCoeff E12 ≠ 0 := by simp [E12]
  have h1 : PowerSeries.rescale (691 : ℚ) E12⁻¹ = (PowerSeries.rescale (691 : ℚ) E12)⁻¹ := by
    rw [PowerSeries.eq_inv_iff_mul_eq_one]
    · rw [← map_mul, PowerSeries.mul_inv_cancel _ h0, map_one]
    · rw [← PowerSeries.coeff_zero_eq_constantCoeff_apply, PowerSeries.coeff_rescale]
      simpa [PowerSeries.coeff_zero_eq_constantCoeff_apply] using h0
  rw [← PowerSeries.coeff_rescale, h1, rescale_E12]

def N12 : ℕ := 170

theorem check12 : convCheck e12Z N12 = true := by decide +kernel

/-- The period-4 pattern `(-,-,+,+)` for `n = 1..163`, and its failure at `n = 164`. -/
def pat12 (L : List ℤ) : Bool :=
  (List.range 163).all fun i =>
    let n := i + 1
    if n % 4 = 1 ∨ n % 4 = 2 then decide (L.getD n 0 < 0) else decide (0 < L.getD n 0)

theorem pat12_ok : pat12 (Ls e12Z N12) = true := by decide +kernel
theorem fail164 : (Ls e12Z N12).getD 164 0 < 0 := by decide +kernel

/-- `[FINITE]` For `1 ≤ n ≤ 163` the signs of `c_12(n)` follow `(-,-,+,+)` (period 4). -/
theorem H17_k12_pattern (n : ℕ) (h1 : 1 ≤ n) (h2 : n ≤ 163) :
    (n % 4 = 1 ∨ n % 4 = 2 → coeff n E12⁻¹ < 0) ∧ (¬ (n % 4 = 1 ∨ n % 4 = 2) → 0 < coeff n E12⁻¹) := by
  have hv := coeff_inv_Ls e12Z (by simp [e12Z]) N12 check12 n (by unfold N12; omega)
  have hp := pat12_ok
  unfold pat12 at hp
  rw [List.all_eq_true] at hp
  have := hp (n - 1) (List.mem_range.mpr (by omega))
  have e : n - 1 + 1 = n := by omega
  simp only [e] at this
  have hpos : (0 : ℚ) < 691 ^ n := by positivity
  have key : coeff n E12⁻¹ = coeff n (Ek e12Z)⁻¹ / 691 ^ n := by
    rw [← coeff_E12_inv]; field_simp
  rw [key, hv]
  constructor
  · intro h
    simp only [h, if_true, decide_eq_true_eq] at this
    exact div_neg_of_neg_of_pos (by exact_mod_cast this) hpos
  · intro h
    simp only [h, if_false, decide_eq_true_eq] at this
    exact div_pos (by exact_mod_cast this) hpos

/-- `[FINITE]` The pattern fails at `n = 164`: `c_12(164) < 0`, though the pattern predicts `+`
(`164 ≡ 0 mod 4`).  So the "periodic sign pattern" is not persistent. -/
theorem H17_k12_fails_at_164 : coeff 164 E12⁻¹ < 0 := by
  have hv := coeff_inv_Ls e12Z (by simp [e12Z]) N12 check12 164 (by unfold N12; omega)
  have hpos : (0 : ℚ) < 691 ^ 164 := by positivity
  have key : coeff 164 E12⁻¹ = coeff 164 (Ek e12Z)⁻¹ / 691 ^ 164 := by
    rw [← coeff_E12_inv]; field_simp
  rw [key, hv]
  exact div_neg_of_neg_of_pos (by exact_mod_cast fail164) hpos

end DualScale.Elenchus.Autoresearch.Known.H17
