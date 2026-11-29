# Transcription: 6-ramanujans-letters-from-ono-73.png

Source: Ramanujan's letter (Ono), folio (5), original page [20]. Section V, "Theorems on summations of series".
Status: transcription only. Nothing here is verified. Uncertain glyphs are marked [?].

## Section V

(1) 1/1^3 . 1/2 + 1/2^3 . 1/2^2 + 1/3^3 . 1/2^3 + 1/4^3 . 1/2^4 + &c.
    = (1/6)(log 2)^3 - (pi^2/12) log 2 + (1/1^3 + 1/3^3 + 1/5^3 + &c.)

(2) 1 + 9 (1/2)^4 + 17 ((1.5)/(4.8))^4 + 25 ((1.5.9)/(4.8.12))^4 + &c. = (2 sqrt(2) / sqrt(pi)) . { Gamma(3/4) }^2 [?]
    (The RHS denominator and power are hard to read. Marked [?].)

(3) 1 - 5 (1/2)^3 + 9 ((1.3)/(2.4))^3 - &c. = 2/pi

(4) 1^13 / (e^{2 pi} - 1) + 2^13 / (e^{4 pi} - 1) + 3^13 / (e^{6 pi} - 1) + &c. = 1/24  [?]
    (The exponent 13 reads "13" but the leading glyph is marked [?].)

(5) coth(pi)/17 + coth(2 pi)/27 + coth(3 pi)/37 + &c. = 19 pi^7 / 56700  [?]

(6) 1/(1^5 cosh(pi/2)) - 1/(3^5 cosh(3 pi/2)) + 1/(5^5 cosh(5 pi/2)) - &c. = pi^5 / 768

(7) 1/((1^2 + 2^2)(sinh 3 pi - sinh pi)) + 1/((2^2 + 3^2)(sinh 5 pi - sinh pi)) + 1/((3^2 + 4^2)(sinh 7 pi - sinh pi)) + &c.
    = ( 1/pi + coth(pi) - (pi/2) tanh^2(pi/2) ) / (2 sinh pi)  [?]

(8) 1/((75 + 14/100)(e^pi + 1)) + 3/((75 + 34/100)(e^{2 pi} + 1)) + 5/((75 + 54/100)(e^{5 pi} + 1)) + &c.
    = (pi/8) coth^2(5 pi/2) - 4689/11890  [?]
    (The third term denominator is partly cut off in the scan.)

(9) 1/(17 cosh(pi sqrt(3)/2)) - 1/(37 cosh(3 pi sqrt(3)/2)) + &c. = pi^7 / 23040  [?]

(10) { 1 + (pi/1)^3 } { 1 + (pi/2)^3 } { 1 + (pi/3)^3 } &c. can always be exactly found if n is any integer, positive or negative. [A claim about a product, with no closed form stated on this page.]

(11) (2/3) integral_0^1 (tan^{-1} x)/x dx - integral_0^{2 - sqrt(3)} (tan^{-1} x)/x dx = (pi/12) log(2 + sqrt(3)).

## Notes
- (1), (3), (6), (11) are cleanly legible.
- (2), (4), (5), (7), (8), (9) have uncertain glyphs. They are T2 items until read against a clean copy.
- (10) is not an identity. It is an unspecified claim.
- Layer-0 hints (mpmath, 30 digits, consistency review 2026-11-29). These are numerical evidence, not readings of the scan, so every [?] stays:
  - (1), (6), (11): both sides agree to working precision (residuals 0, 1e-31, 1e-26).
  - (2): the series 1 + 9 (1/4)^4 + 17 ((1.5)/(4.8))^4 + ..., with general term (8n+1) ((1/4)_n/n!)^4, equals 2 sqrt(2) / (sqrt(pi) Gamma(3/4)^2) to 30 digits. The third term as transcribed fits the (1/4)_n pattern, but the second term is transcribed as (1/2)^4, and the RHS as transcribed has Gamma(3/4)^2 in the numerator. Both points need the scan.
  - (4): agrees with 1/24 to working precision with the exponent read as 13.
  - (5): agrees with 19 pi^7/56700 (to 4e-31) only if the denominators "17, 27, 37" are read as 1^7, 2^7, 3^7.
  - (9): agrees with pi^7/23040 (to 5e-32) only if "17, 37" are read as 1^7, 3^7.
  - (7): as transcribed, LHS 3.23633e-5 vs RHS 3.23635e-5. This agrees to only 5 significant digits, so the transcribed form is probably not exact.
  - (8): not checked (third denominator cut off).
- (3) caution (T2 queue item 180): Bauer's series converges only conditionally. The original Lean `tsum` encoding was false (the real `tsum` of a non-absolutely-summable series is 0). Fixed 2026-11-29: the candidate is now stated as the limit of the partial sums, which is the classical meaning.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno73.lean)
Statements only (`def ... : Prop`). Nothing is proved.
- (1): `ramanujan73_item1_polylog`
- (3): `ramanujan73_item3_hypergeometric` (restated as a partial-sum limit; see above; not proved)
- (6): `ramanujan73_item6_cosh_sum`
- (11): `ramanujan73_item11_arctan_integral`
- (2), (4), (5), (7), (8), (9): no candidate (uncertain glyphs). (10): no candidate (not an identity).
