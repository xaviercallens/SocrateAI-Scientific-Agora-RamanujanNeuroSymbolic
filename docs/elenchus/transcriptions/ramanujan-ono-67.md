# Transcription: 6-ramanujans-letters-from-ono-67.png

Source: Ramanujan's letter of 1913 (Ono, "Ramanujan's Letters", section XI). Folio marked (11), original page [15]. Pencil note at the top: "[misbound: should follow f 19]".
Status: transcription re-read against the image on 2026-11-29 (see the last section). Readings are checked numerically where a value is stated; a numerical check is evidence for a reading, not a proof. No uncertain glyph remains on this page.

## Section XI (text)

I have got theorems on divergent series, theorems to calculate the convergent values corresponding to the divergent series viz.

- (a) 1 - 2 + 3 - 4 + &c. = 1/4
- (b) 1 - 1! + 2! - 3! + &c. = .596.... (The ink has the old factorial sign, an L-shaped bracket under the numeral: |1, |2, |3 with an underline.)
- (c) 1 + 2 + 3 + 4 + &c. = -1/12
- (d) 1^3 + 2^3 + 3^3 + &c. = 1/120

Theorems to calculate such values for any given series (say 1 - 1^1 + 2^2 - 3^3 + 4^4 - 5^5 + &c), and the meaning of such values.

I have also [struck out: written statements dealing] dealt with such questions "When to use, where to use, and how to use such values; where do they fail and where do they not?"

I have also given meanings to the fractional and negative no of terms in a series as well as in a product, and I have got theorems to calculate such values exactly and approximately. Many wonderful results have been got from such theorems; e.g.

(e) 1/n + (1/2)^2 . 1/(n+1) + (1.3/2.4)^2 . 1/(n+2) + (1.3.5/2.4.6)^2 . 1/(n+3) + &c.
    = { Gamma(n) / Gamma(n + 1/2) }^2 { 1 + (1/2)^2 + (1.3/2.4)^2 + &c. to n terms }

(Read as: the left side has successive terms ((1/2)_k / k!)^2 / (n+k) for k = 0, 1, 2, ...; the right side has the Gamma ratio squared times the first n terms of 1 + (1/2)^2 + (1.3/2.4)^2 + ..., that is ((1/2)_k/k!)^2 for k = 0..n-1. The words "to n terms" are clear in the ink.)

It is even possible to find the true value in the cases in which the use of divergent series fails by finding the diffce [= difference] between the true and apparent values.

## Notes
- Items (a), (c), (d) are regularized values. Their meaning depends on the summation method (Abel for (a); zeta regularization for (c) and (d)). This is a T2 question.
- Item (b) is legible: it is Euler's series 1 - 1! + 2! - 3! + ... (see the re-read section).
- Item (e): the finite-sum extent on the right side was earlier marked ambiguous (T2 queue). Layer-0 check (mpmath, 30 digits, consistency review 2026-11-29): with the finite sum over k = 0..n-1, both sides agree to 30 digits at n = 1 (both equal 4/pi), n = 2 and n = 3. Re-read 2026-11-29: the scan says "to n terms", which is exactly k = 0..n-1, so the [?] is removed.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno67.lean)
All three statements are PROVED in Lean from Mathlib (no hypotheses, axioms or `sorry`; `#print axioms` shows only propext, Classical.choice, Quot.sound). What is proved is the formal reading: an Abel sum for (a), zeta values for (c), (d). That these are the regularizations Ramanujan intended is an interpretation, not a theorem.
- (a): `ramanujan67_abel_one_minus_two_plus`, proved by `ramanujan67_abel_one_minus_two_plus_proof` (closed form 1/(1+r)^2 for |r| < 1, then the limit r -> 1-)
- (c): `ramanujan67_zeta_natural_sum`, proved by `ramanujan67_zeta_natural_sum_proof` (zeta(-1) = -B_2/2)
- (d): `ramanujan67_zeta_cube_sum`, proved by `ramanujan67_zeta_cube_sum_proof` (zeta(-3) = B_4/4 with B_4 = -1/30)
- (b): no candidate yet. The item is now legible (1 - 1! + 2! - 3! + ... = .596...); a candidate would need a stated summation method (Borel sum, equal to integral_0^infinity e^{-t}/(1+t) dt). (e): no candidate yet; the reading is now fixed (finite sum over k = 0..n-1, n a positive integer).

## Image re-read (2026-11-29)
Method: the whole image was read, then the display lines were cropped and enlarged 2x to 3x. Checks use mpmath at 40 digits.

| Item | Old reading | New reading | Numerical evidence | Legible now |
|---|---|---|---|---|
| (a) | 1 - 2 + 3 - 4 + &c = 1/4 | unchanged | lim_{r->1-} 1/(1+r)^2 - 1/4 = 0 | yes |
| (b) | 1 - 1^1 + 1^2 - 1^3 + &c = .596... [?] | 1 - 1! + 2! - 3! + &c = .596.... (old factorial sign under 1, 2, 3) | Borel sum = integral_0^inf e^{-t}/(1+t) dt = e E_1(1) = 0.59634736232319407434...; the two evaluations agree to 40 digits and match .596 | yes |
| (c) | 1 + 2 + 3 + 4 + &c = -1/12 | unchanged | zeta(-1) + 1/12 = 0 at 40 digits | yes |
| (d) | 1^3 + 2^3 + 3^3 + &c = 1/120 | unchanged | zeta(-3) - 1/120 = 0 at 40 digits | yes |
| "say" series | 1 - 1^r + 2^r - 3^r + 4^r - 5^r + &c | 1 - 1^1 + 2^2 - 3^3 + 4^4 - 5^5 + &c (exponent equals base in each term) | no value is stated on the page, so there is nothing to test | yes |
| (e) | finite sum extent k = 0..n-1 [?] | "to n terms" = k = 0..n-1, no doubt in the ink | n = 1, 2, 3, 4, 5, 7: residual at most 1.2e-41. The alternative k = 0..n fails (residual -0.318 at n = 1, -0.0796 at n = 2) | yes |

Other corrections to the text: "written statements dealing" is struck out and replaced by "dealt"; "difference" is written "diffce"; there is an ink blot after "It is even possible".
Not tested: the meaning of the regularized values (summation method) remains an interpretation question for T2.
