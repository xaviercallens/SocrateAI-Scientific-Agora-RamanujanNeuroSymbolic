import DualScale.Elenchus.Autoresearch.JacobiCube
import DualScale.Elenchus.LostNotebook.PartitionMod5
import DualScale.Elenchus.Autoresearch.H06

/-!
# Ramanujan's congruences p(5n+4) = 0 (mod 5) and p(7n+5) = 0 (mod 7), unconditionally

Formalisation of classical results (Ramanujan 1919; the proof via Jacobi's cube identity is the
classical one). Nothing new. Uses `JacobiCube.jacobi_cube` (proved, no residual hypothesis).

Main theorems (`p n = Fintype.card (Nat.Partition n)`):
* `euler_partSeries_mul : partSeries * pentagonalSeries ℤ = 1` (from Mathlib's
  `hasProd_powerSeriesMk_card_restricted` and `tprod_one_sub_X_pow`; Euler's `P = 1/E`).
* `ramanujan_mod5 : 5 ∣ p (5n+4)`, `ramanujan_mod7 : 7 ∣ p (7n+5)` (no hypothesis).
* `H06_euler_unconditional`: `H06.H06_euler` with its Jacobi hypothesis discharged.
-/

open PowerSeries
open scoped PowerSeries.WithPiTopology

namespace DualScale.Elenchus.Autoresearch.RamanujanCongruences

open DualScale.Elenchus.LostNotebook.Mod5 (partSeries eulerSeries jacobiSeries)

/-- Euler: `(∑ p(n) X^n) * ∏(1 - X^n) = 1`. -/
theorem euler_partSeries_mul : partSeries * eulerSeries = 1 := by
  have h1 := PowerSeries.WithPiTopology.hasProd_one_sub_X_pow ℤ
  have h2 := Nat.Partition.hasProd_powerSeriesMk_card_restricted ℤ (fun _ => True)
  have hP : (PowerSeries.mk fun n => ((Nat.Partition.restricted n fun _ => True).card : ℤ))
      = partSeries := by
    ext n; simp [partSeries, Nat.Partition.restricted]
  have h3 := h2.mul h1
  have h4 : (fun i : ℕ => (if True then ∑' j : ℕ, (X ^ ((i + 1) * j) : ℤ⟦X⟧) else 1)
      * (1 - X ^ (i + 1))) = fun _ => 1 := by
    funext i
    simp only [ite_true]
    have hc : constantCoeff ((X : ℤ⟦X⟧) ^ (i + 1)) = 0 := by simp
    have := PowerSeries.WithPiTopology.tsum_pow_mul_one_sub_of_constantCoeff_eq_zero hc
    simpa [pow_mul] using this
  rw [hP] at h3
  have h5 : HasProd (fun i : ℕ => (if True then ∑' j : ℕ, (X ^ ((i + 1) * j) : ℤ⟦X⟧) else 1)
      * (1 - X ^ (i + 1))) (partSeries * PowerSeries.pentagonalSeries ℤ) := by
    simpa [Pi.mul_def] using h3
  rw [h4] at h5
  exact h5.unique hasProd_one

/-- Jacobi's cube identity, in the form used by `PartitionMod5` (same series, definitionally). -/
theorem jacobi_cube_mod5form : eulerSeries ^ 3 = jacobiSeries :=
  JacobiCube.jacobi_cube

/-! ## Generic deduction `P * E = 1`, `l ∣ coeff (l n + r) (E^(l-1))` implies `l ∣ p(l n + r)` -/

theorem dvd_card_of_dvd_coeff (l : ℕ) [hl : Fact l.Prime] (r : ℕ) (hr : r < l)
    (hc : ∀ n : ℕ, (l : ℤ) ∣ PowerSeries.coeff (l * n + r) (eulerSeries ^ (l - 1)))
    (n : ℕ) : l ∣ Fintype.card (Nat.Partition (l * n + r)) := by
  have hlpos : 0 < l := hl.out.pos
  let π : ℤ⟦X⟧ →+* (ZMod l)⟦X⟧ := PowerSeries.map (Int.castRingHom (ZMod l))
  have hmul : π partSeries * π eulerSeries = 1 := by
    rw [← map_mul, euler_partSeries_mul, map_one]
  have h1 : π partSeries * PowerSeries.expand l hl.out.ne_zero (π eulerSeries)
      = (π eulerSeries) ^ (l - 1) := by
    rw [← H06.frobenius_powerSeries]
    have hp : π eulerSeries ^ l = π eulerSeries * π eulerSeries ^ (l - 1) := by
      rw [← pow_succ']; congr 1; omega
    rw [hp, ← mul_assoc, hmul, one_mul]
  induction n using Nat.strong_induction_on with
  | _ n ih =>
    have hc0 : PowerSeries.coeff (l * n + r) ((π eulerSeries) ^ (l - 1)) = 0 := by
      rw [← map_pow, PowerSeries.coeff_map]
      have := (ZMod.intCast_zmod_eq_zero_iff_dvd _ l).mpr (hc n)
      simpa using this
    rw [← h1, PowerSeries.coeff_mul, Finset.sum_eq_single (l * n + r, 0)] at hc0
    · rw [PowerSeries.coeff_expand] at hc0
      simp only [dvd_zero, ite_true, Nat.zero_div] at hc0
      have h0 : PowerSeries.coeff 0 eulerSeries = 1 := DualScale.Elenchus.LostNotebook.Mod5.coeff_eulerSeries_zero
      simp only [π, PowerSeries.coeff_map, h0, map_one, mul_one] at hc0
      have hc' : ((Fintype.card (Nat.Partition (l * n + r)) : ℕ) : ZMod l) = 0 := by
        simpa [partSeries, PowerSeries.coeff_map, PowerSeries.coeff_mk] using hc0
      exact (ZMod.natCast_eq_zero_iff _ _).mp hc'
    · intro p hp hne
      rw [Finset.HasAntidiagonal.mem_antidiagonal] at hp
      rw [PowerSeries.coeff_expand]
      by_cases hd : l ∣ p.2
      · obtain ⟨t, ht⟩ := hd
        have ht1 : 1 ≤ t := by
          rcases Nat.eq_zero_or_pos t with h | h
          · exfalso; apply hne; subst h; ext <;> simp <;> omega
          · exact h
        have htn : t ≤ n := by
          by_contra hcon
          have : l * (n + 1) ≤ l * t := Nat.mul_le_mul_left _ (by omega)
          nlinarith
        have hi : p.1 = l * (n - t) + r := by
          have := Nat.mul_le_mul_left l htn
          rw [Nat.mul_sub]; omega
        have := ih (n - t) (by omega)
        have hz : PowerSeries.coeff p.1 (π partSeries) = 0 := by
          rw [hi]
          simpa [π, partSeries, PowerSeries.coeff_map, PowerSeries.coeff_mk] using
            ((ZMod.natCast_eq_zero_iff _ _).mpr this)
        rw [hz, zero_mul]
      · simp [hd]
    · intro hn
      exfalso; apply hn
      rw [Finset.HasAntidiagonal.mem_antidiagonal]; rfl

/-! ## p(5n+4) = 0 mod 5 -/

/-- Ramanujan's congruence `p(5n+4) ≡ 0 (mod 5)`, unconditional. -/
theorem ramanujan_mod5 (n : ℕ) : 5 ∣ Fintype.card (Nat.Partition (5 * n + 4)) := by
  have : Fact (Nat.Prime 5) := ⟨by norm_num⟩
  exact dvd_card_of_dvd_coeff 5 4 (by norm_num)
    (fun n => DualScale.Elenchus.LostNotebook.Mod5.five_dvd_coeff_euler_pow_four
      jacobi_cube_mod5form n) n

/-! ## p(7n+5) = 0 mod 7 -/

/-- If `a = m(m+1)/2`, `b = m'(m'+1)/2` and `a + b = 7n+5` then `7 ∣ 2m+1`
(`(2m+1)^2 + (2m'+1)^2 = 8(a+b)+2 = 7(8n+6)` and `-1` is a non-residue mod 7). -/
lemma seven_dvd_of_tri_tri (a b m m' n : ℕ) (ha : m * (m + 1) / 2 = a)
    (hb : m' * (m' + 1) / 2 = b) (hab : a + b = 7 * n + 5) : (7 : ℤ) ∣ 2 * (m : ℤ) + 1 := by
  have hA : 2 * (a : ℤ) = (m : ℤ) * (m + 1) := by
    have : 2 * a = m * (m + 1) := by
      rw [← ha]; exact Nat.two_mul_div_two_of_even (Nat.even_mul_succ_self m)
    exact_mod_cast this
  have hB : 2 * (b : ℤ) = (m' : ℤ) * (m' + 1) := by
    have : 2 * b = m' * (m' + 1) := by
      rw [← hb]; exact Nat.two_mul_div_two_of_even (Nat.even_mul_succ_self m')
    exact_mod_cast this
  have hs : (a : ℤ) + b = 7 * n + 5 := by exact_mod_cast hab
  have heq : (2 * (m : ℤ) + 1) ^ 2 + (2 * (m' : ℤ) + 1) ^ 2 = 7 * (8 * n + 6) := by
    linear_combination (-4) * hA + (-4) * hB + 8 * hs
  have key : ∀ x y : ZMod 7, x ^ 2 + y ^ 2 = 0 → x = 0 := by decide
  have hz := congrArg (Int.cast : ℤ → ZMod 7) heq
  push_cast at hz
  have h7 : (7 : ZMod 7) = 0 := by decide
  rw [h7, zero_mul] at hz
  have := key _ _ hz
  have := (ZMod.intCast_zmod_eq_zero_iff_dvd (2 * (m : ℤ) + 1) 7).mp (by push_cast; exact this)
  exact_mod_cast this

lemma seven_dvd_coeff_sq (a b n : ℕ) (hab : a + b = 7 * n + 5) :
    (7 : ℤ) ∣ PowerSeries.coeff a jacobiSeries * PowerSeries.coeff b jacobiSeries := by
  by_cases hb0 : PowerSeries.coeff b jacobiSeries = 0
  · rw [hb0, mul_zero]; exact dvd_zero _
  · have hb' := hb0
    rw [jacobiSeries, PowerSeries.coeff_mk] at hb'
    obtain ⟨m', _, hm'⟩ := Finset.exists_ne_zero_of_sum_ne_zero hb'
    have hm'2 : m' * (m' + 1) / 2 = b := by
      by_contra h; exact hm' (by simp [h])
    refine Dvd.dvd.mul_right ?_ _
    rw [jacobiSeries, PowerSeries.coeff_mk]
    refine Finset.dvd_sum fun m _ => ?_
    split_ifs with hm
    · exact Dvd.dvd.mul_left (seven_dvd_of_tri_tri a b m m' n hm hm'2 hab) _
    · exact dvd_zero _

lemma seven_dvd_coeff_euler_pow_six (n : ℕ) :
    (7 : ℤ) ∣ PowerSeries.coeff (7 * n + 5) (eulerSeries ^ 6) := by
  have : eulerSeries ^ 6 = jacobiSeries * jacobiSeries := by
    rw [← jacobi_cube_mod5form]; ring
  rw [this, PowerSeries.coeff_mul]
  exact Finset.dvd_sum fun p hp => seven_dvd_coeff_sq p.1 p.2 n
    (Finset.HasAntidiagonal.mem_antidiagonal.mp hp)

/-- Ramanujan's congruence `p(7n+5) ≡ 0 (mod 7)`, unconditional. -/
theorem ramanujan_mod7 (n : ℕ) : 7 ∣ Fintype.card (Nat.Partition (7 * n + 5)) := by
  have : Fact (Nat.Prime 7) := ⟨by norm_num⟩
  exact dvd_card_of_dvd_coeff 7 5 (by norm_num) seven_dvd_coeff_euler_pow_six n

/-! ## H06 with its Jacobi hypothesis discharged -/

lemma map_jacobiCube (l : ℕ) :
    PowerSeries.map (Int.castRingHom (ZMod l)) (JacobiCube.jacobiCube) = H06.jacobiCube (ZMod l) := by
  ext n
  simp [JacobiCube.jacobiCube, H06.jacobiCube, map_sum, apply_ite]

lemma map_pentagonalSeries (l : ℕ) :
    PowerSeries.map (Int.castRingHom (ZMod l)) (PowerSeries.pentagonalSeries ℤ)
      = PowerSeries.pentagonalSeries (ZMod l) := by
  ext n
  simp only [PowerSeries.coeff_map, PowerSeries.pentagonalSeries, PowerSeries.coeff_mk]
  split_ifs with h
  · simp [Int.negOnePow_def]
  · simp

/-- Jacobi's identity mod `l`. -/
theorem jacobi_cube_zmod (l : ℕ) :
    PowerSeries.pentagonalSeries (ZMod l) ^ 3 = H06.jacobiCube (ZMod l) := by
  rw [← map_pentagonalSeries, ← map_pow, JacobiCube.jacobi_cube, map_jacobiCube]

/-- `H06.H06_euler` with its Jacobi hypothesis proved: for every prime `l`, `j` with `3 ≤ j l`,
and `8b+1 ≡ 0 (mod l)`, the coefficient of `q^(l n + b)` in `(∏(1-q^m))^{-(j l - 3)}` over `ZMod l`
vanishes. Known (Kiming–Olsson 1992 for `j = 1`). -/
theorem H06_euler_unconditional (l : ℕ) [hl : Fact l.Prime] (j : ℕ) (hjl : 3 ≤ j * l)
    (b : ℕ) (hb : 8 * b + 1 ≡ 0 [MOD l]) (n : ℕ) :
    coeff (l * n + b) ((PowerSeries.pentagonalSeries (ZMod l) ^ (j * l - 3))⁻¹) = 0 :=
  H06.H06_euler l j hjl (jacobi_cube_zmod l) b hb n

end DualScale.Elenchus.Autoresearch.RamanujanCongruences
