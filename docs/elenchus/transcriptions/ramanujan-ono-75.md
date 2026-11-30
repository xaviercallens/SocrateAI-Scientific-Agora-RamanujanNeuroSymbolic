# Transcription: 6-ramanujans-letters-from-ono-75.png

Source: Ramanujan's letter (Ono), folio (7), original page [22]. Section VII, "Theorems on approximate integration and summation of series".
Status: transcription, re-read against the image on 2026-11-29 (see the last section). Numerical agreement is evidence for a reading, not a proof.

## Section VII

(1) 1^2 log 1 + 2^2 log 2 + 3^2 log 3 + ... + x^2 log x
    = x(x+1)(2x+1)/6 . log x - x^3/9 + (1/(4 pi^2)) (1/1^3 + 1/2^3 + 1/3^3 + &c.) + x/12 - 1/(360 x) + &c.

(2) 1 + x/1! + x^2/2! + x^3/3! + ... + (x^x/x!) theta = e^x / 2
    where theta = 1/3 + 4/(135 (x + k)), where k lies between 8/45 and 2/21.
    (Re-read: the last term is x^x/x!, the denominator is 135(x + k), the second bound is 2/21. Legible.)

(3) 1 + (x/1!)^5 + (x^2/2!)^5 + (x^3/3!)^5 + &c.
    = (sqrt(5)/(4 pi^2)) . e^{5x} / (5 x^2 - x + theta), where theta vanishes when x = infinity.
    (Re-read: the denominators are factorials 1!, 2!, 3! in the old L-shaped notation, not powers of 4. Legible.)

(4) 1^2/(e^x - 1) + 2^2/(e^{2x} - 1) + 3^2/(e^{3x} - 1) + 4^2/(e^{4x} - 1) + &c.
    = (2/x^3) (1/1^3 + 1/2^3 + 1/3^3 + &c.) - 1/(12 x) + x/1440 + x^3/181440 + x^5/7257600 + x^7/159667200 + &c.
    when x is small. (Note: x may be given values from 0 to 2.)
    [Re-read: the leading coefficient is "2". It is Ramanujan's 2 (a hooked top and a flat foot, like the 2 in "2/21", "2a" and "e^x/2" on this page), and unlike his 3 in "x^3", "1^3", "3/1003^3".]

(5) 1/1001 + 1/1002^2 + 3/1003^3 + 4^2/1004^4 + 5^3/1005^5 + &c. = 1/1000 - 10^{-440} x 1.0125 nearly.
    (The numerator pattern k^{k-2} fits 1, 1, 3, 16, 125. The "nearly" claim is an approximation with a tiny stated error. Re-read: all numerals confirmed.)

(6) integral_0^a e^{-x^2} dx = sqrt(pi)/2 - e^{-a^2} / ( 2a + 1/(a + 2/(2a + 3/(a + 4/(2a + &c.)))))
    (Re-read: written in the linear notation e^{-a^2}/(2a +) 1/(a +) 2/(2a +) 3/(a +) 4/(2a + &c). Legible. A faint pencil copy of the same fraction, by another hand, stands above it with the word "print".)

(7) The coefficient of x^n in 1 / (1 - 2x + 2x^4 - 2x^9 + 2x^16 - &c.)
    = the nearest integer to (1/(4n)) { cosh(pi sqrt(n)) - sinh(pi sqrt(n)) / (pi sqrt(n)) }.

## Notes
- (1) is an Euler-Maclaurin type asymptotic. The constant is 1/(4 pi^2) times the full cube sum 1/1^3 + 1/2^3 + ... = zeta(3), and zeta(3)/(4 pi^2) = -zeta'(-2) (checked with mpmath to 30 digits). The "-1/(360 x)" term matches the B_4 correction for f(t) = t^2 log t. Layer-0 (mpmath): without the -1/(360x) term the residual is -1/(360x) + O(x^-3); with it the residual is 1.3e-7, 1.3e-10, 1.3e-13 at x = 10, 100, 1000. The statement is asymptotic, with "&c." indicating the continuation.
- (4) The Euler-Maclaurin check gives leading term 2 zeta(3)/x^3 (because the integral of t^2/(e^{xt}-1) over (0, infinity) equals 2 zeta(3)/x^3). The constant terms -1/(12x) and x/1440 match Euler-Maclaurin. The earlier pass read the coefficient as "3"; the image re-read of 2026-11-29 reads "2" (last section), so the letter and the computation agree. Layer-0 (mpmath): with 2, the full right side (through x^7/159667200) matches to 2e-16 at x = 0.2 and 9e-13 at x = 0.5.
- (5) Layer-0 (independent audit, AUDIT_2026-11-29.md section 4): 1/1000 - S = 1.01249403491e-440, consistent with "1.0125 nearly".
- (7) The n = 1 and n = 2 cases agree with the coefficient of x^n (values 2 and 4) when the RHS is evaluated numerically. The literal nearest-integer claim is nevertheless FALSE: the coefficients are the overpartition numbers, and exact computation finds 143 mismatches for n <= 200, the first at n = 20 (coefficient 7336, RHS 7336.516, which rounds to 7337). Re-checked in the 2026-11-29 consistency review. See T2 queue items 171 and 194.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno75.lean)
The candidates are statements (`def ... : Prop`) and are OPEN. The only things proved are the refutation of (7), three single cases of (2), and elementary lemmas, as listed.
- (1): `ono75_item1_square_log_sum` (residual tends to 0; weaker than the full expansion)
- (5): `ono75_item5_near_identity` (|deficit - 1.0125e-440| <= 5e-445)
- (7): `ono75_item7_nearest_integer_literal`. This is the literal reading, which is false. It must never be promoted. REFUTED in Lean (2026-11-29): `ono75_item7_nearest_integer_literal_false` proves the negation with standard axioms only. At n = 36 the coefficient is exactly 504886 (`ono75C_36`, kernel-checked) and the expression is below 504885.5 (from `ono75_exp_six_pi_lt`: exp(6 pi) < 153552940).
- (2): `ono75_item2_theta_bounds` (OPEN; for every integer x >= 1, theta(x) lies strictly between 1/3 + 4/(135(x + 8/45)) and 1/3 + 4/(135(x + 2/21)), with theta defined by `ono75Theta` and `ono75Theta_spec`). Proved for x = 1, 2, 3 only (`ono75_item2_case_one`, `_two`, `_three`).
- (3): `ono75_item3_fifth_power_series` (OPEN; theta eliminated, the statement is that (sqrt 5/(4 pi^2)) e^{5x}/(series) - (5x^2 - x) tends to 0).
- (4): `ono75_item4_lambert_square_three_terms` (OPEN; weaker than the letter: leading coefficient 2, and only the terms through x/1440).
- (6): `ono75_item6_erf_continued_fraction` (OPEN; limit of the truncations `ono75CF`). Proved: only the elementary bounds `ono75CF_ge`, `ono75CF_pos`, `ono75CF_zero_bounds`.
- These four names were read from the Lean file on 2026-11-29 (406 lines, no `sorry` found by grep); the file was not rebuilt in this pass.

## Image re-read (2026-11-29)

Method: the page image was cut into enlarged strips and the leading numeral of (4) was cropped at 8x. Each reading was then tested with mpmath (60 digits). Agreement is evidence for the reading, not a proof.

| Item | Old reading -> new reading | Numerical evidence | Legible now |
|---|---|---|---|
| (1) | unchanged | residual 1.3e-7, 1.3e-10, 1.3e-13 at x = 10, 100, 1000 (asymptotic series cut after -1/(360x)) | yes |
| (2) | "x^k/k! theta" -> "(x^x/x!) theta"; "135(k + 8)" -> "135(x + k)"; "9/21" -> "2/21" | theta(x) solved from the defining equation for every integer x from 0 to 1000 and k(x) = 4/(135(theta - 1/3)) - x computed: k(0) = 8/45 exactly (to 30 digits, with 0^0 = 1), k(1) = 0.148097907697, k(2) = 0.126931735137, k(10) = 0.102363095355, k(100) = 0.0959625901765, k(1000) = 0.0953106465037, and 2/21 = 0.0952380952381. For x = 1..1000, k is strictly decreasing and always inside (2/21, 8/45); x (k(x) - 2/21) is 0.07245 at x = 100 and 0.07255 at x = 1000, consistent with k -> 2/21. The old reading is not viable: 9/21 = 0.4286 is far from every k(x), and with "k + 8" the value needed at x = 10 would be k = 2.10. Only integer x was tested. | yes |
| (3) | "(x/4)^5, (x^2/4^2)^5, (x^3/4^3)^5" -> "(x/1!)^5, (x^2/2!)^5, (x^3/3!)^5"; [?] removed from the right side | theta(x) solved from the formula by direct summation: 5.702e-3, 1.253e-3, 2.421e-4, 4.808e-5, 1.2005e-5, 2.4002e-6 at x = 5, 20, 100, 500, 2000, 10000; x theta(x) = 0.02851, 0.02506, 0.02421, 0.02404, 0.02401, 0.024002, so theta vanishes like about 0.024/x. With the old reading the left side is a geometric series (1.311 at x = 3) against a right side of 4408.5: not viable. | yes |
| (4) | leading coefficient "3" -> "2" | with 2: residual 4.4e-19, 2.3e-16, 8.8e-13, 4.9e-10, 4.1e-7 at x = 0.1, 0.2, 0.5, 1, 2 (series cut after x^7/159667200). With 3: residual -1202, -150, -9.6, -1.2, -0.15. The five stated coefficients -1/12, 1/1440, 1/181440, 1/7257600, 1/159667200 equal the Euler-Maclaurin values B_m zeta(-1-m)/m! for m = 0, 2, 4, 6, 8 to 12 digits. | yes |
| (5) | unchanged ([?] removed) | not recomputed in this pass; the earlier audit (520 digits, T2 queue items 172 and 195) found the deficit 1.01249403491e-440 | yes |
| (6) | reconstruction marked [?] -> read directly: 2a + 1/(a + 2/(2a + 3/(a + 4/(2a + &c)))) | truncation at depth 40000 (depth 20000 gives the same 60 digits): left minus right is 4e-62 at a = 1/2 and 0 at a = 1, 2, 3 | yes |
| (7) | unchanged | coefficients 1, 2, 4, 8, 14, 24, 40, 64 recomputed exactly; the literal nearest-integer claim fails first at n = 20 and at 28 values of n <= 60 (20, 21, 23, 24, 26, 27, ...). The reading is right; the literal statement is false (already refuted in Lean). | yes (false as written) |

Summary: 5 items agree numerically as read ((1), (2), (3), (4), (6)); (7) is false as written; (5) was not recomputed here; none is unreadable. The earlier "illegible" verdict on (2), (3), (6) and the "3" in (4) were reading errors of the first pass, not defects of the page.
