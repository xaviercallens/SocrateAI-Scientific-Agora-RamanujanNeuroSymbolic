# Transcription: 6-ramanujans-letters-from-ono-74.png

Source: Ramanujan's letter (Ono), folio (6), original page [21]. Section VI, "Theorems on transformation of series and integrals".
Status: transcription only. Nothing here is verified. Uncertain glyphs are marked [?].

## Section VI

(1) pi ( 1/2 - 1/(sqrt(1)+sqrt(3)) + 1/(sqrt(3)+sqrt(5)) - 1/(sqrt(5)+sqrt(7)) + &c. )
    = 1/(1 sqrt(1)) - 1/(3 sqrt(3)) + 1/(5 sqrt(5)) - &c.

(2) log 1/sqrt(1) - log 3/sqrt(3) + log 5/sqrt(5) - log 7/sqrt(7) + &c.
    = { pi/4 - gamma/2 - (1/2) log(2 pi) } ( 1/sqrt(1) - 1/sqrt(3) + 1/sqrt(5) - &c. )
    where gamma = .5772..., the Eulerian constant.

(3) 1 - x^2 . 1^3/(1.2)^3 + ... [?] (The general term is hard to read. The RHS is { 1 + x/(1.2)^3 + x^2/(1.2)^3 + ... } { 1 - x/(1.2)^3 + x^2/(1.2)^3 - &c. } [?].)
    = { 1 + x/(1.1)^3 + x^2/(1.2)^3 + &c. } { 1 - x/(1.1)^3 + x^2/(1.2)^3 - &c. } [?]
    (Both sides of this line are partly illegible. Treat as unread until a clean copy.)

(4) If integral_0^a phi(p, x) cos(nx) dx = psi(p, n), then
    (pi/2) integral_0^a phi(p, x) phi(q, nx) dx = integral_0^infinity psi(q, x) psi(p, nx) dx.

(5) If alpha beta = pi, then sqrt(alpha) integral_0^infinity e^{-x^2} / cosh(alpha x) dx = sqrt(beta) integral_0^infinity e^{-x^2} / cosh(beta x) dx.

(6) If alpha beta = pi^2, then (1/alpha^{1/4} [?]) { 1 + 4 alpha integral_0^infinity x e^{-alpha x^2} / (e^{2 pi x} - 1) dx }
    = (1/beta^{1/4} [?]) { 1 + 4 beta integral_0^infinity x e^{-beta x^2} / (e^{2 pi x} - 1) dx }.
    (The fractional-power prefactors are hard to read. Marked [?].)

(7) n ( e^{-n^2} - e^{-n^2/3}/(3 sqrt(3)) + e^{-n^2/5}/(5 sqrt(5)) - &c. )
    = sqrt(pi) ( e^{-n sqrt(pi)} sin(n sqrt(pi)) - e^{-n sqrt(3 pi)} sin(n sqrt(3 pi)) + &c. )  [?]

(8) If n is any positive integer excluding 0,
    1^{4n}/(e^pi - e^{-pi})^2 + 2^{4n}/(e^{2pi} - e^{-2pi})^2 + 3^{4n}/(e^{3pi} - e^{-3pi})^2 + &c.
    = (n/pi) { B_{4n}/(8n) + 1^{4n-1}/(e^{2pi} - 1) + 2^{4n-1}/(e^{4pi} - 1) + 3^{4n-1}/(e^{6pi} - 1) + &c. }
    where B_2 = 1/6, B_4 = 1/30, &c.

## Notes
- (1) and (2) are legible. Their numeric plausibility is a T2 check. (1) is a Ramanujan-type relation with an arctangent-like setup. The printed RHS and LHS are legible but the exact form of the infinite sums is a T2 question.
- (4), (5), (6), (7) are integral transformation claims.
- (5) is the self-reciprocal form. It is the most direct conditional statement on this page.
- (8) is the Bernoulli-number formula. Its n = 1 case has been checked numerically (see the candidate file).
- Items (3), (6), (7) have transcription uncertainty.
- Layer-0 check (mpmath, 30 digits, consistency review 2026-11-29), numerical evidence only: (1) both sides equal 0.8645026534612020403627957643; (2) both sides equal -0.2818647483156117819119795945; (5) at (alpha, beta) = (1, pi) both sides equal 0.7395305857247879454; (8) at n = 1 both sides equal 0.001930765502285994939.

## Lean candidates (dualscale/lean/DualScale/Elenchus/Candidates/RamanujanOno74.lean)
Statements only (`def ... : Prop`). Nothing is proved.
- (5): `ramanujan74_item5_self_reciprocal` (conditional on alpha, beta > 0 and alpha beta = pi)
- (8): `ramanujan74_item8_bernoulli_n1` (n = 1 only; general n needs the Bernoulli convention)
- (3), (6), (7): no candidate (transcription uncertainty). (4): no candidate (hypotheses and ranges not fixed; T2 queue).
- (1), (2): no candidate yet. They are legible and agree numerically (above), but no Lean statement was written, and they have no T2 queue entry. Both series converge only conditionally, so a `tsum` encoding would be false for the reason in T2 queue item 180. A candidate must use limits of partial sums.
