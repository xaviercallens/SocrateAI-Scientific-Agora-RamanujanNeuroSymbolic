# Transcription: 6-ramanujans-letters-from-ono-71.png

Source: Ramanujan's letter (Ono), folio (3), original page [18]. Section label "A" in the margin, section "IV" heading.
Status: transcription only. Nothing here is verified. Uncertain glyphs are marked [?].

## Text (section IV, item 1, the only item on this page)

IV. Theorems on integrals. The following are a few examples.

(1) integral_0^infinity [ (1 + (x/(b+1))^2) / (1 + (x/a)^2) ] . [ (1 + (x/(b+2))^2) / (1 + (x/(a+1))^2) ] . [ (1 + (x/(b+3))^2) / (1 + (x/(a+2))^2) ] ... &c dx
    = (sqrt(pi)/2) . Gamma(a + 1/2) Gamma(b + 1) Gamma(b - a + 1/2) / [ Gamma(a) Gamma(b + 1/2) Gamma(b - a + 1) ]

Notes on reading:
- The symbol that reads "6" in the numerator denominators is presumably the parameter b. This is marked [?] because the glyph is ambiguous. The RHS shows Gamma(6+1), Gamma(6+1/2), Gamma(6-a+1/2), Gamma(6-a+1). These are consistent with b = 6 as a literal or as a symbol.
- The "&c" means the factor pattern continues. The integrand is an infinite product over k >= 1 of (1 + x^2/(b+k)^2) / (1 + x^2/(a+k-1)^2). The convergence of this product, and whether the product is intended as written, is a T2 question.
- The RHS is written in terms of Gamma functions and is a claimed closed form.
- Later check (T2 queue item 183; AUDIT_2026-11-29.md section 4): with the product written exactly as prod_k (1 + x^2/(c+k)^2) = Gamma(c)^2/|Gamma(c+ix)|^2, both sides agree to 30 digits at (a, b) = (1/2, 1) (both 2/pi), (1, 2) and (0.3, 0.7). An earlier 0.636639 vs 0.636620 gap was a quadrature error, not a defect in the formula. This supports reading the glyph as b, but it is numerical evidence only.

## Lean candidate (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno71.lean)
- (1): `ono71_item1_gamma_product_integral`, stated for 0 < a < b + 1/2. Statement only; not proved.
