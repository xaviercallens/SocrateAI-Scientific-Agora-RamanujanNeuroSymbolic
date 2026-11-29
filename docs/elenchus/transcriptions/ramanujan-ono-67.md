# Transcription: 6-ramanujans-letters-from-ono-67.png

Source: Ramanujan's letter of 1913 (Ono, "Ramanujan's Letters", section XI). Folio marked (11), original page [15].
Status: transcription only. Nothing here is verified. Uncertain glyphs are marked [?].

## Section XI (text)

I have got theorems on divergent series, theorems to calculate the convergent values corresponding to the divergent series viz.

- (a) 1 - 2 + 3 - 4 + &c. = 1/4
- (b) 1 - 1^1 + 1^2 - 1^3 + &c. = .596... [?] (the base of the second term is hard to read; it may be 1 - u + u^2 - u^3 with u unclear)
- (c) 1 + 2 + 3 + 4 + &c. = -1/12
- (d) 1^3 + 2^3 + 3^3 + &c. = 1/120

Theorems to calculate such values for any given series (say 1 - 1^r + 2^r - 3^r + 4^r - 5^r + &c.), and the meaning of such values.

I have also written statements dealing with such questions: "When to use, where to use, and how to use such values; where do they fail and where do they not?"

I have also given meanings to the fractional and negative no of terms in a series as well as in a product, and I have got theorems to calculate such values exactly and approximately. Many wonderful results have been got from such theorems; e.g.

(e) 1/n + (1/2)^2 . 1/(n+1) + (1.3/2.4)^2 . 1/(n+2) + (1.3.5/2.4.6)^2 . 1/(n+3) + &c.
    = { Gamma(n) / Gamma(n + 1/2) }^2 { 1 + (1/2)^2 + (1.3/2.4)^2 + &c. to n terms }

(Read as: the left side has successive terms ((1/2)_k / k!)^2 / (n+k) for k = 0, 1, 2, ...; the right side has the Gamma ratio squared times a finite sum of ((1/2)_k/k!)^2 for k = 0..n-1 [?].)

It is even possible to find the true value in the cases in which the use of divergent series fails by finding the difference between the true and apparent values.

## Notes
- Items (a), (c), (d) are regularized values. Their meaning depends on the summation method (Abel for (a); zeta regularization for (c) and (d)). This is a T2 question.
- Item (b) is not confidently readable.
- Item (e) has an ambiguous finite-sum extent on the right side; see the T2 queue. Layer-0 check (mpmath, 30 digits, consistency review 2026-11-29): with the finite sum over k = 0..n-1, both sides agree to 30 digits at n = 1 (both equal 4/pi), n = 2 and n = 3. This is numerical support for that reading, not a reading of the scan, so the [?] stays.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno67.lean)
All three statements are PROVED in Lean from Mathlib (no hypotheses, axioms or `sorry`; `#print axioms` shows only propext, Classical.choice, Quot.sound). What is proved is the formal reading: an Abel sum for (a), zeta values for (c), (d). That these are the regularizations Ramanujan intended is an interpretation, not a theorem.
- (a): `ramanujan67_abel_one_minus_two_plus`, proved by `ramanujan67_abel_one_minus_two_plus_proof` (closed form 1/(1+r)^2 for |r| < 1, then the limit r -> 1-)
- (c): `ramanujan67_zeta_natural_sum`, proved by `ramanujan67_zeta_natural_sum_proof` (zeta(-1) = -B_2/2)
- (d): `ramanujan67_zeta_cube_sum`, proved by `ramanujan67_zeta_cube_sum_proof` (zeta(-3) = B_4/4 with B_4 = -1/30)
- (b): no candidate (not legible). (e): no candidate (finite-sum extent ambiguous).
