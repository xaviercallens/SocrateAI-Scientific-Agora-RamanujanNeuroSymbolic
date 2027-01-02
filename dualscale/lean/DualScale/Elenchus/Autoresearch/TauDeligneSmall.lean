import DualScale.Elenchus.Autoresearch.TauStabilisation

/-!
# Deligne's bound at p = 2 and p = 3, for the `tau` defined from Δ

`TauCongruences.tau n` is the coefficient of `qⁿ` in `Δ = q ∏_{m ≥ 1} (1 - q^m)^24`. Its values
`tau 2 = -24` (`TauCongruences.tau_two`) and `tau 3 = 252` (`TauStabilisation.tau_three`) are derived
there from Δ. This file checks Deligne's bound `τ(p)² ≤ 4 p¹¹` at these two primes, as arithmetic on
those derived values.

What this is: two finite checks. What this is not: Deligne's theorem (Publ. Math. IHÉS 43, 1974),
which is not formalised here, at any other prime.

Negative control: with `p⁷` in place of `p¹¹` the inequality fails at `p = 2` (`576 > 512`), so the
check depends on the value of `τ(2)` and is not true for every integer.

Written by an AI (Claude), 2 January 2027. No tier is set by this file.
-/

namespace DualScale.Elenchus.Autoresearch.TauDeligneSmall

open DualScale.Elenchus.Autoresearch

theorem deligne_two : (TauCongruences.tau 2) ^ 2 ≤ 4 * (2 : ℤ) ^ 11 := by
  rw [TauCongruences.tau_two]; norm_num

theorem deligne_three : (TauCongruences.tau 3) ^ 2 ≤ 4 * (3 : ℤ) ^ 11 := by
  rw [TauStabilisation.tau_three]; norm_num

theorem neg_ctrl_exponent_seven : ¬ (TauCongruences.tau 2) ^ 2 ≤ 4 * (2 : ℤ) ^ 7 := by
  rw [TauCongruences.tau_two]; norm_num

end DualScale.Elenchus.Autoresearch.TauDeligneSmall
