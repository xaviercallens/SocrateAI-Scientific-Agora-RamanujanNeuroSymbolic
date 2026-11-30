<!--
Explainers for the new edition (English). 16 sections, in book order. Each is a fragment to be
inserted at the END of the section named in explainers_plan.md (before the next heading).
Figure numbers 10-28 follow the order of appearance in the book (see the plan).
Sources of constants, in words: G = 6.67430e-11 m^3 kg^-1 s^-2 (CODATA 2022, NIST); c, hbar, k_B
are exact SI values; solar mass 1.989e30 kg from the IAU 2015 nominal GM_sun = 1.3271244e20 m^3/s^2
divided by G; Earth 5.972e24 kg and Moon 7.342e22 kg (NASA planetary fact sheets);
CMB temperature 2.7255 K (Fixsen and Mather 2002, COBE-FIRAS).
Every derived number was recomputed for this book with mpmath or exact integers.
-->

### Explainer — Can empty space push two plates together?

**The question.** If nothing lies between two metal plates, why do they attract each other?

Quantum theory says each mode of the electromagnetic field has a zero-point energy $\hbar\omega/2$, even in the dark and the cold. Between two parallel conducting plates a distance $d$ apart (written $a$ in Section 3.1), only some modes fit; outside, all of them do. The energy of the modes that fit differs from the energy of those that do not, and that *difference* depends on $d$. After regularization it gives, per unit area, $E/A = -\pi^2\hbar c/(720\,d^3)$, hence an attractive pressure

$$P(d) = \frac{\pi^2 \hbar c}{240\, d^4}.$$

Here are the numbers, computed with the exact SI values of $\hbar$ and $c$:

| gap $d$ | pressure |
|---|---|
| 1 µm | 0.0013 Pa |
| 100 nm | 13 Pa |
| 10 nm | $1.3\times10^{5}$ Pa, about 1.3 atmospheres |

Halve the gap and the pressure is multiplied by 16. That is why the effect is invisible at the scale of a hand and decisive at the scale of the parts of a nanomachine.

The measurements are real. In 1997 Lamoreaux used a torsion pendulum at gaps from 0.6 to 6 µm and found agreement with the prediction to about 5%. In 1998 Mohideen and Roy used an atomic force microscope between a metallized sphere and a plate, from 0.1 to 0.9 µm, with a statistical precision of about 1% at the smallest gap [Physics]. Be careful with the word "agreement": real plates are not perfect conductors, are rough and are not at zero temperature, and the theory used for comparison includes these corrections. The sphere-plate geometry is not the parallel-plate geometry either.

![The Casimir pressure between two ideal plates](figures/f16_casimir_force.svg)

*Figure 10 — Casimir pressure of two ideal parallel plates as a function of the gap, on logarithmic axes: a straight line of slope $-4$. The gap ranges of the two experiments cited in the text are marked. No measured point is drawn: the curve is the formula.*

The link with Ramanujan is the number $\zeta(-3) = 1/120$ of the 1913 letter, which turns $-\pi^2\hbar c/(6d^3)\,\zeta(-3)$ into $-\pi^2\hbar c/(720\,d^3)$.

**What is established / what is not.** **[Lean ✓]** the number: $-(\pi^2/6)\zeta(-3) = -\pi^2/720$ (`casimir_coefficient`), and $\zeta(-3)=1/120$ (`ramanujan67_zeta_cube_sum_proof`). **[Physics]** the force exists and has been measured, with the corrections above. Not established: that this proves the zero-point energy of the vacuum "is real" in the sense of a gravitating energy. The same force can be derived from fluctuating charges in the plates (Lifshitz theory) without any infinite sum, and physicists do not all draw the same conclusion about the vacuum. The sentence "the 1/120 of the letter is inside an experimental result" is therefore a manner of speaking: the number is in the ideal formula, not in a measured quantity.

---

### Explainer — Why 26 and 10, and what does that prove?

**The question.** Why does string theory ask for 26 dimensions, or 10, and does the calculation of Chapter 3 show that space has that many?

The argument has three steps. First, a closed bosonic string in $D$ dimensions has, in the usual gauge, $D-2$ independent directions of vibration. Second, the zero-point energy of these $D-2$ directions is $(D-2)\cdot\tfrac12\zeta(-1) = -(D-2)/24$, and the constant $a$ that enters the mass formula is minus that, $a=(D-2)/24$. Third comes the physical requirement. The first excited level contains vibrations with $D-2$ possible polarizations. A particle of the Lorentz-invariant theory with $D-2$ polarizations must be massless, like the photon; the mass formula makes it massless only if $a = 1$. If $a \neq 1$, the theory does not respect Lorentz symmetry, which is to say it does not describe a spacetime. Hence $(D-2)/24 = 1$ and $D = 26$. With fermions added (the superstring), the offset becomes $(D-2)/16$ and the requirement is $1/2$, hence $D = 10$.

The tidy part is the arithmetic, which is two lines, and Lean checks it. The part that carries the physics is the choice of the equation $a = 1$ and the meaning given to $\zeta(-1)$.

What the result does not say is also instructive. In Polyakov's approach, strings can be formulated in fewer than 26 dimensions by adding an extra field (the Liouville field), which makes up for the missing "central charge". The number 26 is therefore the dimension of the simplest consistent formulation, not an observable. As for the 10 of the superstring, the six extra dimensions are supposed to be rolled up so small that we do not see them; no experiment has detected them. And no experiment has confirmed string theory at all: the formula for $D$ is a theorem of a framework, not a measurement of the universe [Conjecture] as a description of nature.

For the reader who wants a single sentence: the cancellation that fixes $D$ is the same sum $1+2+3+\cdots$ as in the first letter, interpreted by $\zeta(-1) = -1/12$. That is why this explainer belongs next to Ramanujan's letter, and why it is not an argument that Ramanujan knew string theory.

**What is established / what is not.** **[Lean ✓]** $\tfrac12\zeta(-1) = -\tfrac1{24}$ (`zero_point_boson`); $\zeta(-1,\tfrac12)=\tfrac1{24}$ (`hurwitz_half_neg_one`); $a = 1 \iff D = 26$ (`bosonic_critical_dimension`); $a=\tfrac12 \iff D=10$ (`superstring_critical_dimension`). **[Physics]** the consistency conditions [Lovelace1971; Polchinski1998], not formalized. **[Conjecture]** that nature is described by a string theory. Nothing here shows that spacetime has 10 or 26 dimensions.

---

### Explainer — How large is p(300), and how good was the 1918 formula?

**The question.** The formula of Hardy and Ramanujan is an approximation. By how much does it miss, and what replaced it?

Exact counting is possible but heavy. By Euler's recurrence, one finds $p(100) = 190{,}569{,}292$ and, with exact integers,

$$p(300) = 9{,}253{,}082{,}936{,}723{,}602,$$

a number of 16 digits. The next one is startling: $p(1000)$ has 32 digits, about $2.4\times10^{31}$, and $p(n)$ exceeds $10^{80}$, the order of magnitude usually quoted for the number of atoms in the observable universe, as soon as $n = 5768$ (computed here).

The 1918 formula $\dfrac{1}{4n\sqrt3}\,e^{\pi\sqrt{2n/3}}$ always overestimates, and the excess shrinks slowly:

| $n$ | formula / exact |
|---|---|
| 100 | 1.0457 |
| 200 | 1.0320 |
| 300 | 1.0260 |
| 1000 | 1.0142 |

The relative error is of the order of $1/(\pi\sqrt{2n/3})$, which tends to 0 but like an inverse square root of $n$. The decisive improvement is Rademacher's exact series: its first term already corrects most of this error, and each further term reduces it again:

| $n$ | error with 1 term | 2 terms | 3 terms | 5 terms |
|---|---|---|---|---|
| 100 | $-347$ | $+1.65$ | $-0.94$ | $+0.06$ |
| 200 | $-36{,}202$ | $+80.9$ | $-6.7$ | $-0.14$ |
| 300 | $-1.4\times10^{6}$ | $-1409$ | $-31.9$ | $+0.018$ |

Once the error is below $1/2$, rounding to the nearest integer gives $p(n)$ exactly: five terms suffice for $n = 100$, 200 and 300.

![p(n) at scale, and the accuracy of the formulas](figures/f10_partitions_scale.svg)

*Figure 11 — On the left, $p(n)$ for $n \le 1000$ on a logarithmic axis, with the 1918 formula; $p(300)$ is marked. On the right, the error of Rademacher's series as a function of the number of terms kept, for $n = 100, 200, 300$.*

**What is established / what is not.** **[Theorem]** the asymptotic formula [HardyRamanujan1918] and the exact series [Rademacher1937]. All numbers in the tables were computed for this book, with exact integers for $p(n)$ and 40-digit arithmetic for the series; a table is evidence, not a proof. In Lean, only the exponent is related to partitions (`cardy_c1_eq_hardy_ramanujan`, an algebraic identity); no asymptotic law for $p(n)$ is proved there. The elementary bound $\ln p(n)\le\pi\sqrt{2n/3}$ is proved on paper in Appendix E.4.

---

### Explainer — Congruences you can see, and the crank

**The question.** Why is $p(5n+4)$ always a multiple of 5, and what hidden structure explains it?

The first values are $p(4)=5$, $p(9)=30$, $p(14)=135$, $p(19)=490$, $p(24)=1575$, $p(29)=4565$. By exact computation, for all $n\le 999$ with $n \equiv 4 \pmod 5$ (200 values) $p(n)$ is divisible by 5. The same holds for $p(7n+5)$ modulo 7 (143 values) and $p(11n+6)$ modulo 11 (91 values). Outside these classes, the proportion of multiples is 17.7%, 14.1% and 11.8% respectively: ordinary chance. Figure 12 shows the first as a table of residues, in rows of five: one column is entirely zero.

![p(n) modulo 5: one column is zero](figures/f20_congruences_mod5.svg)

*Figure 12 — The residues of $p(n)$ modulo 5 for $0 \le n \le 99$, in rows of five. In the column $n \equiv 4 \pmod 5$ every cell is 0.*

A congruence calls for an explanation of the form "the $p(5n+4)$ partitions fall into five equal groups". In 1944 Dyson proposed a statistic, the *rank* (largest part minus number of parts), which does this modulo 5 and 7 but fails modulo 11. He conjectured that a second statistic should exist. It was found in 1988 by Andrews and Garvan: the *crank*. For a partition with largest part $\ell$, $\omega$ parts equal to 1 and $\mu$ parts larger than $\omega$, the crank is $\ell$ if $\omega = 0$, and $\mu - \omega$ otherwise. For the 30 partitions of 9 it takes values from $-9$ to $9$, and the residues modulo 5 are distributed $6,6,6,6,6$. We verified the same equal split for $n = 4, 9, 14, 19$ (sizes $1, 6, 27, 98$ per class).

![The crank of the 30 partitions of 9](figures/f17_crank_mod5.svg)

*Figure 13 — Distribution of the crank of the partitions of 9 (left) and its residues modulo 5 (right): five classes of 6.*

In the lost notebook, pages 58 and 59 write coefficients of the crank generating function; Lean has checked a finite number of these coefficients (`crank_at_one`: at $x = 1$ they are $p(n)$). We do not claim that Ramanujan knew the combinatorial definition.

**What is established / what is not.** **[Theorem]** the three congruences (Ramanujan) and the crank splitting (Andrews and Garvan 1988). **[Lean ✓]** only finite statements about the crank coefficients (`crank_at_one`, `crank_logDeriv`). The congruence for every $n$ is not covered by the Lean statements above. Computing 1000 values proves nothing about $n = 1001$. <!-- LEAN-NEW -->

---

### Explainer — A black hole in numbers: 3 km, 9 mm

**The question.** How small would the Sun, or the Earth, have to be to become a black hole?

For a mass $M$ the Schwarzschild radius is $r_s = 2GM/c^2$, proportional to $M$: about 2.95 km per solar mass. With CODATA 2022 for $G$:

| object | mass | $r_s$ | mean density inside $r_s$ |
|---|---|---|---|
| Moon | $7.34\times10^{22}$ kg | 0.109 mm | |
| Earth | $5.97\times10^{24}$ kg | 8.87 mm | |
| Sun | $1.989\times10^{30}$ kg | 2.95 km | $1.8\times10^{19}$ kg/m$^3$ |
| Sgr A* | $4.0\times10^{6}\,M_\odot$ | $1.18\times10^{10}$ m, 17 solar radii | |
| M87* | $6.5\times10^{9}\,M_\odot$ | $1.92\times10^{13}$ m, 128 AU | 0.44 kg/m$^3$ |

For the supermassive ones, masses are those of the Event Horizon Telescope papers (M87*: 6.5 billion; Sgr A*: 4.0 million solar masses). The density row is the lesson. Compressing the Sun into 3 km requires $1.8\times10^{19}$ kg/m$^3$, about eighty times nuclear density. The mass of M87*, spread inside its own horizon, has a density lower than that of air (0.44 kg/m$^3$ against 1.2). A black hole is not "very dense matter"; it is a region whose escape speed reaches $c$, and its size grows with its mass. The horizon of M87* is four times the radius of Neptune's orbit.

Beware of two misreadings. The Sun, the Earth and the Moon are not black holes: these radii say what they would be *if* all their mass were inside. And not just any compression leads to this: a collapsing star becomes a black hole only above a few solar masses; lighter objects stop as white dwarfs or neutron stars.

Also note what the formula does not need: nothing quantum. $r_s$ is the 1916 result of general relativity, long before anyone dreamed of entropy.

**What is established / what is not.** **[Physics]** the radius formula and the masses (stellar orbits for Sgr A*, gas dynamics and imaging for M87*, with uncertainties of about ten percent). Lean contains no statement about $r_s$. The table is computed for this book. For the formation of black holes from stars, only the order of magnitude "a few solar masses" is given here, without proof.

---

### Explainer — How many states does a black hole hide?

**The question.** What does it mean that a black hole has an entropy, and how big is it for real objects?

Boltzmann's definition is $S = k_B\ln\Omega$, where $\Omega$ is the number of microscopic states compatible with what we see. Bekenstein and Hawking showed that a black hole's entropy is its horizon area in Planck units:

$$\frac{S}{k_B} = \frac{A}{4\,\ell_P^2}, \qquad \ell_P^2 = \frac{\hbar G}{c^3} = 2.612\times10^{-70}\ \text{m}^2 \quad(\ell_P = 1.616\times10^{-35}\ \text{m}).$$

For a Schwarzschild black hole, $A = 16\pi G^2M^2/c^4$, so $S\propto M^2$: doubling the mass multiplies the entropy by four.

| object (as a black hole) | $S/k_B$ |
|---|---|
| Moon | $1.4\times10^{62}$ |
| Earth | $9.5\times10^{65}$ |
| Sun | $1.05\times10^{77}$ |
| Sgr A* ($4.0\times10^6\,M_\odot$) | $1.7\times10^{90}$ |
| M87* ($6.5\times10^9\,M_\odot$) | $4.4\times10^{96}$ |

For the Sun, $\Omega = e^{1.05\times10^{77}}$: written in decimal, that number has about $4.6\times10^{76}$ digits, and this is $1.5\times10^{77}$ bits. For comparison, the ordinary Sun has an entropy of the order of $10^{57}$ to $10^{58}\,k_B$: roughly one to ten $k_B$ per nucleon, for $1.2\times10^{57}$ nucleons (an order of magnitude, not a precise value). The black hole of the same mass would have $10^{19}$ to $10^{20}$ times more.

![Entropy of black holes of real masses](figures/f14_entropy_real.svg)

*Figure 14 — $S/k_B$ of Schwarzschild black holes as a function of mass (logarithmic axes: a straight line of slope 2), with the Moon, Earth, Sun, Sgr A* and M87* marked.*

Two things are odd. The entropy grows with the *area*, not the volume, which is what one would expect of ordinary matter. And the question "what are the $\Omega$ states?" has an answer only in special cases: Strominger and Vafa counted the states of particular extremal black holes in string theory and recovered the area law (Section 5.3). For the black holes of the sky, nobody can count.

**What is established / what is not.** **[Physics]** the area law [Bekenstein1973; Hawking1975], as a semiclassical result. **[Lean ✓]** $S = 4\pi GM^2$ *assuming* the area law, and $dS/dM = 8\pi GM$ (`schwarzschild_entropy`, `schwarzschild_first_law`). The table is computed for this book. Not established: any microscopic count for astrophysical black holes; Kerr black holes have a different area formula than the one used here.

---

### Explainer — Why the same formula counts partitions and states of black holes

**The question.** Why does the function that counts partitions appear in the entropy of strings and black holes?

Take one free boson in two dimensions. Its states at level $n$ are in one-to-one correspondence with the partitions of $n$: a partition says how many quanta of each energy. So $p(n)$ counts states, and the central charge is $c = 1$. Cardy's formula says that for *any* conformal field theory of central charge $c$, $\ln\Omega(n)\sim 2\pi\sqrt{cn/6}$. For $c=1$: $2\pi\sqrt{n/6}=\pi\sqrt{2n/3}$, the exponent of Hardy and Ramanujan.

Where does it come from? The generating function $\sum\Omega(n)\,e^{-nt}$ is a modular object: its behaviour as $t\to0$ (high temperature) follows from its behaviour at the other end, where only the vacuum matters, and it grows like $e^{\pi^2c/(6t)}$. Heuristically, one term is smaller than the sum: $\Omega(n)\,e^{-nt}\lesssim e^{\pi^2c/(6t)}$, so $\ln\Omega(n)\le nt+\pi^2c/(6t)$; the best $t$ is $\pi\sqrt{c/(6n)}$ and gives $2\pi\sqrt{cn/6}$. This is exactly the proof of Appendix E.4 with $c=1$: that proof is Cardy's formula in miniature. The exponent only is predicted: for $n=100$ it is $25.65$, while $\ln p(100) = 19.07$. The difference is the prefactor, $\ln(4\cdot100\sqrt3)=6.54$, which the formula neglects (see Figure 11).

The same recipe gives other counts: $c=24$ gives $4\pi\sqrt n$ (the states of 24 transverse bosons, the factor $1/\eta^{24}$ of Chapter 6); $c_{\text{eff}} = 2/5$ gives $2\pi\sqrt{n/15}$ (the Lee–Yang model of Chapter 7). A black hole enters when its microstates are described by such a theory, which string theory proposes for certain extremal charged black holes.

**What is established / what is not.** **[Lean ✓]** the algebra: `cardy_c1_eq_hardy_ramanujan`, `cardy_c24`, `cardy_lee_yang`, `cardy_strominger_vafa`. **[Theorem]** Cardy's formula for unitary theories with a unique vacuum [Cardy1986], at fixed $c$ and large $n$. Not established: that the states of an astrophysical black hole form such a theory. In this repository the Cardy formula is a definition (Section 5.5), and nothing here is a micro-macro theorem. <!-- LEAN-NEW -->

---

### Explainer — The 2.7 K sky and the number $\zeta(4)$

**The question.** What is the cosmic microwave background, and where does $\pi^4/15$ come from?

The universe is filled with radiation that is almost exactly that of a black body at temperature $T = 2.7255$ K (COBE-FIRAS, Fixsen and Mather 2002). The 1996 measurement of its spectrum deviates from a perfect Planck curve by less than 50 parts per million of the peak brightness (root mean square) [Physics]. Per unit frequency the spectrum peaks near 160 GHz (near 1.06 mm if it is plotted per unit wavelength).

Where does the $\zeta(4)$ come from? Planck's law gives each mode an energy $x/(e^x-1)$ (in units of $k_BT$), with $x = h\nu/k_BT$, and the number of modes grows like $x^2$. The total energy is proportional to $\int_0^\infty x^3/(e^x-1)\,dx$. Expand $1/(e^x-1)=\sum_{n\ge1}e^{-nx}$ and integrate term by term: $\int x^3e^{-nx}dx = 6/n^4$. So the integral is $6\,\zeta(4) = 6\cdot\pi^4/90=\pi^4/15$. The Stefan–Boltzmann constant $\sigma = 2\pi^5k_B^4/(15h^3c^2) = 5.6704\times10^{-8}$ W m$^{-2}$ K$^{-4}$ follows, and with it the energy density $aT^4 = 4.17\times10^{-14}$ J/m$^3$ (0.26 eV per cm$^3$). A related integral, with $\zeta(3)$, counts the photons: 411 per cm$^3$.

![The Planck spectrum at 2.7255 K](figures/f15_cmb_planck.svg)

*Figure 15 — Planck spectrum at 2.7255 K: brightness as a function of frequency, peak at 160 GHz; the area under the curve is $\propto\zeta(4)$. The curve is the formula; the real spectrum is indistinguishable from it at this scale.*

![The cosmic microwave background seen by the Planck satellite](images/cmb.jpg)

*Figure 16 — The sky in microwaves, map of the Planck satellite (credit given in the file's metadata): the colours show temperature differences of about one part in 100,000 around 2.7255 K. The tiny irregularities are what matters for cosmology; the mean value is what matters here.*

This is the same function $\zeta$ as for the vacuum ($\zeta(-3)$) and the zero-point of strings ($\zeta(-1)$). It is also the radiation with which a black hole must compete (next explainer).

**What is established / what is not.** **[Lean ✓]** the number $\Gamma(4)\zeta(4)=\pi^4/15$ (`stefan_boltzmann_constant`). **[Theorem]** the equality with the integral, the term-by-term integration above, not formalized. **[Physics]** the temperature and the spectrum, measured. Lean knows nothing of the value 2.7255 K, and the cosmology behind the background is not discussed here.

---

### Explainer — Are real black holes hotter or colder than the sky?

**The question.** Does a black hole of the sky evaporate today?

Hawking's temperature is $T_H = \hbar c^3/(8\pi G M k_B)$. Computed for real masses:

| black hole | $T_H$ | colder than 2.7255 K? | evaporation time (isolated) |
|---|---|---|---|
| Moon mass | 1.67 K | yes | $1.0\times10^{45}$ years |
| Earth mass | 0.0205 K | yes | $5.7\times10^{50}$ years |
| 1 solar mass | $6.2\times10^{-8}$ K | yes | $2.1\times10^{67}$ years |
| GW150914 remnant (62 $M_\odot$) | $1.0\times10^{-9}$ K | yes | $5\times10^{72}$ years |
| Sgr A* | $1.5\times10^{-14}$ K | yes | $1.3\times10^{87}$ years |
| M87* | $9.5\times10^{-18}$ K | yes | $6\times10^{96}$ years |

All are colder than the sky: only a black hole lighter than $4.5\times10^{22}$ kg (61% of the mass of the Moon) is hotter than 2.7255 K. The universe is 13.8 billion years old, about $1.4\times10^{10}$ years: negligible on these scales.

A power comparison is more telling. A black hole of one solar mass radiates $9.0\times10^{-29}$ W by Hawking radiation. The sky, at 2.7255 K, delivers $\sigma T^4 = 3.1\times10^{-6}$ W/m$^2$, and the horizon (area $1.1\times10^{8}$ m$^2$) absorbs at least 340 W. Absorption exceeds emission by a factor of about $4\times10^{30}$. Its mass therefore *grows*, very slowly. It will start to lose mass only when the sky has cooled to its own temperature, 62 nanokelvin, a factor $4.4\times10^{7}$ below the present one, if the expansion continues.

![Hawking temperature of real black holes](figures/f13_hawking_real.svg)

*Figure 17 — $T_H$ as a function of mass on logarithmic axes, with the Moon, the Earth, the Sun, the remnant of GW150914, Sgr A* and M87* marked, and the horizontal line of the cosmic background at 2.7255 K. Everything on the right of the point where the line cuts the curve is colder than the sky.*

**What is established / what is not.** **[Lean ✓]** $dS/dM = 8\pi GM$, hence $T_H = 1/(8\pi GM)$ in natural units (`schwarzschild_first_law`, from the area law taken as a hypothesis). **[Physics]** Hawking's computation [Hawking1975]: semiclassical, not an observation. Hawking radiation from an astrophysical black hole has never been observed, and its temperature is far below any possible measurement. The table is computed for this book; the evaporation times assume an isolated black hole in an empty cold universe.

---

### Explainer — What the telescopes and the detectors show

**The question.** What do the images of M87* and Sgr A* and the signal GW150914 tell us about black holes, and what do they not?

**Images.** The Event Horizon Telescope links radio antennas across the Earth into one instrument; its resolution is of the order of 20 microarcseconds. The M87* image (observations of 2017, published 10 April 2019) shows a bright ring of diameter $42\pm3$ µas; the Sgr A* image (published 12 May 2022) a ring of diameter $51.8\pm2.3$ µas. Prediction for a non-rotating black hole: the dark "shadow" has diameter $2\sqrt{27}\,GM/c^2 \approx 5.2\,r_s$. With $6.5\times10^9\,M_\odot$ at 16.8 megaparsecs, we compute 40 µas; with $4.0\times10^6\,M_\odot$ at about 8 kiloparsecs, about 50 µas. The agreement is at the level of ten percent.

![M87*, Event Horizon Telescope](images/m87.jpg)

*Figure 18 — M87* (EHT Collaboration; credit in the file's metadata). False colours encode brightness.*

![Sgr A*, Event Horizon Telescope](images/sgra.jpg)

*Figure 19 — Sgr A* (EHT Collaboration; credit in the file's metadata).*

These are *reconstructions* from sparse data, not photographs. They do not show the horizon itself, do not test Hawking radiation, and say nothing of entropy or of microstates.

**Waves.** On 14 September 2015 the two LIGO detectors recorded GW150914: two black holes of about 36 and 29 solar masses merged into one of about 62 solar masses with spin about 0.67, radiating about 3 solar masses of energy (Abbott et al. 2016, 410 Mpc). Hawking's area theorem says that the total horizon area cannot decrease in classical processes. With central values and neglecting initial spins, the area, expressed as the entropy $S/k_B$, goes from $2.2\times10^{80}$ to $3.5\times10^{80}$: a factor of about 1.57. Isi and collaborators (2021) estimated the area before the merger from the inspiral and after it from the ringdown, and found that the data agree with the theorem at about 95% credibility, roughly two standard deviations, for this single event.

![GW150914](images/gw150914.jpg)

*Figure 20 — The signal GW150914 in the two detectors (LIGO and Virgo collaborations; credit in the file's metadata).*

**What is established / what is not.** **[Physics]** the detection, the masses and the ring sizes, with their uncertainties. A statistical test of the area theorem at about 2σ on one event is evidence, not a proof; it is a test of a *classical* theorem. Nothing here probes quantum black-hole states. Our areas are an illustration computed from central values.

---

### Explainer — Does $\tau(p)$ keep inside Deligne's bound?

**The question.** Ramanujan guessed $|\tau(p)|\le 2p^{11/2}$ in 1916; Deligne proved it in 1974. How much room is there?

Expand $\Delta = q\prod(1-q^n)^{24}$: $\tau(1..6)=1,-24,252,-1472,4830,-6048$, and indeed $\tau(6) = \tau(2)\tau(3)$. We computed $\tau(n)$ exactly up to $n=3000$ (integers of up to 19 digits) and, for the 430 primes $p\le3000$, the ratio $|\tau(p)|/(2p^{11/2})$.

The result: all ratios are below 1. The largest is 0.959, at $p = 103$. The mean of the squared ratios is 0.238, close to $1/4$. That is what the Sato–Tate law predicts: writing the ratio as $\cos\theta$, the angle $\theta$ spreads with density proportional to $\sin^2\theta$, and the mean of $\cos^2\theta$ under this law is $1/4$. This law is a theorem for forms like $\Delta$ (Barnet-Lamb, Geraghty, Harris and Taylor, 2011).

![Ramanujan's tau function and Deligne's bound](figures/f11_tau_deligne.svg)

*Figure 21 — The ratio $\tau(p)/(2p^{11/2})$ for the 430 primes up to 3000. The bound $\pm1$ is Deligne's theorem; the points fill the band without crossing it.*

Another relation connects $\tau$ to the Bernoulli numbers. Ramanujan found $\tau(n)\equiv\sigma_{11}(n)\pmod{691}$, where $\sigma_{11}(n)=\sum_{d\mid n}d^{11}$. We checked it for $n<300$. The reason is that 691 is the numerator of $B_{12}=-691/2730$: Chapter 2 and Chapter 6 meet here.

Finally, a link with physics: $1/\Delta$ counts the states of the bosonic string (Chapter 6), so the growth of the coefficients of $1/\Delta$ is Cardy's formula with $c=24$.

**What is established / what is not.** **[Theorem]** multiplicativity (Mordell 1917), Deligne's bound [Deligne1974], the congruence modulo 691 and the Sato–Tate law. **[Lean ✓]** only $\Delta$'s weight, computed from its exponent (`ramanujan_delta_weight`); none of the above is proved in Lean. The sample of 430 primes is evidence, not a proof. It is also open whether $\tau(n)\neq0$ for every $n$ (Lehmer's question).

---

### Explainer — Why Ramanujan's series for $\pi$ is so fast

**The question.** How many digits of $\pi$ does each term of a series give?

Compare. The Leibniz series $\pi = 4(1 - 1/3 + 1/5 - \cdots)$ after 1000 terms is wrong by $10^{-3}$: three digits for a thousand terms. Ramanujan's series (1914),

$$\frac1\pi=\frac{2\sqrt2}{9801}\sum_{k\ge0}\frac{(4k)!\,(1103+26390k)}{(k!)^4\,396^{4k}},$$

gives, with 1, 2, 3, 4 terms, errors $7.6\times10^{-8}$, $6.4\times10^{-16}$, $5.7\times10^{-24}$, $5.2\times10^{-32}$: eight digits per term.

Where does 8 come from? The number $396^4 = 24{,}591{,}257{,}856$ is almost exactly $e^{\pi\sqrt{58}} = 24{,}591{,}257{,}752$, and the factor $(4k)!/(k!)^4$ grows like $256^k$: $\log_{10}(396^4/256)=7.98$. The 1988 series of the Chudnovsky brothers has $\log_{10}(640320^3/1728)=14.18$ digits per term, and a similar near-coincidence ($e^{\pi\sqrt{163}}=262{,}537{,}412{,}640{,}768{,}743.99\ldots$ against $640320^3+744$). A single term gives 14 digits ($5.9\times10^{-14}$ off). These series come from modular equations, so $\eta$ and the modular forms of Chapter 6 are what make them fast. The practical meaning: to get a thousand digits one needs about 125 terms of Ramanujan's series, about 71 of Chudnovsky's, and about $10^{1000}$ of Leibniz's, a number that no computer will ever reach.

![Digits of π against number of terms](figures/f12_pi_series_speed.svg)

*Figure 22 — Number of correct digits of $\pi$ as a function of the number of terms: Leibniz (slope almost zero), Ramanujan (8 digits per term), Chudnovsky (14.2 digits per term).*

**What is established / what is not.** **[Theorem]** the series is correct (proved by the Borwein brothers in 1987), and Chudnovsky-type series are used for the record computations of digits of $\pi$. Lean checks none of this; the error table is a computation with 50-digit arithmetic, which is evidence for the values listed, not a proof for all $k$. This explainer does not claim that Ramanujan knew why: he gave 17 series without proof.

---

### Explainer — Rogers–Ramanujan seen in numbers, and the gas of hard hexagons

**The question.** Two very different expressions are equal: what does that say, and what has it to do with a gas of particles?

The first identity can be read as a statement about partitions. On the left, partitions into parts that differ by at least 2; on the right, partitions into parts $\equiv\pm1\pmod 5$. For $n=4$: $\{4,\ 3+1\}$ on one side, $\{4,\ 1+1+1+1\}$ on the other, two each. We computed both counts exactly: they coincide for every $n\le100$ (for $n=100$ both equal 74,040). Numerically, at $q=0.5$ the sum $\sum q^{n^2}/(q;q)_n$ and the product $\prod(1-q^{5n+1})^{-1}(1-q^{5n+4})^{-1}$ both give 2.172668750849663656, to 20 digits; at $q=0.9$ both give 437.6694353760989.

![Rogers–Ramanujan: sum and product](figures/f19_rogers_ramanujan.svg)

*Figure 23 — Left: the counting functions of the two sets of partitions, which coincide for $n\le100$. Right: the partial sums of the series against the infinite product for $q=0.5$.*

Now the physics. A *hard hexagon gas* places particles on the sites of a triangular lattice so that no two are neighbours. In 1980 Baxter solved this model exactly, in the physicist's sense; the Rogers–Ramanujan functions appear in the solution, and the critical value of the activity (the control of how many particles) is $z_c=(11+5\sqrt5)/2=11.0902\ldots=\left(\tfrac{1+\sqrt5}{2}\right)^5$, the fifth power of the golden ratio, an equality we checked to 50 digits. The numbers $z_c$ and $-1/z_c$ are the roots of $z^2-11z-1=0$. The critical point is in the universality class of the three-state Potts model, central charge $4/5$ [Physics]; the Rogers–Ramanujan sums are characters of a different minimal model, the Lee–Yang one, of effective charge $2/5$, which describes the singularity at negative activity.

**What is established / what is not.** **[Theorem]** the Rogers–Ramanujan identities (Rogers 1894, Ramanujan, Schur 1917). **[Lean ✓]** $\mathrm{Cardy}(c=2/5)=2\pi\sqrt{n/15}$ (`cardy_lee_yang`), pure algebra. <!-- LEAN-NEW --> **[Physics]** Baxter's solution, exact in the physicist's sense, not formalized. The agreement to $n=100$ and at two values of $q$ is evidence; it is not the identity. We do not claim that the hard hexagon model describes any particular experiment.

---

### Explainer — How fast do the coefficients of a mock theta function grow?

**The question.** Ramanujan's $f(q)$ has coefficients of alternating signs: how big do they get?

$$f(q)=\sum_{n\ge0}\frac{q^{n^2}}{(1+q)^2\cdots(1+q^n)^2}=1+q-2q^2+3q^3-3q^4+3q^5-5q^6+7q^7-6q^8+6q^9-10q^{10}+12q^{11}-\cdots$$

Computed exactly: the coefficient of $q^{50}$ is $-614$, of $q^{100}$ is $-18{,}520$, of $q^{199}$ is $2{,}548{,}877$; the sign is $(-1)^{n-1}$. Compare with the asymptotic formula of Dragonette and Andrews,

$$(-1)^{n-1}\,\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}:$$

the ratio of exact value to formula is 0.9993 at $n=100$ and 1.00016 at $n=199$.

The exponent $\pi\sqrt{n/6}$ is *half* the exponent $\pi\sqrt{2n/3}=2\pi\sqrt{n/6}$ of the partitions, so $|a(n)|$ behaves roughly like $\sqrt{p(n)}$: $p(100)\approx1.9\times10^{8}$ and $\sqrt{p(100)}\approx1.4\times10^{4}$, against $|a(100)|=1.85\times10^{4}$.

![Growth of the coefficients of f(q)](figures/f18_mock_theta_growth.svg)

*Figure 24 — Absolute value of the coefficients of $f(q)$ (logarithmic axis, sign shown by colour), with the asymptotic formula, and for comparison $\sqrt{p(n)}$.*

*Mock* means this. A modular form transforms exactly under the symmetries of the upper half-plane. $f(q)$ nearly does, near the roots of unity, but not exactly. In 2002, Zwegers showed that adding a correction built on an integral (the "shadow") makes it modular. In string theory, Dabholkar, Murthy and Zagier showed in 2012 that the degeneracies of certain black holes in four dimensions with $N=4$ supersymmetry are coefficients of mock modular forms. This is a result *inside* string theory, which has no experimental confirmation.

**What is established / what is not.** **[Theorem]** the asymptotics (Dragonette, Andrews), the theory of Zwegers [Zwegers2002] and [BringmannOno2006], and [DMZ2012]. **[Lean ✓]** only finite coefficient tables, for example the fifth-order relations of page 19 to 60 terms (`p019_05_mod_q60`), not an identity and not the asymptotics. The numerical ratio is evidence, not a proof. Nothing here suggests that Ramanujan anticipated black holes.

---

### Explainer — How to read a page of the lost notebook, and the ledger

**The question.** What exactly do the book's tables and Lean theorems say about a page that Ramanujan wrote in 1919–1920?

The lost notebook was found in 1976 by George Andrews among papers in the library of Trinity College, Cambridge. The Narosa facsimile has 133 pages used here.

![The library of Trinity College, Cambridge](images/trinity.jpg)

*Figure 25 — Trinity College, Cambridge (credit in the file's metadata), where the sheets were found in 1976.*

Here is the chain, shown in Figure 26 on one page. (1) The photograph is read by two independent AI readers, who transcribe each statement. (2) Each statement becomes an entry of the *ledger*, with an identifier such as `p049-05`. (3) If it is an identity of power series, both sides are expanded in exact rational arithmetic and the first 60 coefficients are compared. (4) For some, Lean states and proves the finite fact.

![An annotated page, from photograph to Lean](figures/f23_notebook_page.svg)

*Figure 26 — One page, annotated: the photograph, the transcription, the ledger identifier, the 60-term test and the corresponding Lean theorem when there is one.*

The ledger holds 1514 entries: 812 verified, 35 mismatches (26 judged slips of the page, 9 readings left open) and 667 statements that are not power series identities (tables, asymptotics, prose).

![The ledger in numbers](figures/f22_ledger_summary.svg)

*Figure 27 — The 1514 ledger entries by verdict.*

"Agrees to 60 terms" means exactly: two series have the same first 60 coefficients. It supports a reading; it proves nothing. Examples of what the ledger records: on page 49 two cells, $u_{98}$ and $v_{94}$, differ from the computed values; on page 58 the line for $n=21$ as inked is false (`crank_21_inked_false`).

**What is established / what is not.** **[Lean ✓]** finite facts only, among them `crank_at_one`, `rrU_table`, `e6InvCoeff_twelve`. <!-- LEAN-NEW --> The readings were made by AI agents and no human has read these transcriptions. Three levels must stay separate: reading, truth, proof. We make no claim of novelty: the slips we list are not known to us to be recorded, which only means that we could not read the standard volumes.

---

### Explainer — One thread through the whole book

**The question.** Is there one story here, or eleven? There is one, and it fits on a map.

![The concept map of the book](figures/f21_concept_map.svg)

*Figure 28 — The thread: counting with a variable $q$ leads to partitions and $\eta$; $\eta$ leads to modular forms and the number 24; the Bernoulli numbers give $\zeta$ at negative integers (vacuum energy, string zero-point); modular invariance gives Cardy's formula and the counting of states. Solid arrows are statements of the book with a tag; dashed arrows are interpretations.*

Read the map from the left. Counting objects with a variable $q$ gives the partition numbers (Chapter 4) and, by inversion, the function $\eta$ (Chapter 6). The same $\eta$ carries the number 24 and the exponent $1/24$, which is the zero-point value $\tfrac12\zeta(-1)$ of Chapter 3, where the Bernoulli numbers of Chapter 2 give the values of $\zeta$. Modular invariance of $\eta$ then produces the growth of the number of states, Cardy's formula (Chapter 5), and with it the Hardy–Ramanujan exponent. The Rogers–Ramanujan sums (Chapter 7) and the mock theta functions (Chapter 8) are two further families of $q$-series that meet the same physics. Chapter 9 is the test bench for the whole chain.

**Where each object appears.**

| Object | Chapters | Lean theorems that exist | Physical meaning |
|---|---|---|---|
| $\eta$ | 3.2, 5, 6, 8 | `ramanujan_delta_weight`, `ramanujan_delta_cEff`, `partition_cEff` (arithmetic on the exponents, not modularity) | $1/\eta$: states of one boson; $1/\eta^{24}$: the bosonic string; $q^{1/24}$: zero-point energy |
| $\theta$ | 9, E.8, App. F | `ono75_item7_nearest_integer_literal_false` (coefficients of $1/\theta$); no theorem on modularity of $\theta$ | $\sum q^{n^2}$ is the heat trace on a circle |
| partitions | 4, 5.2, 7, E.4, App. F | `cardy_c1_eq_hardy_ramanujan`, `crank_at_one`, `rrU_table` | states of a boson at level $n$; entropy |
| $\zeta$ | 2, 3, 5.4, 9 | `zeta_neg_one`, `zeta_neg_three`, `ramanujan67_zeta_natural_sum_proof`, `ramanujan67_zeta_cube_sum_proof`, `hurwitz_half_neg_one`, `ono70_hasSum_zeta_eight`, `stefan_boltzmann_constant` | $\zeta(-3)$: Casimir; $\zeta(-1)$: strings; $\zeta(4)$: thermal radiation; $\zeta(2)$: the $\pi$ of Hardy–Ramanujan |
| Bernoulli | 2, 3.2, App. A, Explainer on $\tau$ | none by name; used inside the `ramanujan67_*` proofs through Mathlib's formula | the coefficients behind vacuum energies |
| modular forms | 6, 8, 10 | `ramanujan_delta_weight` (weight bookkeeping only), `e6InvCoeff_twelve` (coefficients of $1/E_6$, not modularity) | invariance of the string partition function; Cardy's formula; mock modularity of black holes |

**Notation dictionary.** Symbols whose meaning changes between chapters; the right-hand column is the convention used in the explainers.

| Symbol | Meanings in the book | Convention in the explainers |
|---|---|---|
| $q$ | nome $e^{2\pi i\tau}$ and formal variable (Ch. 4, 6, 7, 8); gene frequency $q=1-p$ (Ch. 1, E.9) | $q$ is the series variable; gene frequency only in Ch. 1 |
| $x$ | variable of the Planck integral (5.4); variable of the series $1/(1-2x+2x^4-\cdots)$ (9, E.8); second variable of the crank, integer in page 75 (F); the variable of notebook pages 26–57 | $x$ is a dummy variable, always defined where used |
| $\varphi$, $\psi$ | not used in Chapters 1–11; in the notebook, $\varphi(q)=\sum q^{n^2}$, mock theta functions $\phi_3,\phi_0,\dots$, and more than ten other meanings (the dictionary of `MATHEMATICS.md` lists them) | not used unqualified |
| $E_k$ | Eisenstein series $E_4,E_6$ (Ch. 10, F); energy $E$ (3.1, E.7) | $E_k$ only with an index |
| $p(n)$ | partition number (Ch. 4); gene frequency $p$ (Ch. 1); prime $p$ in $\tau(p)$ (Ch. 6); $p_n$ coefficient of $1/E_6$ (Ch. 10, F.2) | $p(n)$ is the partition number; coefficients of $1/E_6$ are written $[q^n]\,1/E_6$ |
| $c$ | central charge (5.2, Glossary); speed of light (3.1, 5.4); coefficient $c_n$ (E.8) | central charge $c$ or $c_{\text{eff}}$; speed of light only inside $\hbar c$ |
| $D$ | spacetime dimension (3.3, D.4); the function $D$ on page 20 of the notebook | $D$ is a dimension |
| $a$ | plate gap (3.1); normal-ordering constant (3.3); $a_k=x^k+x^{-k}$ (F.3); $a^3+b^3$ (1, E.1); Hurwitz parameter | plate gap is $d$; $a$ is the normal-ordering constant |
| $\tau$ | complex modular variable (Ch. 6); Ramanujan's function $\tau(n)$ | $\tau$ without argument is the variable; $\tau(n)$ is the function |

**What is established / what is not.** **[Lean ✓]** the theorems named in the first table exist and compile in the modules named in Chapter 10; they are finite or algebraic. The map is an *organization* of the book, not a theorem: dashed arrows are interpretations. Nothing in it implies that Ramanujan intended or foresaw the physical readings.
