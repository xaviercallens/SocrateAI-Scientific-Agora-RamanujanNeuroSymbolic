# H161: a written proof of the 3-dissections of u and 1/u, for all q

Written 2026-12-29 by an AI agent. It completes the sketch given by the reader of round 13
(`../verification/round13/REPORT.md`, step 2). **Not read by a human; nothing here is in Lean.** Wording decided by
the owner on 2026-12-29: *proved (written proof), not found in the sources searched*; the register status stays
`keep`. "Not found in the sources searched" is not a novelty claim (section 7). Consequences and possible uses:
`IMPLICATIONS.md`, with `corollaries_check.py`.

What this adds to the sketch: the two cube identities are proved (section 3, a norm computed on
the products), the coset computation is written out (section 2), and A1, B1, B2, D follow from
explicit polynomial certificates (section 5), without the determinant argument of the sketch.

`python3 check_proof.py` checks the bookkeeping of every section exactly (section 7).

## 0. Notation

All series are formal, in Z[[q]] or, where a cube root of unity w is used, in Z[w][[q]]. Both are
integral domains, and a series with constant term 1 is a unit. Some intermediate expressions leave these rings:
(JTP) below for r outside 0..15 is a Laurent series in x, the single sums of section 2 carry powers x^(k/5), and
s(r) in section 5 carries x^(k/30). They live in Z((x^(1/30))); every identity that is used afterwards is, once
the common monomial is removed, an identity in Z[[x]].

- x = q^3; [r] = (x^r; x^15)_inf for 1 <= r <= 15; E = (x; x)_inf = [1][2]...[15].
- j_r = [r][15-r][15] for 1 <= r <= 7, and j_(15-r) = j_r. Each j_r has constant term 1.
- N = (q, q^4, q^5; q^5)_inf and T = (q^2, q^3, q^5; q^5)_inf.
- By the Rogers-Ramanujan identities, u = H/G = N/T.
- u = A0 + q A1 + q^2 A2 and 1/u = B0 + q B1 + q^2 B2 with A_i, B_i series in x (the 3-dissections), and
  D = A1 B0 - x A2 B2.

Jacobi's triple product gives, for every integer r (both sides are 0 when 15 divides r),

    (JTP)   sum_{k in Z} (-1)^k x^((15k^2 + (2r-15)k)/2) = j(x^r) := (x^r, x^(15-r), x^15; x^15)_inf.

## 1. Splitting N and T modulo 3

Jacobi's triple product in base q^5 gives N = sum (-1)^n q^((5n^2-3n)/2), T = sum (-1)^n q^((5n^2-n)/2).
Put n = 3k + s and use (JTP):

| s | term of N | term of T |
|---|---|---|
| 0 | j_6 | j_7 |
| 1 | -q j_4 | -q^2 j_3 |
| -1 | -q^4 j_1 = -q x j_1 | -q^3 j_2 = -x j_2 |

With **M = j_4 + x j_1** and **K = j_7 - x j_2**:

    N = j_6 - q M,        T = K - q^2 j_3.

## 2. The identity E^2 = j_6 K - x j_3 M

Euler's pentagonal theorem, squared:
E^2 = sum_{m,n} (-1)^(m+n) x^((3m^2-m+3n^2-n)/2).

Put a = 2m + n, b = m - 2n. This is a bijection from Z^2 onto the pairs (a, b) with
b = 3a (mod 5), because b - 3a = -5(m+n) and the determinant is -5. Since a^2 + b^2 = 5(m^2+n^2)
and 3a - b = 5(m+n),

    exponent = (3a^2 - 3a)/10 + (3b^2 + b)/10,     sign = (-1)^(a+b).

For fixed a = c (mod 5), b runs over the class 3c (mod 5), so the double sum is a sum of five
products of single sums. With (JTP), a = 5k + c gives r = 3c + 6, and b = 5k + d gives r = 3d + 8:

| c | d | sum over a | sum over b | product |
|---|---|---|---|---|
| 0 | 0 | j_6 | j_7 | j_6 j_7 |
| 1 | -2 | -j_6 | x j_2 | -x j_6 j_2 |
| 2 | 1 | x^(3/5) j_3 | -x^(2/5) j_4 | -x j_3 j_4 |
| -1 | 2 | -x^(3/5) j_3 | x^(7/5) j_1 | -x^2 j_3 j_1 |
| -2 | -1 | 0 (r = 0) | | 0 |

The sum is j_6 (j_7 - x j_2) - x j_3 (j_4 + x j_1) = j_6 K - x j_3 M.

## 3. The two cubes

Let w be a primitive cube root of unity. For n >= 1,

    prod_{k=0,1,2} (1 - (w^k q)^n) = 1 - x^n if 3 does not divide n,   (1 - x^(n/3))^3 if it does.

The product of T(w^k q) is, by section 1, prod (K - w^(2k) q^2 j_3) = K^3 - x^2 j_3^3. By the
product form of T it is also the product of (1 - x^n) over n = 0, 2, 3 (mod 5) with 3 not dividing n,
times the product of (1 - x^m)^3 over 3m = 0, 2, 3 (mod 5), i.e. m = 0, 1, 4 (mod 5). In residues modulo 15:

    K^3 - x^2 j_3^3 = [2][5][7][8][10][13] ([1][4][5][6][9][10][11][14][15])^3 = E^2 P,
    P = j_1 j_4 j_5^2 j_6 / (j_2 j_3^2 j_7).

In the same way, with n = 0, 1, 4 and m = 0, 2, 3 (mod 5),

    j_6^3 - x M^3 = [1][4][5][10][11][14] ([2][3][5][7][8][10][12][13][15])^3 = E^2 R,
    R = j_2 j_3 j_5^2 j_7 / (j_1 j_4 j_6^2).

The equalities with E^2 P and E^2 R are equalities of exponents of [1], ..., [15].

## 4. The components, and A0, A2, B0

From 1/(K - y) = (K^2 + K y + y^2)/(K^3 - y^3) with y = q^2 j_3, and 1/(j_6 - z) likewise with z = q M,
and with section 2 (write W = j_6 K - x j_3 M = E^2):

    E^2 P A0 = K (j_6 K - x j_3 M) = K E^2           E^2 R B0 = j_6 (j_6 K - x j_3 M) = j_6 E^2
    E^2 P A1 = x j_6 j_3^2 - M K^2                   E^2 R B1 = M (j_6 K - x j_3 M) = M E^2
    E^2 P A2 = j_3 (j_6 K - x j_3 M) = j_3 E^2       E^2 R B2 = K M^2 - j_3 j_6^2

Hence, for all q,

    A0 = K/P,   A2 = j_3/P,   B0 = j_6/R,   B1 = M/R.

In terms of the [r] these are the forms of H161 for A0, A2 and B0. For B1 see section 5.

## 5. A1, B1, B2 and D

Weierstrass's three-term relation: put s(r) = x^((r^2-15r)/30) j(x^r). Then s(-r) = -s(r),
s(r+15) = -s(r), and

    s(a+b)s(a-b)s(c+d)s(c-d) - s(a+c)s(a-c)s(b+d)s(b-d) + s(a+d)s(a-d)s(b+c)s(b-c) = 0.

(Classical; Whittaker and Watson, *A Course of Modern Analysis*, section 20.53, for sigma functions.
Cited from memory, not opened for this file; the reader of 2026-12-29 gives it as Example 5 of that section.)
From sigma to s: with x^15 = e^(2 pi i tau) and z = r pi tau / 15, s(r) is a constant times x^(r^2/30) times
theta_1(z, tau), and theta_1 is sigma times a constant times a Gaussian factor exp(c z^2). In each of the three
terms the squares of the four arguments add up to 2(a^2 + b^2 + c^2 + d^2), so both Gaussian factors are common
to the three terms and cancel. The relation is an identity of analytic functions for |x| < 1, hence of series. Six instances, after division by the common factor shown:

| | (a,b,c,d) | divided by | relation, = 0 |
|---|---|---|---|
| R1 | (6,4,2,1) | j_5 | j_3 j_4 j_7 - j_2 j_6 j_7 - x^2 j_1 j_2 j_3 |
| R2 | (6,4,3,1) | j_5 | j_3^2 j_6 - j_1 j_7^2 - x j_2^2 j_4 |
| R3 | (6,4,1,0) | j_5 | j_4^2 j_7 - j_3 j_6^2 - x^3 j_1^2 j_2 |
| R4 | (6,5,4,1) | j_5 | j_2 j_4 j_6 - j_1 j_6 j_7 - x j_1 j_3 j_4 |
| R5 | (6,4,3,0) | 1 | j_3 j_4^2 j_6 - j_1 j_6^2 j_7 - x j_2 j_3^2 j_5 |
| R6 | (6,5,3,0) | 1 | j_3 j_5^2 j_6 - j_2 j_6^2 j_7 - x^2 j_1 j_3^2 j_4 |

The following are identities of polynomials in x, j_1, ..., j_7 (W, K, M as above):

    (C1)  j_3 (M K^2 - x j_6 j_3^2) - j_2 j_7 W    =  K R1 - x j_3 R2
    (C2)  j_6 (K M^2 - j_3 j_6^2) - x j_1 j_4 W    =  j_6 R3 - x M R4
    (C3)  M j_3 j_4 j_6 - j_2 j_4 j_6^2 - x j_2 j_3^2 j_5  =  R5 - j_6 R4

The right sides vanish. Since W = E^2:

- (C1): A1 = -(j_2 j_7 / j_3) / P = -j_2^2 j_3 j_7^2 / (j_1 j_4 j_5^2 j_6).
- (C2): B2 = x (j_1 j_4 / j_6) / R = x j_1^2 j_4^2 j_6 / (j_2 j_3 j_5^2 j_7).
- (C3), multiplied by j_1 j_6 / (j_2 j_3^2 j_5^2 j_7): B1 = B0 j_2/j_3 + x j_1 j_6/(j_5 j_7).
- D = A1 B0 - x A2 B2 = -(j_2 j_6^2 j_7 + x^2 j_1 j_3^2 j_4)/j_5^4 = -j_3 j_6/j_5^2, by R6.

## 6. Back to the brackets of H161

Replace j_r by [r][15-r][15]. The powers of [15] cancel and the seven forms are those of the statement:

- A1 = -[2]^2[3][7]^2[8]^2[12][13]^2 / Da and A2 = [2][3]^3[7][8][12]^3[13] / Da;
- A0 = ([2][3]^2[7]^2[8]^2[12]^2[13] - x [2]^2[3]^2[7][8][12]^2[13]^2) / Da;
- B0 = [1][4][6]^3[9]^3[11][14] / Db and B2 = x [1]^2[4]^2[6][9][11]^2[14]^2 / Db;
- B1 = B0 [2][13]/([3][12]) + x [1][6][9][14]/([5][7][8][10]);
- D = -[3][6][9][12]/([5]^2[10]^2) = -(x^3;x^3)_inf (x^15;x^15)_inf / (x^5;x^5)_inf^2,

with Da = [1][4][5]^2[6][9][10]^2[11][14] and Db = [2][3][5]^2[7][8][10]^2[12][13].

## 7. What is used, what is checked, what is not

**Used without proof:** Jacobi's triple product, Euler's pentagonal theorem, the Rogers-Ramanujan
identities (proved in Lean in this repository, `LostNotebook/RogersRamanujan.lean`), and
Weierstrass's three-term relation.

**Checked by `check_proof.py`** (Python standard library, integers only):

1. the table of section 1 entry by entry, and for section 2 the change of variables (exponent, sign, inverse,
   image) and the sum of the five products, not each single sum of the table;
2. the exponents of the brackets in sections 3 to 6, without the signs and the powers of x of section 6, which
   only item 4 sees, and the two forms of D;
3. R1 to R6 derived from the three-term relation, (C1) to (C3) and the six components of section 4 as
   polynomial identities;
4. as a sanity check only, as power series to x^299: E^2 = W, R1 to R6, and the seven forms (not (JTP) and not
   the two cubes of section 3 directly);
5. eight altered statements, each of which must be rejected.

**Read by a model of another family** on 2026-12-29 (Gemini, through `agy`, on a copy of this folder): ACCEPT
WITH NOTES, seven findings (two errors of wording in the journal section, four imprecisions, one of style), all
acted on; its report is in `../verification/h161_proof/`. It recomputed the seven forms with its own code to
1600 coefficients and re-derived every section. The corrections were not read again.

**Not done:** no reading by a human; no Lean; the
references and the books on the subject (Andrews-Berndt, Hirschhorn) were not opened, so the result
may be known.
