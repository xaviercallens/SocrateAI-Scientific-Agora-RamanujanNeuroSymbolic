import DualScale.Elenchus.LostNotebook.RogersRamanujan
import Mathlib.Data.Nat.Fib.Basic

/-!
# H22 (known): Schur and Andrews polynomials at `q = 1` are Fibonacci numbers

Statement tested (`docs/elenchus/autoresearch/hypotheses/H22.md`): for every `M ≥ 0`,
`L0(1,M) = ∑_k C(M-k,k) = F_{M+1}`, `L1(1,M) = F_M`, and the Andrews sums `Fa(1,a,M)` equal
`F_{M+1}` (`a = 0`) and `F_M` (`a = 1`).  Status in the literature: known (Schur / Carlitz /
Andrews, "Fibonacci numbers and the Rogers-Ramanujan identities"; Lucas 1878 for the binomial sum).
This file is a formalisation of a known result, not a discovery.

All tiers below are `[GENERAL]`: they hold for every `M : ℕ`, over `ℤ`, with no hypotheses.

* `gb_one_eq_choose` `[GENERAL]`: the Gaussian binomial at base `1` is the ordinary binomial,
  `gb 1 n k = Nat.choose n k`.
* `L0_one_eq_choose_sum` `[GENERAL]`: `L0 1 M = ∑_{k ≤ M} C(M-k, k)` (in `ℤ`).
* `L0_one` `[GENERAL]`: `L0 (1:ℤ) M = Nat.fib (M+1)`.
* `L1_one` `[GENERAL]`: `L1 (1:ℤ) M = Nat.fib M`.
* `Fa_zero_one` `[GENERAL]`: `Fa (1:ℤ) 0 M = Nat.fib (M+1)` (Schur-Andrews sum, via `L0_eq_Fa`).
* `Fa_one_one` `[GENERAL]`: `Fa (1:ℤ) 1 M = Nat.fib M`  (valid for all `M`, including `M = 0`).
* `L1_one_ne_L0_one` `[GENERAL]`: control, `L1 1 M ≠ L0 1 M` for `M ≥ 2` (so "L1 vs F_{M+1}" fails).

Not proved here: nothing of the stated claim is left open; the 700-value computation in the
experiment is superseded by these all-`M` proofs.  The Andrews form is stated for the project's
own definition `Fa` (floor-binomial `gz`), not re-derived from scratch.
-/

namespace DualScale.Elenchus.Autoresearch.Known.H22

open DualScale.Elenchus.LostNotebook.RogersRamanujan Finset

theorem gb_one_eq_choose (n k : ℕ) : gb (1 : ℤ) n k = (Nat.choose n k : ℤ) := by
  induction n generalizing k with
  | zero => cases k <;> simp
  | succ n ih =>
    cases k with
    | zero => simp
    | succ k => simp [gb, ih, Nat.choose_succ_succ]

theorem L0_one_eq_choose_sum (M : ℕ) :
    L0 (1 : ℤ) M = ∑ k ∈ range (M + 1), (Nat.choose (M - k) k : ℤ) := by
  simp [L0, gb_one_eq_choose]

theorem L0_one (M : ℕ) : L0 (1 : ℤ) M = (Nat.fib (M + 1) : ℤ) := by
  induction M using Nat.twoStepInduction with
  | zero => simp [L0]
  | one => simp [L0, sum_range_succ]
  | more n ih1 ih2 =>
    rw [L0_rec]
    simp only [one_pow, one_mul] at *
    rw [ih1, ih2, Nat.fib_add_two (n := n + 1)]
    push_cast; ring

theorem L1_one (M : ℕ) : L1 (1 : ℤ) M = (Nat.fib M : ℤ) := by
  induction M using Nat.twoStepInduction with
  | zero => simp [L1]
  | one => simp [L1]
  | more n ih1 ih2 =>
    rw [L1_rec]
    simp only [one_pow, one_mul] at *
    rw [ih1, ih2, Nat.fib_add_two (n := n)]
    push_cast; ring

theorem Fa_zero_one (M : ℕ) : Fa (1 : ℤ) 0 M = (Nat.fib (M + 1) : ℤ) := by
  rw [← L0_eq_Fa, L0_one]

theorem Fa_one_one (M : ℕ) : Fa (1 : ℤ) 1 M = (Nat.fib M : ℤ) := by
  rw [← L1_eq_Fa, L1_one]

theorem L1_one_ne_L0_one (M : ℕ) (hM : 2 ≤ M) : L1 (1 : ℤ) M ≠ L0 (1 : ℤ) M := by
  rw [L0_one, L1_one]
  have : Nat.fib M < Nat.fib (M + 1) := Nat.fib_lt_fib_succ hM
  omega

end DualScale.Elenchus.Autoresearch.Known.H22
