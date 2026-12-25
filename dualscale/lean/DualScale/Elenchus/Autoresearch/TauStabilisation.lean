import DualScale.Elenchus.Autoresearch.H21
import DualScale.Elenchus.Autoresearch.TauCongruences

/-!
# The truncated-product `tau` of H21 is Ramanujan's `tau`

`H21.tau n` is the coefficient of `Xⁿ` in `X * ∏_{m < n} (1 - X^(m+1))^24` (a finite product
that depends on `n`). `TauCongruences.tau n` is the coefficient of `Xⁿ` in
`X * (∏_{m ≥ 1} (1 - X^m))^24`. The H21 docstring records that their equality was not proved.

* `H21_tau_eq`: `H21.tau n = TauCongruences.tau n` for all `n`.
* `tau_three`, `tau_four`: `τ(3) = 252`, `τ(4) = -1472` for the infinite-product `tau`.

Consequence: the negative results `H21.noCongruence_11 … 31` are statements about
Ramanujan's `tau`. Classical; no custom axiom, no unfinished proof.
-/

open PowerSeries Filter Topology
open scoped PowerSeries.WithPiTopology

namespace DualScale.Elenchus.Autoresearch.TauStabilisation

open DualScale.Elenchus.Autoresearch

/-- The partial product `∏_{m < k} (1 - X^(m+1))`. -/
noncomputable def P (k : ℕ) : ℤ⟦X⟧ := ∏ m ∈ Finset.range k, (1 - X ^ (m + 1))

lemma coeff_step (n k : ℕ) (h : n ≤ k) :
    coeff n (X * P (k + 1) ^ 24) = coeff n (X * P k ^ 24) := by
  have hd : (X : ℤ⟦X⟧) ^ (k + 1) ∣ X * P (k + 1) ^ 24 - X * P k ^ 24 := by
    have h1 : (X : ℤ⟦X⟧) ^ (k + 1) ∣ (1 - X ^ (k + 1)) ^ 24 - 1 := by
      have h2 : ((1 : ℤ⟦X⟧) - X ^ (k + 1)) - 1 ∣ (1 - X ^ (k + 1)) ^ 24 - 1 ^ 24 :=
        sub_dvd_pow_sub_pow _ _ _
      rw [one_pow] at h2
      refine dvd_trans ?_ h2
      rw [sub_sub_cancel_left]
      exact (dvd_neg).mpr dvd_rfl
    have hP : P (k + 1) = P k * (1 - X ^ (k + 1)) := Finset.prod_range_succ _ _
    have e : X * P (k + 1) ^ 24 - X * P k ^ 24 =
        X * P k ^ 24 * ((1 - X ^ (k + 1)) ^ 24 - 1) := by
      rw [hP]; ring
    rw [e]
    exact Dvd.dvd.mul_left h1 _
  have := (PowerSeries.X_pow_dvd_iff.mp hd) n (by omega)
  rw [map_sub, sub_eq_zero] at this
  exact this

lemma coeff_stable (n k : ℕ) (h : n ≤ k) :
    coeff n (X * P k ^ 24) = coeff n (X * P n ^ 24) := by
  induction k, h using Nat.le_induction with
  | base => rfl
  | succ k hk ih => rw [coeff_step n k hk, ih]

lemma eventually_coeff (n : ℕ) :
    ∀ᶠ k in atTop, coeff n (X * P k ^ 24) = TauCongruences.tau n := by
  have h := (PowerSeries.WithPiTopology.hasProd_one_sub_X_pow ℤ).tendsto_prod_nat
  have h2 : Tendsto (fun k => (X : ℤ⟦X⟧) * P k ^ 24) atTop
      (𝓝 (X * pentagonalSeries ℤ ^ 24)) := tendsto_const_nhds.mul (h.pow 24)
  rw [PowerSeries.WithPiTopology.tendsto_iff_coeff_tendsto] at h2
  have h3 := h2 n
  rw [nhds_discrete, tendsto_pure] at h3
  exact h3

/-- The truncated-product definition of H21 agrees with the infinite-product definition. -/
theorem H21_tau_eq (n : ℕ) : H21.tau n = TauCongruences.tau n := by
  obtain ⟨k, hk, hn⟩ := ((eventually_coeff n).and (eventually_ge_atTop n)).exists
  have h : H21.tau n = coeff n (X * P n ^ 24) := by rw [H21.tau, P, Finset.prod_pow]
  rw [h, ← coeff_stable n k hn, hk]

theorem tau_three : TauCongruences.tau 3 = 252 := by rw [← H21_tau_eq, H21.tau_three]

theorem tau_four : TauCongruences.tau 4 = -1472 := by rw [← H21_tau_eq, H21.tau_four]

end DualScale.Elenchus.Autoresearch.TauStabilisation
