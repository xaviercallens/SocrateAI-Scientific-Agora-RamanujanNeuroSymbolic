# Transcription: 6-ramanujans-letters-from-ono-73.png

Source: Ramanujan's letter (Ono), folio (5), original page [20]. Section V, "Theorems on summations of series; e.g.".
Status: transcription, re-read against the image on 2026-11-29 (see the last section). Numerical agreement is evidence for a reading, not a proof. Nothing here is proved.

## Section V

(1) 1/1^3 . 1/2 + 1/2^3 . 1/2^2 + 1/3^3 . 1/2^3 + 1/4^3 . 1/2^4 + &c.
    = (1/6)(log 2)^3 - (pi^2/12) log 2 + (1/1^3 + 1/3^3 + 1/5^3 + &c.)

(2) 1 + 9 (1/4)^4 + 17 ((1.5)/(4.8))^4 + 25 ((1.5.9)/(4.8.12))^4 + &c. = 2 sqrt(2) / ( sqrt(pi) . { Gamma(3/4) }^2 )
    (Re-read: second term is (1/4)^4; sqrt(pi) and { Gamma(3/4) }^2 are both under the fraction bar.)

(3) 1 - 5 (1/2)^3 + 9 ((1.3)/(2.4))^3 - &c. = 2/pi

(4) 1^13 / (e^{2 pi} - 1) + 2^13 / (e^{4 pi} - 1) + 3^13 / (e^{6 pi} - 1) + &c. = 1/24
    (Re-read: the exponent is 13 on all three terms; legible.)

(5) coth(pi)/1^7 + coth(2 pi)/2^7 + coth(3 pi)/3^7 + &c. = 19 pi^7 / 56700

(6) 1/(1^5 cosh(pi/2)) - 1/(3^5 cosh(3 pi/2)) + 1/(5^5 cosh(5 pi/2)) - &c. = pi^5 / 768

(7) 1/((1^2 + 2^2)(sinh 3 pi - sinh pi)) + 1/((2^2 + 3^2)(sinh 5 pi - sinh pi)) + 1/((3^2 + 4^2)(sinh 7 pi - sinh pi)) + &c.
    = ( 1/pi + coth(pi) - (pi/2) tanh^2(pi/2) ) / (2 sinh pi)
    (Re-read: every glyph is legible and the ink says "sinh" in all three denominators. As written the identity is numerically FALSE; see the last section.)

(8) 1/((25 + 1^4/100)(e^pi + 1)) + 3/((25 + 3^4/100)(e^{3 pi} + 1)) + 5/((25 + 5^4/100)(e^{5 pi} + 1)) + &c.
    = (pi/8) coth^2(5 pi/2) - 4689/11890
    (Re-read: 25, not 75; 1^4, 3^4, 5^4 over 100; e^{3 pi} in the second term. The third term runs off the right edge of the scan after "(e^{5 pi} +"; the closing "1)" is not visible. As written the right side has the wrong SIGN; see the last section.)

(9) 1/(1^7 cosh(pi sqrt(3)/2)) - 1/(3^7 cosh(3 pi sqrt(3)/2)) + &c. = pi^7 / 23040

(10) { 1 + (n/1)^3 } { 1 + (n/2)^3 } { 1 + (n/3)^3 } &c. can always be exactly found if n is any integer positive or negative. [A claim about a product, with no closed form stated on this page. Re-read: the letter in the numerators is n, not pi.]

(11) (2/3) integral_0^1 (tan^{-1} x)/x dx - integral_0^{2 - sqrt(3)} (tan^{-1} x)/x dx = (pi/12) log(2 + sqrt(3)).

## Notes
- After the image re-read of 2026-11-29 every item on this page is legible; no [?] remains. (7) and (8) are legible but numerically false as written (last section).
- (10) is not an identity. It is an unspecified claim.
- Earlier Layer-0 hints (mpmath, 30 digits, consistency review 2026-11-29), kept for the record. They were written before the image re-read, which has since confirmed the readings they suggested for (2), (5), (9):
  - (1), (6), (11): both sides agree to working precision (residuals 0, 1e-31, 1e-26).
  - (2): the series 1 + 9 (1/4)^4 + 17 ((1.5)/(4.8))^4 + ..., with general term (8n+1) ((1/4)_n/n!)^4, equals 2 sqrt(2) / (sqrt(pi) Gamma(3/4)^2) to 30 digits. The third term as transcribed fits the (1/4)_n pattern, but the second term is transcribed as (1/2)^4, and the RHS as transcribed has Gamma(3/4)^2 in the numerator. Both points need the scan.
  - (4): agrees with 1/24 to working precision with the exponent read as 13.
  - (5): agrees with 19 pi^7/56700 (to 4e-31) only if the denominators "17, 27, 37" are read as 1^7, 2^7, 3^7.
  - (9): agrees with pi^7/23040 (to 5e-32) only if "17, 37" are read as 1^7, 3^7.
  - (7): as transcribed, LHS 3.23633e-5 vs RHS 3.23635e-5. This agrees to only 5 significant digits, so the transcribed form is probably not exact.
  - (8): not checked at that time (third denominator cut off). Checked in the image re-read below.
- (3) caution (T2 queue item 180): Bauer's series converges only conditionally. The original Lean `tsum` encoding was false (the real `tsum` of a non-absolutely-summable series is 0). Fixed 2026-11-29: the candidate is now stated as the limit of the partial sums, which is the classical meaning.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno73.lean)
Statements only (`def ... : Prop`). Nothing is proved.
- (1): `ramanujan73_item1_polylog`
- (3): `ramanujan73_item3_hypergeometric` (restated as a partial-sum limit; see above; not proved)
- (6): `ramanujan73_item6_cosh_sum`
- (11): `ramanujan73_item11_arctan_integral`
- (2), (4), (5), (9): no candidate written yet. They are now legible and agree numerically (last section), so they are ready for a T2 statement.
- (7), (8): no candidate. They are numerically false as written; a candidate of the literal text must not be promoted. (10): no candidate (not an identity).

## Image re-read (2026-11-29)

Method: the page image was cut into enlarged strips and the doubtful regions were cropped at 3x to 4x. Each reading was then tested with mpmath at 40 digits (script kept in the session scratch directory, not in the repository). Agreement is evidence for the reading, not a proof.

| Item | Old reading -> new reading | Numerical evidence | Legible now |
|---|---|---|---|
| (1) | unchanged | Li_3(1/2) vs right side: residual 1e-41 | yes |
| (2) | second term (1/2)^4 -> (1/4)^4; RHS (2 sqrt 2/sqrt pi) Gamma(3/4)^2 -> 2 sqrt 2 / (sqrt pi Gamma(3/4)^2) | sum (8n+1)((1/4)_n/n!)^4 = 1.0626798999168436511...; new RHS agrees, residual 5e-41; old RHS is 2.396 (off by 1.33) | yes |
| (3) | unchanged | alternating sum of (-1)^n (4n+1)((1/2)_n/n!)^3 vs 2/pi: residual 0 at 40 digits (conditionally convergent; summed with an alternating-series accelerator) | yes |
| (4) | [?] removed; exponent 13 confirmed | residual 0 at 40 digits against 1/24 | yes |
| (5) | denominators 17, 27, 37 -> 1^7, 2^7, 3^7 | residual 2e-41 against 19 pi^7/56700 | yes |
| (6) | unchanged | residual 6e-42 | yes |
| (7) | [?] removed; no glyph changed | FALSE as written: LHS 3.236329522121e-5, RHS 3.236352078421e-5, difference 2.26e-10 (relative 7e-6). If "sinh" is replaced by "cosh" in the three denominators, i.e. 1/((k^2+(k+1)^2)(cosh((2k+1) pi) - cosh pi)), the sum equals the stated right side to 40 digits. The ink reads "sinh" each time (three crops), so the reading is not altered. Either a slip of the pen in the letter or a different intended formula; not decided here. | yes (false as written) |
| (8) | 75 -> 25; 14/100, 34/100, 54/100 -> 1^4/100, 3^4/100, 5^4/100; e^{2 pi} -> e^{3 pi} | With the new reading LHS = +0.001665694195127834328346934 and the written RHS = -0.001665694195127834328346934: equal in absolute value to 40 digits, opposite in sign. So the terms are now read correctly, and the right side as written, (pi/8) coth^2(5 pi/2) - 4689/11890, has the wrong sign (the true value is 4689/11890 - (pi/8) coth^2(5 pi/2)). The ink is clear: "pi/8 coth^2 5pi/2 - 4689/11890". With the old reading (75, e^{2 pi}) the absolute values do not agree either (5.55e-4). | yes (sign false as written); end of third term off the scan edge |
| (9) | denominators 17, 37 -> 1^7, 3^7 | residual 3e-42 against pi^7/23040 | yes |
| (10) | (pi/1)^3, (pi/2)^3, (pi/3)^3 -> (n/1)^3, (n/2)^3, (n/3)^3 | Not an identity. Test of the claim for positive n only: the product equals 1/(Gamma(1+n) Gamma(1+n w) Gamma(1+n w^2)), w = e^{2 pi i/3}, for n = 1, 2, 3 (residual <= 4e-40), and for n = 1 it equals cosh(pi sqrt 3/2)/pi (residual 0). For a negative integer n the factor with k = -n is zero. The general "exactly found" claim was not otherwise tested. | yes |
| (11) | unchanged | residual 6e-42 | yes |

Summary: 9 items agree numerically as read ((1)-(6), (9), (10) for n = 1, 2, 3, (11)); 2 items are numerically false as written ((7), (8)); none is unreadable.
