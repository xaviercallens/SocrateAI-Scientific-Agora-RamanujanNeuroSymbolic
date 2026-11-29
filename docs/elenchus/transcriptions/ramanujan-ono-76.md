# Transcription: 6-ramanujans-letters-from-ono-76.png

Source: Ramanujan's letter (Ono), folio (9), original page [23]. Section IX, "Theorems on Continued Fractions. A few examples are:".
Status: transcription only. Nothing here is verified. Uncertain glyphs are marked [?].

## Section IX

(1) 4/(x +) 1^2/(2x +) 3^2/(2x +) 5^2/(2x +) 7^2/(2x +) &c.
    = { Gamma((x+1)/4) / Gamma((x+3)/4) }^2

(2) If P = [ Gamma((x+m+n+1)/4) Gamma((x+m-n+1)/4) / ( Gamma((x-m+n+1)/4) Gamma((x-m-n+1)/4) ) ]
          x [ Gamma((x-m+n+3)/4) Gamma((x-m-n+3)/4) / ( Gamma((x+m+n+3)/4) Gamma((x+m-n+3)/4) ) ], then
    (1 - P)/(1 + P) = m/(x +) (1^2 - m^2)/(x +) (2^2 - m^2)/(x +) (3^2 - m^2)/(x +) (4^2 - m^2)/(x +) &c.
    [The arrangement of the continued fraction is partly illegible. Marked [?].]

(3) If z = 1 + (1/2)^2 x + (1.3/2.4)^2 x^2 + &c.
    and y = (pi/2) . [ 1 + (1/2)^2 (1-x) + (1.3/2.4)^2 (1-x)^2 + &c. ] / [ 1 + (1/2)^2 x + (1.3/2.4)^2 x^2 + &c. ], then
    1/((1 + a^2) cosh y) + 1/((1 + 9 a^2) cosh 3y) + 1/((1 + 25 a^2) cosh 5y) + &c.
    = (1/2) . z sqrt(x) / ( 1 + (a z)^2 / ( 1 + (2 a z)^2 x / ( 1 + (3 a z)^2 / ( 1 + (4 a z)^2 x / (1 + &c.) ) ) ) )  [?]
    where a is any quantity.
    (The continued-fraction nesting on the RHS is partly illegible. Marked [?].)

(4) If u = x / (1 +) x^5 / (1 +) x^10 / (1 +) x^15 / (1 +) x^20 / (1 +) &c.
    and v = (5/x)... [?] (The displayed v is (5 / x) / (1 +) x / (1 +) x^2 / (1 +) x^3 / (1 +) &c. [?] )
    then v^5 = u . (1 - 3u + 4u^2 - 3u^3 + u^4) / (1 + 3u + 4u^2 + 2u^3 + u^4).

(5) 1 / (1 +) e^{-2 pi} / (1 +) e^{-4 pi} / (1 +) e^{-6 pi} / (1 +) &c.
    = ( sqrt( (5 + sqrt(5))/2 ) - (sqrt(5) + 1)/2 ) . ( e^{2 pi} )^{1/5}.

(6) 1 / (1 -) e^{-pi} / (1 +) e^{-2 pi} / (1 -) e^{-3 pi} / (1 +) &c.
    = ( sqrt( (5 - sqrt(5))/2 ) - (sqrt(5) - 1)/2 ) . ( e^{pi} )^{1/5}.
    [The sign pattern of the continued fraction is partly illegible. Marked [?].]

(7) 1 / (1 +) e^{-pi sqrt(n)} / (1 +) e^{-2 pi sqrt(n)} / (1 +) e^{-3 pi sqrt(n)} / (1 +) &c. can be exactly found if n be any positive rational quantity.
    [A claim with no closed form stated. Partly legible; a note in the margin reads "... omit", which is not transcribed.]

## Notes
- (1) is a Ramanujan-type continued fraction for a ratio of Gamma functions. T2 numeric check.
- (4) involves Rogers-Ramanujan-type continued fractions in u and v. The exact nesting is a T2 item.
- (5) and (6) are the Rogers-Ramanujan continued fraction values at q = e^{-2 pi} and q = e^{-pi} (with signs). The two RHS forms are legible. The fifth-root prefactor is e^{2pi/5} and e^{pi/5} respectively.
- (7) is a claim, not an identity.
