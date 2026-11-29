# Transcription: 6-ramanujans-letters-from-ono-76.png

Source: Ramanujan's letter (Ono), folio (9), original page [23]. Section IX, "Theorems on Continued Fractions. A few examples are:".
Status: transcription, re-read against the image on 2026-11-29 (see the last section). Numerical agreement is evidence for a reading, not a proof. Nothing here is proved.

## Section IX

(1) 4/(x +) 1^2/(2x +) 3^2/(2x +) 5^2/(2x +) 7^2/(2x +) &c.
    = { Gamma((x+1)/4) / Gamma((x+3)/4) }^2

(2) If P = [ Gamma((x+m+n+1)/4) Gamma((x+m-n+1)/4) / ( Gamma((x-m+n+1)/4) Gamma((x-m-n+1)/4) ) ]
          x [ Gamma((x-m+n+3)/4) Gamma((x-m-n+3)/4) / ( Gamma((x+m+n+3)/4) Gamma((x+m-n+3)/4) ) ], then
    (1 - P)/(1 + P) = m/(x +) (1^2 - n^2)/(x +) (2^2 - m^2)/(x +) (3^2 - n^2)/(x +) (4^2 - m^2)/(x +) &c.
    [Re-read: the subtracted squares alternate n^2, m^2, n^2, m^2. The earlier pass read m^2 everywhere. Legible.]

(3) If z = 1 + (1/2)^2 x + (1.3/2.4)^2 x^2 + &c.
    and y = (pi/2) . [ 1 + (1/2)^2 (1-x) + (1.3/2.4)^2 (1-x)^2 + &c. ] / [ 1 + (1/2)^2 x + (1.3/2.4)^2 x^2 + &c. ], then
    1/((1 + a^2) cosh y) + 1/((1 + 9 a^2) cosh 3y) + 1/((1 + 25 a^2) cosh 5y) + &c.
    = (1/2) . z sqrt(x) / ( 1 + (a z)^2 / ( 1 + (2 a z)^2 x / ( 1 + (3 a z)^2 / ( 1 + (4 a z)^2 x / (1 + &c.) ) ) ) )
    a being any quantity.
    (Re-read: written in the linear notation (1/2) . z sqrt(x)/(1 +) (az)^2/(1 +) (2az)^2 x/(1 +) (3az)^2/(1 +) (4az)^2 x/(1 + &c). The nesting above is what the ink shows. Legible.)

(4) If u = x / (1 +) x^5 / (1 +) x^10 / (1 +) x^15 / (1 +) x^20 / (1 +) &c.
    and v = x^{1/5} / (1 +) x / (1 +) x^2 / (1 +) x^3 / (1 +) &c.
    then v^5 = u . (1 - 2u + 4u^2 - 3u^3 + u^4) / (1 + 3u + 4u^2 + 2u^3 + u^4).
    (Re-read: the first numerator of v is the fifth root of x, written as a radical sign with a small 5 in its crook; the earlier pass took it for "5/x". The numerator of the quotient begins 1 - 2u: the glyph is Ramanujan's 2, the same as in "2u^3" below it.)

(5) 1 / (1 +) e^{-2 pi} / (1 +) e^{-4 pi} / (1 +) e^{-6 pi} / (1 +) &c.
    = ( sqrt( (5 + sqrt(5))/2 ) - (sqrt(5) + 1)/2 ) . ( e^{2 pi} )^{1/5}.

(6) 1 / (1 -) e^{-pi} / (1 +) e^{-2 pi} / (1 -) e^{-3 pi} / (1 +) &c.
    = ( sqrt( (5 - sqrt(5))/2 ) - (sqrt(5) - 1)/2 ) . ( e^{pi} )^{1/5}.
    [Re-read: the signs are legible and alternate, 1/(1 -) e^{-pi}/(1 +) e^{-2 pi}/(1 -) e^{-3 pi}/(1 + &c), exactly as transcribed. In nested form this is 1/(1 - e^{-pi}/(1 + e^{-2 pi}/(1 - e^{-3 pi}/(1 + ...)))).]

(7) 1 / (1 +) e^{-pi sqrt(n)} / (1 +) e^{-2 pi sqrt(n)} / (1 +) e^{-3 pi sqrt(n)} / (1 +) &c. can be exactly found if n be any positive rational quantity.
    [A claim with no closed form stated. Legible. Below it, at the bottom right, a faint pencil note in another hand reads "[f.11, misbound, should follow here]" [?] (pencil, low contrast; "f.11" and "should follow here" are fairly clear, "misbound" is the likely middle word). The pencil word "omit" appears twice in the left margin, beside the second half of (2) and beside (3); a library stamp "UNIVERSITY LIBRARY CAMBRIDGE, 23 JY 1940" is at the right of (3).]

## Notes
- (1) is a Ramanujan-type continued fraction for a ratio of Gamma functions. T2 numeric check.
- (4) involves Rogers-Ramanujan-type continued fractions in u and v. The first pass read the numerator as 1 - 3u + 4u^2 - 3u^3 + u^4 and v as "(5/x)/(1 + ...)" (T2 queue item 178). The image re-read of 2026-11-29 reads 1 - 2u + 4u^2 - 3u^3 + u^4 and v = x^{1/5}/(1 + x/(1 + ...)), and that reading agrees numerically (last section).
- (5) and (6) are the Rogers-Ramanujan continued fraction values at q = e^{-2 pi} and q = e^{-pi} (with signs). The two RHS forms are legible. The fifth-root prefactor is e^{2pi/5} and e^{pi/5} respectively. Layer-0 (mpmath, depth 80, 40 digits, consistency review 2026-11-29): (5) agrees to working precision. (6) agrees to 2e-41 with numerators (-1)^k e^{-k pi}. The all-plus pattern gives 0.95865018, not 1.04507772. So the stated value supports the alternating reading (T2 queue item 196). The image re-read of 2026-11-29 confirms that the ink shows the alternating signs; the [?] is removed.
- (7) is a claim, not an identity.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno76.lean)
Statements only (`def ... : Prop`), using the truncation `ono76CF`. Nothing is proved.
- (1): `ono76_item1_gamma_cf` (for x > 0)
- (5): `ono76_item5_rogers_ramanujan_2pi`
- (6): `ono76_item6_rogers_ramanujan_pi` (alternating signs)
- (2), (3), (4): no candidate written yet. They are now legible and agree numerically (last section), so they are ready for a T2 statement. (2) and (3) need hypotheses for convergence, which the letter does not give. (7): no candidate (no closed form).

## Image re-read (2026-11-29)

Method: the page image was cut into enlarged strips; the continued fraction of (2), the two lines of v in (4) and the pencil note under (7) were cropped at 4x to 6x. Each reading was then tested with mpmath (30 to 60 digits). Continued fractions were evaluated as finite truncations from the bottom up, at two depths, to see the convergence. Agreement is evidence for the reading, not a proof.

| Item | Old reading -> new reading | Numerical evidence | Legible now |
|---|---|---|---|
| (1) | unchanged | truncation minus right side: -3e-44 at x = 9 (depth 60000), -7e-29 at x = 5.5 (depth 80000), -2e-16 at x = 3 (depth 80000; convergence is slow for small x, and the error shrinks as the depth grows) | yes |
| (2) | partial numerators 1^2 - m^2, 2^2 - m^2, 3^2 - m^2, 4^2 - m^2 -> 1^2 - n^2, 2^2 - m^2, 3^2 - n^2, 4^2 - m^2 (alternating) | x = 6, m = 0.3, n = 0.7: residual -9e-32 at depth 80000 (-4e-28 at depth 20000); x = 8, m = 1.4, n = 2.6: residual 3e-40. With the old reading (m^2 everywhere) the residuals are -4.9e-4 and -1.4e-2 and do not shrink with depth, so the old reading is false. | yes |
| (3) | [?] removed; no glyph changed ("where a is any quantity" -> "a being any quantity") | x = 0.3, a = 0.5: both sides 0.23567274919567554539; x = 0.6, a = 0.2: both 0.45526521083940630006; residual 5e-32 at 30 digits, the same at depths 20000 and 200000 | yes |
| (4) | v = "(5/x)/(1 +) ..." -> v = x^{1/5}/(1 +) x/(1 +) x^2/(1 +) ...; numerator "1 - 3u + ..." -> "1 - 2u + 4u^2 - 3u^3 + u^4" | x = 0.1, 0.5, 0.9: v^5 minus the right side is 0, -2e-52, 2e-52 at 50 digits. With "1 - 3u" the difference is 7.5e-3, 6.4e-2, 7.6e-2; with v = (5/x)/(1 + ...) it is of order 1e8, 1e4, 5e2. Both old readings are false. | yes |
| (5) | unchanged | residual 3e-51 | yes |
| (6) | [?] removed; alternating signs confirmed in the ink | alternating: residual 5e-51; all plus signs: 0.9586501816 against 1.0450777162 (off by 0.086) | yes |
| (7) | pencil note "... omit" -> "[f.11, misbound, should follow here]" [?] (bottom right); "omit" is in the left margin beside (2) and (3) | not testable: a claim with no closed form | yes (ink); pencil note uncertain |

Summary: 6 items agree numerically as read ((1) to (6)); none is false as read; (7) is not testable. The one remaining [?] on this page is the pencil annotation, which is not Ramanujan's text.
