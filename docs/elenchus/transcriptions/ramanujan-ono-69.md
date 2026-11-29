# Transcription: 6-ramanujans-letters-from-ono-69.png

Source: Ramanujan's letter (Ono), folio (1), original page [16]. Marginal page label "p. xxiij]" partly cut off; library folio number 12.
Status: transcription re-read against the image on 2026-11-29 (see the last section). The page states no identity. No uncertain glyph remains on this page.

## Text

In page 36 it is stated that "the no of prime nos less than x = integral_2^x dt/log t + rho(x), where the precise order of rho(x) has not yet been determined".

The precise order itself is not sufficient to find the value of rho(x). Even if it is known that rho(x)/phi(x) = 1 when x becomes infinite, phi(x) being a known function of x, rho(x) cannot be supposed to have been found with sufficient accuracy; for example (x + x/log log x)/x = 1 when x becomes infinite, yet the difference between x + x/(log log x) and x is very great.

From the forms of rho(x) given in page 53, viz.
  O{ x/(log x)^Delta }, O( x e^{-a sqrt(log x)} ), O( sqrt(x) ), &c.
it appears that from particular numerical values the forms have been guessed.

Even in regular functions it is difficult to have an idea of the form from the numerical values. In such a complicated function as rho(x) it is difficult to have an idea even for large values of log x; for example even if we give billion for x, rho(x) is very difficult to be found.

I have observed that rho(e^{2 pi x}) is of such a nature that its value is very small when x lies between 0 and 3 (its value is less than a few hundreds when x = 3) and rapidly increases when x is greater than 3.

I [section I] I have found a function which exactly represents the no. of prime nos less than x, 'exactly' in the sense that the difference between the function and the actual no. of primes is generally 0 or some small finite value even when x becomes infinite.

## Notes
- The displayed formula integral_2^x dt/log t + rho(x) is a quoted claim from page 36 of the manuscript, not a stated identity proved here.
- The remainder function is written with the Greek letter rho throughout this page (rho(x)), not P(x). The phrase about rho(e^{2 pi x}) is fully legible.
- The section I claim gives no explicit formula on this page. It is a claim without a formula, so no Lean candidate is written for it.
- There is no RamanujanOno69.lean: this page states no identity to formalize.

## Image re-read (2026-11-29)
Method: the whole image was read; the first display, the O-forms line and the rho(e^{2 pi x}) line were cropped and enlarged 2x.

| Item | Old reading | New reading | Numerical evidence | Legible now |
|---|---|---|---|---|
| remainder symbol | P(x) | rho(x) (Greek rho, the same glyph at every occurrence) | none needed (a letter) | yes |
| observed function | P(e^{3 pi x}) [?] | rho(e^{2 pi x}); the exponent digit is the same looped "2" as the lower limit of the integral in line 2 | with rho(x) = pi(x) - integral_2^x dt/log t (exact prime count by sieve, li by mpmath): x = 1: rho(e^{2 pi}) = 99 - 106.428 = -7.43; x = 2: rho(e^{4 pi}) = 24976 - 25033.254 = -57.25; x = 3: rho(e^{6 pi}) = 8632792 - 8633743.418 = -951.42 | yes |
| O-forms | O{x/(log x)^Delta}, O(x e^{-a sqrt(log x)}), O(sqrt x), &c | unchanged | not a testable identity | yes |
| example | (x + x/log log x)/x = 1 when x becomes infinite | unchanged | limit is 1 since 1/log log x -> 0 (elementary; not computed further) | yes |

On the remark "its value is less than a few hundreds when x = 3": as computed, |rho(e^{6 pi})| is about 951 (x = e^{6 pi} = 153552935.4). This is of the order of several hundreds to a thousand, so the remark is only roughly right for the 2 pi reading. Under the old 3 pi reading the point would be e^{9 pi}, about 1.9e12, where the remainder is known from tables to be in the tens of thousands (not computed here); the old reading therefore fits the remark much worse. The reading 2 pi rests on the ink; the numbers are a plausibility check only, and the claim "very small between 0 and 3, rapidly increases after 3" is too vague to verify.
