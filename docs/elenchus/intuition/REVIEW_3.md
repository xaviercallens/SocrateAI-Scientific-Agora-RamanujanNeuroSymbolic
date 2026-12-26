# Review of a pasted Lean specification ("ThreeTierMath")

Written 2026-12-26 by an AI agent. No human review. Nothing here is a novelty claim.

The owner pasted a Lean 4 specification written by another AI system (author not stated), presented as compiling
with no unfinished proof. It was compiled as given, then read against the repository.

## 1. Does it compile

No. `review_3/Paste.lean.txt` is the pasted code in one file, without the theorem
`h61_even_relations_up_to_six`, which contains an unfinished proof (`sorry`) in the text itself. Compiled with
`lake env lean` in `dualscale/lean` (Lean v4.34.0-rc2, Mathlib): exit code 1, 20 errors
(`review_3/paste_compile_messages.txt`). They are in the level-2 trace file (three `unfold`), the threshold
lemmas of the Niemeier file (`linarith`), three definitions that need `noncomputable`, the abstract involution
theorem (a `rw`), and the obstruction modulo 16 (`omega` cannot deduce the parity of a and b from a nonlinear
hypothesis; four `have ... := by ring; omega` lines). No new Lake package was created: a second copy of Mathlib
is against the disk rules of this machine, and nothing in the specification needs one.

## 2. Part by part

| Part of the specification | Verdict | What was done |
|---|---|---|
| Tier 1, level-2 trace (H62) | Sound algebra, and not yet in Lean: it is part 4 of `deep/H62.md`, listed as "not formalised". The names "Eisenstein forms of level 2" and "M₂(SL₂(ℤ)) = 0" are comments: the theorems are polynomial identities in two variables. | Proved again: `f_sum_zero`, `X_e1`, `X_e2`, `X_e3`, `G_zero`, `G_one`, `G_two`, `G_rec`. |
| Tier 1, cubic theta (I08) | Correct, and already proved as matrix statements in `IntuitionChecks.lean`. | Nothing added. |
| Tier 2, `NiemeierAnalyticData` (H71) | Not kept. The functions are arbitrary real functions, not `riemannZeta`; the field `ratio_strictMono` is the conclusion of the uniqueness theorem in disguise (rule R3). The text says "instantiate with the certified bounds of `RealZeroIntervals.lean`": that file proves sign changes, not monotonicity; the monotonicity is certified by interval computation only (H81, round 6). | Nothing added. |
| Tier 2, mass lemma (H74) | A true lemma on finite sets. It "discharges AtMost 24" only once 24 classes, the orders of their automorphism groups and the mass formula are in Lean; none is. | Kept as `eq_of_weights_saturated`, with that warning in its docstring. |
| Tier 3, abstract involution (H61) | Superseded: `H61Full.lean` proves the law itself for formal power series. | Nothing added. |
| Tier 3, `h61_direct_y2_y4_y6` | Not kept: its three hypotheses are its three conclusions multiplied by −2 (rule R3). The hypothesis of degree 4 also has a wrong sign: the exact coefficient of u⁴ in D(u)·D(−u/D(u)) − 1 is −2y₄ − y₂² + 2y₁y₃ − y₁²y₂, not −2y₄ + 2y₁y₃ + y₂(y₂ + 2y₁²). The relations themselves (y₂ = 0, y₄ = y₁y₃, y₆ = 2y₁y₅ + y₃² − y₁³y₃) are right and were already in `deep/H61.md`, from an exact computation; they are still not in Lean. | Recomputed exactly (degrees 1 to 6, generic y_k); nothing added to Lean. |
| Tier 3, obstruction for d ≡ 3 (mod 8) (H76) | Sound and more general than `H76.lean` (which has c = 1 only). | Proved again: `four_dvd_of_even`, `sq_mod_sixteen`, `norm_sq_mod_sixteen`. |
| Tier 3, witness for 2192 | Already in `H76.lean` (`eight_2192`). | Nothing added. |
| Tier 3, reduction to a threshold M₇ | Sound as a conditional statement. Its hypothesis (7 squares for every large M outside two classes modulo 16) is open, is not the conclusion in disguise, and agrees with the computation of H76 up to 4·10⁷ for M₇ = 137. It proves nothing about the converse of H76 by itself. | Proved with the definitions of `H76.lean`: `eight_suffice_of_seven_eventually`. |
| Master file, "verified by check_axioms.py and leanchecker --fresh" | Not true of the pasted text: it does not compile. | See section 3 for what was run on the new file. |

## 3. The file that was written

`dualscale/lean/DualScale/Elenchus/Autoresearch/ThreeTierChecks.lean`: 18 theorems; `lake env lean` on the author's
workstation, exit code 0, no warning; `#print axioms` shows no axiom other than `propext`, `Classical.choice`,
`Quot.sound` for each. `audit_lean.py` passes. It is in no workflow and no axiom ledger; `leanchecker` was not
run on it; nobody else has read it.

## 4. What it changes in the list of open points

- H62: the algebra of the modular reading is now in Lean; the identification of the three quantities with modular
  forms of level 2 is still not.
- H76: the converse is reduced, conditionally, to a statement on 7 squares. That statement is open.
- H71, H74, H61 (coefficient relations): unchanged.
