# Transcription: 6-ramanujans-letters-from-ono-70.png

Source: Ramanujan's letter (Ono), folio (2), original page [17]; library folio number 13.
Page boundary (re-read 2026-11-29): image 70 ends after item III (1). Items III (2), (3) and (4) below are written on image 71 (folio (3), page [18]); they are kept in this file because the Lean file RamanujanOno70.lean is indexed to it.
Status: transcription re-read against images 70 and 71 on 2026-11-29 (see the last section). Numerical checks are evidence for a reading, not proofs. No uncertain glyph remains.

## Text

I have got the function in the form of infinite series and have expressed it in two ways.

(1) In terms of Bernoullian numbers. From this we can easily calculate the no of prime nos up to 100 millions, with generally no error and in some cases with an error of 1 or 2.

(2) As a definite integral from which we can calculate for all values.

II. I have also got expressions to find the actual no of prime nos of the form An + B, which are less than any given number however large.

The difference between the no of prime nos of the form 4n-1 and which are less than x and those of the form 4n+1, less than x is infinite when x becomes infinite.

Theorems connected with the calculation of the difference when x is a given number and similar calculations have also been got.

III. I have found out expressions for finding not only irregularly increasing functions but also irregular functions without increase (e.g. the no. of divisors of natural nos.) not merely the order but the exact form. The following are a few examples from my theorems:

(1) The nos of the form 2^p . 3^q less than n = (1/2) . log(2n) log(3n) / (log 2 log 3), where p and q may have any positive integral value including 0.

[image 70 ends here; what follows is on image 71]

(2) Let us take all nos containing an odd no of dissimilar prime divisors viz.
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 30, 31, 37, 41, 42, 43, 47 &c.
  (a) The no of such nos less than n = 3n/pi^2 .
  (b) 1/2^2 + 1/3^2 + 1/5^2 + 1/7^2 + ..... + 1/30^2 + 1/31^2 + .... = 9/(2 pi^2)
  (c) 1/2^4 + 1/3^4 + 1/5^4 + 1/7^4 + &c = 15/(2 pi^4)

(3) Let us take the no of divisors of natural nos. viz. 1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2 &c. (1 having 1 divisor, 2 having 2, 3 having 2, 4 having 3, 5 having 2 &c.). The sum of such nos to n terms
    = n(2 gamma - 1 + log n) + (1/2) of the no of divisors of n,
    where gamma = .5772156649..., the Eulerian Constant.

(4) 1, 2, 4, 5, 8, 9, 10, 13, 16, 17, 18 &c are nos which are either themselves sqq. [= squares] or which can be expressed as the sum of two sqq. (In the list, 13 and 16 are written over earlier digits.)
    The no of such nos greater than A and less than B
    = K integral_A^B dx / sqrt(log x) + theta(x), where K = .764...
    and theta(x) is very small when compared with the previous integral. K and theta(x) have been exactly found though complicated.

## Notes
- (2)(a) As read, the set is "all nos containing an odd no of dissimilar prime divisors". The listed members are squarefree (30 and 42 are squarefree with three prime factors, and 4 is not listed although it has one distinct prime factor). The density 3/pi^2 and the value 9/(2 pi^2) are consistent with restriction to squarefree n. This restriction is a T2 question. (T2 queue item 190: only the squarefree reading reproduces the stated values.)
- (2)(b), (2)(c) are Dirichlet-series values under the same squarefree reading. Numerical check in the re-read section below.
- (3) The "+ (1/2) of the no of divisors of n" term is not exact at small n as read. This is a T2 question.
- (4) The constant K = .764... matches the Landau-Ramanujan constant to the digits shown. The "theta(x) is small" claim is asymptotic.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno70.lean)
The `def ... : Prop` entries are statements only. Each uses an asymptotic reading, which is weaker than Ramanujan's "=".
- (1): `ono70_item1_smooth23_count`
- (2)(a): `ono70_item2a_density`
- (2)(b): `ono70_item2b_sum_sq`; (2)(c): `ono70_item2c_sum_fourth`. Both are PROVED unconditionally (`ono70_item2b_sum_sq_proof`, `ono70_item2c_sum_fourth_proof`; standard axioms only). The Dirichlet values sum mu/n^s = 1/zeta(s) and sum mu^2/n^s = zeta(s)/zeta(2s) (s = 2, 4) are proved in the same file from Mathlib's Euler product, with zeta(8) = pi^8/9450 from B_8 = -1/30. The proofs concern the squarefree reading of the set (T2 item 190).
- (3): `ono70_item3_divisor_sum` (O(sqrt n) error; a weaker true reading, which drops the (1/2) d(n) term; T2 queue item 192).
- (4): `ono70_item4_two_squares`
- Item I's prime-counting claim, item II (An + B, 4n-1 vs 4n+1) and the opening of item III state no formula, so they have no candidate.

## Image re-read (2026-11-29)
Method: images 70 and 71 were read in full; item (1) on image 70 and items (2), (3), (4) on image 71 were cropped and enlarged 2x. Checks use exact integer counts (sieves) and mpmath at 40 digits.

Structural finding: items III (2), (3), (4) are on image 71, not image 70. The text was not moved (see the note under Source).

| Item | Old reading | New reading | Numerical evidence | Legible now |
|---|---|---|---|---|
| III (1) | (1/2) log(2n) log(3n)/(log 2 . log 3) | unchanged | exact count of 2^p 3^q < n minus formula: n = 10^2: 20 - 19.843 = 0.157; 10^3: 0.042; 10^6: 142 - 142.077 = -0.077; 10^9: -0.859; 10^12: -0.303; 10^18: 1178 - 1177.176 = 0.824. Close but not exact, so "=" is an approximation | yes |
| III (2) list | 2, 3, 5, ..., 29, 30, 31, 37, 41, 42, 43, 47 | unchanged | equals the first 17 squarefree integers with an odd number of prime factors (mu(n) = -1), computed by sieve. The literal reading (odd number of distinct primes, squares allowed) starts 2, 3, 4, 5, 7, 8, 9 and does not match | yes |
| III (2)(a) | 3n/pi^2 | unchanged | count of mu(n) = -1 below n minus 3n/pi^2: n = 10^3: 303 - 303.96 = -0.96; 10^5: 24.6; 10^7: 3039127 - 3039635.5 = -508.5. Density agrees; "=" is asymptotic. Literal reading has density 0.5000 at 10^7 and fails | yes |
| III (2)(b) | 9/(2 pi^2) [?] | 9/(2 pi^2), no doubt in the ink | (zeta(2)/zeta(4) - 1/zeta(2))/2 - 9/(2 pi^2) = -5.7e-42; direct partial sum over mu(n) = -1, n < 10^7: 0.455945296 against 0.455945326 (tail about 3e-8). Literal reading gives 0.5571 and fails | yes |
| III (2)(c) | 15/(2 pi^4) [?] | 15/(2 pi^4), no doubt in the ink | (zeta(4)/zeta(8) - 1/zeta(4))/2 - 15/(2 pi^4) = 2.2e-41; direct partial sum n < 10^7: 0.07699486691013252 against 0.07699486691013251. Literal reading gives 0.0813 and fails | yes |
| III (3) list | 1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2 | unchanged | equals d(1..11) by sieve | yes |
| III (3) formula | n(2 gamma - 1 + log n) + (1/2) of the no of divisors of n; gamma = .5772156649... | unchanged | gamma digits correct. With D(n) = sum of d(k), k <= n: D - n(2 gamma - 1 + log n) = 0.846 (n = 1), 2.43 (10), 6.04 (10^2), 20.28 (10^4), 92.11 (10^6), 94.19 (10^7). Adding d(n)/2 leaves residuals 0.346, 0.430, 1.54, 7.78, 67.6, 62.2. Over n <= 10^5 the mean absolute residual drops only from 11.65 to 9.63 (largest 73.7). So the formula as read is NOT an equality; the main term is right and the (1/2) d(n) term is a partial correction | yes |
| III (4) list | 1, 2, 4, 5, 8, 9, 10, 13, 16, 17, 18 | unchanged (13 and 16 overwritten in the ink) | equals the first 11 sums of two squares, by direct enumeration | yes |
| III (4) formula | K integral_A^B dx/sqrt(log x) + theta(x), K = .764... | unchanged | Landau-Ramanujan constant by the zeta/beta product: K = 0.764223653589220662990698731250, matches .764. Exact counts: (A, B) = (2, 10^4): 2746 against K int = 2686.6 (theta/int = 2.2%); (2, 10^6): 216338 against 214059.9 (1.06%); (2, 10^7): 1985456 against 1969212.9 (0.82%); (10^6, 10^7): 0.80%. theta is small relative to the integral but its ratio falls slowly | yes |

Summary for this file: all [?] marks are resolved from the ink. Item (3) is numerically false as an exact equality (mismatch as read); items (1), (2)(a) and (4) hold only as approximations or asymptotics, which is how the Lean candidates already state them.
