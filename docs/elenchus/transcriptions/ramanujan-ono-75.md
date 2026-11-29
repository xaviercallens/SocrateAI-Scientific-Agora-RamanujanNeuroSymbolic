# Transcription: 6-ramanujans-letters-from-ono-75.png

Source: Ramanujan's letter (Ono), folio (7), original page [22]. Section VII, "Theorems on approximate integration and summation of series".
Status: transcription only. Nothing here is verified. Uncertain glyphs are marked [?].

## Section VII

(1) 1^2 log 1 + 2^2 log 2 + 3^2 log 3 + ... + x^2 log x
    = x(x+1)(2x+1)/6 . log x - x^3/9 + (1/(4 pi^2)) (1/1^3 + 1/2^3 + 1/3^3 + &c.) + x/12 - 1/(360 x) + &c.

(2) 1 + x/1 + x^2/2! + x^3/3! + ... + x^k/k! theta = e^x / 2  [?]
    where theta = 1/3 + 4/(135 (k + 8)) [?] ; where k lies between 8/45 and 9/21 [?].
    (The denominators and the range for k are hard to read. Marked [?].)

(3) 1 + (x/4)^5 + (x^2/4^2)^5 + (x^3/4^3)^5 + &c. [?]
    = (sqrt(5)/(4 pi^2)) . e^{5x} / (5 x^2 - x + theta), where theta vanishes when x = infinity. [?]

(4) 1^2/(e^x - 1) + 2^2/(e^{2x} - 1) + 3^2/(e^{3x} - 1) + 4^2/(e^{4x} - 1) + &c.
    = (3/x^3) (1/1^3 + 1/2^3 + 1/3^3 + &c.) - 1/(12 x) + x/1440 + x^3/181440 + x^5/7257600 + x^7/159667200 + &c.
    when x is small. (Note: x may be given values from 0 to 2.)
    [The leading coefficient is read as "3" and is marked as a T2 item below.]

(5) 1/1001 + 1/1002^2 + 3/1003^3 + 4^2/1004^4 + 5^3/1005^5 + &c. = 1/1000 - 10^{-440} x 1.0125 nearly.
    (The numerator pattern k^{k-2} fits 1, 1, 3, 16, 125. The "nearly" claim is an approximation with a tiny stated error. [?])

(6) integral_0^a e^{-x^2} dx = sqrt(pi)/2 - e^{-a^2} / ( 2a + 1/(a + 2/(2a + 3/(a + &c.)))) [?]
    (The continued-fraction display is partly illegible. The shape shown is a reconstruction. Marked [?].)

(7) The coefficient of x^n in 1 / (1 - 2x + 2x^4 - 2x^9 + 2x^16 - &c.)
    = the nearest integer to (1/(4n)) { cosh(pi sqrt(n)) - sinh(pi sqrt(n)) / (pi sqrt(n)) }.

## Notes
- (1) is an Euler-Maclaurin type asymptotic. The constant is 1/(4 pi^2) times the full cube sum 1/1^3 + 1/2^3 + ... = zeta(3), and zeta(3)/(4 pi^2) = -zeta'(-2) (checked with mpmath to 30 digits). The "-1/(360 x)" term matches the B_4 correction for f(t) = t^2 log t. Layer-0 (mpmath): without the -1/(360x) term the residual is -1/(360x) + O(x^-3); with it the residual is 1.3e-7, 1.3e-10, 1.3e-13 at x = 10, 100, 1000. The statement is asymptotic, with "&c." indicating the continuation.
- (4) The Euler-Maclaurin check gives leading term 2 zeta(3)/x^3 (because the integral of t^2/(e^{xt}-1) over (0, infinity) equals 2 zeta(3)/x^3). The constant terms -1/(12x) and x/1440 match Euler-Maclaurin. The coefficient "3" as read disagrees with "2". Layer-0 (mpmath): with 2, the full right side as transcribed (through x^7/159667200) matches to 2e-16 at x = 0.2 and 9e-13 at x = 0.5. This is a T2 item and no candidate is written for it.
- (5) Layer-0 (independent audit, AUDIT_2026-11-29.md section 4): 1/1000 - S = 1.01249403491e-440, consistent with "1.0125 nearly".
- (7) The n = 1 and n = 2 cases agree with the coefficient of x^n (values 2 and 4) when the RHS is evaluated numerically. The literal nearest-integer claim is nevertheless FALSE: the coefficients are the overpartition numbers, and exact computation finds 143 mismatches for n <= 200, the first at n = 20 (coefficient 7336, RHS 7336.516, which rounds to 7337). Re-checked in the 2026-11-29 consistency review. See T2 queue items 171 and 194.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno75.lean)
Statements only (`def ... : Prop`). Nothing is proved.
- (1): `ono75_item1_square_log_sum` (residual tends to 0; weaker than the full expansion)
- (5): `ono75_item5_near_identity` (|deficit - 1.0125e-440| <= 5e-445)
- (7): `ono75_item7_nearest_integer_literal`. This is the literal reading, which is false. It must never be promoted. REFUTED in Lean (2026-11-29): `ono75_item7_nearest_integer_literal_false` proves the negation with standard axioms only. At n = 36 the coefficient is exactly 504886 (`ono75C_36`, kernel-checked) and the expression is below 504885.5 (from `ono75_exp_six_pi_lt`: exp(6 pi) < 153552940).
- (2), (3), (6): no candidate (illegible). (4): no candidate (leading coefficient disputed).
