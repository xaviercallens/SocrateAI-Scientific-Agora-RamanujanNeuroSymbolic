# Transcription: 6-ramanujans-letters-from-ono-74.png

Source: Ramanujan's letter (Ono), folio (6), original page [21]. Section VI, "Theorems on transformation of series and Integrals. e.g.".
Status: transcription, re-read against the image on 2026-11-29 (see the last section). Numerical agreement is evidence for a reading, not a proof. Nothing here is proved.

## Section VI

(1) pi ( 1/2 - 1/(sqrt(1)+sqrt(3)) + 1/(sqrt(3)+sqrt(5)) - 1/(sqrt(5)+sqrt(7)) + &c. )
    = 1/(1 sqrt(1)) - 1/(3 sqrt(3)) + 1/(5 sqrt(5)) - &c.

(2) log 1/sqrt(1) - log 3/sqrt(3) + log 5/sqrt(5) - log 7/sqrt(7) + &c.
    = { pi/4 - gamma/2 - (1/2) log(2 pi) } ( 1/sqrt(1) - 1/sqrt(3) + 1/sqrt(5) - &c. )
    where gamma = .5772..., the Eulerian constant.

(3) 1 - x^2 . 3!/(1! 2!)^3 + x^4 . 6!/(2! 4!)^3 - x^6 . 9!/(3! 6!)^3 + &c.
    = { 1 + x/(1!)^3 + x^2/(2!)^3 + &c. } { 1 - x/(1!)^3 + x^2/(2!)^3 - &c. }
    (Re-read: Ramanujan writes the factorial n! as the old "L-shaped" sign under and beside the numeral. The earlier pass took these signs for "1." and ".2". Both sides are legible.)

(4) If integral_0^a phi(p, x) cos(nx) dx = psi(p, n), then
    (pi/2) integral_0^a phi(p, x) phi(q, nx) dx = integral_0^infinity psi(q, x) psi(p, nx) dx.

(5) If alpha beta = pi, then sqrt(alpha) integral_0^infinity e^{-x^2} / cosh(alpha x) dx = sqrt(beta) integral_0^infinity e^{-x^2} / cosh(beta x) dx.

(6) If alpha beta = pi^2, then (1/alpha^{1/4}) { 1 + 4 alpha integral_0^infinity x e^{-alpha x^2} / (e^{2 pi x} - 1) dx }
    = (1/beta^{1/4}) { 1 + 4 beta integral_0^infinity x e^{-beta x^2} / (e^{2 pi x} - 1) dx }.
    (Re-read: the prefactors are written as 1 over a fourth-root sign, with a small 4 in the crook of the radical. Legible.)

(7) n ( e^{-n^2} - e^{-n^2/3}/(3 sqrt(3)) + e^{-n^2/5}/(5 sqrt(5)) - &c. )
    = sqrt(pi) ( e^{-n sqrt(pi)} sin(n sqrt(pi)) - e^{-n sqrt(3 pi)} sin(n sqrt(3 pi)) + &c. )

(8) If n is any positive integer excluding 0,
    1^{4n}/(e^pi - e^{-pi})^2 + 2^{4n}/(e^{2pi} - e^{-2pi})^2 + 3^{4n}/(e^{3pi} - e^{-3pi})^2 + &c.
    = (n/pi) { B_{4n}/(8n) + 1^{4n-1}/(e^{2pi} - 1) + 2^{4n-1}/(e^{4pi} - 1) + 3^{4n-1}/(e^{6pi} - 1) + &c. }
    where B_2 = 1/6, B_4 = 1/30, &c.

## Notes
- (1) and (2) are legible. Their numeric plausibility is a T2 check. (1) is a Ramanujan-type relation with an arctangent-like setup. The printed RHS and LHS are legible but the exact form of the infinite sums is a T2 question.
- (4), (5), (6), (7) are integral transformation claims.
- (5) is the self-reciprocal form. It is the most direct conditional statement on this page.
- (8) is the Bernoulli-number formula. Its n = 1 case has been checked numerically (see the candidate file).
- After the image re-read of 2026-11-29, items (3), (6), (7) are legible and no [?] remains on this page (last section).
- Pencil marks by another hand (not Ramanujan's): "omit" beside the third terms of both lines of (8), which are circled and struck through; several items are ringed or bracketed in pencil. These are editorial marks, not part of the text.
- Layer-0 check (mpmath, 30 digits, consistency review 2026-11-29), numerical evidence only: (1) both sides equal 0.8645026534612020403627957643; (2) both sides equal -0.2818647483156117819119795945; (5) at (alpha, beta) = (1, pi) both sides equal 0.7395305857247879454; (8) at n = 1 both sides equal 0.001930765502285994939.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno74.lean)
Statements only (`def ... : Prop`). Nothing is proved.
- (5): `ramanujan74_item5_self_reciprocal` (conditional on alpha, beta > 0 and alpha beta = pi)
- (8): `ramanujan74_item8_bernoulli_n1` (n = 1 only; general n needs the Bernoulli convention)
- (3), (6), (7): no candidate written yet. They are now legible and agree numerically (last section), so they are ready for a T2 statement. (3) is an identity of formal power series with rational coefficients, checked exactly through x^40. In (7) both series converge absolutely (left terms are of size 1/k^{3/2}, right terms decay exponentially), so a `tsum` encoding is not excluded there. (4): no candidate (hypotheses and ranges not fixed; T2 queue).
- (1), (2): no candidate yet. They are legible and agree numerically (above), but no Lean statement was written, and they have no T2 queue entry. Both series converge only conditionally, so a `tsum` encoding would be false for the reason in T2 queue item 180. A candidate must use limits of partial sums.

## Image re-read (2026-11-29)

Method: the page image was cut into enlarged strips and item (7) was cropped at 4x. Each reading was then tested with mpmath at 40 digits, or with exact rational arithmetic for (3). Agreement is evidence for the reading, not a proof.

| Item | Old reading -> new reading | Numerical evidence | Legible now |
|---|---|---|---|
| (1) | unchanged | both sides 0.8645026534612020403627958 (right side computed as the Dirichlet beta value beta(3/2)); residual 2e-41 | yes |
| (2) | unchanged | left side computed as -beta'(1/2), right side with beta(1/2); both -0.2818647483156117819119796; residual 6e-42 | yes |
| (3) | "1 - x^2 . 1^3/(1.2)^3 + ... [?]" and factors with (1.1)^3, (1.2)^3 -> general term (-1)^n x^{2n} (3n)!/(n! (2n)!)^3 on the left; { sum x^k/(k!)^3 } { sum (-x)^k/(k!)^3 } on the right | exact arithmetic (Python fractions): the Cauchy product of the two series on the right has the same coefficients as the left side for every power up to x^40 (coefficients 1, 0, -3/4, 0, 5/768, 0, -7/1555200, ...). A finite check, not a proof. | yes |
| (4) | unchanged (upper limits read as "a" in the first two integrals, infinity in the third) | A general statement, not testable as such. One instance only: phi(p, x) = e^{-px} with a = infinity gives psi(p, n) = p/(p^2+n^2), and both sides equal pi/(2(p + qn)); at p = 0.7, q = 1.3, n = 2.1 both are 0.4579581127681914341782279 (residual 6e-42). The roles and ranges remain a T2 question. | yes (statement open) |
| (5) | unchanged | alpha = 1: both 0.7395305857247879454272269; alpha = 0.4: both 0.5400212365123473218385873; residuals <= 1e-41 | yes |
| (6) | prefactors "1/alpha^{1/4} [?]", "1/beta^{1/4} [?]" -> confirmed as 1/alpha^{1/4}, 1/beta^{1/4} | alpha = 1: both sides 1.152993805219891580819974; alpha = 2.5: both 1.071681383551584635306667; residual 0 at 40 digits. Without the prefactors the two sides differ by 0.89 and 0.16, so the fourth roots are needed. | yes |
| (7) | [?] removed; no glyph changed | n = 1: both sides 0.2754622609424930107708514; n = 1/2: both 0.3277916871660161287748451; n = 2: both -0.01893734461129092576492448; residual 0 at 40 digits | yes |
| (8) | unchanged | with B_{4n} taken as the absolute value (B_4 = 1/30, B_8 = 1/30, B_12 = 691/2730): n = 1 both 0.001930765502285994939041582; n = 2 both 0.002810736771900507293509624; n = 3 both 0.0198293289558059672669422; residuals <= 5e-43 | yes |

Summary: 7 items agree numerically as read ((1), (2), (3), (5), (6), (7), (8)); (4) is a general statement checked in one instance only; none is false as read; none is unreadable.
