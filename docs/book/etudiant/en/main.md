# Ramanujan — The Man Who Understood Eternity and the Universe

**Student's book.** A tribute to Srinivasa Ramanujan (1887–1920) and Godfrey Harold Hardy (1877–1947): intuition and proof, what has been proved of their formulas, and their reach in physics — vacuum energy, string theory, the entropy and radiation of black holes.

*Xavier Callens*

---

> **To my son Alexis Callens.**
>
> Thank you. At eleven years old, you remind me every day that one has the right to be different.
> May this book encourage you to stay that way, to trust your intuition, and to look at nature with the curious eyes of Ramanujan — and then, like Hardy, to seek out why it is true.
>
> Six treasures are hidden in these pages. They are for you. None of them is in the table of contents.

<!-- Treasure no. 6: well done, Alexis. You looked under the hood, where nobody looks. That is exactly what Ramanujan used to do. -->

---

## Foreword: how to read this book

The title is a tribute, not a historical thesis. Ramanujan never wrote a line of physics. He knew nothing of quantum mechanics, of black holes, or of strings. What is true, and what is enough for wonder, is this: the objects he discovered for their beauty alone — tamed divergent sums, partitions, the $\eta$ function, mock theta functions — became, fifty to a hundred years later, the natural language of questions about the vacuum, the dimension of spacetime and the entropy of black holes.

For a tribute to be worthy of him, it must be exact. Every statement in this book therefore carries a tag:

| Tag | Meaning |
|---|---|
| **[Lean ✓]** | Proved in this repository in Lean 4 with Mathlib, with no added axiom and no `sorry`. The name of the theorem is given. |
| **[Theorem]** | Classical theorem proved in the literature, cited, but not formalized here. |
| **[Physics]** | Established result of physics (standard calculation or measurement), with its hypotheses. |
| **[Conjecture]** | Heuristic, conjectural or debated idea. |
| **[False]** | Statement that is false as written — including when it is Ramanujan's. |

References in square brackets, such as [HardyRamanujan1918], point to `dualscale/refs/bib/dualscale.bib`.

One reading rule: **a [Lean ✓] tag applies to the exact mathematical statement, never to the physical interpretation surrounding it.** Lean certifies that $\zeta(-1) = -1/12$; it does not certify that nature regularizes its sums in this way.

---

## Chapter 1 — From Kumbakonam to Cambridge: Ramanujan and Hardy

Srinivasa Ramanujan was born on 22 December 1887 in Erode, in southern India, and grew up in Kumbakonam. Almost entirely self-taught, he filled notebooks with formulas without proofs. On 16 January 1913, while a clerk at the port of Madras, he wrote to G. H. Hardy, in Cambridge, a letter containing several pages of formulas. Hardy would say of some of them that they had to be true, because nobody would have had the imagination to invent them false [Hardy1940].

Ramanujan arrived in Cambridge in 1914. In five years, with Hardy, he transformed the theory of partitions and created the "circle method". He was elected to the Royal Society in 1918. Ill, he returned to India in 1919 and died on 26 April 1920, at the age of thirty-two. His last letter to Hardy, dated 12 January 1920, introduces the *mock theta functions*, whose meaning would only be understood in 2002. The sheets from his final year, the "lost notebook", were found by George Andrews in 1976 in a library at Trinity College [AndrewsBerndt]. For the biography, see [Kanigel1991].

The following sentence is attributed to him: "An equation has no meaning for me unless it expresses a thought of God." He said that he received his formulas from the goddess Namagiri. Whatever the source, the measurable fact is this: the overwhelming majority of his formulas are correct, a few are false, and both kinds have advanced mathematics.

### Hardy: the man who demanded proofs

In 1913 G. H. Hardy was the greatest analyst in England. Two other mathematicians had received Ramanujan's letter and had ignored it; Hardy read it, reread it in the evening with Littlewood, and concluded that it came from a genius. He brought Ramanujan over, taught him what a proof is without extinguishing what made his strength, and wrote with him papers that bear both their names. On a scale of pure talent from 0 to 100, Hardy gave himself 25, gave Littlewood 30, Hilbert 80 and Ramanujan 100. He would say that his collaboration with him was "the one romantic incident" of his life [Hardy1940].

This book is a tribute to both, because both are needed. Ramanujan's intuition without Hardy's rigor would have left notebooks of formulas, some of which are false (Chapter 9). Hardy's rigor without Ramanujan's intuition would not have known what to prove. Our audit in Lean extends Hardy's role: the machine is a reader that takes nothing on trust.

**The taxi.** Hardy tells how he visited Ramanujan when he was ill and remarked that his taxi bore a rather dull number, 1729. "No," Ramanujan replied, "it is a very interesting number: the smallest number expressible as the sum of two cubes in two different ways."

$$1729 = 1^3 + 12^3 = 9^3 + 10^3.$$

**[Lean ✓]** `taxicab_1729` for the two representations, and `taxicab_minimal`: no smaller integer is a sum of two strictly positive cubes in two ways. Ramanujan's reply is therefore proved in full. **[Theorem]** This number also hides a K3 surface, a central object of string theory [OnoTrebatLeder2016].

**Hardy's irony.** Hardy boasted of never having done anything "useful" [HardyApology1940]. Yet, in 1908, he wrote a one-page note to correct an error made by biologists: in a population where mating occurs at random, the proportions of genes do not change from one generation to the next [Hardy1908]. If a gene has two versions with frequencies $p$ and $q = 1 - p$, the three genotypes have frequencies $p^2$, $2pq$, $q^2$, and in the next generation the frequency is $p^2 + pq = p$.
**[Lean ✓]** `hardy_weinberg`. This is the Hardy–Weinberg law, the foundation of population genetics. And the "useless" number theory of Hardy and Ramanujan today counts the states of black holes.

> **Exercise 1.1.** Verify $1729 = 1^3 + 12^3 = 9^3 + 10^3$, then work out by hand why $1^3 + 12^3$ is the smallest solution: draw up the table of the sums $a^3 + b^3$ for $1 \le a \le b \le 11$.
>
> **Exercise 1.2.** Show that $p^2 + pq = p$ when $p + q = 1$. If a recessive gene has frequency $q = 0.1$, what fraction of the population carries it without expressing it?

**What this repository contains.** We transcribed pages of his letters to Hardy and subjected them to three tests: high-precision numerical computation, formal statement in Lean, and, when possible, machine-checked proof. Chapter 9 takes stock of this without indulgence.

---

## Chapter 2 — "1 + 2 + 3 + 4 + … = −1/12": eternity tamed

In his first letter, Ramanujan writes to Hardy:

$$1 + 2 + 3 + 4 + \cdots = -\frac{1}{12}, \qquad 1^3 + 2^3 + 3^3 + \cdots = \frac{1}{120}, \qquad 1 - 2 + 3 - 4 + \cdots = \frac14 .$$

In the ordinary sense, these three series diverge; written this way, the equalities are false. Ramanujan knew it: in his notebooks he speaks of the "constant" of a series. There are two rigorous ways of giving a meaning to these values.

**Abel summation.** One replaces $\sum a_k$ by $\lim_{r \to 1^-} \sum a_k r^k$. For $|r| < 1$,

$$\sum_{k \ge 0} (-1)^k (k+1)\, r^k = \frac{1}{(1+r)^2},$$

and the limit as $r \to 1^-$ equals $1/4$.
**[Lean ✓]** `ramanujan67_abel_series_closed_form`, `ramanujan67_abel_one_minus_two_plus_proof`.

**Analytic continuation.** The function $\zeta(s) = \sum n^{-s}$ converges for $\operatorname{Re}(s) > 1$ and extends to the whole complex plane (except $s = 1$). At the negative integers, $\zeta(-k) = (-1)^k B_{k+1}/(k+1)$, where the $B_n$ are the Bernoulli numbers. With $B_2 = 1/6$ and $B_4 = -1/30$:

$$\zeta(-1) = -\frac{1}{12}, \qquad \zeta(-3) = \frac{1}{120}.$$

**[Lean ✓]** `ramanujan67_zeta_natural_sum_proof`, `ramanujan67_zeta_cube_sum_proof`.

What the machine certifies: the two values of $\zeta$ and the Abel sum. What it does not certify: that "$1+2+3+\cdots$" *means* $\zeta(-1)$. That is a choice of interpretation — the right one, according to the whole literature, but a choice.

> **Exercise 2.1.** Show that the series $1 + 2 + 3 + \cdots$ is not summable in Abel's sense. Why, then, must one go through $\zeta$?
>
> **Exercise 2.2.** With $\eta(s) = \sum (-1)^{n-1} n^{-s} = (1 - 2^{1-s})\zeta(s)$, recover $\zeta(-1) = -1/12$ from the Abel sum $1 - 2 + 3 - \cdots = 1/4$.
>
> **Exercise 2.3.** Compute $\zeta(-5)$ given that $B_6 = 1/42$.

---

## Chapter 3 — From the quantum vacuum to the dimensions of the universe

### 3.1 Vacuum energy and the Casimir effect

In quantum theory, each mode of vibration of frequency $\omega$ has a zero-point energy $\hbar\omega/2$. Between two parallel conducting plates a distance $a$ apart, the allowed modes are discrete, and the sum of their energies diverges. Once regularized, the part that depends on $a$ is finite:

$$\frac{E}{A} = -\frac{\hbar c\,\pi^2}{6 a^3}\,\zeta(-3) = -\frac{\pi^2 \hbar c}{720\, a^3}.$$

**[Lean ✓]** for the number: $-(\pi^2/6)\,\zeta(-3) = -\pi^2/720$ (`casimir_coefficient`).
**[Physics]** for the rest: the attractive force between the plates, predicted by [Casimir1948], has been measured in the laboratory. The "$1/120$" of the 1913 letter is therefore inside an experimental result. The validity of the regularization is justified physically by the fact that only the *difference* in energy between two configurations is observable.

### 3.2 The 1/24 of a vibrating string

A closed string has modes $n = 1, 2, 3, \dots$ Its zero-point energy per direction of vibration is

$$\frac12 \sum_{n \ge 1} n \;\longrightarrow\; \frac12\,\zeta(-1) = -\frac{1}{24}.$$

**[Lean ✓]** `zero_point_boson`.

This $1/24$ is everywhere. It is the exponent of the Dedekind $\eta$ function, $\eta(\tau) = q^{1/24}\prod_{n \ge 1}(1 - q^n)$; it is the shift $L_0 - c/24$ of conformal field theories; and it is the reason for the number 24 of Chapter 6.

### 3.3 Why 26, why 10

A bosonic string in a spacetime of dimension $D$ vibrates in $D - 2$ transverse directions. Its normal-ordering constant is

$$a = -\frac{D-2}{2}\,\zeta(-1) = \frac{D-2}{24}.$$

**[Physics]** The quantum consistency of the theory (Lorentz invariance, absence of negative-norm states) requires $a = 1$ [Lovelace1971; Polchinski1998].
**[Lean ✓]** The equation $a = 1$ has the unique solution $D = 26$ (`bosonic_critical_dimension`).

For the superstring, each direction also carries a fermion. In the Neveu–Schwarz sector its modes are half-integers, and the regularized sum is a value of the Hurwitz zeta function:

$$\tfrac12 + \tfrac32 + \tfrac52 + \cdots \;\longrightarrow\; \zeta(-1, \tfrac12) = \frac{1}{24}.$$

**[Lean ✓]** `hurwitz_half_neg_one`.

Hence $a = \frac{D-2}{2}\left(\zeta(-1,\tfrac12) - \zeta(-1)\right) = \frac{D-2}{16}$. **[Physics]** Consistency requires $a = 1/2$. **[Lean ✓]** The unique solution is $D = 10$ (`superstring_critical_dimension`).

It must be said clearly what is proved. The machine certifies: *if* the constant is given by these values of $\zeta$ and *if* consistency requires $a = 1$ (or $1/2$), *then* $D = 26$ (or $10$). The two "ifs" are theoretical physics, not formalized here. And string theory itself remains, to this day, without experimental confirmation. **[Conjecture]** as a description of nature.

> **Exercise 3.1.** Redo the calculation of $a$ for the bosonic string and verify that $D = 26$.
>
> **Exercise 3.2.** The Bernoulli polynomial $B_2(x) = x^2 - x + 1/6$ gives $\zeta(-1, x) = -B_2(x)/2$. Verify $\zeta(-1, 1/2) = 1/24$ and recover $\zeta(-1, 1) = \zeta(-1) = -1/12$.
>
> **Exercise 3.3.** In the Ramond sector, the fermions have integer modes. Show that the fermion's contribution cancels that of the boson, hence $a = 0$.

---

## Chapter 4 — Partitions: counting the infinite

A *partition* of $n$ is a way of writing $n$ as a sum of positive integers, disregarding order. Their number is denoted $p(n)$: $p(4) = 5$ because $4 = 3+1 = 2+2 = 2+1+1 = 1+1+1+1$. Euler gave the generating series

$$\sum_{n \ge 0} p(n)\, q^n = \prod_{k \ge 1} \frac{1}{1 - q^k}.$$

**[Theorem]** Hardy and Ramanujan [HardyRamanujan1918]:

$$p(n) \sim \frac{1}{4n\sqrt3}\, \exp\!\left(\pi\sqrt{\frac{2n}{3}}\right).$$

This is the birth of the circle method. Rademacher [Rademacher1937] turned it into an *exact* formula, a convergent series whose sum is the integer $p(n)$. For $n = 200$, eight terms of the asymptotic series of Hardy and Ramanujan were already enough to recover, to within one unit, the value $p(200) = 3{,}972{,}999{,}029{,}388$ computed by hand by MacMahon [HardyRamanujan1918].

**[Theorem]** Ramanujan's congruences: for every $n$,

$$p(5n+4) \equiv 0 \pmod 5, \qquad p(7n+5) \equiv 0 \pmod 7, \qquad p(11n+6) \equiv 0 \pmod{11}.$$

The first follows from an identity that Hardy regarded as Ramanujan's most beautiful:

$$\sum_{n \ge 0} p(5n+4)\, q^n = 5 \prod_{k \ge 1} \frac{(1 - q^{5k})^5}{(1 - q^k)^6}.$$

In this repository, this identity is verified on finite prefixes of coefficients, by exact computation; the proof for every $n$ is not formalized there.

> **Exercise 4.1.** Compute $p(n)$ for $n \le 10$ and check $p(4)$, $p(9)$ modulo 5. In passing: there are exactly eleven ways to partition 6. Eleven is also the third prime number of Ramanujan's congruences. It is a fine age to start counting.
>
> **Exercise 4.2.** Evaluate the Hardy–Ramanujan formula for $n = 100$ and compare with $p(100) = 190{,}569{,}292$. What is the relative error?

---

## Chapter 5 — Black holes: entropy as a counting problem

### 5.1 The riddle

**[Physics]** Bekenstein and Hawking showed that a black hole has an entropy proportional to the area $A$ of its horizon [Bekenstein1973; Hawking1975]:

$$S_{BH} = \frac{k_B c^3 A}{4 G \hbar}.$$

Now, since Boltzmann, an entropy counts states: $S = k_B \ln \Omega$. What are the $\Omega$ microstates of a black hole? For a black hole of one solar mass, $S/k_B \approx 10^{77}$. To answer is to count.

### 5.2 The Cardy formula is the Hardy–Ramanujan formula

**[Theorem]** In a two-dimensional conformal field theory of effective central charge $c$, the number of states at level $n$ grows as [Cardy1986]

$$\ln \Omega(n) \sim 2\pi\sqrt{\frac{c\, n}{6}}.$$

For $c = 1$ (one free boson), the states at level $n$ are exactly the partitions of $n$, and

$$2\pi\sqrt{\frac{n}{6}} = \pi\sqrt{\frac{2n}{3}}.$$

**[Lean ✓]** `cardy_c1_eq_hardy_ramanujan`. The Cardy formula in the case $c = 1$ *is* the Hardy–Ramanujan exponent of 1918. For 24 bosons, $c = 24$, one obtains $4\pi\sqrt n$ (**[Lean ✓]** `cardy_c24`): this is the growth of the number of states of the bosonic string, the "Hagedorn temperature".

### 5.3 Strominger–Vafa: the first successful count

**[Physics]** In 1996, Strominger and Vafa [StromingerVafa1996] consider, in string theory, a five-dimensional supersymmetric extremal black hole with charges $Q_1$, $Q_5$, $n$. Its microstates are described by a conformal field theory of central charge $c = 6 Q_1 Q_5$. The Cardy formula gives $\ln \Omega = 2\pi\sqrt{Q_1 Q_5 n}$, exactly the Bekenstein–Hawking entropy computed from the area. For the first time, the entropy of a black hole was obtained by counting.

The tool of the count is that of 1918: the asymptotics of the coefficients of a modular form by the circle method.

**[Lean ✓]** for the algebra: with $c = 6 Q_1 Q_5$, the Cardy formula equals $2\pi\sqrt{Q_1 Q_5 n}$ (`cardy_strominger_vafa`).

### 5.4 The black holes of the sky: temperature and evaporation

For a Schwarzschild black hole of mass $M$ (units $c = \hbar = k_B = 1$), the area of the horizon is $A = 16\pi G^2 M^2$, so

$$S = \frac{A}{4G} = 4\pi G M^2, \qquad \frac{dS}{dM} = 8\pi G M, \qquad T_H = \left(\frac{dS}{dM}\right)^{-1} = \frac{1}{8\pi G M}.$$

**[Lean ✓]** `schwarzschild_entropy` (starting from the area law, taken as a hypothesis) and `schwarzschild_first_law` (the derivative).
**[Physics]** $T_H$ is the Hawking temperature [Hawking1975]: a black hole radiates like a black body. Now the power radiated by a black body is governed by the Planck integral

$$\int_0^\infty \frac{x^3}{e^x - 1}\,dx = \Gamma(4)\,\zeta(4) = \frac{\pi^4}{15}.$$

**[Lean ✓]** for the number $\Gamma(4)\zeta(4) = \pi^4/15$ (`stefan_boltzmann_constant`); the equality with the integral is a classical **[Theorem]**, not formalized here. The same function $\zeta$ therefore gives the vacuum energy ($\zeta(-3)$), the zero-point of strings ($\zeta(-1)$) and thermal radiation ($\zeta(4)$) — that of the cosmic microwave background as well as that of black holes.

**Orders of magnitude.** **[Physics]** For one solar mass, $T_H \approx 6 \times 10^{-8}$ K, far less than the 2.7 K of the cosmic background: astrophysical black holes today absorb more than they radiate. Isolated, such a black hole would evaporate in about $10^{67}$ years. The smaller a black hole is, the hotter it is: $T_H \propto 1/M$. Its heat capacity is therefore negative: as it loses energy, it heats up.

### 5.5 What this does not say

Honesty calls for three reservations.

1. **These are not the black holes of the sky.** The count succeeds for extremal, charged and supersymmetric black holes, in string theory. Astrophysical black holes (Sgr A*, M87*, the sources of gravitational waves) are of Kerr type, neutral and non-supersymmetric. **[Conjecture]** The Kerr/CFT correspondence [GHSS2009] proposes applying the Cardy formula to an extremal Kerr black hole; it reproduces the entropy, but the underlying conformal field theory is not identified.
2. **None of this physics is formalized here.** In this repository, the Cardy formula is a *definition* (`macroscopicEntropy`), and the Lean theorems concerning it are algebraic identities.
3. **A lesson in rigor drawn from this very repository.** An earlier version contained a micro-macro correspondence "theorem". The audit showed that it was circular: its two entropies were defined by the same formula, and the conclusion was merely the hypothesis rewritten. It was removed. A true bridge would require a microscopic entropy defined independently (the logarithm of series coefficients) and an asymptotic theorem. It is a fine open project.

> **Exercise 5.1.** Verify that $2\pi\sqrt{cn/6}$ with $c = 6Q_1Q_5$ gives $2\pi\sqrt{Q_1 Q_5 n}$.
>
> **Exercise 5.2.** The Rogers–Ramanujan sums (Chapter 7) are characters of a theory of effective charge $c = 2/5$. What growth does the Cardy formula predict?
>
> **Exercise 5.3.** Estimate $S_{BH}/k_B$ for a Schwarzschild black hole of one solar mass ($A = 16\pi G^2 M^2/c^4$).
>
> **Exercise 5.4.** Restoring the constants, $T_H = \hbar c^3/(8\pi G M k_B)$. Compute $T_H$ for one solar mass, then the mass of a black hole whose temperature would be that of the cosmic background (2.7 K).

---

## Chapter 6 — $\eta$, $\Delta$, $\tau$ and the number 24

The Dedekind function $\eta(\tau) = q^{1/24}\prod_{n\ge1}(1-q^n)$, with $q = e^{2\pi i \tau}$, is the inverse (up to $q^{1/24}$) of the partition series. Its 24th power is the modular discriminant:

$$\Delta(\tau) = \eta(\tau)^{24} = q\prod_{n \ge 1}(1 - q^n)^{24} = \sum_{n \ge 1} \tau(n)\, q^n,$$

a modular form of weight 12. In this repository, the weight $12$ of $\Delta$ is computed exactly from its list of exponents (**[Lean ✓]** `ramanujan_delta_weight`; this is an arithmetic computation on the eta quotient, not a proof of modularity).

Ramanujan studies the coefficients $\tau(n)$ in [Ramanujan1916]: $\tau(1) = 1$, $\tau(2) = -24$, $\tau(3) = 252$… He conjectures that $\tau$ is multiplicative and that $|\tau(p)| \le 2p^{11/2}$ for $p$ prime. **[Theorem]** Multiplicativity was proved by Mordell in 1917; the bound, by Deligne in 1974, as a consequence of the Weil conjectures [Deligne1974] — one of the summits of twentieth-century mathematics.

**The physical link.** **[Physics]** The partition function of a bosonic string is $1/\eta^{24}$: one factor $1/\eta$ per transverse direction, and there are $26 - 2 = 24$ of them. The 24 of $\Delta = \eta^{24}$ and the 24 of Chapter 3 are the same number. The modular invariance of $\Delta$ expresses the fact that a closed string does not distinguish "time" from "space" on its worldsheet.

**Twenty-four cannonballs.** If cannonballs are stacked in a pyramid with a square base, how many layers are needed for the total number of cannonballs to be a perfect square? The only answer, apart from a single cannonball, is twenty-four layers:

$$1^2 + 2^2 + 3^2 + \cdots + 24^2 = 70^2.$$

**[Lean ✓]** `cannonball_24` for the equality. **[Theorem]** Uniqueness is due to Watson [Watson1918]. **[Theorem]** This identity says that the vector $(0, 1, 2, \dots, 24 \mid 70)$ has zero length in Lorentzian space of $25 + 1 = 26$ dimensions; it is used to construct the Leech lattice, the most remarkable of the lattices of dimension 24 [ConwaySloane1988]. 24 again, 26 again.

> **Exercise 6.0 — the secret code.** Let us number the letters: A = 1, B = 2, …, Z = 26. Find a six-letter first name such that: the cubes of its first two letters sum to the number of Hardy's taxi; its fourth letter is the number of directions in which a bosonic string vibrates; and the sum of its six letters is the side of the cannonball square. The answer is not in the appendix. It is at the beginning of the book.
>
> **Exercise 6.1.** Expand $q\prod(1-q^n)^{24}$ up to $q^3$ and recover $\tau(2) = -24$, $\tau(3) = 252$.
>
> **Exercise 6.2.** Verify $\tau(6) = \tau(2)\tau(3)$ given that $\tau(6) = -6048$.

---

## Chapter 7 — Rogers–Ramanujan: from the continued fraction to hard hexagons

**[Theorem]** The Rogers–Ramanujan identities:

$$\sum_{n \ge 0} \frac{q^{n^2}}{(1-q)\cdots(1-q^n)} = \prod_{n \ge 0} \frac{1}{(1-q^{5n+1})(1-q^{5n+4})},$$

and a second one with $q^{n^2+n}$ and the residues $2, 3$ modulo 5. Their quotient is the continued fraction

$$R(q) = \cfrac{q^{1/5}}{1 + \cfrac{q}{1 + \cfrac{q^2}{1 + \cdots}}},$$

of which Ramanujan gives, in his first letter, the value

$$\cfrac{1}{1 + \cfrac{e^{-2\pi}}{1 + \cfrac{e^{-4\pi}}{1 + \cdots}}} = \left(\sqrt{\frac{5 + \sqrt5}{2}} - \frac{\sqrt5 + 1}{2}\right) e^{2\pi/5}.$$

This is one of those formulas of which Hardy said that they "had to be true". In this repository, this value and its companion in $e^{-\pi}$ are stated in Lean and verified numerically to 50 digits; they are not yet formally proved.

**The physical link.** **[Physics]** In 1980, Baxter solves exactly the "hard hexagons" model, a gas on a triangular lattice in which two particles cannot be neighbors [Baxter1980]. The Rogers–Ramanujan identities appear in the solution. The two sums are also the characters of the Lee–Yang minimal conformal field theory, of effective charge $2/5$ — which links this chapter to the Cardy formula: it predicts a growth of $2\pi\sqrt{n/15}$ (**[Lean ✓]** `cardy_lee_yang`, algebra).

> **Exercise 7.1.** Verify the first identity up to order $q^6$.
>
> **Exercise 7.2.** Compute numerically the first four convergents of the fraction in $e^{-2\pi}$ and compare with the right-hand side ($\approx 0.998136$).

---

## Chapter 8 — The last letter: mock theta functions and quantum black holes

On 12 January 1920, three months before his death, Ramanujan writes to Hardy that he has discovered "very interesting" functions which he calls *mock theta*. He gives seventeen examples, among them

$$f(q) = \sum_{n \ge 0} \frac{q^{n^2}}{(1+q)^2(1+q^2)^2\cdots(1+q^n)^2},$$

with no precise definition. Near the roots of unity, they behave like modular forms, without being modular forms.

**[Theorem]** For eighty years, nobody knows what they are. In 2002, Zwegers [Zwegers2002] shows that they are made modular by adding to them a *non-holomorphic* correction term, their "shadow". Bringmann and Ono derive from this an exact formula for the coefficients of $f(q)$ [BringmannOno2006].

**The physical link.** **[Physics]** Dabholkar, Murthy and Zagier [DMZ2012] show that the degeneracies of certain supersymmetric black holes (four-dimensional string theory, $N = 4$ supersymmetry) are coefficients of mock modular forms. The reason is physical: depending on the values of the parameters at infinity, bound states of two black holes appear or disappear ("wall-crossing"). Isolating the single-centered black hole breaks modularity in exactly the way Zwegers had described. Ramanujan's shadow measures what the black hole loses.

**[Conjecture]** The "moonshines" (Mathieu, umbral) relate these same functions to sporadic finite groups [EOT2011; CDH2014]; their complete physical interpretation remains open.

In this repository, classical mock theta functions are defined as formal series and their first coefficients are computed exactly; no modular property is formalized.

> **Exercise 8.1.** Compute the coefficients of $f(q)$ up to $q^5$. (Answer: $1 + q - 2q^2 + 3q^3 - 3q^4 + 3q^5$.)

---

## Chapter 9 — The letters on the test bench: what the audit found

We subjected pages of Ramanujan's letters to Hardy to a three-level audit: independent numerical computation (30 to 50 digits), formal statement, proof in Lean. Here is the assessment, bad news included.

**Proved in Lean** — with no hypothesis, using only Lean's standard axioms:

* $\zeta(-1) = -1/12$, $\zeta(-3) = 1/120$, Abel sum of $1 - 2 + 3 - \cdots = 1/4$ (page 67).
* Over the squarefree integers having an odd number of prime factors:
  $$\sum \frac{1}{n^2} = \frac{9}{2\pi^2}, \qquad \sum \frac{1}{n^4} = \frac{15}{2\pi^4} \qquad \text{(page 70).}$$
  The proof uses Euler products: $\sum \mu(n)/n^s = 1/\zeta(s)$ and $\sum \mu(n)^2/n^s = \zeta(s)/\zeta(2s)$.

**Confirmed numerically, not proved here:**

* The integral of a quotient of infinite products equal to a quotient of $\Gamma$ functions (page 71): agreement to 30 digits; at one test point, both sides equal exactly $2/\pi$.
* Bauer's series $\sum (-1)^n (4n+1)\left(\frac{(1/2)_n}{n!}\right)^3 = \frac{2}{\pi}$ (page 73).
* The Rogers–Ramanujan continued fractions in $e^{-2\pi}$ and $e^{-\pi}$ (page 76): agreement to 50 digits.

**[False]** A statement in the first letter (page 75, item 7) says that the coefficient of $x^n$ in a certain series is "the nearest integer" to an explicit expression. Taken literally, it is false: 143 discrepancies for $n \le 200$, the first at $n = 20$ (coefficient $7336$, expression $7336.516$, which rounds to $7337$). Hardy had already noted this. **[Lean ✓]** The machine confirms it with no approximate computation: at $n = 36$ the coefficient is exactly $504\,886$, while Ramanujan's expression stays strictly below $504\,885.5$ (`ono75_item7_nearest_integer_literal_false`). The idea — approximating a coefficient by the first term of an expansion — is exactly the one which, corrected, would give the Hardy–Ramanujan–Rademacher formula. The error was the seed of the theorem.

**Two lessons in formalization.**

1. *A conditionally convergent series is not an "infinite sum" for the machine.* Bauer's series converges, but not absolutely. In Lean, the infinite sum of such a real family equals $0$ by convention; our first statement was therefore false, even though the formula is true. It had to be stated as a limit of partial sums.
2. *One of Ramanujan's "=" signs is not always an equality.* Several of his formulas are asymptotic equivalents. To formalize is first of all to decide what the sentence means.

**Overall state.** The repository is not "certified": most of the statements drawn from the letters remain without formal proof, and certain readings of barely legible pages require a human eye. The details are in `docs/elenchus/AUDIT_2026-11-29.md`.

---

## Chapter 10 — Map of the results

| Result | Lean name | File (`dualscale/lean/DualScale/`) | Status |
|---|---|---|---|
| $\zeta(-1) = -1/12$ | `ramanujan67_zeta_natural_sum_proof` | `Elenchus/Candidates/RamanujanOno67.lean` | [Lean ✓] |
| $\zeta(-3) = 1/120$ | `ramanujan67_zeta_cube_sum_proof` | idem | [Lean ✓] |
| Abel: $1-2+3-\cdots = 1/4$ | `ramanujan67_abel_one_minus_two_plus_proof` | idem | [Lean ✓] |
| $\sum \mu(n)/n^2 = 6/\pi^2$, $\sum \mu(n)^2/n^2 = 15/\pi^2$ | `ono70_hasSum_moebius_two`, `ono70_hasSum_moebius_sq_two` | `Elenchus/Candidates/RamanujanOno70.lean` | [Lean ✓] |
| $\zeta(8) = \pi^8/9450$ | `ono70_hasSum_zeta_eight` | idem | [Lean ✓] |
| Sums over the odd squarefree integers | `ono70_item2b_sum_sq_proof`, `ono70_item2c_sum_fourth_proof` | idem | [Lean ✓] |
| $\tfrac12\zeta(-1) = -1/24$ | `zero_point_boson` | `Physics/RamanujanBridge.lean` | [Lean ✓] |
| $\zeta(-1, 1/2) = 1/24$ | `hurwitz_half_neg_one` | idem | [Lean ✓] |
| $a = 1 \iff D = 26$ | `bosonic_critical_dimension` | idem | [Lean ✓] (arithmetic) |
| $a = 1/2 \iff D = 10$ | `superstring_critical_dimension` | idem | [Lean ✓] (arithmetic) |
| Casimir coefficient $-\pi^2/720$ | `casimir_coefficient` | idem | [Lean ✓] (arithmetic) |
| Cardy($c=1$) = Hardy–Ramanujan | `cardy_c1_eq_hardy_ramanujan` | idem | [Lean ✓] (algebra) |
| Cardy($c=24$) $= 4\pi\sqrt n$ | `cardy_c24` | idem | [Lean ✓] (algebra) |
| Cardy($c = 2/5$), Cardy($c = 6Q_1Q_5$) | `cardy_lee_yang`, `cardy_strominger_vafa` | idem | [Lean ✓] (algebra) |
| $S = 4\pi G M^2$; $dS/dM = 8\pi G M$ | `schwarzschild_entropy`, `schwarzschild_first_law` | idem | [Lean ✓] (under the area law) |
| $\Gamma(4)\zeta(4) = \pi^4/15$ | `stefan_boltzmann_constant` | idem | [Lean ✓] |
| $1^2 + \cdots + 24^2 = 70^2$ | `cannonball_24` | idem | [Lean ✓] |
| $1729 = 1^3 + 12^3 = 9^3 + 10^3$, minimal | `taxicab_1729`, `taxicab_minimal` | `Elenchus/HardyRamanujan.lean` | [Lean ✓] |
| Hardy–Weinberg law | `hardy_weinberg` | idem | [Lean ✓] |
| $\Gamma$ integral (p. 71) | `ono71_item1_gamma_product_integral` | `Elenchus/Candidates/RamanujanOno71.lean` | stated, not proved |
| Bauer's series (p. 73) | `ramanujan73_item3_hypergeometric` | `Elenchus/Candidates/RamanujanOno73.lean` | stated, not proved |
| Density $3/\pi^2$ (p. 70) | `ono70_item2a_density` | `Elenchus/Candidates/RamanujanOno70.lean` | stated, not proved |
| Landau–Ramanujan constant (p. 70) | `ono70_item4_two_squares` | idem | stated, not proved |

To check for yourself, from `dualscale/lean`: `lake build DualScale.Physics.RamanujanBridge`, then `#print axioms` on the chosen theorem. One should read only `propext`, `Classical.choice`, `Quot.sound`.

---

## Chapter 11 — Projects for students

Ranked from the most accessible to the most ambitious. Each is a genuine open problem *for this repository*. (This book has eleven chapters. That is no accident, and someone knows why.)

1. **Prove the density $3/\pi^2$** (`ono70_item2a_density`). One needs the density $6/\pi^2$ of the squarefree integers and the fact that $\sum_{n \le N}\mu(n) = o(N)$, which is equivalent to the prime number theorem.
2. **Prove Bauer's series** as a limit of partial sums.
3. **Formalize $p(5n+4) \equiv 0 \pmod 5$ for every $n$**, via the identity of Chapter 4.
4. **Formalize the Hardy–Ramanujan upper bound**: $\ln p(n) \le \pi\sqrt{2n/3}$. Elementary proof by Erdős using the generating series.
5. **A true micro-macro bridge.** Define the microscopic entropy $\ln p(n)$ and prove $\ln p(n) \sim \pi\sqrt{2n/3}$: this would be the Cardy formula for $c = 1$, proved and no longer defined.
6. **The value $R(e^{-2\pi})$** in Lean: requires the modular transformation of $\eta$.
7. **Link Dedekind sums to Rademacher's formula**: the multiplier of the exact series for $p(n)$.
8. **Connect these results to the same author's other public Lean libraries**: values of $\zeta$ at the even integers and the Bose integral (physics of quantum fluids), $SL_2(\mathbb Z)$ invariance of charge lattices, arithmetic of eta quotients. A common "Casimir – zero-point – Stefan–Boltzmann" package would be its first fruit.

---

## Epilogue — Eternity and the universe

Ramanujan sought formulas that were true and beautiful; he never claimed to describe the physical world. That his "impossible" sums fix the coefficient of a force measured between two metal plates; that his asymptotics of partitions became the tool with which the states of a black hole are counted; that the functions of his last letter, written by a dying man, are exactly those the theorists needed ninety years later — none of this was foreseeable, and all of it is established.

Six pieces of advice for anyone who would like to follow them:

* **A**sk questions, and love them more than the answers: an answer closes one door, a question opens ten.
* **L**et your intuition speak first; Ramanujan wrote first, and he was almost always right.
* **E**xperiment on examples, compute by hand, get it wrong: the error in the first letter became a theorem.
* **X** is the unknown; never be afraid of not knowing yet.
* **I**magine that nature is written in a language, and learn it one word at a time.
* **S**tay different, then prove it: that is Hardy's part.

"The man who understood eternity and the universe": eternity, because he knew how to give a finite value to what does not end; the universe, because those values turned up in its structure. The finest tribute one can pay him is to continue his work with what he lacked for want of time: proofs. That is what this repository attempts, line by line, and that is why it also says so clearly what remains to be done.

---

## Appendix A — Hints for the exercises

* **1.1** The 66 sums $a^3 + b^3$ with $1 \le a \le b \le 11$ are all different; the first repetition arrives with $12^3$.
* **1.2** $p^2 + pq = p(p + q) = p$. Carriers: $2pq = 2 \times 0.9 \times 0.1 = 18\%$.
* **2.1** $\sum n r^n = r/(1-r)^2 \to +\infty$ as $r \to 1^-$.
* **2.2** $\eta(-1) = 1/4 = (1 - 4)\zeta(-1)$, so $\zeta(-1) = -1/12$.
* **2.3** $\zeta(-5) = -B_6/6 = -1/252$.
* **3.2** $B_2(1/2) = 1/4 - 1/2 + 1/6 = -1/12$; $B_2(1) = 1/6$.
* **3.3** Boson: $\tfrac12\zeta(-1)$; fermion with integer modes: $-\tfrac12\zeta(-1)$; the sum is zero.
* **4.1** $p(0..10) = 1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42$; $p(4) = 5$, $p(9) = 30$.
* **4.2** The formula gives about $1.993 \times 10^8$; relative error of about $4.6\%$.
* **5.2** $\ln\Omega \sim 2\pi\sqrt{n/15}$.
* **5.3** $S/k_B = 4\pi G M^2/(\hbar c) \approx 1.0 \times 10^{77}$.
* **5.4** $T_H \approx 6.2 \times 10^{-8}$ K; $T_H = 2.7$ K for $M \approx 4.5 \times 10^{22}$ kg, about 60% of the mass of the Moon.
* **6.1** $(1-q)^{24}(1-q^2)^{24} = 1 - 24q + 252q^2 - \cdots$
* **7.2** Convergents: $1$; $0.998136038$; $0.998136045$; the limiting value is $0.9981360446\ldots$ Convergence is immediate because $e^{-2\pi} \approx 0.00187$.

## Appendix B — Glossary

* **Modular form**: function of $\tau$ (upper half-plane) that transforms simply under $\tau \mapsto \tau + 1$ and $\tau \mapsto -1/\tau$.
* **Eta quotient**: finite product of powers $\eta(d\tau)^{r_d}$.
* **Central charge $c$**: number that measures the "number of degrees of freedom" of a two-dimensional conformal field theory.
* **Extremal black hole**: black hole whose charge (or angular momentum) is maximal for its mass; its Hawking temperature is zero.
* **Zeta regularization**: assignment of a finite value to a divergent sum by analytic continuation.
* **Curious eyes**: the most precise measuring instrument known. It is tuned around the age of eleven; it never goes out of tune if it is used every day.
* **Lean / Mathlib**: proof assistant and its mathematical library; an accepted proof is checked line by line by a logical kernel.

## Appendix C — References

[AndrewsBerndt], [Baxter1980], [Bekenstein1973], [BringmannOno2006], [Cardy1986], [Casimir1948], [CDH2014], [ConwaySloane1988], [Deligne1974], [DMZ2012], [EOT2011], [GHSS2009], [Hardy1908], [Hardy1940], [HardyApology1940], [HardyRamanujan1918], [Hawking1975], [Kanigel1991], [Lovelace1971], [OnoTrebatLeder2016], [Polchinski1998], [Rademacher1937], [Ramanujan1916], [StromingerVafa1996], [Watson1918], [Zwegers2002] — full entries in `dualscale/refs/bib/dualscale.bib`.
