# Transcription: 6-ramanujans-letters-from-ono-71.png

Source: Ramanujan's letter (Ono), folio (3), original page [18]; library folio number 14. Letter "A" in pencil at the top left; marginal label "xxv]" beside the section "IV" heading.
Page content (re-read 2026-11-29): the upper three quarters of this image carry items III (2), (3), (4), which are transcribed in ramanujan-ono-70.md. Only section IV is transcribed here.
Status: transcription re-read against the image on 2026-11-29 (see the last section). Numerical checks are evidence for a reading, not proofs. No uncertain glyph remains.

## Text (section IV, item 1; the only item of section IV on this page)

IV. Theorems on integrals. The following are a few examples.

(1) integral_0^infinity [ (1 + (x/(b+1))^2) / (1 + (x/a)^2) ] . [ (1 + (x/(b+2))^2) / (1 + (x/(a+1))^2) ] . [ (1 + (x/(b+3))^2) / (1 + (x/(a+2))^2) ] ... &c dx
    = (sqrt(pi)/2) . Gamma(a + 1/2) Gamma(b + 1) Gamma(b - a + 1/2) / [ Gamma(a) Gamma(b + 1/2) Gamma(b - a + 1) ]

Notes on reading:
- The symbol in the numerators is the letter b. Re-read 2026-11-29: the glyph has a tall ascender and an open bowl, and is the same as the letter in the item label "(b)" higher on the same page; it differs from the digit 6 in ".5772156649" on the same page (closed loop, short stem). The RHS reads Gamma(b+1), Gamma(b+1/2), Gamma(b-a+1/2), Gamma(b-a+1).
- Pencil marks by another hand: the third factor (1 + (x/(b+3))^2)/(1 + (x/(a+2))^2) is circled and crossed with the word "omit" above it, and a pencil loop surrounds the right side. These are editorial marks, not part of Ramanujan's formula.
- The "&c" means the factor pattern continues. The integrand is an infinite product over k >= 1 of (1 + x^2/(b+k)^2) / (1 + x^2/(a+k-1)^2). The convergence of this product, and whether the product is intended as written, is a T2 question.
- The RHS is written in terms of Gamma functions and is a claimed closed form.
- Later check (T2 queue item 183; AUDIT_2026-11-29.md section 4): with the product written exactly as prod_k (1 + x^2/(c+k)^2) = Gamma(c)^2/|Gamma(c+ix)|^2, both sides agree to 30 digits at (a, b) = (1/2, 1) (both 2/pi), (1, 2) and (0.3, 0.7). An earlier 0.636639 vs 0.636620 gap was a quadrature error, not a defect in the formula. This supports reading the glyph as b, but it is numerical evidence only.

## Lean candidate (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno71.lean)
- (1): `ono71_item1_gamma_product_integral`, stated for 0 < a < b + 1/2. Statement only; not proved.

## Image re-read (2026-11-29)
Method: the whole image was read; section IV was cropped and enlarged 2x. Checks use mpmath at 40 digits, with the infinite product evaluated in closed form, prod_{k>=0} (1 + x^2/(c+k)^2) = Gamma(c)^2/|Gamma(c+ix)|^2, and the integral by mpmath quadrature (tanh-sinh) on the breakpoints 0, 1, 2, 4, ..., 128, infinity.

| Item | Old reading | New reading | Numerical evidence | Legible now |
|---|---|---|---|---|
| IV (1) parameter | "6" or b [?] | b (a letter), in all seven places | the formula holds for non-integer and for general b, as below | yes |
| IV (1) formula | as transcribed | unchanged | LHS - RHS: (a, b) = (1/2, 1): -1.1e-41 (both 2/pi); (1, 2): 0 (both pi/3); (3/10, 7/10): -1.1e-41; (2, 6): -2.3e-41; (5/2, 6): -4.6e-41 | yes |
| pencil marks | not recorded | third factor circled, crossed, marked "omit"; RHS looped in pencil | not mathematical | yes |

The check at b = 6 shows the formula is also true if the glyph were the digit 6, so the numbers cannot decide between "b" and "6"; that decision rests on the letter shape. The condition 0 < a < b + 1/2 in the Lean candidate is not on the page; it is the convergence range (integrand decays like x^{2a-2b-2}).
Items III (2), (3), (4) on this image: see the re-read table in ramanujan-ono-70.md.
