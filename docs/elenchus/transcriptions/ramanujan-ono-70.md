# Transcription: 6-ramanujans-letters-from-ono-70.png

Source: Ramanujan's letter (Ono), folio (2), original page [17].
Status: transcription only. Nothing here is verified. Uncertain glyphs are marked [?].

## Text

I have got the function in the form of infinite series and have expressed it in two ways.

(1) In terms of Bernoullian numbers. From this we can easily calculate the no of prime nos up to 100 millions, with generally no error and in some cases with an error of 1 or 2.

(2) As a definite integral from which we can calculate for all values.

II. I have also got expressions to find the actual no of prime nos of the form An + B, which are less than any given number however large.

The difference between the no of prime nos of the form 4n-1 and which are less than x and those of the form 4n+1, less than x is infinite when x becomes infinite.

Theorems connected with the calculation of the difference when x is a given number and similar calculations have also been got.

III. I have found out expressions for finding not only irregularly increasing functions but also irregular functions without increase (e.g. the no. of divisors of natural nos.) not merely the order but the exact form. The following are a few examples from my theorems:

(1) The nos of the form 2^p . 3^q less than n = (1/2) . log(2n) log(3n) / (log 2 . log 3), where p and q may have any positive integral value including 0.

(2) Let us take all nos containing an odd no of dissimilar prime divisors viz.
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 30, 31, 37, 41, 42, 43, 47 &c.
  (a) The no of such nos less than n = 3n/pi^2 .
  (b) 1/2^2 + 1/3^2 + 1/5^2 + 1/7^2 + ... + 1/30^2 + 1/31^2 + ... = 9/(2 pi^2)  [?]
  (c) 1/2^4 + 1/3^4 + 1/5^4 + 1/7^4 + &c. = 15/(2 pi^4)  [?]

(3) Let us take the no of divisors of natural nos. viz. 1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2 &c. (1 having 1 divisor, 2 having 2, 3 having 2, 4 having 3, 5 having 2 &c.). The sum of such nos to n terms
    = n(2 gamma - 1 + log n) + (1/2) of the no of divisors of n,
    where gamma = .5772156649..., the Eulerian Constant.

(4) 1, 2, 4, 5, 8, 9, 10, 13, 16, 17, 18 &c are nos which are either themselves squares or which can be expressed as the sum of two squares.
    The no of such nos greater than A and less than B
    = K integral_A^B dx / sqrt(log x) + theta(x), where K = .764...
    and theta(x) is very small when compared with the previous integral. K and theta(x) have been exactly found though complicated.

## Notes
- (2)(a) As read, the set is "all nos containing an odd no of dissimilar prime divisors". The listed members are squarefree (30 and 42 are squarefree with three prime factors, and 4 is not listed although it has one distinct prime factor). The density 3/pi^2 and the value 9/(2 pi^2) are consistent with restriction to squarefree n. This restriction is a T2 question. (T2 queue item 190: only the squarefree reading reproduces the stated values.)
- (2)(b), (2)(c) are Dirichlet-series values under the same squarefree reading. They are not verified here.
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
