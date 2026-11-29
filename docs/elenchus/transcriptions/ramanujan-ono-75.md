# Transcription: 6-ramanujans-letters-from-ono-75.png

Source: Ramanujan's letter (Ono), folio (7), original page [22]. Section VII, "Theorems on approximate integration and summation of series".
Status: transcription only. Nothing here is verified. Uncertain glyphs are marked [?].

## Section VII

(1) 1^2 log 1 + 2^2 log 2 + 3^2 log 3 + ... + x^2 log x
    = x(x+1)(2x+1)/6 . log x - x^3/9 + (1/(4 pi^2)) (1/1^3 + 1/2^3 + 1/3^3 + &c.) + x/12 - 1/(360 x) + &c.

(2) 1 + x/1 + x^2/2! + x^3/3! + ... + x^k/k! theta = e^x / 2  [?]
    where theta = 1/3 + 4/(135 (k + 8)) [?] ; where k lies between 8/45 and 9/21 [?].
    (The denominators and the range for k are hard to read. Marked [?].)

(3) 1 + (x/4)^5 + (x^2/4^2)^5 + (x^3/4^3)^5 + &c. [?]
    = (sqrt(5)/(4 pi^2)) . e^{5x} / (5 x^2 - x + theta), where theta vanishes when x = infinity. [?]

(4) 1^2/(e^x - 1) + 2^2/(e^{2x} - 1) + 3^2/(e^{3x} - 1) + 4^2/(e^{4x} - 1) + &c.
    = (3/x^3) (1/1^3 + 1/2^3 + 1/3^3 + &c.) - 1/(12 x) + x/1440 + x^3/181440 + x^5/7257600 + x^7/159667200 + &c.
    when x is small. (Note: x may be given values from 0 to 2.)
    [The leading coefficient is read as "3" and is marked as a T2 item below.]

(5) 1/1001 + 1/1002^2 + 3/1003^3 + 4^2/1004^4 + 5^3/1005^5 + &c. = 1/1000 - 10^{-440} x 1.0125 nearly.
    (The numerator pattern k^{k-2} fits 1, 1, 3, 16, 125. The "nearly" claim is an approximation with a tiny stated error. [?])

(6) integral_0^a e^{-x^2} dx = sqrt(pi)/2 - e^{-a^2} / ( 2a + 1/(a + 2/(2a + 3/(a + &c.)))) [?]
    (The continued-fraction display is partly illegible. The shape shown is a reconstruction. Marked [?].)

(7) The coefficient of x^n in 1 / (1 - 2x + 2x^4 - 2x^9 + 2x^16 - &c.)
    = the nearest integer to (1/(4n)) { cosh(pi sqrt(n)) - sinh(pi sqrt(n)) / (pi sqrt(n)) }.

## Notes
- (1) is an Euler-Maclaurin type asymptotic. The constant 1/(4 pi^2) times the odd-cube sum matches zeta'(-2) = -zeta(3)/(4 pi^2) in shape. The "-1/(360 x)" term matches the B_4 correction for f(t) = t^2 log t. The statement is asymptotic, with "&c." indicating the continuation.
- (4) The Euler-Maclaurin check gives leading term 2 zeta(3)/x^3 (because the integral of t^2/(e^{xt}-1) over (0, infinity) equals 2 zeta(3)/x^3). The constant terms -1/(12x) and x/1440 match Euler-Maclaurin. The coefficient "3" as read disagrees with "2". This is a T2 item and no candidate is written for it.
- (7) The n = 1 and n = 2 cases agree with the coefficient of x^n (values 2 and 4) when the RHS is evaluated numerically.
