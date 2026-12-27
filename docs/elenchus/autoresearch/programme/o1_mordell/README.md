# O1: the correction term of the formula for ψ₁ and the Mordell integrals of the literature

Open statement O1 of the article: *the correction term of the formula for ψ₁ equals the Mordell integral of
Watson (1937) or of Gordon and McIntosh (2003).*

Files: `o1_check.py` (exit code 1 if a check fails or a control does not fail), `o1_check_output.txt` (its
output; exit code 0, run with `taskset -c 2,3 nice -n 19`, 40 s, mpmath 1.3.0 of the AutoevolveAI venv).

## 1. The formula under test (F)

ψ₁(q) = Σ_{n≥0} q^{n(n+1)/2}(−q;q)_n, t > 0, q = e^{−t}, p = e^{−π²/t}:

    ψ₁(e^{−t}) = M(t)[φ₀(−p²) + ((√5−1)/2) p^{−4/5} φ₁(−p²)] − e^{11t/60} J(t),
    M(t) = √(2/(5−√5)) √(π/t) exp(π²/(60t) + 11t/60),
    J(t) = π^{−1/2} ∫_ℝ e^{−x²} cosh(3wx)/(2cosh(10wx) − 1) dx,   w = √(t/15).

Multiplied by q^{11/60} = e^{−11t/60} it reads

    q^{11/60} ψ₁(q) = e^{−11t/60} M(t)[…] − J(t).                                   (F′)

## 2. Sources: what was actually read

| source | access | what was read |
|---|---|---|
| R. J. McIntosh, *The H and K family of mock theta functions*, Canad. J. Math. 64 (2012), no. 4, 935–960, doi:10.4153/CJM-2011-066-0, PDF at https://www.cambridge.org/core/services/aop-cambridge-core/content/view/0C99A233135BAFD308606B5D3B724669/S0008414X00009317a.pdf/the-h-and-k-family-of-mock-theta-functions.pdf (free on the publisher's site) | read (text extracted with pdftotext) | pp. 936–937 (definitions of M(x,q) and N(y,q), and the remark that N(r,q) of [GM2003] is N(e^{2πir},q) with a misprint corrected), Section 4 "Transformation Laws", pp. 947–948, in particular the display introduced by "The analogous transformation laws for M(q^r, q) are [12]" and the definition of the Mordell integrals J, J₁, J₂ (p. 948); reference [12] there is Gordon–McIntosh 2003. |
| S. Zwegers, *Mock Theta Functions*, PhD thesis, Utrecht 2002, arXiv:0807.4834 (https://arxiv.org/pdf/0807.4834) | read (pdftotext) | Definition 1.1 (Mordell integral h), Proposition 1.2, Proposition 1.10, Definition 4.1, Proposition 4.2, Lemma 4.11, Proposition 4.13, Proposition 4.14 (Section 4.4, pp. 77–83). |
| B. Gordon and R. J. McIntosh, *Modular transformations of Ramanujan's fifth and seventh order mock theta functions*, Ramanujan J. 7 (2003), no. 1–3, 193–222, doi:10.1023/A:1026299229509 | **not read** | the publisher page returned HTTP 503; it is not open access as far as I could tell. Its law for M(q^r,q) is known here only through McIntosh's 2012 restatement. Whether it states a law for ψ₁ itself, and in which form, is not known to me. |
| G. N. Watson, *The mock theta functions (2)*, Proc. London Math. Soc. (2) 42 (1937), 274–304, doi:10.1112/plms/s2-42.1.274 | **not read** | publisher page (Wiley) returned HTTP 403 (paywalled). |
| Gordon and McIntosh, *A survey of classical mock theta functions* (2012) | **not read** | no free copy found. |

BibTeX of the source used that is not in `dualscale/refs/bib/dualscale.bib` (the .bib was not edited):

```bibtex
@article{McIntosh2012HK,
  author  = {R. J. McIntosh},
  title   = {The {$H$} and {$K$} family of mock theta functions},
  journal = {Canad. J. Math.},
  volume  = {64},
  number  = {4},
  year    = {2012},
  pages   = {935--960},
  doi     = {10.4153/CJM-2011-066-0}
}
```

(The .bib also lacks the pages and doi of `GordonMcIntosh2003`: 193–222, doi:10.1023/A:1026299229509, as given
in reference [12] of McIntosh 2012.)

## 3. The literature formula used (L), as read in McIntosh 2012, p. 948

With q = e^{−α}, q₁ = e^{−β}, αβ = π², r a non-integer rational,

    M(x,q) = Σ_{n≥0} q^{n(n+1)} / ((x;q)_{n+1} (q/x;q)_{n+1}),
    N(y,q) = Σ_{n≥0} q^{n²} / ((yq;q)_n (y^{−1}q;q)_n),

    q^{(3/2)r(1−r) − 1/24} M(q^r, q) = √(π/(2α)) csc(πr) q₁^{−1/6} N(e^{2πir}, q₁⁴) − √(3α/(2π)) J(r, α),
    J(r, α) = ∫₀^∞ e^{−(3/2)αx²} [cosh((3r−2)αx) + cosh((3r−1)αx)] / cosh((3/2)αx) dx.

McIntosh attributes this law to Gordon–McIntosh 2003 ([12] in his list). It is a law for M(q^r, q), **not** for
ψ₁; the link to ψ₁ is in Section 5 below. I call his integral J_McI(r, α) to avoid a clash with J(t).

## 4. Identification of the integrals (exact change of variables)

1. Kernel. cosh 15y = cosh 5y (4cosh² 5y − 3) = cosh 5y (2cosh 10y − 1), so
   cosh 3y / (2cosh 10y − 1) = cosh 3y cosh 5y / cosh 15y = (cosh 8y + cosh 2y) / (2 cosh 15y).
2. The integrand is even, so J(t) = π^{−1/2} ∫₀^∞ e^{−x²} (cosh 8wx + cosh 2wx) / cosh 15wx dx.
3. Put α = 10t and x = s·u with s = √(15t) = √(3α/2). Then x² = (3/2)α u², ws = √(t/15)·√(15t) = t = α/10, so
   15wx = (3/2)αu, 8wx = (4/5)αu, 2wx = (1/5)αu. With r = 2/5: 3r − 2 = −4/5 and 3r − 1 = 1/5, and cosh is even.
   Hence

       J(t) = π^{−1/2} √(3α/2) ∫₀^∞ e^{−(3/2)αu²} [cosh((3r−2)αu) + cosh((3r−1)αu)] / cosh((3/2)αu) du
            = √(3α/(2π)) J_McI(2/5, α),     α = 10t.

So **the integral term of (F′) is, with the same sign, factor and normalisation, the integral term
−√(3α/(2π)) J_McI(r, α) of the law (L) taken at r = 2/5 and α = 10t**, that is, at base q^{10} = e^{−α} and
argument q^{4} = (q^{10})^{2/5}. Conventions: McIntosh's q is our q^{10} (α = 10t, not t; not q vs q² but q vs
q^{10}); his q₁ = e^{−π²/(10t)} = p^{1/10}, and q₁⁴ = p^{2/5}; the exponent (3/2)r(1−r) − 1/24 at r = 2/5 is
191/600, so his left side is q^{191/60} M(q⁴, q^{10}). The value r = 3/5 gives the same law (M and J_McI are
symmetric under r ↦ 1 − r); r = 1/5, 1/10, 3/10 and α = 5t do not give J(t) (controls below).

Same integral in Zwegers' normalisation (Definition 1.1, h(z;τ) = ∫_ℝ e^{πiτx²−2πzx}/cosh πx dx, h even by
Proposition 1.2(4)): substituting x = πu/(15w),

    J(t) = ½ √(−iτ′) [h(1/15; τ′) + h(4/15; τ′)],   τ′ = iπ/(15t) = −1/(30τ),  where q = e^{2πiτ}.

The level 30τ is the one at which Zwegers' non-holomorphic part G_{5,2} of Proposition 4.13 is built
(R_{a,b}(30τ)); with Proposition 1.10(2) this is consistent, but I did **not** derive the correction term of ψ₁
from Proposition 4.13 (that needs M₅ of Proposition 4.10 and the transformation of G_{5,2}, not done).

## 5. Why the integral of a law for M(q⁴, q^{10}) is the integral of ψ₁

Subtracting (L) at r = 2/5, α = 10t from (F′), the two integrals cancel exactly (Section 4), leaving an
integral-free relation:

    q^{11/60}[ψ₁(q) − q³ M(q⁴, q^{10})]
       = e^{−11t/60} M(t)[φ₀(−p²) + ((√5−1)/2) p^{−4/5} φ₁(−p²)] − √(π/(20t)) csc(2π/5) e^{π²/(60t)} N(e^{4πi/5}, p^{2/5}).

This is the shape of a mock theta conjecture (ψ₁ minus an Appell–Lerch-type sum is a theta quotient; compare
Hickerson 1988 and Zwegers' Proposition 4.14, where 2q^{11/60}ψ₁ + q^{11/60}f₁ is a component of a modular
form). I did **not** find this exact relation in a source I read, and I did not prove it; it is a consequence
of (F) and (L), and is checked below at five points only. No novelty is claimed: relations of this kind are
the subject of Hickerson (1988) and Gordon–McIntosh, which I did not read on this point.

## 6. Numbers (o1_check_output.txt)

Fresh points t = 3, 7/10, 1/3, 13/2, 5/4 (none is 2^k or 1/(10·2^j)). Interval arithmetic (mpmath.iv, 100 digits).
Tolerance for a check: |difference| ≤ 10^{−60}; a control must give |difference| ≥ 10^{−30}.

| t | (F) certified bound on \|ψ₁ − RHS\| | (L) at r = 2/5, α = 10t | integral-free relation of §5 |
|---|---|---|---|
| 3 | 6.9e−87 | 4.0e−87 | 1.0e−97 |
| 7/10 | 4.7e−87 | 4.2e−87 | 7.6e−99 |
| 1/3 | 4.7e−87 | 4.4e−87 | 1.4e−92 |
| 13/2 | 1.3e−86 | 3.9e−87 | 1.2e−96 |
| 5/4 | 5.1e−87 | 4.0e−87 | 3.4e−100 |

Controls (certified lower bounds of |difference| in (F)), all clearly nonzero:

| t | 13t/60 for 11t/60 | (√5−1)/2 dropped | cosh 2wx for cosh 3wx | correction omitted |
|---|---|---|---|---|
| 3 | 0.0547 | 0.0117 | 0.0172 | 0.520 |
| 7/10 | 0.0138 | 4.4e−8 | 0.0112 | 0.586 |
| 1/3 | 0.00758 | 6.4e−16 | 0.00871 | 0.678 |
| 13/2 | 0.171 | 0.123 | 0.0274 | 0.705 |
| 5/4 | 0.0226 | 5.7e−5 | 0.0132 | 0.532 |

(The (√5−1)/2 control is small at small t only because the φ₁ term itself is of size M(t)p^{6/5}; it is still
10^{70} times the certified error.) Float controls (mpmath.quad, not certified), t = 3: replacing r = 2/5 by
1/5, 1/10, 3/10 changes J by −0.233, −0.754, −0.0643; α = 5t instead of 10t by −0.0955.

## 7. What is certified and what is not

Certified (interval arithmetic with explicit tail and quadrature bounds), at the five points only:
- the series ψ₁, φ₀, φ₁, M(q⁴,q^{10}), N(e^{4πi/5},p^{2/5}): partial sums in interval arithmetic plus a tail
  bound (written in each function's docstring: geometric majorants of q^{n(n+1)/2}, |x|^{n²}, Q^{n(n+1)}, u^{n²},
  with the products bounded by exp(q/(1−q)), exp(|x|/(1−|x|²)), the lower bound 1 − (x+Q/x)Q^{n+1}/(1−Q) of the
  remaining denominator, and 1 for N since cos(4π/5) < 0);
- the integral J(t): trapezoid sum with step h in interval arithmetic; f(z) = π^{−1/2}e^{−z²}cosh 3wz cosh 5wz /
  cosh 15wz is analytic for |Im z| < π/(30w); on |Im z| ≤ d = π/(60w) one has |cosh 15wz|² = sinh²15wx + cos²15wb
  ≥ cosh²15wx / 2 and |cosh 3wz cosh 5wz| ≤ cosh 3wx cosh 5wx ≤ cosh 15wx, so ∫|f(x+ib)|dx ≤ M_d = √2 e^{d²}. By
  Poisson summation h Σ f(kh) − ∫f = Σ_{m≠0} f̂(2πm/h) with |f̂(ξ)| ≤ M_d e^{−d|ξ|} (shift of contour), so the
  discretisation error is ≤ 2M_d/(e^{2πd/h} − 1); h = 2πd/200 makes it ≈ 4e−87. Truncation at |x| ≤ X ≈ 14.5:
  ≤ e^{−X²}/(X√π) since |f(x)| ≤ e^{−x²}/√π. The same bound covers the control kernel cosh 2wx.
- hence the three relations (F), (L) and §5 hold at these five points to within the stated bounds, and the four
  controls fail at every point.

Exact, by a written argument (not formalised): the change of variables of Section 4, J(t) = √(3α/(2π)) J_McI(2/5, α),
α = 10t, and the Zwegers form J(t) = ½√(−iτ′)[h(1/15;τ′) + h(4/15;τ′)]. (Also cross-checked in floating point by
mpmath.quad, differences ≤ 1e−81, not certified.)

Not certified / not done:
- (F), (L) and the relation of Section 5 are verified at five points, not proved for all t > 0.
- The law (L) was read in McIntosh's 2012 restatement, not in Gordon–McIntosh 2003; it holds numerically at
  the five points, which confirms the reading of its constants.
- Watson 1937 and Gordon–McIntosh 2003 were not read (paywalled / unavailable); whether either states a
  transformation law for ψ₁ itself, with this integral, is not known to me.
- The relation ψ₁(q) − q³M(q⁴,q^{10}) = (theta-type expression) was not matched with a statement in the
  literature and not proved.
- The derivation of the correction term from Zwegers' Proposition 4.13 (G_{5,2}, M₅) was not carried out.

## 8. What this settles of O1

O1 as worded ("equals the Mordell integral of Watson (1937) or of Gordon and McIntosh (2003)"): the integral
term e^{11t/60}J(t) of the ψ₁ formula is, by an exact change of variables, the Mordell integral
√(3α/(2π))J(2/5, α), α = 10t, of the Gordon–McIntosh transformation law for M(q^r, q) as restated by McIntosh
(Canad. J. Math. 2012, p. 948), times e^{11t/60}. Watson 1937 is not involved in what was checked. The remaining
step, that ψ₁ and q³M(q⁴,q^{10}) differ by a function with an integral-free transformation law, is checked at
five points (certified arithmetic) but taken from no source and not proved.
