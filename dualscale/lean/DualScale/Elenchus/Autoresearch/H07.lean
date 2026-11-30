import Mathlib

/-!
# H07 (autoresearch): overpartitions, pbar(n) = 8 sigma(n) (mod 128) for n = 7 (mod 8)

Source: docs/elenchus/autoresearch/ (SELECTION_FINAL.md, hypotheses/H07.md, deep/H07.md).
This is a KNOWN result (corollary of Kim, "The overpartition function modulo 128", Integers 8
(2008), A38; Mahlburg for the expansion). Nothing here is a discovery; the file is a kernel-checked
formalisation of the hand proof in deep/H07.md section 4, conditional on two classical facts that
Mathlib does not contain. A finite numerical check (750000 cases to 6e6) is evidence and is NOT
used here.

## Objects

* `phi` = sum_{m >= 1} q^(m^2) in `PowerSeries ℤ` (coefficient 1 exactly at the positive squares).
* `theta3` = 1 + 2 phi (Jacobi theta_3) and `theta4` = 1 + 2 sum_{m>=1} (-1)^m q^(m^2)
  (Jacobi theta_4; `theta4` is built as `1 + 2 * rescale (-1) phi`, and `coeff_theta4_sq` checks
  that its coefficient at q^(m^2) is 2 (-1)^m).
* `c k n` = coefficient of q^n in `phi ^ k`. Mathematically this is the number of ordered
  k-tuples of positive integers with squares summing to n; that identification is standard but is
  NOT formalised here (`c` is defined as the coefficient).
* `P : PowerSeries ℤ` is the overpartition generating function, `coeff n P = pbar n`.

## Hypotheses (explicit parameters, R1; both are used)

* `hGauss : P * theta4 = 1`, i.e. (sum pbar(n) q^n) * theta_4(q) = 1, which is Gauss's identity
  prod (1+q^m)/(1-q^m) = 1/theta_4(q) (equivalently prod (1-q^m)/(1+q^m) = theta_4). It is not in
  Mathlib. It determines `P` uniquely and is satisfiable: `exists_gauss`. The identification of
  this `P` with the infinite product / the combinatorial count of overpartitions is NOT proved
  here.
* `hJacobi : ∀ m odd, coeff m (theta3 ^ 4) = 8 * sigma 1 m`, i.e. Jacobi's four-square theorem
  r_4(m) = 8 sigma(m) for odd m (with r_4 counting ordered representations with signs and
  zeros). Absent from Mathlib (only Lagrange's existence theorem is there).

## What is proved (no `sorry`, no axiom beyond propext, Classical.choice, Quot.sound)

* `expansion`: from `hGauss` alone, for every n there is an integer t with
  pbar(n) = sum_{j<7} (-2)^j (-1)^n c_j(n) + 128 t (Mahlburg's expansion modulo 128; proof:
  (1+2x) * sum_{j<7} (-2x)^j = 1 + 128 x^7 with x = theta_4's x, and `rescale (-1)` gives the
  sign (-1)^n).
* `c1`, `c2`, `c3` (n = 7 mod 8 gives c_1 = c_2 = c_3 = 0), via squares mod 8 in {0,1,4} and a
  residue-support lemma for power series (`supp_mul`, `supp_pow`, closed by `decide`).
* `sq_parity`, `sq_decomp`: phi^2 = psi + 2 T in ℤ[[q]] with psi = phi(q^2) (Frobenius mod 2,
  via `Finset.sum_involution` on the antidiagonal).
* `c5_mod4` (n = 7 mod 8: 4 divides c_5(n); uses phi^4 = psi^2 mod 4 and x^2+2y^2+2z^2 != 7
  mod 8) and `c6_even` (n odd: 2 divides c_6(n)).
* `sigma_dvd8`: n = 7 mod 8 implies 8 divides sigma(n) (fixed-point-free involution d -> n/d
  in ZMod 8, `Finset.sum_involution`).
* `theta3_pow4`: coeff n (theta3^4) = 8 c_1 + 24 c_2 + 32 c_3 + 16 c_4 for n != 0.
* `overpartition_mod128` (main theorem): under `hGauss` and `hJacobi`, for every n with
  n % 8 = 7, 128 divides pbar(n) - 8 sigma(n).
* `overpartition_prime_mod16`: for a prime N, N % 16 = 7 gives pbar(N) = 64 (mod 128) and
  N % 16 = 15 gives pbar(N) = 0 (mod 128) (sigma(N) = N + 1, `sigma_prime`).
* `exists_gauss`, `constantCoeff_theta4`, `coeff_phi_sq`, `coeff_theta4_sq`, `theta3_coeff_sq`:
  non-vacuity and faithfulness checks of the definitions.

## What is NOT proved

* Gauss's identity and Jacobi's four-square theorem (the two hypotheses): conditional theorem.
* That `P` equals the product prod (1+q^m)/(1-q^m) or counts overpartitions, and that `c k n`
  counts ordered tuples of positive integers (definitions here are via power series).
* Sharpness of mod 128 (the statement mod 256 is false in general; numerical only, not in Lean).
-/

open PowerSeries Finset ArithmeticFunction Pointwise
open scoped ArithmeticFunction.sigma

namespace DualScale.Elenchus.Autoresearch.H07

open Classical in
noncomputable def phi : PowerSeries ℤ :=
  PowerSeries.mk fun n => if ∃ m : ℕ, 0 < m ∧ m ^ 2 = n then 1 else 0

noncomputable def theta4 : PowerSeries ℤ := 1 + C (2 : ℤ) * rescale (-1 : ℤ) phi

noncomputable def theta3 : PowerSeries ℤ := 1 + C (2 : ℤ) * phi

noncomputable def c (k n : ℕ) : ℤ := coeff n (phi ^ k)

theorem coeff_phi_sq (m : ℕ) (hm : 0 < m) : coeff (m ^ 2) phi = 1 := by
  classical
  simp [phi, hm.ne']

theorem coeff_theta4_sq (m : ℕ) (hm : 0 < m) : coeff (m ^ 2) theta4 = 2 * (-1) ^ m := by
  have : (-1 : ℤ) ^ (m ^ 2) = (-1) ^ m := by
    rcases Nat.even_or_odd m with h | h
    · rw [(Nat.even_pow.mpr ⟨h, by norm_num⟩).neg_one_pow, h.neg_one_pow]
    · rw [(h.pow).neg_one_pow, h.neg_one_pow]
  have h0 : m ^ 2 ≠ 0 := by positivity
  rw [theta4, map_add, coeff_one, coeff_C_mul, coeff_rescale, coeff_phi_sq m hm, this]
  simp only [h0, ite_false, zero_add]
  ring

theorem coeff_phi_ne_zero {n : ℕ} (h : coeff n phi ≠ 0) : ∃ m : ℕ, 0 < m ∧ m ^ 2 = n := by
  classical
  by_contra hc
  apply h
  simp [phi, hc]

theorem coeff_phi_mul_self (k : ℕ) : coeff k phi * coeff k phi = coeff k phi := by
  classical
  simp only [phi, coeff_mk]
  split_ifs <;> simp

theorem coeff_zero_phi : coeff 0 phi = 0 := by
  classical
  simp [phi]

/-- expansion mod 128 -/
theorem expansion (P : PowerSeries ℤ) (hP : P * theta4 = 1) (n : ℕ) :
    ∃ t : ℤ, coeff n P = (∑ j ∈ range 7, (-2) ^ j * (-1) ^ n * c j n) + 128 * t := by
  set x : PowerSeries ℤ := rescale (-1 : ℤ) phi with hx
  set y : PowerSeries ℤ := C (-2 : ℤ) * x with hy
  have h1 : 1 - y = theta4 := by
    simp [hy, theta4, hx, sub_eq_add_neg]
  have h2 := geom_sum_mul_neg y 7
  have hy7 : y ^ 7 = C (-128 : ℤ) * x ^ 7 := by
    rw [hy, mul_pow, ← map_pow]; congr 2
  have h3 : P = (∑ i ∈ range 7, y ^ i) + C (-128 : ℤ) * (x ^ 7 * P) := by
    have : P = P * ((∑ i ∈ range 7, y ^ i) * (1 - y)) + P * y ^ 7 := by
      rw [h2]; ring
    rw [h1] at this
    calc P = P * ((∑ i ∈ range 7, y ^ i) * theta4) + P * y ^ 7 := this
      _ = (∑ i ∈ range 7, y ^ i) * (P * theta4) + P * y ^ 7 := by ring
      _ = _ := by rw [hP, hy7]; ring
  refine ⟨-coeff n (x ^ 7 * P), ?_⟩
  have h4 := congrArg (coeff n) h3
  rw [map_add, coeff_C_mul, map_sum] at h4
  rw [h4]
  have : ∀ j, coeff n (y ^ j) = (-2) ^ j * (-1) ^ n * c j n := by
    intro j
    rw [hy, mul_pow, ← map_pow, coeff_C_mul, hx, ← map_pow, coeff_rescale]
    simp only [c]; ring
  simp only [this]; ring


/-! ### residue supports -/

def iterAdd {M : ℕ} (S : Finset (ZMod M)) : ℕ → Finset (ZMod M)
  | 0 => {0}
  | k + 1 => iterAdd S k + S

theorem supp_mul {M : ℕ} (f g : PowerSeries ℤ) (S T : Finset (ZMod M))
    (hf : ∀ n, coeff n f ≠ 0 → (n : ZMod M) ∈ S) (hg : ∀ n, coeff n g ≠ 0 → (n : ZMod M) ∈ T) :
    ∀ n, coeff n (f * g) ≠ 0 → (n : ZMod M) ∈ S + T := by
  intro n hn
  rw [coeff_mul] at hn
  obtain ⟨p, hp, hne⟩ := Finset.exists_ne_zero_of_sum_ne_zero hn
  rw [HasAntidiagonal.mem_antidiagonal] at hp
  have h1 : coeff p.1 f ≠ 0 := left_ne_zero_of_mul hne
  have h2 : coeff p.2 g ≠ 0 := right_ne_zero_of_mul hne
  rw [← hp]; push_cast
  exact Finset.add_mem_add (hf _ h1) (hg _ h2)

theorem supp_pow {M : ℕ} (f : PowerSeries ℤ) (S : Finset (ZMod M))
    (hf : ∀ n, coeff n f ≠ 0 → (n : ZMod M) ∈ S) :
    ∀ k n, coeff n (f ^ k) ≠ 0 → (n : ZMod M) ∈ iterAdd S k := by
  intro k
  induction k with
  | zero =>
    intro n hn
    rw [pow_zero, coeff_one] at hn
    have : n = 0 := by by_contra h; apply hn; simp [h]
    subst this; simp [iterAdd]
  | succ k ih =>
    intro n hn
    rw [pow_succ] at hn
    exact supp_mul _ _ _ _ ih hf n hn

theorem supp_phi : ∀ n, coeff n phi ≠ 0 → (n : ZMod 8) ∈ ({0, 1, 4} : Finset (ZMod 8)) := by
  intro n hn
  obtain ⟨m, -, rfl⟩ := coeff_phi_ne_zero hn
  push_cast
  generalize (m : ZMod 8) = a
  revert a; decide

theorem c_zero_of_mod8 (k : ℕ) (hk : (7 : ZMod 8) ∉ iterAdd ({0, 1, 4} : Finset (ZMod 8)) k)
    (n : ℕ) (hn : n % 8 = 7) : c k n = 0 := by
  by_contra h
  have := supp_pow phi _ supp_phi k n h
  apply hk
  have e : (n : ZMod 8) = 7 := by
    obtain ⟨q, rfl⟩ : ∃ q, n = 8 * q + 7 := ⟨n / 8, by omega⟩
    push_cast
    have : (8 : ZMod 8) = 0 := by decide
    rw [this]; simp
  rwa [e] at this

theorem c1 (n : ℕ) (hn : n % 8 = 7) : c 1 n = 0 := c_zero_of_mod8 1 (by decide) n hn
theorem c2 (n : ℕ) (hn : n % 8 = 7) : c 2 n = 0 := c_zero_of_mod8 2 (by decide) n hn
theorem c3 (n : ℕ) (hn : n % 8 = 7) : c 3 n = 0 := c_zero_of_mod8 3 (by decide) n hn


/-! ### phi^2 = psi mod 2 -/

noncomputable def psi : PowerSeries ℤ :=
  PowerSeries.mk fun n => if 2 ∣ n then coeff (n / 2) phi else 0

theorem sq_parity (n : ℕ) : ∃ t : ℤ, coeff n (phi ^ 2) = coeff n psi + 2 * t := by
  classical
  rw [pow_two, coeff_mul]
  have hsplit := Finset.sum_filter_add_sum_filter_not (antidiagonal n) (fun p : ℕ × ℕ => p.1 = p.2)
    (fun p => coeff p.1 phi * coeff p.2 phi)
  have hfix : ∑ p ∈ (antidiagonal n).filter (fun p : ℕ × ℕ => p.1 = p.2),
      coeff p.1 phi * coeff p.2 phi = coeff n psi := by
    by_cases h2 : 2 ∣ n
    · obtain ⟨k, rfl⟩ := h2
      have : (antidiagonal (2 * k)).filter (fun p : ℕ × ℕ => p.1 = p.2) = {(k, k)} := by
        ext p
        simp only [mem_filter, HasAntidiagonal.mem_antidiagonal, mem_singleton, Prod.ext_iff]
        omega
      rw [this, sum_singleton]
      have h2k : 2 ∣ 2 * k := dvd_mul_right 2 k
      simp [psi, coeff_mk, h2k, coeff_phi_mul_self]
    · have : (antidiagonal n).filter (fun p : ℕ × ℕ => p.1 = p.2) = ∅ := by
        ext p
        simp only [mem_filter, HasAntidiagonal.mem_antidiagonal, notMem_empty, iff_false]
        omega
      rw [this, sum_empty]
      simp [psi, coeff_mk, h2]
  have hnon : (2 : ℤ) ∣ ∑ p ∈ (antidiagonal n).filter (fun p : ℕ × ℕ => ¬ p.1 = p.2),
      coeff p.1 phi * coeff p.2 phi := by
    have : (((∑ p ∈ (antidiagonal n).filter (fun p : ℕ × ℕ => ¬ p.1 = p.2),
      coeff p.1 phi * coeff p.2 phi : ℤ)) : ZMod 2) = 0 := by
      push_cast
      refine Finset.sum_involution (fun p _ => p.swap) ?_ ?_ ?_ ?_
      · intro p _
        rw [Prod.fst_swap, Prod.snd_swap, mul_comm]
        exact CharTwo.add_self_eq_zero _
      · intro p hp _
        simp only [mem_filter] at hp
        intro h
        apply hp.2
        have := congrArg Prod.fst h
        simpa [Eq.comm] using this
      · intro p hp
        simp only [mem_filter, HasAntidiagonal.mem_antidiagonal, Prod.fst_swap, Prod.snd_swap] at hp ⊢
        omega
      · intro p _; simp
    exact_mod_cast (ZMod.intCast_zmod_eq_zero_iff_dvd _ 2).mp this
  obtain ⟨t, ht⟩ := hnon
  exact ⟨t, by rw [← hsplit, hfix, ht]⟩

theorem sq_decomp : ∃ T : PowerSeries ℤ, phi ^ 2 = psi + C 2 * T := by
  refine ⟨PowerSeries.mk fun n => (coeff n (phi ^ 2) - coeff n psi) / 2, ?_⟩
  ext n
  obtain ⟨t, ht⟩ := sq_parity n
  simp only [map_add, coeff_C_mul, coeff_mk]
  rw [ht]; omega

theorem supp_psi8 : ∀ n, coeff n psi ≠ 0 → (n : ZMod 8) ∈ ({0, 2} : Finset (ZMod 8)) := by
  intro n hn
  simp only [psi, coeff_mk] at hn
  by_cases h2 : 2 ∣ n
  · obtain ⟨k, rfl⟩ := h2
    have h2k : 2 ∣ 2 * k := dvd_mul_right 2 k
    simp [h2k] at hn
    obtain ⟨m, -, rfl⟩ := coeff_phi_ne_zero hn
    push_cast
    generalize (m : ZMod 8) = a
    revert a; decide
  · simp [h2] at hn

theorem supp_psi2 : ∀ n, coeff n psi ≠ 0 → (n : ZMod 2) ∈ ({0} : Finset (ZMod 2)) := by
  intro n hn
  simp only [psi, coeff_mk] at hn
  by_cases h2 : 2 ∣ n
  · obtain ⟨k, rfl⟩ := h2
    have : (2 : ZMod 2) = 0 := by decide
    simp [this]
  · simp [h2] at hn

/-- c 5 is divisible by 4 for n = 7 mod 8 -/
theorem c5_mod4 (n : ℕ) (hn : n % 8 = 7) : (4 : ℤ) ∣ c 5 n := by
  obtain ⟨T, hT⟩ := sq_decomp
  have e : phi ^ 5 = psi ^ 2 * phi + C 4 * ((psi * T + C 1 * T ^ 2) * phi) := by
    have h4 : (C 4 : PowerSeries ℤ) = 4 := map_ofNat C 4
    have h2 : (C 2 : PowerSeries ℤ) = 2 := map_ofNat C 2
    have h1 : (C 1 : PowerSeries ℤ) = 1 := map_one C
    rw [h4, h1]; rw [h2] at hT
    calc phi ^ 5 = (phi ^ 2) ^ 2 * phi := by ring
      _ = _ := by rw [hT]; ring
  have hz : coeff n (psi ^ 2 * phi) = 0 := by
    by_contra h
    have := supp_mul _ _ _ _ (supp_pow psi _ supp_psi8 2) supp_phi n h
    have e : (n : ZMod 8) = 7 := by
      obtain ⟨q, rfl⟩ : ∃ q, n = 8 * q + 7 := ⟨n / 8, by omega⟩
      push_cast
      have : (8 : ZMod 8) = 0 := by decide
      rw [this]; simp
    rw [e] at this
    revert this; decide
  unfold c
  rw [e, map_add, hz, coeff_C_mul]
  exact ⟨_, by ring⟩

theorem c6_even (n : ℕ) (hn : n % 2 = 1) : (2 : ℤ) ∣ c 6 n := by
  obtain ⟨T, hT⟩ := sq_decomp
  have e : phi ^ 6 = psi ^ 3 + C 2 * (3 * psi ^ 2 * T + C 2 * 3 * psi * T ^ 2 + C 4 * T ^ 3) := by
    have h4 : (C 4 : PowerSeries ℤ) = 4 := map_ofNat C 4
    have h2 : (C 2 : PowerSeries ℤ) = 2 := map_ofNat C 2
    rw [h4, h2]; rw [h2] at hT
    calc phi ^ 6 = (phi ^ 2) ^ 3 := by ring
      _ = _ := by rw [hT]; ring
  have hz : coeff n (psi ^ 3) = 0 := by
    by_contra h
    have := supp_pow psi _ supp_psi2 3 n h
    have e : (n : ZMod 2) = 1 := by
      obtain ⟨q, rfl⟩ : ∃ q, n = 2 * q + 1 := ⟨n / 2, by omega⟩
      push_cast
      have : (2 : ZMod 2) = 0 := by decide
      rw [this]; simp
    rw [e] at this
    revert this; decide
  unfold c
  rw [e, map_add, hz, coeff_C_mul]
  exact ⟨_, by ring⟩

/-! ### sigma -/

theorem sigma_dvd8 (n : ℕ) (hn : n % 8 = 7) : (8 : ℕ) ∣ σ 1 n := by
  have hn0 : n ≠ 0 := by omega
  have e : (n : ZMod 8) = 7 := by
    obtain ⟨q, rfl⟩ : ∃ q, n = 8 * q + 7 := ⟨n / 8, by omega⟩
    push_cast
    have : (8 : ZMod 8) = 0 := by decide
    rw [this]; simp
  have key : ((σ 1 n : ℕ) : ZMod 8) = 0 := by
    rw [sigma_one_apply]
    push_cast
    refine Finset.sum_involution (fun d _ => n / d) ?_ ?_ ?_ ?_
    · intro d hd
      have hdn : d ∣ n := Nat.dvd_of_mem_divisors hd
      have : (d : ZMod 8) * ((n / d : ℕ) : ZMod 8) = 7 := by
        rw [← Nat.cast_mul, Nat.mul_div_cancel' hdn, e]
      generalize (d : ZMod 8) = a at *
      generalize ((n / d : ℕ) : ZMod 8) = b at *
      revert a b; decide
    · intro d hd _ h
      have hdn : d ∣ n := Nat.dvd_of_mem_divisors hd
      have h2 : d * d = n := by
        have := Nat.mul_div_cancel' hdn
        rw [h] at this; exact this
      have : (d : ZMod 8) * d = 7 := by rw [← Nat.cast_mul, h2, e]
      generalize (d : ZMod 8) = a at *
      revert a; decide
    · intro d hd
      exact Nat.mem_divisors.mpr ⟨Nat.div_dvd_of_dvd (Nat.dvd_of_mem_divisors hd), hn0⟩
    · intro d hd
      exact Nat.div_div_self (Nat.dvd_of_mem_divisors hd) hn0
  exact (ZMod.natCast_eq_zero_iff _ _).mp key


/-! ### four squares and the main theorem -/

theorem theta3_pow4 (n : ℕ) (hn : n ≠ 0) :
    coeff n (theta3 ^ 4) = 8 * c 1 n + 24 * c 2 n + 32 * c 3 n + 16 * c 4 n := by
  have e : theta3 ^ 4 = 1 + C 8 * phi + C 24 * phi ^ 2 + C 32 * phi ^ 3 + C 16 * phi ^ 4 := by
    have h2 : (C 2 : PowerSeries ℤ) = 2 := map_ofNat C 2
    have h8 : (C 8 : PowerSeries ℤ) = 8 := map_ofNat C 8
    have h24 : (C 24 : PowerSeries ℤ) = 24 := map_ofNat C 24
    have h32 : (C 32 : PowerSeries ℤ) = 32 := map_ofNat C 32
    have h16 : (C 16 : PowerSeries ℤ) = 16 := map_ofNat C 16
    rw [h8, h24, h32, h16, theta3, h2]; ring
  rw [e]
  simp only [map_add, coeff_C_mul, coeff_one, c, pow_one]
  simp [hn]

/-- **Main theorem (conditional)** -/
theorem overpartition_mod128
    (P : PowerSeries ℤ) (hGauss : P * theta4 = 1)
    (hJacobi : ∀ m : ℕ, Odd m → coeff m (theta3 ^ 4) = 8 * (σ 1 m : ℤ))
    (n : ℕ) (hn : n % 8 = 7) :
    (128 : ℤ) ∣ coeff n P - 8 * (σ 1 n : ℤ) := by
  obtain ⟨t, ht⟩ := expansion P hGauss n
  have hodd : Odd n := Nat.odd_iff.mpr (by omega)
  have hneg : (-1 : ℤ) ^ n = -1 := hodd.neg_one_pow
  have hn0 : n ≠ 0 := by omega
  have h0 : c 0 n = 0 := by simp [c, coeff_one, hn0]
  have hj := hJacobi n hodd
  rw [theta3_pow4 n hn0, c1 n hn, c2 n hn, c3 n hn] at hj
  obtain ⟨a, ha⟩ := c5_mod4 n hn
  obtain ⟨b, hb⟩ := c6_even n (by omega)
  obtain ⟨s, hs⟩ := sigma_dvd8 n hn
  have hs' : (σ 1 n : ℤ) = 8 * s := by exact_mod_cast hs
  simp only [sum_range_succ, sum_range_zero, hneg, h0, c1 n hn, c2 n hn, c3 n hn, ha, hb] at ht
  rw [hs'] at hj ⊢
  norm_num at ht hj
  omega


theorem sigma_prime (N : ℕ) (hN : N.Prime) : σ 1 N = N + 1 := by
  rw [sigma_one_apply, Nat.Prime.sum_divisors hN]

theorem overpartition_prime_mod16
    (P : PowerSeries ℤ) (hGauss : P * theta4 = 1)
    (hJacobi : ∀ m : ℕ, Odd m → coeff m (theta3 ^ 4) = 8 * (σ 1 m : ℤ))
    (N : ℕ) (hN : N.Prime) :
    (N % 16 = 7 → (128 : ℤ) ∣ coeff N P - 64) ∧ (N % 16 = 15 → (128 : ℤ) ∣ coeff N P) := by
  have hs := sigma_prime N hN
  constructor
  · intro h
    have := overpartition_mod128 P hGauss hJacobi N (by omega)
    rw [hs] at this
    push_cast at this
    omega
  · intro h
    have := overpartition_mod128 P hGauss hJacobi N (by omega)
    rw [hs] at this
    push_cast at this
    omega

theorem constantCoeff_theta4 : constantCoeff theta4 = 1 := by
  rw [← coeff_zero_eq_constantCoeff_apply, theta4, map_add, coeff_one, coeff_C_mul,
    coeff_rescale, coeff_zero_phi]
  simp

/-- the Gauss hypothesis is satisfiable (and P is unique) -/
theorem exists_gauss : ∃ P : PowerSeries ℤ, P * theta4 = 1 := by
  refine ⟨theta4.invOfUnit 1, ?_⟩
  rw [mul_comm]
  exact PowerSeries.mul_invOfUnit theta4 1 (by simp [constantCoeff_theta4])

theorem theta3_coeff_sq (m : ℕ) (hm : 0 < m) : coeff (m ^ 2) theta3 = 2 := by
  have h0 : m ^ 2 ≠ 0 := by positivity
  rw [theta3, map_add, coeff_one, coeff_C_mul, coeff_phi_sq m hm]
  simp [hm.ne']

end DualScale.Elenchus.Autoresearch.H07
