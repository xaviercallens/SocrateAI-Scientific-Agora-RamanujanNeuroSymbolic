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

## Prelude — For Ramanujan, and for Namagiri

This book is a tribute. It is addressed first to a man, Srinivasa Ramanujan, and through him to the one he thanked for everything he found: Namagiri, the goddess of his family, worshipped at the temple of Namakkal, in the Tamil country.

Here is what his biographer reports [Kanigel1991]. His mother had prayed to Namagiri for a child. Ramanujan said that the goddess gave him his formulas in dreams; he once told of having seen a red screen, as if formed by flowing blood, on which a hand was writing elliptic integrals that he noted down on waking. And when it had to be decided whether he would cross the sea to join Hardy — something an orthodox Brahmin was not supposed to do — it was again to Namagiri that they turned: by this account, the journey was accepted only after a pilgrimage to Namakkal and a dream of his mother's.

Hardy, for his part, believed in no god, and he always thought that his friend worked as all mathematicians do: by calculating enormously, by guessing, by checking. This book does not decide between them. It records two facts. The first: what Ramanujan called Namagiri — that source which gave him the result before the reason — produced thousands of formulas, almost all of them correct, which generations took a century to prove. The second: none of these formulas became a theorem before someone, patiently, wrote out its proof.

An honest tribute therefore owes three things. To Namagiri, the respect due to intuition: one does not explain where an idea comes from, one receives it and writes it down. To Hardy, the proof. And to Ramanujan, the truth about his formulas, including those that are false — because a man who said that an equation had to express a thought of God would not have wanted an error to be passed over out of politeness.

> *To the goddess of Namakkal, who whispered the formulas;*
> *to Ramanujan, who listened to them;*
> *to Hardy, who asked why.*

![Anjaneyar temple, Namakkal](../images/img06_namakkal_anjaneyar.jpg)

*Figure 1 — The Anjaneyar temple in Namakkal, the town of the goddess Namagiri (this is the Anjaneyar shrine, not the shrine of Namagiri). Credit: LakshanaRamasamy, CC0, via Wikimedia Commons.*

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
| **[Computed]** | Number computed for this book, in exact integers or with stated precision, by a script of this repository. A finite computation is evidence, never a proof. |

References in square brackets, such as [HardyRamanujan1918], point to `dualscale/refs/bib/dualscale.bib`.

One reading rule: **a [Lean ✓] tag applies to the exact mathematical statement, never to the physical interpretation surrounding it.** Lean certifies that $\zeta(-1) = -1/12$; it does not certify that nature regularizes its sums in this way.

**Three ways of reading.** Each idea is presented three times, as Ramanujan, Hardy and the machine would have done:

1. *the intuition* — a diagram, an example, a calculation done by hand;
2. *the human proof* — the one an undergraduate or master's student can write on the blackboard (Appendix E);
3. *the proof in Lean 4* — the one a machine checks step by step (Appendix D, which teaches how to read it).

![From the letter to the theorem](figures/pipeline.svg)

*Figure 2 — The path followed by every formula in this book. Most of the formulas in the letters still stop at the second-to-last box: stated, tested, not yet proved here.*

Boxes titled "**For Alexis.**" explain the idea of the chapter to an eleven-year-old reader. Older students are allowed to read them too; that is often where one sees whether one has understood.

---

## Chapter 1 — From Kumbakonam to Cambridge: Ramanujan and Hardy

Srinivasa Ramanujan was born on 22 December 1887 in Erode, in southern India, and grew up in Kumbakonam. Almost entirely self-taught, he filled notebooks with formulas without proofs. On 16 January 1913, while a clerk at the port of Madras, he wrote to G. H. Hardy, in Cambridge, a letter containing several pages of formulas. Hardy would say of some of them that they had to be true, because nobody would have had the imagination to invent them false [Hardy1940].

![Srinivasa Ramanujan](../images/img01_ramanujan_1913.jpg)

*Figure 3 — Srinivasa Ramanujan (portrait taken before 1920). Credit: Photographer unknown, public domain (Oberwolfach Photo Collection), via Wikimedia Commons.*

![Ramanujan's house in Kumbakonam](../images/img07_ramanujan_house_kumbakonam.jpg)

*Figure 4 — Ramanujan's house in Sarangapani Street, Kumbakonam (now a memorial). Credit: Adiswini, public domain, via Wikimedia Commons.*

![Sarangapani temple, Kumbakonam](../images/img05_sarangapani_kumbakonam.jpg)

*Figure 5 — The gopuram of the Sarangapani temple in Kumbakonam, the town of Ramanujan's youth. Credit: VasuVR, CC BY 4.0, via Wikimedia Commons.*

Ramanujan arrived in Cambridge in 1914. In five years, with Hardy, he transformed the theory of partitions and created the "circle method". He was elected to the Royal Society in 1918. Ill, he returned to India in 1919 and died on 26 April 1920, at the age of thirty-two. His last letter to Hardy, dated 12 January 1920, introduces the *mock theta functions*, whose meaning would only be understood in 2002. The sheets from his final year, the "lost notebook", were found by George Andrews in 1976 in a library at Trinity College [AndrewsBerndt]. For the biography, see [Kanigel1991].

![Great Court, Trinity College, Cambridge](../images/img03_trinity_great_court.jpg)

*Figure 6 — The Great Court of Trinity College, Cambridge, where Ramanujan worked with Hardy. Credit: Cmglee, CC BY-SA 3.0, via Wikimedia Commons.*

The following sentence is attributed to him: "An equation has no meaning for me unless it expresses a thought of God." He said that he received his formulas from the goddess Namagiri. Whatever the source, the measurable fact is this: the overwhelming majority of his formulas are correct, a few are false, and both kinds have advanced mathematics.

### Hardy: the man who demanded proofs

In 1913 G. H. Hardy was the greatest analyst in England. Two other mathematicians had received Ramanujan's letter and had ignored it; Hardy read it, reread it in the evening with Littlewood, and concluded that it came from a genius. He brought Ramanujan over, taught him what a proof is without extinguishing what made his strength, and wrote with him papers that bear both their names. On a scale of pure talent from 0 to 100, Hardy gave himself 25, gave Littlewood 30, Hilbert 80 and Ramanujan 100. He would say that his collaboration with him was "the one romantic incident" of his life [Hardy1940].

This book is a tribute to both, because both are needed. Ramanujan's intuition without Hardy's rigor would have left notebooks of formulas, some of which are false (Chapter 9). Hardy's rigor without Ramanujan's intuition would not have known what to prove. Our audit in Lean extends Hardy's role: the machine is a reader that takes nothing on trust.

**The taxi.** Hardy tells how he visited Ramanujan when he was ill and remarked that his taxi bore a rather dull number, 1729. "No," Ramanujan replied, "it is a very interesting number: the smallest number expressible as the sum of two cubes in two different ways."

$$1729 = 1^3 + 12^3 = 9^3 + 10^3.$$

**[Lean ✓]** `taxicab_1729` for the two representations, and `taxicab_minimal`: no smaller integer is a sum of two strictly positive cubes in two ways. Ramanujan's reply is therefore proved in full. **[Theorem]** This number also hides a K3 surface, a central object of string theory [OnoTrebatLeder2016].

![Sums of two cubes](figures/taxicab_1729.svg)

*Figure 7 — All the sums $a^3 + b^3$ for $1 \le a \le b \le 12$. Only one number appears twice: 1729. Human proof: Appendix E.1.*

> **For Alexis.** Ramanujan knew numbers the way you know your friends: each one had its own character. For him, 1729 was not "a taxi number", it was "the one that is twice a sum of two cubes". Your father, for his part, does Hardy's job, but with a computer: he takes Ramanujan's formulas one by one and asks a very stubborn machine to check every step. The machine believes nobody, not even Ramanujan. That is why it can be trusted.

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

**The intuition, through a diagram.** Let us soften the sum: instead of $1 + 2 + 3 + \cdots$, let us compute $\sum n\,e^{-\varepsilon n}$, in which each term is slightly damped. This sum converges, and it is known exactly (Appendix E.2):

$$\sum_{n \ge 1} n\, e^{-\varepsilon n} = \frac{1}{\varepsilon^2} - \frac{1}{12} + \frac{\varepsilon^2}{240} - \cdots$$

When the damping disappears ($\varepsilon \to 0$), the sum blows up like $1/\varepsilon^2$: this is the expected infinity. But once that part is removed, a number remains, always the same: $-1/12$. This is what Ramanujan called the "constant" of the series.

![The softened sum](figures/zeta_regularisation.svg)

*Figure 8 — The curve is computed exactly. It arrives at $-1/12$ as $\varepsilon \to 0$. The next term, $\varepsilon^2/240$, is $\zeta(-3)/2$: the $1/120$ of the second formula of the letter is already there.*

> **For Alexis.** Imagine an infinite pile of sand. It cannot be weighed. But if you always take away the same "obvious" mountain, the same small handful is left each time, and that handful weighs $-1/12$. It is not that $1+2+3+\cdots$ "makes" $-1/12$: it is that infinity, neatly put away, leaves a trace, and that Ramanujan knew how to read it.

> **Exercise 2.1.** Show that the series $1 + 2 + 3 + \cdots$ is not summable in Abel's sense. Why, then, must one go through $\zeta$?
>
> **Exercise 2.2.** With $\eta(s) = \sum (-1)^{n-1} n^{-s} = (1 - 2^{1-s})\zeta(s)$, recover $\zeta(-1) = -1/12$ from the Abel sum $1 - 2 + 3 - \cdots = 1/4$.
>
> **Exercise 2.3.** Compute $\zeta(-5)$ given that $B_6 = 1/42$.

---

## Chapter 3 — From the quantum vacuum to the dimensions of the universe

### 3.1 Vacuum energy and the Casimir effect

In quantum theory, each mode of vibration of frequency $\omega$ has a zero-point energy $\hbar\omega/2$. Between two parallel conducting plates a distance $d$ apart, the allowed modes are discrete, and the sum of their energies diverges. Once regularized, the part that depends on $d$ is finite:

$$\frac{E}{A} = -\frac{\hbar c\,\pi^2}{6 d^3}\,\zeta(-3) = -\frac{\pi^2 \hbar c}{720\, d^3}.$$

**[Lean ✓]** for the number: $-(\pi^2/6)\,\zeta(-3) = -\pi^2/720$ (`casimir_coefficient`).
**[Physics]** for the rest: the attractive force between the plates, predicted by [Casimir1948], has been measured in the laboratory. The number $\zeta(-3) = 1/120$ of the 1913 letter thus appears in the formula for ideal plates, whose force has been measured, with corrections for conductivity, roughness and temperature. The validity of the regularization is justified physically by the fact that only the *difference* in energy between two configurations is observable.

### Explainer — Can empty space push two plates together?

**The question.** If nothing lies between two metal plates, why do they attract each other?

Quantum theory says each mode of the electromagnetic field has a zero-point energy $\hbar\omega/2$, even in the dark and the cold. Between two parallel conducting plates a distance $d$ apart, only some modes fit; outside, all of them do. The energy of the modes that fit differs from the energy of those that do not, and that *difference* depends on $d$. After regularization it gives, per unit area, $E/A = -\pi^2\hbar c/(720\,d^3)$, hence an attractive pressure

$$P(d) = \frac{\pi^2 \hbar c}{240\, d^4}.$$

Here are the numbers, computed with the exact SI values of $\hbar$ and $c$:

| gap $d$ | pressure |
|---|---|
| 1 µm | 0.0013 Pa |
| 100 nm | 13 Pa |
| 10 nm | $1.3\times10^{5}$ Pa, about 1.3 atmospheres |

Halve the gap and the pressure is multiplied by 16. That is why the effect is invisible at the scale of a hand and decisive at the scale of the parts of a nanomachine.

The measurements are real. In 1997 Lamoreaux used a torsion pendulum at gaps from 0.6 to 6 µm and found agreement with the prediction to about 5%. In 1998 Mohideen and Roy used an atomic force microscope between a metallized sphere and a plate, from 0.1 to 0.9 µm, with a statistical precision of about 1% at the smallest gap [Physics]. Be careful with the word "agreement": real plates are not perfect conductors, are rough and are not at zero temperature, and the theory used for comparison includes these corrections. The sphere-plate geometry is not the parallel-plate geometry either.

![Casimir pressure of two ideal plates](figures/f16_casimir_curve.svg)

*Figure 9 — Casimir pressure of two ideal parallel plates, $\pi^2\hbar c/(240\,d^4)$, for gaps from 0.1 to 10 µm on logarithmic axes: a straight line of slope $-4$. The curve is the formula; no measured point is drawn.*

The link with Ramanujan is the number $\zeta(-3) = 1/120$ of the 1913 letter, which turns $-\pi^2\hbar c/(6d^3)\,\zeta(-3)$ into $-\pi^2\hbar c/(720\,d^3)$.

**What is established / what is not.** **[Lean ✓]** the number: $-(\pi^2/6)\zeta(-3) = -\pi^2/720$ (`casimir_coefficient`), and $\zeta(-3)=1/120$ (`ramanujan67_zeta_cube_sum_proof`). **[Physics]** the force exists and has been measured, with the corrections above. Not established: that this proves the zero-point energy of the vacuum "is real" in the sense of a gravitating energy. The same force can be derived from fluctuating charges in the plates (Lifshitz theory) without any infinite sum, and physicists do not all draw the same conclusion about the vacuum. So the number $1/120$ is in the ideal formula, not in a measured quantity.

### 3.2 The 1/24 of a vibrating string

A closed string has modes $n = 1, 2, 3, \dots$ Its zero-point energy per direction of vibration is

$$\frac12 \sum_{n \ge 1} n \;\longrightarrow\; \frac12\,\zeta(-1) = -\frac{1}{24}.$$

**[Lean ✓]** `zero_point_boson`.

This $1/24$ is everywhere. It is the exponent of the Dedekind $\eta$ function, $\eta(\tau) = q^{1/24}\prod_{n \ge 1}(1 - q^n)$; it is the shift $L_0 - c/24$ of conformal field theories; and it is the reason for the number 24 of Chapter 6.

![Modes of a string](figures/string_modes.svg)

*Figure 10 — A string vibrates only in integer modes. Each mode $n$ keeps, even at rest, an energy $\tfrac{n}{2}\hbar\omega_1$. Their sum is "$\tfrac12(1 + 2 + 3 + \cdots)$": the series of the 1913 letter.*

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

### Explainer — Why 26 and 10, and what does that prove?

**The question.** Why does string theory ask for 26 dimensions, or 10, and does the calculation of Chapter 3 show that space has that many?

The argument has three steps. First, a closed bosonic string in $D$ dimensions has, in the usual gauge, $D-2$ independent directions of vibration. Second, the zero-point energy of these $D-2$ directions is $(D-2)\cdot\tfrac12\zeta(-1) = -(D-2)/24$, and the constant $a$ that enters the mass formula is minus that, $a=(D-2)/24$. Third comes the physical requirement. The first excited level contains vibrations with $D-2$ possible polarizations. A particle of the Lorentz-invariant theory with $D-2$ polarizations must be massless, like the photon; the mass formula makes it massless only if $a = 1$. If $a \neq 1$, the theory does not respect Lorentz symmetry, which is to say it does not describe a spacetime. Hence $(D-2)/24 = 1$ and $D = 26$. With fermions added (the superstring), the offset becomes $(D-2)/16$ and the requirement is $1/2$, hence $D = 10$.

The tidy part is the arithmetic, which is two lines, and Lean checks it. The part that carries the physics is the choice of the equation $a = 1$ and the meaning given to $\zeta(-1)$.

What the result does not say is also instructive. In Polyakov's approach, strings can be formulated in fewer than 26 dimensions by adding an extra field (the Liouville field), which makes up for the missing "central charge". The number 26 is therefore the dimension of the simplest consistent formulation, not an observable. As for the 10 of the superstring, the six extra dimensions are supposed to be rolled up so small that we do not see them; no experiment has detected them. And no experiment has confirmed string theory at all: the formula for $D$ is a theorem of a framework, not a measurement of the universe [Conjecture] as a description of nature.

For the reader who wants a single sentence: the cancellation that fixes $D$ is the same sum $1+2+3+\cdots$ as in the first letter, interpreted by $\zeta(-1) = -1/12$. That is why this explainer belongs next to Ramanujan's letter, and why it is not an argument that Ramanujan knew string theory.

**What is established / what is not.** **[Lean ✓]** $\tfrac12\zeta(-1) = -\tfrac1{24}$ (`zero_point_boson`); $\zeta(-1,\tfrac12)=\tfrac1{24}$ (`hurwitz_half_neg_one`); $a = 1 \iff D = 26$ (`bosonic_critical_dimension`); $a=\tfrac12 \iff D=10$ (`superstring_critical_dimension`). **[Physics]** the consistency conditions [Lovelace1971; Polchinski1998], not formalized. **[Conjecture]** that nature is described by a string theory. Nothing here shows that spacetime has 10 or 26 dimensions.

---

## Chapter 4 — Partitions: counting the infinite

A *partition* of $n$ is a way of writing $n$ as a sum of positive integers, disregarding order. Their number is denoted $p(n)$: $p(4) = 5$ because $4 = 3+1 = 2+2 = 2+1+1 = 1+1+1+1$. Euler gave the generating series

$$\sum_{n \ge 0} p(n)\, q^n = \prod_{k \ge 1} \frac{1}{1 - q^k}.$$

![The eleven partitions of 6](figures/partitions_6.svg)

*Figure 11 — Each partition can be drawn as rows of squares (Ferrers diagram). For 6, there are eleven of them.*

> **For Alexis.** Take six sweets and arrange them in piles, from the biggest to the smallest. How many different arrangements are there? Eleven — count them on the drawing. With 100 sweets, there are more than 190 million, and with 200, nearly four trillion. Nobody can count them one by one. Ramanujan and Hardy found a formula that gives the answer without counting. That is what "counting the infinite" means.

**[Theorem]** Hardy and Ramanujan [HardyRamanujan1918]:

$$p(n) \sim \frac{1}{4n\sqrt3}\, \exp\!\left(\pi\sqrt{\frac{2n}{3}}\right).$$

This is the birth of the circle method. Rademacher [Rademacher1937] turned it into an *exact* formula, a convergent series whose sum is the integer $p(n)$. For $n = 200$, five terms of Rademacher's series already give the value $p(200) = 3{,}972{,}999{,}029{,}388$ to within $0.14$ (computed for this book; the table is in the explainer at the end of this chapter), a value that MacMahon had computed by hand [HardyRamanujan1918].

![p(n) and the Hardy–Ramanujan formula](figures/partitions_asymptotic.svg)

*Figure 12 — On the left, the exact $p(n)$ (computed by recurrence) and the 1918 formula: at this scale, they cannot be told apart. On the right, their ratio, which tends to 1. An elementary proof of the bound $\ln p(n) \le \pi\sqrt{2n/3}$ is given in Appendix E.4; the $\pi$ there comes from $\zeta(2) = \pi^2/6$.*

**[Theorem]** Ramanujan's congruences: for every $n$,

$$p(5n+4) \equiv 0 \pmod 5, \qquad p(7n+5) \equiv 0 \pmod 7, \qquad p(11n+6) \equiv 0 \pmod{11}.$$

The first follows from an identity that Hardy regarded as Ramanujan's most beautiful:

$$\sum_{n \ge 0} p(5n+4)\, q^n = 5 \prod_{k \ge 1} \frac{(1 - q^{5k})^5}{(1 - q^k)^6}.$$

In this repository, this identity is verified on finite prefixes of coefficients, by exact computation; the proof for every $n$ is not formalized there.

> **Exercise 4.1.** Compute $p(n)$ for $n \le 10$ and check $p(4)$, $p(9)$ modulo 5. In passing: there are exactly eleven ways to partition 6. Eleven is also the third prime number of Ramanujan's congruences. It is a fine age to start counting.
>
> **Exercise 4.2.** Evaluate the Hardy–Ramanujan formula for $n = 100$ and compare with $p(100) = 190{,}569{,}292$. What is the relative error?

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

![p(n) at scale and the accuracy of the formulas](figures/f10_partition_growth.svg)

*Figure 13 — Growth of $p(n)$ for $n \le 300$: the exact values, the leading Hardy–Ramanujan term and Rademacher's sum with 1, 2 and 5 terms; below, the relative error.*

**What is established / what is not.** **[Theorem]** the asymptotic formula [HardyRamanujan1918] and the exact series [Rademacher1937]. All numbers in the tables were computed for this book, with exact integers for $p(n)$ and 40-digit arithmetic for the series; a table is evidence, not a proof. In Lean, only the exponent is related to partitions (`cardy_c1_eq_hardy_ramanujan`, an algebraic identity); no asymptotic law for $p(n)$ is proved there. The elementary bound $\ln p(n)\le\pi\sqrt{2n/3}$ is proved on paper in Appendix E.4.

### Explainer — Congruences you can see, and the crank

**The question.** Why is $p(5n+4)$ always a multiple of 5, and what hidden structure explains it?

The first values are $p(4)=5$, $p(9)=30$, $p(14)=135$, $p(19)=490$, $p(24)=1575$, $p(29)=4565$. By exact computation, for all $n\le 999$ with $n \equiv 4 \pmod 5$ (200 values) $p(n)$ is divisible by 5. The same holds for $p(7n+5)$ modulo 7 (143 values) and $p(11n+6)$ modulo 11 (91 values). Outside these classes, the proportion of multiples is 17.7%, 14.1% and 11.8% respectively: ordinary chance. Figure 14 shows the residues modulo 5, 7 and 11 as a grid with rows of the length of the modulus: the column of each class $n \equiv 4 \pmod 5$, $n\equiv5\pmod 7$, $n\equiv6\pmod{11}$ is entirely zero.

![p(n) modulo 5, 7 and 11](figures/f20_residues_heatmap.svg)

*Figure 14 — $p(n)$ modulo 5, 7 and 11 for $n = 0$ to $240$. The columns $n = 5k+4$, $7k+5$ and $11k+6$ (marked by triangles) are always 0: Ramanujan's congruences.*

A congruence calls for an explanation of the form "the $p(5n+4)$ partitions fall into five equal groups". In 1944 Dyson proposed a statistic, the *rank* (largest part minus number of parts), which does this modulo 5 and 7 but fails modulo 11. He conjectured that a second statistic should exist. It was found in 1988 by Andrews and Garvan: the *crank*. For a partition with largest part $\ell$, $\omega$ parts equal to 1 and $\mu$ parts larger than $\omega$, the crank is $\ell$ if $\omega = 0$, and $\mu - \omega$ otherwise. For the 30 partitions of 9 it takes values from $-9$ to $9$, and the residues modulo 5 are distributed $6,6,6,6,6$. We verified the same equal split for $n = 4, 9, 14, 19$ (sizes $1, 6, 27, 98$ per class).

![Crank and rank classes](figures/f17_crank_equidistribution.svg)

*Figure 15 — The crank splits the partitions of $5k+4$ and of $11k+6$ into classes of equal size; Dyson's rank does so for $5k+4$ but not for $11k+6$ (exact counts, $n \le 99$).*

In the lost notebook, pages 58 and 59 write coefficients of the crank generating function; Lean has checked a finite number of these coefficients (`crank_at_one`: at $x = 1$ they are $p(n)$). We do not claim that Ramanujan knew the combinatorial definition.

**What is established / what is not.** **[Theorem]** the three congruences (Ramanujan) and the crank splitting (Andrews and Garvan 1988). **[Lean ✓]** only finite statements about the crank coefficients (`crank_at_one`, `crank_logDeriv`). Also **[Lean ✓]**, finite: $5\mid p(5n+4)$, $7\mid p(7n+5)$ and $11\mid p(11n+6)$ for every $n$ with the index at most 250 (`ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250`), and a *conditional* theorem for every $n$, `ramanujan_mod5_of_euler_jacobi`, which takes as hypotheses the product form of the partition series and Jacobi's cube identity (neither is proved in Lean). The congruence for every $n$ without hypothesis is proved by hand in Appendix G.3, not in Lean. Computing 1000 values proves nothing about $n = 1001$.

---

## Chapter 5 — Black holes: entropy as a counting problem

### 5.1 The riddle

**[Physics]** Bekenstein and Hawking showed that a black hole has an entropy proportional to the area $A$ of its horizon [Bekenstein1973; Hawking1975]:

$$S_{BH} = \frac{k_B c^3 A}{4 G \hbar}.$$

Now, since Boltzmann, an entropy counts states: $S = k_B \ln \Omega$. What are the $\Omega$ microstates of a black hole? For a black hole of one solar mass, $S/k_B \approx 10^{77}$. To answer is to count.

### Explainer — A black hole in numbers: 3 km, 9 mm

**The question.** How small would the Sun, or the Earth, have to be to become a black hole?

For a mass $M$ the Schwarzschild radius is $r_s = 2GM/c^2$, proportional to $M$: about 2.95 km per solar mass. With CODATA 2022 for $G$:

| object | mass | $r_s$ | mean density inside $r_s$ |
|---|---|---|---|
| Moon | $7.34\times10^{22}$ kg | 0.109 mm | |
| Earth | $5.97\times10^{24}$ kg | 8.87 mm | |
| Sun | $1.989\times10^{30}$ kg | 2.95 km | $1.8\times10^{19}$ kg/m$^3$ |
| Sgr A* | $4.30\times10^{6}\,M_\odot$ | $1.27\times10^{10}$ m, 18 solar radii | |
| M87* | $6.5\times10^{9}\,M_\odot$ | $1.92\times10^{13}$ m, 128 AU | 0.44 kg/m$^3$ |

For the supermassive ones, the masses are $6.5\times10^{9}\,M_\odot$ for M87* (Event Horizon Telescope, 2019) and $4.30\times10^{6}\,M_\odot$ for Sgr A* (GRAVITY collaboration, 2022; the EHT paper of 2022 adopts $4.0\times10^{6}$). The density row is the lesson. Compressing the Sun into 3 km requires $1.8\times10^{19}$ kg/m$^3$, about eighty times nuclear density. The mass of M87*, spread inside its own horizon, has a density lower than that of air (0.44 kg/m$^3$ against 1.2). A black hole is not "very dense matter"; it is a region whose escape speed reaches $c$, and its size grows with its mass. The horizon of M87* is four times the radius of Neptune's orbit.

Beware of two misreadings. The Sun, the Earth and the Moon are not black holes: these radii say what they would be *if* all their mass were inside. And not just any compression leads to this: a collapsing star becomes a black hole only above a few solar masses; lighter objects stop as white dwarfs or neutron stars.

Also note what the formula does not need: nothing quantum. $r_s$ is the 1916 result of general relativity, long before anyone dreamed of entropy.

**What is established / what is not.** **[Physics]** the radius formula and the masses (stellar orbits for Sgr A*, gas dynamics and imaging for M87*, with uncertainties of about ten percent). Lean contains no statement about $r_s$. The table is computed for this book. For the formation of black holes from stars, only the order of magnitude "a few solar masses" is given here, without proof.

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
| Sgr A* ($4.30\times10^6\,M_\odot$) | $1.9\times10^{90}$ |
| M87* ($6.5\times10^9\,M_\odot$) | $4.4\times10^{96}$ |

For the Sun, $\Omega = e^{1.05\times10^{77}}$: written in decimal, that number has about $4.6\times10^{76}$ digits, and this is $1.5\times10^{77}$ bits. For comparison, the ordinary Sun has an entropy of the order of $10^{57}$ to $10^{58}\,k_B$: roughly one to ten $k_B$ per nucleon, for $1.2\times10^{57}$ nucleons (an order of magnitude, not a precise value). The black hole of the same mass would have $10^{19}$ to $10^{20}$ times more.

![Entropy of black holes of real masses](figures/f14_entropy_real.svg)

*Figure 16 — Bekenstein–Hawking entropy $S/k_B$ of black holes of these masses (logarithmic axes: a straight line of slope 2), compared with the thermodynamic entropy of the Sun (an order of magnitude, not a measured value) and with the entropy of the photons of the cosmic microwave background (computed). The figure uses $4.30\times10^{6}\,M_\odot$ for Sgr A*.*

Two things are odd. The entropy grows with the *area*, not the volume, which is what one would expect of ordinary matter. And the question "what are the $\Omega$ states?" has an answer only in special cases: Strominger and Vafa counted the states of particular extremal black holes in string theory and recovered the area law (Section 5.3). For the black holes of the sky, nobody can count.

**What is established / what is not.** **[Physics]** the area law [Bekenstein1973; Hawking1975], as a semiclassical result. **[Lean ✓]** $S = 4\pi GM^2$ *assuming* the area law, and $dS/dM = 8\pi GM$ (`schwarzschild_entropy`, `schwarzschild_first_law`). The table is computed for this book. Not established: any microscopic count for astrophysical black holes; Kerr black holes have a different area formula than the one used here.

### 5.2 The Cardy formula is the Hardy–Ramanujan formula

**[Theorem]** In a two-dimensional conformal field theory of effective central charge $c$, the number of states at level $n$ grows as [Cardy1986]

$$\ln \Omega(n) \sim 2\pi\sqrt{\frac{c\, n}{6}}.$$

For $c = 1$ (one free boson), the states at level $n$ are exactly the partitions of $n$, and

$$2\pi\sqrt{\frac{n}{6}} = \pi\sqrt{\frac{2n}{3}}.$$

**[Lean ✓]** `cardy_c1_eq_hardy_ramanujan`. The Cardy formula in the case $c = 1$ *is* the Hardy–Ramanujan exponent of 1918. For 24 bosons, $c = 24$, one obtains $4\pi\sqrt n$ (**[Lean ✓]** `cardy_c24`): this is the growth of the number of states of the bosonic string, the "Hagedorn temperature".

### Explainer — Why the same formula counts partitions and states of black holes

**The question.** Why does the function that counts partitions appear in the entropy of strings and black holes?

Take one free boson in two dimensions. Its states at level $n$ are in one-to-one correspondence with the partitions of $n$: a partition says how many quanta of each energy. So $p(n)$ counts states, and the central charge is $c = 1$. Cardy's formula says that for *any* conformal field theory of central charge $c$, $\ln\Omega(n)\sim 2\pi\sqrt{cn/6}$. For $c=1$: $2\pi\sqrt{n/6}=\pi\sqrt{2n/3}$, the exponent of Hardy and Ramanujan.

Where does it come from? The generating function $\sum\Omega(n)\,e^{-nt}$ is a modular object: its behaviour as $t\to0$ (high temperature) follows from its behaviour at the other end, where only the vacuum matters, and it grows like $e^{\pi^2c/(6t)}$. Heuristically, one term is smaller than the sum: $\Omega(n)\,e^{-nt}\lesssim e^{\pi^2c/(6t)}$, so $\ln\Omega(n)\le nt+\pi^2c/(6t)$; the best $t$ is $\pi\sqrt{c/(6n)}$ and gives $2\pi\sqrt{cn/6}$. This is exactly the proof of Appendix E.4 with $c=1$: that proof is Cardy's formula in miniature. The exponent only is predicted: for $n=100$ it is $25.65$, while $\ln p(100) = 19.07$. The difference is the prefactor, $\ln(4\cdot100\sqrt3)=6.54$, which the formula neglects (see Figure 13).

The same recipe gives other counts: $c=24$ gives $4\pi\sqrt n$ (the states of 24 transverse bosons, the factor $1/\eta^{24}$ of Chapter 6); $c_{\text{eff}} = 2/5$ gives $2\pi\sqrt{n/15}$ (the Lee–Yang model of Chapter 7). A black hole enters when its microstates are described by such a theory, which string theory proposes for certain extremal charged black holes.

**What is established / what is not.** **[Lean ✓]** the algebra: `cardy_c1_eq_hardy_ramanujan`, `cardy_c24`, `cardy_lee_yang`, `cardy_strominger_vafa`. **[Theorem]** Cardy's formula for unitary theories with a unique vacuum [Cardy1986], at fixed $c$ and large $n$. Not established: that the states of an astrophysical black hole form such a theory. In this repository the Cardy formula is a definition (Section 5.5), and nothing here is a micro-macro theorem.

### 5.3 Strominger–Vafa: the first successful count

**[Physics]** In 1996, Strominger and Vafa [StromingerVafa1996] counted the states of a class of extremal black holes in string theory. In the standard formulation of that count (a later reformulation, not the charges of the 1996 paper), it is a five-dimensional supersymmetric extremal black hole with charges $Q_1$, $Q_5$, $n$. Its microstates are described by a conformal field theory of central charge $c = 6 Q_1 Q_5$. The Cardy formula gives $\ln \Omega = 2\pi\sqrt{Q_1 Q_5 n}$, which agrees with the Bekenstein–Hawking entropy computed from the area (in the limit of large charges). For the first time, the entropy of a black hole was obtained by counting.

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

![Hawking temperature](figures/hawking_temperature.svg)

*Figure 17 — $T_H = \hbar c^3 / (8\pi G M k_B)$. A black hole is hotter than the sky only if it is lighter than about 60% of the Moon.*

> **For Alexis.** A black hole has a temperature, like a cup of hot chocolate. And where there is a temperature, there are "little pieces that move": so the black hole must be made of something that can be counted. How many ways are there to build it? For some very special black holes, physicists have managed this count, with a formula of the same family as the one for the piles of sweets of Chapter 4. Ramanujan was counting partitions; without knowing it, he was preparing the tool for counting the inside of black holes.

### Explainer — The 2.7 K sky and the number $\zeta(4)$

**The question.** What is the cosmic microwave background, and where does $\pi^4/15$ come from?

The universe is filled with radiation that is almost exactly that of a black body at temperature $T = 2.7255$ K (COBE-FIRAS, as re-analysed by Fixsen in 2009; the earlier papers quote $2.725\pm0.001$ K). The 1996 measurement of its spectrum deviates from a perfect Planck curve by less than 50 parts per million of the peak brightness (root mean square) [Physics]. Per unit frequency the spectrum peaks near 160 GHz (near 1.06 mm if it is plotted per unit wavelength).

Where does the $\zeta(4)$ come from? Planck's law gives each mode an energy $x/(e^x-1)$ (in units of $k_BT$), with $x = h\nu/k_BT$, and the number of modes grows like $x^2$. The total energy is proportional to $\int_0^\infty x^3/(e^x-1)\,dx$. Expand $1/(e^x-1)=\sum_{n\ge1}e^{-nx}$ and integrate term by term: $\int x^3e^{-nx}dx = 6/n^4$. So the integral is $6\,\zeta(4) = 6\cdot\pi^4/90=\pi^4/15$. The Stefan–Boltzmann constant $\sigma = 2\pi^5k_B^4/(15h^3c^2) = 5.6704\times10^{-8}$ W m$^{-2}$ K$^{-4}$ follows, and with it the energy density $aT^4 = 4.17\times10^{-14}$ J/m$^3$ (0.26 eV per cm$^3$). A related integral, with $\zeta(3)$, counts the photons: 411 per cm$^3$.

![The Planck spectrum at 2.7255 K](figures/f15_planck_cmb.svg)

*Figure 18 — The Planck spectrum at 2.7255 K, with its peak near 160 GHz; the shaded area under $x^3/(e^x-1)$ is the Stefan–Boltzmann integral $\pi^4/15 = \Gamma(4)\zeta(4)$. The curve is the formula.*

![The cosmic microwave background seen by Planck](../images/img11_planck_cmb.jpg)

*Figure 19 — The sky in microwaves, map of the Planck satellite: the colours show temperature differences of about one part in 100,000 around 2.7255 K. The tiny irregularities are what matters for cosmology; the mean value is what matters here. Credit: ESA and the Planck Collaboration, CC BY 4.0, via Wikimedia Commons.*

This is the same function $\zeta$ as for the vacuum ($\zeta(-3)$) and the zero-point of strings ($\zeta(-1)$). It is also the radiation with which a black hole must compete (next explainer).

**What is established / what is not.** **[Lean ✓]** the number $\Gamma(4)\zeta(4)=\pi^4/15$ (`stefan_boltzmann_constant`). **[Theorem]** the equality with the integral, the term-by-term integration above, not formalized. **[Physics]** the temperature and the spectrum, measured. Lean knows nothing of the value 2.7255 K, and the cosmology behind the background is not discussed here.

### Explainer — Are real black holes hotter or colder than the sky?

**The question.** Does a black hole of the sky evaporate today?

Hawking's temperature is $T_H = \hbar c^3/(8\pi G M k_B)$. Computed for real masses:

| black hole | $T_H$ | colder than 2.7255 K? | evaporation time (isolated) |
|---|---|---|---|
| Moon mass | 1.67 K | yes | $1.0\times10^{45}$ years |
| Earth mass | 0.0205 K | yes | $5.7\times10^{50}$ years |
| 1 solar mass | $6.2\times10^{-8}$ K | yes | $2.1\times10^{67}$ years |
| GW150914 remnant (62 $M_\odot$) | $1.0\times10^{-9}$ K | yes | $5\times10^{72}$ years |
| Sgr A* | $1.4\times10^{-14}$ K | yes | $1.7\times10^{87}$ years |
| M87* | $9.5\times10^{-18}$ K | yes | $6\times10^{96}$ years |

All are colder than the sky: only a black hole lighter than $4.5\times10^{22}$ kg (61% of the mass of the Moon) is hotter than 2.7255 K. The universe is 13.8 billion years old, about $1.4\times10^{10}$ years: negligible on these scales.

A power comparison is more telling. A black hole of one solar mass radiates $9.0\times10^{-29}$ W by Hawking radiation. The sky, at 2.7255 K, delivers $\sigma T^4 = 3.1\times10^{-6}$ W/m$^2$, and the horizon (area $1.1\times10^{8}$ m$^2$) absorbs at least 340 W. Absorption exceeds emission by a factor of about $4\times10^{30}$. Its mass therefore *grows*, very slowly. It will start to lose mass only when the sky has cooled to its own temperature, 62 nanokelvin, a factor $4.4\times10^{7}$ below the present one, if the expansion continues.

![Hawking temperature of black holes of real masses](figures/f13_hawking_real.svg)

*Figure 20 — Hawking temperature and evaporation time against mass, with the remnant of GW150914, Sgr A* and M87*, and with black holes of the mass of Ceres, the Moon, the Earth and the Sun (hypothetical: these bodies are not black holes). The horizontal line is the 2.7255 K sky. A black hole of the mass of Ceres would be hotter than the sky; every astrophysical black hole is colder. Masses: Sgr A* $4.30\times10^{6}\,M_\odot$ (GRAVITY 2022), M87* $6.5\times10^{9}\,M_\odot$ (EHT 2019), GW150914 remnant $62\,M_\odot$.*

**What is established / what is not.** **[Lean ✓]** $dS/dM = 8\pi GM$, hence $T_H = 1/(8\pi GM)$ in natural units (`schwarzschild_first_law`, from the area law taken as a hypothesis). **[Physics]** Hawking's computation [Hawking1975]: semiclassical, not an observation. Hawking radiation from an astrophysical black hole has never been observed, and its temperature is far below any possible measurement. The table is computed for this book; the evaporation times assume an isolated black hole in an empty cold universe.

### Explainer — What the telescopes and the detectors show

**The question.** What do the images of M87* and Sgr A* and the signal GW150914 tell us about black holes, and what do they not?

**Images.** The Event Horizon Telescope links radio antennas across the Earth into one instrument; its resolution is of the order of 20 microarcseconds. The M87* image (observations of 2017, published 10 April 2019) shows a bright ring of diameter $42\pm3$ µas; the Sgr A* image (published 12 May 2022) a ring of diameter $51.8\pm2.3$ µas. Prediction for a non-rotating black hole: the dark "shadow" has diameter $2\sqrt{27}\,GM/c^2 \approx 5.2\,r_s$. With $6.5\times10^9\,M_\odot$ at 16.8 megaparsecs, we compute 40 µas; with $4.0\times10^6\,M_\odot$ at about 8 kiloparsecs, about 50 µas. The agreement is at the level of ten percent.

![M87*, Event Horizon Telescope](../images/img08_m87_eht_2019.jpg)

*Figure 21 — M87*: the shadow of the black hole of 6.5 billion solar masses, Event Horizon Telescope image (2019). False colours encode brightness. Credit: EHT Collaboration, CC BY 4.0, via ESO / Wikimedia Commons.*

![Sgr A*, Event Horizon Telescope](../images/img09_sgra_eht_2022.jpg)

*Figure 22 — Sagittarius A*, the black hole at the centre of the Milky Way (Event Horizon Telescope, 2022). Credit: EHT Collaboration, CC BY 4.0, via ESO / Wikimedia Commons.*

These are *reconstructions* from sparse data, not photographs. They do not show the horizon itself, do not test Hawking radiation, and say nothing of entropy or of microstates.

**Waves.** On 14 September 2015 the two LIGO detectors recorded GW150914: two black holes of about 36 and 29 solar masses merged into one of about 62 solar masses with spin about 0.67, radiating about 3 solar masses of energy (Abbott et al. 2016, 410 Mpc). Hawking's area theorem says that the total horizon area cannot decrease in classical processes. With central values and neglecting initial spins, the area, expressed as the entropy $S/k_B$, goes from $2.2\times10^{80}$ to $3.5\times10^{80}$: a factor of about 1.57. Isi and collaborators (2021) estimated the area before the merger from the inspiral and after it from the ringdown, and found that the data agree with the theorem at about 95% credibility, roughly two standard deviations, for this single event.

![GW150914](../images/img10_gw150914_strain.jpg)

*Figure 23 — The GW150914 signal (September 2015) in the Hanford and Livingston detectors, compared with the prediction of general relativity. The labels of the original are in English. Credit: Caltech/MIT/LIGO Laboratory, CC0, via Wikimedia Commons.*

**What is established / what is not.** **[Physics]** the detection, the masses and the ring sizes, with their uncertainties. A statistical test of the area theorem at about 2σ on one event is evidence, not a proof; it is a test of a *classical* theorem. Nothing here probes quantum black-hole states. Our areas are an illustration computed from central values.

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

![The cannonballs](figures/cannonball_24.svg)

*Figure 24 — The 24-layer pyramid contains $1 + 4 + 9 + \cdots + 576 = 4900$ cannonballs, exactly enough to make a square of side 70. Human proof: Appendix E.5.*

> **Exercise 6.0 — the secret code.** Let us number the letters: A = 1, B = 2, …, Z = 26. Find a six-letter first name such that: the cubes of its first two letters sum to the number of Hardy's taxi; its fourth letter is the number of directions in which a bosonic string vibrates; and the sum of its six letters is the side of the cannonball square. The answer is not in the appendix. It is at the beginning of the book.
>
> **Exercise 6.1.** Expand $q\prod(1-q^n)^{24}$ up to $q^3$ and recover $\tau(2) = -24$, $\tau(3) = 252$.
>
> **Exercise 6.2.** Verify $\tau(6) = \tau(2)\tau(3)$ given that $\tau(6) = -6048$.

### Explainer — Does $\tau(p)$ keep inside Deligne's bound?

**The question.** Ramanujan guessed $|\tau(p)|\le 2p^{11/2}$ in 1916; Deligne proved it in 1974. How much room is there?

Expand $\Delta = q\prod(1-q^n)^{24}$: $\tau(1..6)=1,-24,252,-1472,4830,-6048$, and indeed $\tau(6) = \tau(2)\tau(3)$. We computed $\tau(n)$ exactly up to $n=3000$ (integers of up to 19 digits) and, for the 430 primes $p\le3000$, the ratio $|\tau(p)|/(2p^{11/2})$.

The result: all ratios are below 1. The largest is 0.959, at $p = 103$. The mean of the squared ratios is 0.238, close to $1/4$. That is what the Sato–Tate law predicts: writing the ratio as $\cos\theta$, the angle $\theta$ spreads with density proportional to $\sin^2\theta$, and the mean of $\cos^2\theta$ under this law is $1/4$. This law is a theorem for forms like $\Delta$ (Barnet-Lamb, Geraghty, Harris and Taylor, 2011).

![Ramanujan's tau function and Deligne's bound](figures/f11_tau_deligne.svg)

*Figure 25 — Left: $\tau(n)/n^{11/2}$ for $n \le 1000$ (primes in red); at primes the values stay between $-2$ and $2$ (Deligne's theorem). Right: histogram of $\tau(p)/(2p^{11/2})$ for the 669 primes up to 5000, with the Sato–Tate density. The numbers quoted in the text refer to the 430 primes up to 3000.*

Another relation connects $\tau$ to the Bernoulli numbers. Ramanujan found $\tau(n)\equiv\sigma_{11}(n)\pmod{691}$, where $\sigma_{11}(n)=\sum_{d\mid n}d^{11}$. We checked it for $n<300$. The reason is that 691 is the numerator of $B_{12}=-691/2730$: Chapter 2 and Chapter 6 meet here.

Finally, a link with physics: $1/\Delta$ counts the states of the bosonic string (Chapter 6), so the growth of the coefficients of $1/\Delta$ is Cardy's formula with $c=24$.

**What is established / what is not.** **[Theorem]** multiplicativity (Mordell 1917), Deligne's bound [Deligne1974], the congruence modulo 691 and the Sato–Tate law. **[Lean ✓]** only $\Delta$'s weight, computed from its exponent (`ramanujan_delta_weight`); none of the above is proved in Lean. The sample of 430 primes is evidence, not a proof. It is also open whether $\tau(n)\neq0$ for every $n$ (Lehmer's question).

### Explainer — Why Ramanujan's series for $\pi$ is so fast

**The question.** How many digits of $\pi$ does each term of a series give?

Compare. The Leibniz series $\pi = 4(1 - 1/3 + 1/5 - \cdots)$ after 1000 terms is wrong by $10^{-3}$: three digits for a thousand terms. Ramanujan's series (1914),

$$\frac1\pi=\frac{2\sqrt2}{9801}\sum_{k\ge0}\frac{(4k)!\,(1103+26390k)}{(k!)^4\,396^{4k}},$$

gives, with 1, 2, 3, 4 terms, errors $7.6\times10^{-8}$, $6.4\times10^{-16}$, $5.7\times10^{-24}$, $5.2\times10^{-32}$: eight digits per term.

Where does 8 come from? The number $396^4 = 24{,}591{,}257{,}856$ is almost exactly $e^{\pi\sqrt{58}} = 24{,}591{,}257{,}752$, and the factor $(4k)!/(k!)^4$ grows like $256^k$: $\log_{10}(396^4/256)=7.98$. The 1988 series of the Chudnovsky brothers has $\log_{10}(640320^3/1728)=14.18$ digits per term, and a similar near-coincidence ($e^{\pi\sqrt{163}}=262{,}537{,}412{,}640{,}768{,}743.99\ldots$ against $640320^3+744$). A single term gives 14 digits ($5.9\times10^{-14}$ off). These series come from modular equations, so $\eta$ and the modular forms of Chapter 6 are what make them fast. The practical meaning: to get a thousand digits one needs about 125 terms of Ramanujan's series, about 71 of Chudnovsky's, and about $10^{1000}$ of Leibniz's, a number that no computer will ever reach.

![Digits of pi against number of terms](figures/f12_pi_series.svg)

*Figure 26 — Correct decimals of $\pi$ against the number of terms: Leibniz, Machin, Ramanujan (about 8 per term) and Chudnovsky (about 14 per term).*

**What is established / what is not.** **[Theorem]** the series is correct (proved by the Borwein brothers in 1987), and Chudnovsky-type series are used for the record computations of digits of $\pi$. Lean checks none of this; the error table is a computation with 50-digit arithmetic, which is evidence for the values listed, not a proof for all $k$. This explainer does not claim that Ramanujan knew why: he gave 17 series without proof.

---

## Chapter 7 — Rogers–Ramanujan: from the continued fraction to hard hexagons

**[Theorem]** The Rogers–Ramanujan identities:

$$\sum_{n \ge 0} \frac{q^{n^2}}{(1-q)\cdots(1-q^n)} = \prod_{n \ge 0} \frac{1}{(1-q^{5n+1})(1-q^{5n+4})},$$

and a second one with $q^{n^2+n}$ and the residues $2, 3$ modulo 5. Their quotient is the continued fraction

$$R(q) = \cfrac{q^{1/5}}{1 + \cfrac{q}{1 + \cfrac{q^2}{1 + \cdots}}},$$

of which Ramanujan gives, in his first letter, the value

$$\cfrac{1}{1 + \cfrac{e^{-2\pi}}{1 + \cfrac{e^{-4\pi}}{1 + \cdots}}} = \left(\sqrt{\frac{5 + \sqrt5}{2}} - \frac{\sqrt5 + 1}{2}\right) e^{2\pi/5}.$$

This is one of those formulas of which Hardy said that they "had to be true". In this repository, this value and its companion in $e^{-\pi}$ are stated in Lean and verified numerically to 50 digits; they are not yet formally proved.

**[Lean ✓]** The two identities, as identities of formal power series over the integers, are proved in this repository (`rogers_ramanujan_one`, `rogers_ramanujan_two`; the route and its limits are in Appendix G.4; a proof by hand is in Appendix G.2). This is the identity itself, not the numerical agreement; the statement for a number $q$ with $|q|<1$ and the continued-fraction value below are not covered.

**The physical link.** **[Physics]** In 1980, Baxter solves exactly the "hard hexagons" model, a gas on a triangular lattice in which two particles cannot be neighbors [Baxter1980]. The Rogers–Ramanujan identities appear in the solution. The two sums are also the characters of the Lee–Yang minimal conformal field theory, of effective charge $2/5$ — which links this chapter to the Cardy formula: it predicts a growth of $2\pi\sqrt{n/15}$ (**[Lean ✓]** `cardy_lee_yang`, algebra).

> **Exercise 7.1.** Verify the first identity up to order $q^6$.
>
> **Exercise 7.2.** Compute numerically the first four convergents of the fraction in $e^{-2\pi}$ and compare with the right-hand side ($\approx 0.998136$).

### Explainer — Rogers–Ramanujan seen in numbers, and the gas of hard hexagons

**The question.** Two very different expressions are equal: what does that say, and what has it to do with a gas of particles?

The first identity can be read as a statement about partitions. On the left, partitions into parts that differ by at least 2; on the right, partitions into parts $\equiv\pm1\pmod 5$. For $n=4$: $\{4,\ 3+1\}$ on one side, $\{4,\ 1+1+1+1\}$ on the other, two each. We computed both counts exactly: they coincide for every $n\le100$ (for $n=100$ both equal 74,040). Numerically, at $q=0.5$ the sum $\sum q^{n^2}/(q;q)_n$ and the product $\prod(1-q^{5n+1})^{-1}(1-q^{5n+4})^{-1}$ both give 2.172668750849663656, to 20 digits; at $q=0.9$ both give 437.6694353760989.

![Rogers–Ramanujan counts](figures/f19_rr_partitions.svg)

*Figure 27 — Two exact, independent counts (partitions into parts differing by at least 2; partitions into parts congruent to 1 or 4 modulo 5) coincide for $n = 1$ to $100$; right, the case $n = 10$. Finite evidence, not the theorem.*

Now the physics. A *hard hexagon gas* places particles on the sites of a triangular lattice so that no two are neighbours. In 1980 Baxter solved this model exactly, in the physicist's sense; the Rogers–Ramanujan functions appear in the solution, and the critical value of the activity (the control of how many particles) is $z_c=(11+5\sqrt5)/2=11.0902\ldots=\left(\tfrac{1+\sqrt5}{2}\right)^5$, the fifth power of the golden ratio, an equality we checked to 50 digits. The numbers $z_c$ and $-1/z_c$ are the roots of $z^2-11z-1=0$. The critical point is in the universality class of the three-state Potts model, central charge $4/5$ [Physics]; the Rogers–Ramanujan sums are characters of a different minimal model, the Lee–Yang one, of effective charge $2/5$, which describes the singularity at negative activity.

**What is established / what is not.** **[Theorem]** the Rogers–Ramanujan identities (Rogers 1894, Ramanujan, Schur 1917). **[Lean ✓]** $\mathrm{Cardy}(c=2/5)=2\pi\sqrt{n/15}$ (`cardy_lee_yang`), pure algebra. **[Lean ✓]** both identities, as identities of formal power series over the integers (`rogers_ramanujan_one`, `rogers_ramanujan_two`; Appendix G.4); a proof by hand is in Appendix G. Not in Lean: the form with differences at least 2 (only the form `card_mod5_eq_sum_card_le` is), and the statement for a number $|q|<1$. **[Physics]** Baxter's solution, exact in the physicist's sense, not formalized. The agreement to $n=100$ and at two values of $q$ is evidence, not the proof; the proof is the theorem above. We do not claim that the hard hexagon model describes any particular experiment.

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

### Explainer — How fast do the coefficients of a mock theta function grow?

**The question.** Ramanujan's $f(q)$ has coefficients of alternating signs: how big do they get?

$$f(q)=\sum_{n\ge0}\frac{q^{n^2}}{(1+q)^2\cdots(1+q^n)^2}=1+q-2q^2+3q^3-3q^4+3q^5-5q^6+7q^7-6q^8+6q^9-10q^{10}+12q^{11}-\cdots$$

Computed exactly: the coefficient of $q^{50}$ is $-614$, of $q^{100}$ is $-18{,}520$, of $q^{199}$ is $2{,}548{,}877$; the sign is $(-1)^{n-1}$. Compare with the asymptotic formula of Dragonette and Andrews,

$$(-1)^{n-1}\,\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}:$$

the ratio of exact value to formula is 0.9993 at $n=100$ and 1.00016 at $n=199$.

The exponent $\pi\sqrt{n/6}$ is *half* the exponent $\pi\sqrt{2n/3}=2\pi\sqrt{n/6}$ of the partitions, so $|a(n)|$ behaves roughly like $\sqrt{p(n)}$: $p(100)\approx1.9\times10^{8}$ and $\sqrt{p(100)}\approx1.4\times10^{4}$, against $|a(100)|=1.85\times10^{4}$.

![Growth of the coefficients of f(q)](figures/f18_mock_theta_growth.svg)

*Figure 28 — The coefficients of the mock theta function $f(q)$: alternating signs and growth compared with the asymptotic formula of the last letter (numerical agreement, which is evidence and not a proof).*

*Mock* means this. A modular form transforms exactly under the symmetries of the upper half-plane. $f(q)$ nearly does, near the roots of unity, but not exactly. In 2002, Zwegers showed that adding a correction built on an integral (the "shadow") makes it modular. In string theory, Dabholkar, Murthy and Zagier showed in 2012 that the degeneracies of certain black holes in four dimensions with $N=4$ supersymmetry are coefficients of mock modular forms. This is a result *inside* string theory, which has no experimental confirmation.

**What is established / what is not.** **[Theorem]** the asymptotics (Dragonette, Andrews), the theory of Zwegers [Zwegers2002] and [BringmannOno2006], and [DMZ2012]. **[Lean ✓]** only finite coefficient tables, for example the fifth-order relations of page 19 to 60 terms (`p019_05_mod_q60`), not an identity and not the asymptotics. The numerical ratio is evidence, not a proof. Nothing here suggests that Ramanujan anticipated black holes.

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

![The failure of the nearest-integer rule](figures/item7_refutation.svg)

*Figure 29 — Gap between Ramanujan's expression and the true coefficient. As long as the point stays inside the band, "the nearest integer" is the right one. From $n = 20$ onward, the points leave it. The case $n = 36$ is proved in Lean; the human proof is in Appendix E.8.*

> **For Alexis.** Even Ramanujan made a mistake, and that does not matter at all. His formula worked for the first nineteen numbers, so he wrote it as if it always worked. Your father's machine found the exact place where it breaks. And the best part: the same idea, corrected, gave Hardy and Ramanujan a much better formula. A mistake you look straight in the face becomes a discovery.

**Two lessons in formalization.**

1. *A conditionally convergent series is not an "infinite sum" for the machine.* Bauer's series converges, but not absolutely. In Lean, the infinite sum of such a real family equals $0$ by convention; our first statement was therefore false, even though the formula is true. It had to be stated as a limit of partial sums.
2. *One of Ramanujan's "=" signs is not always an equality.* Several of his formulas are asymptotic equivalents. To formalize is first of all to decide what the sentence means.

**Overall state.** The repository is not "certified": most of the statements drawn from the letters remain without formal proof, and certain readings of barely legible pages require a human eye. The details are in `docs/elenchus/AUDIT_2026-11-29.md`.

### Explainer — How to read a page of the lost notebook, and the ledger

**The question.** What exactly do the book's tables and Lean theorems say about a page that Ramanujan wrote in 1919–1920?

The lost notebook was found in 1976 by George Andrews among papers in the library of Trinity College, Cambridge. The Narosa facsimile has 133 pages used here.

![The Wren Library, Trinity College](../images/img04_wren_library.jpg)

*Figure 30 — The Wren Library of Trinity College, Cambridge (photograph, about 1870). The lost notebook was found in 1976 among papers of the library of Trinity College. Credit: Photographer for William Winfield, public domain, via Wikimedia Commons.*

Here is the chain; Figure 31 shows two manuscript excerpts annotated by code. (1) The photograph is read by two independent AI readers, who transcribe each statement. (2) Each statement becomes an entry of the *ledger*, with an identifier such as `p049-05`. (3) If it is an identity of power series, both sides are expanded in exact rational arithmetic and the first 60 coefficients are compared. (4) For some, Lean states and proves the finite fact.

![Two annotated manuscript excerpts](figures/f23_manuscript_pages.svg)

*Figure 31 — Two manuscript excerpts with annotations drawn by code: a rewritten sign (Lost Notebook, p. 13) and an ambiguous digit (letters, p. 75). The images are reproduced with the author's authorisation (Appendix H); the readings behind the annotations were made by AI agents.*

The ledger holds 1514 entries: 812 verified, 35 mismatches (26 judged slips of the page, 9 readings left open) and 667 statements that are not power series identities (tables, asymptotics, prose).

![The ledger in numbers](figures/f22_notebook_ledger.svg)

*Figure 32 — The ledger of the 133 pages of the Lost Notebook: verified, mismatching and unchecked entries, per page and by kind of statement (1514 entries in all).*

"Agrees to 60 terms" means exactly: two series have the same first 60 coefficients. It supports a reading; it proves nothing. Examples of what the ledger records: on page 49 two cells, $u_{98}$ and $v_{94}$, differ from the computed values; on page 58 the line for $n=21$ as inked is false (`crank_21_inked_false`).

**What is established / what is not.** **[Lean ✓]** finite facts only, among them `crank_at_one`, `rrU_table`, `e6InvCoeff_twelve`. Also **[Lean ✓]**: the 506 legible cells of the transcription of the residue tables of pages 87–89 (`lostNotebook_partition_residues_card`; Appendix G.4): each listed residue of $p(n)$ is the true one. That is a statement about the numbers, not about what the manuscript shows. The readings were made by AI agents and no human has read these transcriptions. Three levels must stay separate: reading, truth, proof. We make no claim of novelty: the slips we list are not known to us to be recorded, which only means that we could not read the standard volumes.

---

## Chapter 10 — Map of the results

| Result | Lean name | File (`dualscale/lean/DualScale/`) | Status |
|---|---|---|---|
| $\zeta(-1) = -1/12$ | `ramanujan67_zeta_natural_sum_proof` | `Elenchus/Candidates/RamanujanOno67.lean` | [Lean ✓] |
| $\zeta(-3) = 1/120$ | `ramanujan67_zeta_cube_sum_proof` | idem | [Lean ✓] |
| Abel: $1-2+3-\cdots = 1/4$ | `ramanujan67_abel_one_minus_two_plus_proof` | idem | [Lean ✓] |
| $\sum \mu(n)/n^2 = 6/\pi^2$, $\sum \mu(n)^2/n^2 = 15/\pi^2$ | `ono70_hasSum_moebius_two`, `ono70_hasSum_moebius_sq_two` | `Elenchus/Candidates/RamanujanOno70.lean` | [Lean ✓] |
| $\zeta(8) = \pi^8/9450$ | `ono70_hasSum_zeta_eight` | idem | [Lean ✓] |
| Sums over squarefree integers with an odd number of prime factors | `ono70_item2b_sum_sq_proof`, `ono70_item2c_sum_fourth_proof` | idem | [Lean ✓] |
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
| Page 75 (7), literal reading: **false** | `ono75_item7_nearest_integer_literal_false` | `Elenchus/Candidates/RamanujanOno75.lean` | [Lean ✓] (refutation) |
| $\Gamma$ integral (p. 71) | `ono71_item1_gamma_product_integral` | `Elenchus/Candidates/RamanujanOno71.lean` | stated, not proved |
| Bauer's series (p. 73) | `ramanujan73_item3_hypergeometric` | `Elenchus/Candidates/RamanujanOno73.lean` | stated, not proved |
| Density $3/\pi^2$ (p. 70) | `ono70_item2a_density` | `Elenchus/Candidates/RamanujanOno70.lean` | stated, not proved |
| Landau–Ramanujan constant (p. 70) | `ono70_item4_two_squares` | idem | stated, not proved |
| coefficients $[q^n]\,(1/E_6)$ for $n = 0,\dots,12$, with $[q^{12}]\,(1/E_6) = 524663917940510191509934144603104$ (lost notebook, p. 104) | `e6InvCoeff_table`, `e6InvCoeff_twelve` | `Elenchus/LostNotebook/FourthPowersAndE6.lean` | [Lean ✓] (finite) |
| $\mu^4 + \nu^4 + (\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$ (p. 94) | `fourth_powers_identity` | idem | [Lean ✓] |
| 79 is not a sum of 18 fourth powers | `seventyNine_not_sum_18_fourth_powers` | idem | [Lean ✓] |
| Crank coefficients $\lambda_1,\dots,\lambda_{21}$ as written on p. 58; the line for $n=21$ as inked is **false** | `crank_1`, …, `crank_21`, `crank_21_inked_false` | `Elenchus/LostNotebook/CrankCoefficients.lean` | [Lean ✓] (finite) |
| Coefficients $u_n, v_n$ of the Rogers–Ramanujan product, $n \le 100$; $u_{98}$ and $v_{94}$ differ from the inked values | `rrU_table`, `rrV_table`, `rrU_inked_iff`, `rrV_inked_iff` | `Elenchus/LostNotebook/RRFractionCoefficients.lean` | [Lean ✓] (finite) |
| Fifth-order mock theta relations of p. 19, first 60 coefficients | `p019_05_mod_q60`, `p019_06_mod_q60`, … | `Elenchus/LostNotebook/MockThetaOrder5.lean` | [Lean ✓] (60 terms, not the identity) |
| Page 75 (2), the cases $x = 1,\dots,6$ | `ono75_item2_case_one`, …, `ono75_item2_case_six` | `Elenchus/Candidates/RamanujanOno75.lean` | [Lean ✓] (special cases) |
| Page 73 (8), literal reading: **false** | `ramanujan73_item8_literal_false` | `Elenchus/Candidates/RamanujanOno73.lean` | [Lean ✓] (refutation) |
| Rogers–Ramanujan identities as formal power series over $\mathbb Z$ (sum = limit of finite products) | `rogers_ramanujan_one`, `rogers_ramanujan_two` | `Elenchus/LostNotebook/RogersRamanujan.lean` | [Lean ✓] (formal series; not in `DualScale.lean`) |
| $q$-binomial theorem; Schur–Andrews polynomial identity; finite Jacobi triple product at modulus 5 | `qb_thm`, `L0_eq_Fa`, `L1_eq_Fa`, `jtp_fin` | idem | [Lean ✓] |
| Number of partitions into parts $\equiv\pm1 \pmod 5$ as a sum over $k$ of partitions of $N-k^2$ into parts $\le k$ | `coeff_RR1prod`, `card_mod5_eq_sum_card_le` | idem | [Lean ✓] (not the "differences $\ge 2$" form) |
| Residue tables of $p(n)$, pages 87–89: the 506 legible cells of the transcription | `page87_cells`, `page88_cells`, `page89_cells`, `lostNotebook_partition_residues_card` | `Elenchus/LostNotebook/PartitionResidues.lean` | [Lean ✓] (finite; says nothing about the manuscript itself) |
| $5\mid p(5n+4)$, $7\mid p(7n+5)$, $11\mid p(11n+6)$ for indices up to 250 | `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250` | idem | [Lean ✓] (finite) |
| $5\mid p(5n+4)$ for every $n$, *assuming* Euler's and Jacobi's cube identities | `ramanujan_mod5_of_euler_jacobi` (with `frob5`, `five_dvd_of_pent_tri`) | `Elenchus/LostNotebook/PartitionMod5.lean` | [Lean ✓] (conditional: two hypotheses not proved in Lean) |

To check for yourself, from `dualscale/lean`: `lake build DualScale.Physics.RamanujanBridge`, then `#print axioms` on the chosen theorem. One should read only `propext`, `Classical.choice`, `Quot.sound`.

The three modules `RogersRamanujan`, `PartitionResidues` and `PartitionMod5` (last six rows of the Lean tables of this chapter and of Appendix F) are not imported by `DualScale.lean`: build each with `lake env lean DualScale/Elenchus/LostNotebook/<file>.lean` (one to six minutes).

### Explainer — One thread through the whole book

**The question.** Is there one story here, or eleven? There is one, and it fits on a map.

![The concept map of the book](figures/f21_concept_map.svg)

*Figure 33 — The thread of the book, from Euler to Cardy and mock theta functions, with the chapters concerned. Solid arrows are tagged statements of the book; dashed arrows are interpretations.*

Read the map from the left. Counting objects with a variable $q$ gives the partition numbers (Chapter 4) and, by inversion, the function $\eta$ (Chapter 6). The same $\eta$ carries the number 24 and the exponent $1/24$, which is the zero-point value $\tfrac12\zeta(-1)$ of Chapter 3, where the Bernoulli numbers of Chapter 2 give the values of $\zeta$. Modular invariance of $\eta$ then produces the growth of the number of states, Cardy's formula (Chapter 5), and with it the Hardy–Ramanujan exponent. The Rogers–Ramanujan sums (Chapter 7) and the mock theta functions (Chapter 8) are two further families of $q$-series that meet the same physics. Chapter 9 is the test bench for the whole chain.

**Where each object appears.**

| Object | Chapters | Lean theorems that exist | Physical meaning |
|---|---|---|---|
| $\eta$ | 3.2, 5, 6, 8 | `ramanujan_delta_weight`, `ramanujan_delta_cEff`, `partition_cEff` (arithmetic on the exponents, not modularity) | $1/\eta$: states of one boson; $1/\eta^{24}$: the bosonic string; $q^{1/24}$: zero-point energy |
| $\theta$ | 9, E.8, App. F | `ono75_item7_nearest_integer_literal_false` (coefficients of $1/\theta$); no theorem on modularity of $\theta$ | $\sum q^{n^2}$ is the heat trace on a circle |
| partitions | 4, 5.2, 7, E.4, App. F | `cardy_c1_eq_hardy_ramanujan`, `crank_at_one`, `rrU_table`, `rogers_ramanujan_one`, `ramanujan_mod5_upto250`, `ramanujan_mod5_of_euler_jacobi` (conditional) | states of a boson at level $n$; entropy |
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

---

## Chapter 11 — Projects for students

Ranked from the most accessible to the most ambitious. Each is a genuine open problem *for this repository*. (This book has eleven chapters. That is no accident, and someone knows why.)

1. **Prove the density $3/\pi^2$** (`ono70_item2a_density`). One needs the density $6/\pi^2$ of the squarefree integers and the fact that $\sum_{n \le N}\mu(n) = o(N)$, which is equivalent to the prime number theorem.
2. **Prove Bauer's series** as a limit of partial sums.
3. **Finish $p(5n+4) \equiv 0 \pmod 5$ for every $n$** in Lean: assemble `hEuler` from the two product theorems of Mathlib, and prove Jacobi's cube identity (`hJacobi`), so as to remove the two hypotheses of `ramanujan_mod5_of_euler_jacobi`. The by-hand proof is in Appendix G.3.
4. **Rogers–Ramanujan, the combinatorial form.** Prove in Lean that partitions into parts differing by at least $2$ and partitions into parts $\equiv\pm1 \pmod 5$ are equinumerous, by the gap-encoding bijection (the missing step after `card_mod5_eq_sum_card_le`); then the analytic statement for $|q|<1$.
5. **Formalize the Hardy–Ramanujan upper bound**: $\ln p(n) \le \pi\sqrt{2n/3}$. Elementary proof by Erdős using the generating series.
6. **A true micro-macro bridge.** Define the microscopic entropy $\ln p(n)$ and prove $\ln p(n) \sim \pi\sqrt{2n/3}$: this would be the Cardy formula for $c = 1$, proved and no longer defined.
7. **The value $R(e^{-2\pi})$** in Lean: requires the modular transformation of $\eta$.
8. **Link Dedekind sums to Rademacher's formula**: the multiplier of the exact series for $p(n)$.
9. **Connect these results to the same author's other public Lean libraries**: values of $\zeta$ at the even integers and the Bose integral (physics of quantum fluids), $SL_2(\mathbb Z)$ invariance of charge lattices, arithmetic of eta quotients. A common "Casimir – zero-point – Stefan–Boltzmann" package would be its first fruit.

---

## Epilogue — Eternity and the universe

Ramanujan sought formulas that were true and beautiful; he never claimed to describe the physical world. That his "impossible" sums fix the coefficient of a force measured between two metal plates; that his asymptotics of partitions became the tool with which the states of a black hole are counted; that the functions of his last letter, written by a dying man, are exactly those the theorists needed ninety years later — none of this was foreseeable. The Casimir force is a measurement; the counts of black-hole states are theoretical results inside string theory, which has no experimental confirmation; the mathematics is established.

![The Whirlpool Galaxy, Hubble](../images/img12_whirlpool_m51_hubble.jpg)

*Figure 34 — The Whirlpool Galaxy (M51) photographed by the Hubble Space Telescope: a spiral of the kind whose central black holes are measured. Credit: NASA, ESA, S. Beckwith (STScI) and the Hubble Heritage Team (STScI/AURA), public domain, via Wikimedia Commons.*

Six pieces of advice for anyone who would like to follow them:

* **A**sk questions, and love them more than the answers: an answer closes one door, a question opens ten.
* **L**et your intuition speak first; Ramanujan wrote first, and he was almost always right.
* **E**xperiment on examples, compute by hand, get it wrong: the error in the first letter became a theorem.
* **X** is the unknown; never be afraid of not knowing yet.
* **I**magine that nature is written in a language, and learn it one word at a time.
* **S**tay different, then prove it: that is Hardy's part.

"The man who understood eternity and the universe": eternity, because he knew how to give a finite value to what does not end; the universe, because those values turned up in its structure. The finest tribute one can pay him is to continue his work with what he lacked for want of time: proofs. That is what this repository attempts, line by line, and that is why it also says so clearly what remains to be done.

---

## Letter to Alexis — what your father does

Alexis,

You sometimes ask me what I do in front of my screens. Here is the answer, and it fits on one page.

More than a hundred years ago, a young man in India, Ramanujan, filled notebooks with magnificent formulas. He almost never said *why* they were true. He said that a goddess, Namagiri, whispered them to him. An English professor, Hardy, believed him enough to bring him over, and not enough to do without proofs. Between the two of them, they changed mathematics.

I do not find formulas the way Ramanujan did. I do something else: I build tools to **check**. I take a page from one of his letters. I copy it out carefully, sign by sign. I ask a computer to calculate both sides of the "=" sign to fifty digits, to see whether they look alike. Then comes the hardest part: writing the formula in a language called Lean, so precise that no vague sentence gets through, and looking for a proof that the machine accepts. It refuses everything that is not perfectly justified. When it says yes, you can count on it: what is written is proved.

Often, it says no. Sometimes it is I who made a mistake. Sometimes it is the copy of the letter. Once, it was Ramanujan. In this book, you will see written everywhere what is proved, what is not yet proved, and what is false. That is the part of my work I am proudest of: never saying "it is proved" when it is not.

Why am I telling you this? Because you have the two qualities that are needed. You see things differently from other people: keep that, it is Ramanujan's part. And you ask "why?" until there are no answers left: keep that too, it is Hardy's part. Machines know how to check. They do not yet know how to wonder. That is your job.

Your father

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
* **Namagiri**: goddess of Ramanujan's family, worshipped at Namakkal; he attributed his formulas to her. In this book: the name of intuition, the kind that gives the result before the reason.
* **Kernel**: the small program, at the heart of Lean, that checks every step of a proof. It is the only one that has to be trusted.
* **Tactic**: instruction given to Lean to move forward in a proof (`norm_num`, `ring`, `decide`…). See Appendix D.

## Appendix C — References

[AndrewsBerndt], [Baxter1980], [Bekenstein1973], [BringmannOno2006], [Cardy1986], [Casimir1948], [CDH2014], [ConwaySloane1988], [Deligne1974], [DMZ2012], [EOT2011], [GHSS2009], [Hardy1908], [Hardy1940], [HardyApology1940], [HardyRamanujan1918], [Hawking1975], [Kanigel1991], [Lovelace1971], [OnoTrebatLeder2016], [Polchinski1998], [Rademacher1937], [Ramanujan1916], [StromingerVafa1996], [Watson1918], [Zwegers2002], and, cited in Appendix G, [AtkinSwinnertonDyer1954], [AndrewsGarvan1988], [Dyson1944], [Garvan1988] and [Narosa1988] — full entries in `dualscale/refs/bib/dualscale.bib`.

---

## Appendix D — Reading Lean 4 in half an hour

This appendix does not make you a Lean user. It teaches you to *read* the theorems of this repository, and to know what they guarantee.

### D.1 What a proof assistant is

Lean 4 is a language in which one writes mathematical statements and their proofs. A small program, the **kernel**, checks every step. A proof may be written with all the help one wants — automatic tactics, artificial intelligence, intuition: none of that counts. Only the kernel decides. **Mathlib** is the shared library: more than a million lines of mathematics already checked, including the $\zeta$ function, the Bernoulli numbers and the Euler products used here.

The underlying idea fits in one sentence: *a statement is a type, a proof is an object of that type.* To check a proof is to check that an object really has the announced type — a mechanical check.

### D.2 Reading a first theorem

```lean
theorem cannonball_24 : ∑ k ∈ Finset.range 25, k ^ 2 = 70 ^ 2 := by decide
```

| Piece | Reading |
|---|---|
| `theorem cannonball_24` | the result is given a name |
| `:` … `:=` | between the two, the **statement** |
| `∑ k ∈ Finset.range 25, k ^ 2` | $\sum_{k=0}^{24} k^2$ (`range 25` contains $0, 1, \dots, 24$) |
| `by decide` | the **proof**: "compute both sides and compare" |

The statement is what must be read with care: it is the statement that says what is proved. The proof, for its part, does not need to be believed; the kernel has checked it.

### D.3 A proof in two pieces

```lean
theorem taxicab_1729 : (1729 : ℕ) = 1 ^ 3 + 12 ^ 3 ∧ (1729 : ℕ) = 9 ^ 3 + 10 ^ 3 := by
  constructor <;> norm_num
```

The symbol `∧` means "and". `constructor` splits the goal in two; `<;> norm_num` applies to each half the tactic `norm_num`, which knows how to compute with numbers.

### D.4 An equivalence: why $D = 26$

```lean
theorem bosonic_critical_dimension (D : ℂ) :
    -((D - 2) / 2 * riemannZeta (-1 : ℂ)) = 1 ↔ D = 26 := by
  rw [zeta_neg_one]
  constructor
  · intro h; linear_combination 24 * h
  · rintro rfl; norm_num
```

A step-by-step reading, with the human proof alongside:

| Lean | On the blackboard |
|---|---|
| `(D : ℂ)` | "Let $D$ be a complex number." |
| `↔` | "if and only if" |
| `rw [zeta_neg_one]` | $\zeta(-1)$ is replaced by $-1/12$ (a theorem already proved) |
| `constructor` | the two directions are handled separately |
| `intro h; linear_combination 24 * h` | forward direction: multiplying the hypothesis by 24 gives $D - 2 = 24$ |
| `rintro rfl; norm_num` | converse: set $D = 26$ and compute |

What this theorem **does not say**: that the universe has 26 dimensions. It says that the equation has a single solution. The physics lies in the choice of the equation.

### D.5 Hypotheses are parameters

```lean
theorem taxicab_minimal (a b c d : ℕ) (ha : 0 < a) (hab : a ≤ b) (hc : 0 < c) (hcd : c ≤ d)
    (h : a ^ 3 + b ^ 3 = c ^ 3 + d ^ 3) (hlt : a ^ 3 + b ^ 3 < 1729) : a = c ∧ b = d
```

Everything in parentheses before the last `:` is assumed; what follows is concluded. Here: if two ways of writing a number as a sum of two positive cubes give the same number, smaller than 1729, then they are the same way of writing it.

This is also how this repository treats physics. A physical law is never added as an axiom: it appears as an explicit hypothesis. The theorem `schwarzschild_entropy` assumes the area law, written in black and white in its statement. The reader therefore always sees what is taken for granted.

### D.6 A small dictionary of tactics

| Tactic | What it does | Human equivalent |
|---|---|---|
| `norm_num` | computes with explicit numbers | "one checks numerically" |
| `ring` | proves an algebraic identity | "by expanding" |
| `linarith` | concludes from linear inequalities | "by adding the inequalities" |
| `rw [h]` | rewrites using the equality `h` | "by $h$" |
| `simp` | simplifies using known rules | "after simplification" |
| `decide` | runs a finite computation | "by enumeration of cases" |
| `intro`, `constructor` | introduces a hypothesis; splits a goal | "suppose…"; "let us prove both points" |
| `exact` | supplies exactly the proof required | "this is theorem X" |

### D.7 What Lean guarantees, and the pitfalls

For each theorem, the command `#print axioms` lists what it rests on. In this repository, one should read at most `propext`, `Classical.choice`, `Quot.sound`: the three standard axioms of classical logic in Lean. The word `sorry` ("proof to come") is forbidden in a result marked [Lean ✓].

But Lean checks only what has been written for it. Three pitfalls that we actually ran into:

1. **The infinite sum of a non-summable series equals 0.** By convention, `∑'` equals $0$ when the family is not summable — and, for real numbers, "summable" means absolutely convergent. Our first statement of Bauer's series was therefore *false* even though the formula is true (Chapter 9).
2. **$1/0 = 0$ and $2 - 5 = 0$.** In Lean, division by zero equals $0$, and subtraction of natural numbers stops at $0$. These are convenient conventions, but a badly written statement can become true for the wrong reasons.
3. **A theorem can be true and empty.** A former "theorem" of this repository equated two entropies defined by the same formula. Lean accepted it; it said nothing. It was removed (Chapter 5.5).

The machine checks the proof. The question "does the statement really say what we mean?" remains human. It is the part of Hardy that cannot be automated.

### D.8 Trying it yourself

Without installing anything: open `live.lean-lang.org`, write `import Mathlib` and then the theorem `cannonball_24` above. Change 70 to 71 and watch Lean refuse.

With the repository: install `elan`, then, from `dualscale/lean`, run `lake build DualScale.Elenchus.HardyRamanujan`. Then open the file in VS Code with the Lean 4 extension: by placing the cursor inside a proof, one sees at each line what remains to be proved.

---

## Appendix E — Human proofs

Each proof begins with the idea, then gives the proof, then says what Lean has checked. Level: undergraduate mathematics or physics.

### E.1 The taxi: 1729 is the smallest

*Idea.* There are only a few cubes below 1729: those of 1 to 12. It is enough to look at all their sums.

*Proof.* If $a^3 + b^3 < 1729$ with $1 \le a \le b$, then $b \le 11$, because $12^3 + 1 = 1729$. The 66 sums $a^3 + b^3$ with $1 \le a \le b \le 11$ are pairwise distinct (Figure 7: no value is repeated below the line $b = 12$). So no integer smaller than 1729 has two representations. And $1729 = 1^3 + 12^3 = 9^3 + 10^3$ has two. $\blacksquare$

*In Lean.* `taxicab_minimal` follows exactly this plan: bound $b, d < 12$, then finite enumeration by `decide` (`taxicab_small`). It is a proof "by exhaustion of cases", perfectly rigorous, which the machine carries out without tiring.

### E.2 The trace of infinity: $1/\varepsilon^2 - 1/12$

*Idea.* A geometric series can be differentiated term by term.

*Proof.* For $\varepsilon > 0$, $\sum_{n \ge 0} e^{-\varepsilon n} = \dfrac{1}{1 - e^{-\varepsilon}}$. Differentiating with respect to $\varepsilon$ and changing sign:

$$\sum_{n \ge 1} n\, e^{-\varepsilon n} = \frac{e^{-\varepsilon}}{(1 - e^{-\varepsilon})^2} = \frac{1}{4 \sinh^2(\varepsilon/2)}.$$

Now $\dfrac{1}{\sinh^2 x} = \dfrac{1}{x^2} - \dfrac13 + \dfrac{x^2}{15} - \cdots$; with $x = \varepsilon/2$,

$$\sum_{n \ge 1} n\, e^{-\varepsilon n} = \frac{1}{\varepsilon^2} - \frac{1}{12} + \frac{\varepsilon^2}{240} - \cdots \qquad \blacksquare$$

*What this proves.* That the softened sum has constant term $-1/12$. That this constant term is $\zeta(-1)$ is a general **[Theorem]** (Mellin transform): the coefficients of the expansion are $\zeta(-1), \zeta(-3)/2, \dots$

*Another route (Exercise 2.2).* The same differentiation with $r = -e^{-\varepsilon}$ gives the Abel sum $1 - 2 + 3 - \cdots = 1/4$. Since $1 - 2 + 3 - \cdots = (1 - 4)(1 + 2 + 3 + \cdots)$ in the sense of the functions $\eta(s) = (1 - 2^{1-s})\zeta(s)$ at $s = -1$, one recovers $\zeta(-1) = -1/12$.

*In Lean.* `ramanujan67_abel_series_closed_form` proves $\sum (-1)^k (k+1) r^k = 1/(1+r)^2$ for $|r| < 1$, then the limit. The value $\zeta(-1) = -1/12$ comes from Mathlib's formula $\zeta(-k) = (-1)^k B_{k+1}/(k+1)$ and from $B_2 = 1/6$.

### E.3 Why 26

*Proof.* $a = -\dfrac{D-2}{2}\,\zeta(-1) = \dfrac{D-2}{24}$. So $a = 1 \iff D - 2 = 24 \iff D = 26$. For the superstring, $\dfrac{D-2}{2}\left(\dfrac{1}{24} + \dfrac{1}{12}\right) = \dfrac{D-2}{16}$, and $\dfrac{D-2}{16} = \dfrac12 \iff D = 10$. $\blacksquare$

Two lines: all the difficulty lies upstream, in the physics that imposes $a = 1$, and in the meaning given to $\zeta(-1)$.

### E.4 Counting partitions: the bound $\ln p(n) \le \pi\sqrt{2n/3}$

*Idea.* The generating series $P(q) = \sum p(n) q^n = \prod_k (1 - q^k)^{-1}$ contains all the $p(n)$ at once. A single term of a sum of positive terms is smaller than the sum.

*Proof.* For $0 < q < 1$, $p(n)\,q^n \le P(q)$. Let us compute $\ln P(q)$ by expanding $-\ln(1 - x) = \sum_m x^m/m$:

$$\ln P(q) = \sum_{k \ge 1} \sum_{m \ge 1} \frac{q^{km}}{m} = \sum_{m \ge 1} \frac{1}{m} \cdot \frac{q^m}{1 - q^m}.$$

Set $q = e^{-t}$, $t > 0$. Then $\dfrac{q^m}{1 - q^m} = \dfrac{1}{e^{mt} - 1} \le \dfrac{1}{mt}$, because $e^x - 1 \ge x$. So

$$\ln P(e^{-t}) \le \frac{1}{t} \sum_{m \ge 1} \frac{1}{m^2} = \frac{\pi^2}{6t}, \qquad \text{hence} \qquad \ln p(n) \le nt + \frac{\pi^2}{6t} \quad \text{for every } t > 0.$$

The right-hand side is minimal for $t = \pi/\sqrt{6n}$, where the two terms are each equal to $\pi\sqrt{n/6}$. So $\ln p(n) \le 2\pi\sqrt{n/6} = \pi\sqrt{2n/3}$. $\blacksquare$

*What one sees in it.* The Hardy–Ramanujan exponent comes from $\zeta(2) = \pi^2/6$. The optimal choice of $t$ is a "saddle point": it is, in miniature, the circle method, and it is the calculation that physicists call the Cardy formula. Check: $\ln p(100) \approx 19.07 \le 25.65$.

*In Lean.* Not formalized here: it is project 4 of Chapter 11. The asymptotic equivalent $\ln p(n) \sim \pi\sqrt{2n/3}$ requires a lower bound as well.

### E.5 The cannonballs

*Proof.* By induction, $\sum_{k=1}^{n} k^2 = \dfrac{n(n+1)(2n+1)}{6}$: the formula is true for $n = 1$, and $\dfrac{n(n+1)(2n+1)}{6} + (n+1)^2 = \dfrac{(n+1)(n+2)(2n+3)}{6}$. For $n = 24$:

$$\frac{24 \cdot 25 \cdot 49}{6} = 4 \cdot 25 \cdot 49 = (2 \cdot 5 \cdot 7)^2 = 70^2. \qquad \blacksquare$$

*The intuition.* $n(n+1)(2n+1)/6$ has to be a square. For $n = 24$, the three factors $24/6 = 4$, $25$ and $49$ are *each* a square. It is a small miracle, and [Watson1918] proved that, for $n > 1$, the sum is a square for no other $n$.

*In Lean.* `cannonball_24`, by direct computation (`decide`).

### E.6 The sums of page 70

*Statement.* Over the squarefree integers $n$ having an odd number of prime factors, $\sum 1/n^2 = 9/(2\pi^2)$.

*Idea.* The Möbius function $\mu(n)$ equals $-1$ on these integers, $+1$ on the squarefree integers with an even number of factors, $0$ elsewhere. So the indicator function we want is $\tfrac12\left(\mu(n)^2 - \mu(n)\right)$.

*Proof.* By Euler product, for $s > 1$:

$$\sum_n \frac{\mu(n)}{n^s} = \prod_p \left(1 - p^{-s}\right) = \frac{1}{\zeta(s)}, \qquad \sum_n \frac{\mu(n)^2}{n^s} = \prod_p \left(1 + p^{-s}\right) = \prod_p \frac{1 - p^{-2s}}{1 - p^{-s}} = \frac{\zeta(s)}{\zeta(2s)}.$$

So the sum we want equals $\dfrac12\left(\dfrac{\zeta(s)}{\zeta(2s)} - \dfrac{1}{\zeta(s)}\right)$. With $\zeta(2) = \pi^2/6$ and $\zeta(4) = \pi^4/90$: $\dfrac12\left(\dfrac{15}{\pi^2} - \dfrac{6}{\pi^2}\right) = \dfrac{9}{2\pi^2}$. For $s = 4$, with $\zeta(8) = \pi^8/9450$: $\dfrac12\left(\dfrac{105}{\pi^4} - \dfrac{90}{\pi^4}\right) = \dfrac{15}{2\pi^4}$. $\blacksquare$

*In Lean.* `ono70_item2b_sum_sq_proof` and `ono70_item2c_sum_fourth_proof` follow this plan word for word. The extra work, invisible on the blackboard, is to justify every convergence and every infinite product.

### E.7 Temperature of a black hole

*Proof.* Assuming the area law, $S(M) = 4\pi G M^2$. So $dS/dM = 8\pi G M$. Thermodynamics defines temperature by $1/T = dS/dE$, and $E = M$ (with $c = 1$): $T_H = 1/(8\pi G M)$. $\blacksquare$

*In Lean.* `schwarzschild_first_law` is exactly the derivative. The area law and the identification $E = M$ are physics.

### E.8 Where Ramanujan was wrong

*Ramanujan's statement.* The coefficient $c_n$ of $x^n$ in $1/(1 - 2x + 2x^4 - 2x^9 + \cdots)$ would be the nearest integer to

$$F(n) = \frac{1}{4n}\left(\cosh(\pi\sqrt n) - \frac{\sinh(\pi\sqrt n)}{\pi\sqrt n}\right).$$

*Exact computation of the coefficients.* The product of the series and its inverse equals 1, so for $n \ge 1$:

$$c_n = 2c_{n-1} - 2c_{n-4} + 2c_{n-9} - 2c_{n-16} + \cdots, \qquad c_0 = 1.$$

One finds $1, 2, 4, 8, 14, 24, 40, 64, \dots$ and, continuing, $c_{36} = 504\,886$.

*Upper bound for $F(36)$.* Since $\sqrt{36} = 6$, we need $e^{6\pi}$. Let us write $e^{6\pi} = e^{19}/e^{19 - 6\pi}$, with $19 - 6\pi \approx 0.1504$. On the one hand, $e < 2.7182818286$ bounds $e^{19}$ from above. On the other hand, $e^x \ge 1 + x + \cdots + x^6/720$ bounds $e^{19-6\pi}$ from below by $1.16235029$. Hence $e^{6\pi} < 153\,552\,940$. Finally, with $s = 6\pi$,

$$\cosh s - \frac{\sinh s}{s} \le e^{s}\left(\frac12 - \frac{1}{2s}\right) + 1,$$

which gives $F(36) < 504\,885.5$. The nearest integer to $F(36)$ is therefore at most $504\,885$, and not $504\,886$. $\blacksquare$

*Why $n = 36$ and not $n = 20$?* The first failure is at $n = 20$, but one would have to bound $e^{\pi\sqrt{20}}$ on both sides: the perfect square avoids a square root. Choosing the counterexample that is easiest to *prove*, and not the first one, is a habit of formalization.

*What should have been read.* $F(n)$ is the first term of an exact expansion of Rademacher type. Ramanujan had the right first term and believed that it was enough.

*In Lean.* `ono75_item7_nearest_integer_literal_false`. The coefficients are defined by the recurrence and $c_{36}$ is computed by the kernel; the upper bound follows the lines above.

### E.9 Hardy's law

*Proof.* With $p + q = 1$: $p' = p^2 + \tfrac12 (2pq) = p(p + q) = p$. $\blacksquare$

One line. Hardy almost apologized for publishing it. It founded a science.

---

## Appendix F — The manuscripts re-read: what changed, what Lean now checks

*Where this comes from.* After the first version of this book, the photographs of the eight letters to Hardy and all 133 pages of the *Lost Notebook* (Narosa facsimile, [Narosa1988]) were read again, page by page, by two independent AI readers each. Every statement that is a formal power series identity was then tested by exact computation of its first 60 coefficients. The result is in `docs/elenchus/lost_notebook/`: 812 verified rows, 35 mismatches, 667 statements that are not power series identities (tables, asymptotics, prose). **No human has read these transcriptions.** Three levels must stay separate: *reading* (what is written), *truth* (is it correct), *proof* (is it established). Sixty matching coefficients support a reading; they prove nothing.

### F.1 What re-reading changed

- **The letters.** The items that had been marked "illegible" are legible. The earlier errors were ours: a factorial sign read as a digit, a "2" read as a "3". On page 75, item (4), the leading coefficient is $2$, not $3$, so the formula of Ramanujan is correct and the "disagreement" disappeared. Item (2) reads $\theta = \tfrac13 + \tfrac{4}{135(x+k)}$ with $k$ between $\tfrac{8}{45}$ and $\tfrac{2}{21}$; for every integer $x$ from $1$ to $1000$ the computed $k(x)$ lies strictly between them.
- **Four items are legible and false as written.** Page 73, item (7) (a $\sinh$ where a $\cosh$ gives equality to 40 digits), item (8) (right-hand side of the wrong sign), page 70/71 item III (3) (an approximation written as an equality), page 75 item (7) (nearest integer). Nobody should correct them silently: they are recorded as written.
- **The Lost Notebook.** Of the 35 mismatches, 26 are judged slips on the page itself and 9 are readings that stay open. One example: the list on page 61 omits $n = 214$; a published study of these tables records the same omission. Many other slips are not known to have been noted before, which means only that the readers could not open the Andrews–Berndt volumes ([AndrewsBerndt]).

### F.2 What Lean now checks

Each of these is a theorem of this repository. The tag applies to the exact statement, never to what it suggests.

| Result | Lean name | File (`dualscale/lean/DualScale/`) | Status |
|---|---|---|---|
| coefficients $[q^n]\,(1/E_6)$ for $n = 0,\dots,12$, with $[q^{12}]\,(1/E_6) = 524663917940510191509934144603104$ (lost notebook, p. 104) | `e6InvCoeff_table`, `e6InvCoeff_twelve` | `Elenchus/LostNotebook/FourthPowersAndE6.lean` | [Lean ✓] (finite) |
| $\mu^4 + \nu^4 + (\mu+\nu)^4 = 2(\mu^2+\mu\nu+\nu^2)^2$ (p. 94) | `fourth_powers_identity` | idem | [Lean ✓] |
| 79 is not a sum of 18 fourth powers | `seventyNine_not_sum_18_fourth_powers` | idem | [Lean ✓] |
| Crank coefficients $\lambda_1,\dots,\lambda_{21}$ as written on p. 58; the line for $n=21$ as inked is **false** | `crank_1`, …, `crank_21`, `crank_21_inked_false` | `Elenchus/LostNotebook/CrankCoefficients.lean` | [Lean ✓] (finite) |
| Coefficients $u_n, v_n$ of the Rogers–Ramanujan product, $n \le 100$; $u_{98}$ and $v_{94}$ differ from the inked values | `rrU_table`, `rrV_table`, `rrU_inked_iff`, `rrV_inked_iff` | `Elenchus/LostNotebook/RRFractionCoefficients.lean` | [Lean ✓] (finite) |
| Fifth-order mock theta relations of p. 19, first 60 coefficients | `p019_05_mod_q60`, `p019_06_mod_q60`, … | `Elenchus/LostNotebook/MockThetaOrder5.lean` | [Lean ✓] (60 terms, not the identity) |
| Page 75 (2), the cases $x = 1,\dots,6$ | `ono75_item2_case_one`, …, `ono75_item2_case_six` | `Elenchus/Candidates/RamanujanOno75.lean` | [Lean ✓] (special cases) |
| Page 73 (8), literal reading: **false** | `ramanujan73_item8_literal_false` | `Elenchus/Candidates/RamanujanOno73.lean` | [Lean ✓] (refutation) |
| Rogers–Ramanujan identities as formal power series over $\mathbb Z$ (sum = limit of finite products) | `rogers_ramanujan_one`, `rogers_ramanujan_two` | `Elenchus/LostNotebook/RogersRamanujan.lean` | [Lean ✓] (formal series; not in `DualScale.lean`) |
| $q$-binomial theorem; Schur–Andrews polynomial identity; finite Jacobi triple product at modulus 5 | `qb_thm`, `L0_eq_Fa`, `L1_eq_Fa`, `jtp_fin` | idem | [Lean ✓] |
| Number of partitions into parts $\equiv\pm1 \pmod 5$ as a sum over $k$ of partitions of $N-k^2$ into parts $\le k$ | `coeff_RR1prod`, `card_mod5_eq_sum_card_le` | idem | [Lean ✓] (not the "differences $\ge 2$" form) |
| Residue tables of $p(n)$, pages 87–89: the 506 legible cells of the transcription | `page87_cells`, `page88_cells`, `page89_cells`, `lostNotebook_partition_residues_card` | `Elenchus/LostNotebook/PartitionResidues.lean` | [Lean ✓] (finite; says nothing about the manuscript itself) |
| $5\mid p(5n+4)$, $7\mid p(7n+5)$, $11\mid p(11n+6)$ for indices up to 250 | `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250` | idem | [Lean ✓] (finite) |
| $5\mid p(5n+4)$ for every $n$, *assuming* Euler's and Jacobi's cube identities | `ramanujan_mod5_of_euler_jacobi` (with `frob5`, `five_dvd_of_pent_tri`) | `Elenchus/LostNotebook/PartitionMod5.lean` | [Lean ✓] (conditional: two hypotheses not proved in Lean) |

To check: from `dualscale/lean`, `lake env lean DualScale/Elenchus/LostNotebook/<file>.lean`, then `#print axioms` on a theorem. One should read only `propext`, `Classical.choice`, `Quot.sound`. The evaluations by the kernel are long (minutes) for the larger tables.

### F.3 How to read these theorems (a worked example)

*The crank page.* Ramanujan writes the coefficient of $q^n$ in $\prod_{k\ge1} \frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ as a product of small polynomials in $a_k = x^k + x^{-k}$. Lean represents such a symmetric polynomial as a list of integers (the coefficients of $1, a_1, a_2, \dots$), with multiplication following the rule $a_i a_j = a_{i+j} + a_{|i-j|}$. The theorem `crank_k` says: the coefficient computed from the definition equals the product on the page. For $n = 21$ the page leaves out one factor; `crank_21_inked_false` says that the product as inked is *not* the coefficient (constant terms $44$ and $48$). Two cross-checks tie the definition to something independent: at $x = 1$ the coefficients must be the partition numbers $p(n)$ (`crank_at_one`), and they must satisfy the recurrence given by the logarithmic derivative (`crank_logDeriv`).

*What it does not say.* That the infinite product has these coefficients for all $n$; that the page is complete; or anything about the crank as a statistic on partitions.

### F.4 What is not proved

- Any Lost Notebook identity **in full**, as written on its page. Only finite statements (60 coefficients, $n \le 21$, $n \le 100$, residue cells) and special cases are in Lean. The Rogers–Ramanujan identities, which are not specific to the notebook, are now proved in Lean as formal power series (Appendix G.4); the equality of the page's continued fraction with the product whose coefficients are tabulated is not, nor is the analytic form, nor the combinatorial form with differences at least $2$.
- Page 75 item (2) for every $x$; items (3), (4), (6) of the same page are stated as candidates, not proved.
- The congruence $p(5n+4) \equiv 0 \pmod 5$ **for all $n$, unconditionally**. It is Ramanujan's theorem, with a classical proof (given by hand in Appendix G.3). In Lean there are the finite statements up to index $250$ (and the same for $7n+5$ and $11n+6$) and a conditional theorem, `ramanujan_mod5_of_euler_jacobi`, whose two hypotheses (the product form of the partition series, Jacobi's cube identity) are not proved in Lean.
- The residue tables of pages 87 to 89 beyond the 506 legible cells of the transcription; and the faithfulness of the transcription itself, which no human has checked. Lean checks that each listed residue is the true one, not that the manuscript shows it.

### F.5 Why it matters for the book's thread

Chapter 9 said that the letters contain errors next to astonishing truths. The re-reading makes that statement checkable page by page: most identities hold to the last coefficient we can compute; a few do not, and we know exactly where. That is the intuition-and-proof pair of this book, applied to a whole notebook: Namagiri proposes, the arithmetic of the integers judges, and the person decides what it means.

---

## Appendix G — Rogers–Ramanujan and Ramanujan's congruence, proved by hand

Chapter 7 stated the Rogers–Ramanujan identities and Chapter 4 showed the table of $p(n)$. This appendix proves both from scratch. Level: second or third year of university. Everything is done with formal power series, so no analysis is needed beyond what a first course on series gives. Every displayed identity below was also recomputed with exact integers by `parts/appendix_G_checks.py` ("checked to order 40"); such a check is evidence, never a proof. The proofs are in the text.

Tags used: **[Theorem]** (a classical theorem, proved by hand in this appendix), **[Literature]** (a result stated and cited, not proved here), **[Lean ✓]** (as in the rest of the book), **[Computed]** (finite check with exact integers).

### G.1 The two identities

**Notation, fixed once.** For a power series variable $q$ and an integer $n \ge 0$,

$$(a;q)_n = \prod_{k=0}^{n-1} (1 - a q^k), \qquad (a;q)_\infty = \prod_{k \ge 0} (1 - a q^k), \qquad (q)_n := (q;q)_n .$$

Euler's product says that the generating series of the partition numbers is $\sum_{n \ge 0} p(n) q^n = 1/(q)_\infty$: expanding $\prod_k (1 - q^k)^{-1} = \prod_k (1 + q^k + q^{2k} + \cdots)$, choosing $q^{km}$ in the $k$-th factor means "the part $k$ is used $m$ times".

**[Theorem]** (Rogers–Ramanujan). In the ring $\mathbb Z[[q]]$ of formal power series,

$$\sum_{n \ge 0} \frac{q^{n^2}}{(q)_n} = \frac{1}{(q;q^5)_\infty\, (q^4;q^5)_\infty}, \qquad \sum_{n \ge 0} \frac{q^{n^2+n}}{(q)_n} = \frac{1}{(q^2;q^5)_\infty\, (q^3;q^5)_\infty}. \tag{RR}$$

**What this says about integers.** The right-hand sides are generating series of partitions into parts congruent to $\pm 1$ (respectively $\pm 2$) modulo $5$. The left-hand sides count partitions with *differences at least $2$*. Indeed, take a partition with exactly $n$ parts $\lambda_1 < \lambda_2 < \cdots < \lambda_n$ and $\lambda_{k+1} - \lambda_k \ge 2$, $\lambda_1 \ge 1$. Put $\mu_k = \lambda_k - (2k-1)$. Then $\mu_1 \ge 0$ and $\mu_{k+1} - \mu_k = \lambda_{k+1} - \lambda_k - 2 \ge 0$, so $0 \le \mu_1 \le \cdots \le \mu_n$ is a partition with at most $n$ parts, and $|\lambda| = n^2 + |\mu|$ because $1 + 3 + \cdots + (2n-1) = n^2$. The map is reversible, and partitions with at most $n$ parts are counted by $1/(q)_n$ (conjugate: parts of size at most $n$). Hence $q^{n^2}/(q)_n$ counts the partitions with $n$ parts and differences $\ge 2$, and the first sum counts all of them. Requiring in addition that every part is $\ge 2$ shifts $\lambda_k$ to $\lambda_k - 1$ and gives the second sum (the factor $q^{n}$). So (RR) says:

> the number of partitions of $N$ into parts differing by at least $2$ equals the number of partitions of $N$ into parts $\equiv \pm 1 \pmod 5$; and the number of those with all parts $\ge 2$ equals the number of partitions into parts $\equiv \pm 2 \pmod 5$.

**Worked example, $N = 10$.** Differences $\ge 2$: $10$; $9+1$; $8+2$; $7+3$; $6+4$; $6+3+1$ — six partitions. Parts in $\{1,4,6,9\}$: $9+1$; $6+4$; $6+1+1+1+1$; $4+4+1+1$; $4+1^6$; $1^{10}$ — six partitions. The two lists have nothing in common except $9+1$ and $6+4$, yet they have the same length. **[Computed]** The same equality holds for every $N \le 30$ by brute-force enumeration, and for $N = 15$ both numbers are $14$ (Exercise G.5.1).

**A little history.** The identities were first proved by Leonard James Rogers in 1894 in a paper that went almost unnoticed. Srinivasa Ramanujan, in Madras and without access to that paper, had found them by about 1913, from numerical experiments, and stated them without proof in his correspondence with G. H. Hardy; Hardy and his colleagues could not prove them. Percy MacMahon published the combinatorial form (differences $\ge 2$) in his treatise *Combinatory Analysis* around 1916. In 1917 Issai Schur rediscovered and proved them independently, and in the same year Ramanujan found Rogers's old paper; the two corresponded, Rogers simplified his proof, and their results appeared in 1919 (Rogers, then Ramanujan, in the *Proceedings of the Cambridge Philosophical Society*). These dates follow the standard accounts (Andrews' *The Theory of Partitions*; the biography of Rogers at the MacTutor archive); some sources date Rogers's discovery to 1893 and MacMahon's book to 1916 or 1917, and we do not settle that. The bibliography file of this repository has no entry for these classical papers, so we name them in words; for Ramanujan's lost-notebook material see [AndrewsBerndt], for the physical appearance of the identities (the hard hexagon model) see [Baxter1980], and for Ramanujan's own account of his methods see [Hardy1940]. The readings of Ramanujan's manuscripts made in this repository were done by AI agents; nothing in this appendix depends on them.

### G.2 A complete proof of the first identity

**Plan, intuition first.** We will not prove the sum equals the product directly. We prove two simpler facts.

1. The sum $G(x) = \sum_n x^n q^{n^2}/(q)_n$ (with an extra variable $x$ that keeps track of the number of parts) satisfies a *functional equation* that determines it completely. A second, different-looking series $A(x)$, built from $q$-binomial-type terms, satisfies the same equation, hence $A = G$.
2. Setting $x = 1$ in $A$ gives $\frac{1}{(q)_\infty}$ times a *theta series* $\sum_{j \in \mathbb Z} (-1)^j q^{j(5j+1)/2}$, which the Jacobi triple product turns into a product. Dividing by $(q)_\infty$ leaves exactly the right-hand side of (RR).

The proof is Andrews' proof by functional equations, specialised to the smallest case; all the steps are written out.

**Setting.** All identities are in rings of formal power series. $\mathbb Z[[x,q]]$ is the ring of series in two variables. A product $\prod_k (1 - x^a q^{b_k})$ with $b_k \to \infty$ makes sense there, and a series with constant term $1$ (for instance $(x;q)_\infty = (1-x)(xq;q)_\infty$) is invertible. The substitution $\sigma : x \mapsto xq$ is a ring endomorphism. $\mathbb Z[x][[q]] \subset \mathbb Z[[x,q]]$ is the subring of series whose coefficient of each $q^d$ is a polynomial in $x$; on it the evaluation $x = 1$ is a ring homomorphism into $\mathbb Z[[q]]$. A sum $\sum_n u_n$ converges when the order of $u_n$ tends to infinity; this is the only convergence used (coefficientwise stabilisation: each coefficient receives contributions from finitely many $n$).

**Lemma 1 (Euler).** In $\mathbb Z[t][[Q]]$: $\displaystyle\prod_{k \ge 0} (1 + tQ^k) = \sum_{m \ge 0} \frac{Q^{m(m-1)/2}}{(Q)_m}\, t^m$.

*Proof.* Write $F(t) = \prod_{k \ge 0}(1 + tQ^k) = \sum e_m t^m$. Then $F(t) = (1+t)F(tQ)$. Comparing coefficients of $t^m$: $e_m = Q^m e_m + Q^{m-1} e_{m-1}$, i.e. $(1 - Q^m) e_m = Q^{m-1} e_{m-1}$ with $e_0 = 1$. Since $1 - Q^m$ is not a zero divisor, this determines $e_m = Q^{m-1+m-2+\cdots+0}/(Q)_m = Q^{m(m-1)/2}/(Q)_m$. $\blacksquare$

**Lemma 2 (Durfee rectangles).** For every integer $k \ge 0$: $\displaystyle\sum_{n \ge 0} \frac{Q^{n(n+k)}}{(Q)_n (Q)_{n+k}} = \frac{1}{(Q)_\infty}$.

*Proof.* Take any partition $\lambda$ and let $n \ge 0$ be the largest integer such that $\lambda$ has at least $n$ parts and $\lambda_n \ge n + k$ (parts in decreasing order; $n = 0$ always qualifies). Draw the Young diagram: the first $n$ rows each have at least $n+k$ cells, so the diagram contains an $n \times (n+k)$ rectangle, of weight $n(n+k)$. What lies to the right of it is a partition with at most $n$ parts (the $n$ numbers $\lambda_i - (n+k)$), counted by $1/(Q)_n$. What lies below it consists of the parts $\lambda_{n+1} \ge \lambda_{n+2} \ge \cdots$, and by maximality of $n$ we have $\lambda_{n+1} \le n + k$, so it is a partition into parts of size at most $n+k$, counted by $1/(Q)_{n+k}$. Conversely, from $n$ and two such partitions we rebuild $\lambda$, and the rebuilt $\lambda$ has the same $n$ (its $n$-th part is $\ge n+k$ and its $(n+1)$-th is $\le n+k < n+1+k$). So partitions of every integer correspond bijectively to triples, and the sum counts every partition exactly once. $\blacksquare$

**Proposition 3 (Jacobi triple product).** In $\mathbb Z[w, w^{-1}][[Q]]$:

$$(w;Q)_\infty\,(Q/w;Q)_\infty\,(Q;Q)_\infty = \sum_{k \in \mathbb Z} (-1)^k Q^{k(k-1)/2} w^k. \tag{JTP}$$

*Proof.* Lemma 1 with $t = -w$ gives $(w;Q)_\infty = \sum_{m \ge 0} (-1)^m Q^{m(m-1)/2} w^m/(Q)_m$, and with $t = -Q/w$ gives $(Q/w;Q)_\infty = \sum_{n \ge 0} (-1)^n Q^{n(n+1)/2} w^{-n}/(Q)_n$. Multiply; the double sum converges because the $Q$-order of the $(m,n)$ term is at least $m(m-1)/2 + n(n+1)/2$. The coefficient of $w^k$ with $k \ge 0$ comes from the pairs $m = n + k$; the sign is $(-1)^{m+n} = (-1)^k$ and the exponent of $Q$ is $\frac{(n+k)(n+k-1)}{2} + \frac{n(n+1)}{2} = n(n+k) + \frac{k(k-1)}{2}$. So the coefficient is

$$(-1)^k Q^{k(k-1)/2} \sum_{n \ge 0} \frac{Q^{n(n+k)}}{(Q)_{n+k}(Q)_n} = \frac{(-1)^k Q^{k(k-1)/2}}{(Q)_\infty}$$

by Lemma 2. For $k = -l < 0$ take $n = m + l$: the same computation gives $(-1)^l Q^{l(l+1)/2}/(Q)_\infty$, which is $(-1)^k Q^{k(k-1)/2}/(Q)_\infty$ for $k = -l$. Multiplying by $(Q)_\infty$ gives (JTP). $\blacksquare$

*Substitution.* We shall use (JTP) with $Q = q^5$ and $w = q^3$ (and later other values). This is legitimate: every monomial $w^a Q^b$ occurring on either side satisfies $5b + 3a \ge b$, so for each power of $q$ only finitely many monomials contribute. **[Computed]** the four instances used in this appendix were checked to order 40.

**Proposition 4 (the functional equation).** Let $G(x) = \sum_{n \ge 0} \frac{x^n q^{n^2}}{(q)_n}$. Then $G(x) = G(xq) + xq\, G(xq^2)$, and $G$ is the only series $\sum a_n(q) x^n$ with $a_0 = 1$ satisfying it.

*Proof.* The coefficient of $x^n$ on the right is $q^n \frac{q^{n^2}}{(q)_n} + q \cdot q^{2(n-1)} \frac{q^{(n-1)^2}}{(q)_{n-1}} = \frac{q^{n^2}}{(q)_n}\,(q^n + 1 - q^n)$. Uniqueness: the equation reads $(1 - q^n) a_n = q^{2n-1} a_{n-1}$ and $1 - q^n$ is not a zero divisor in $\mathbb Z[[q]]$, so $a_n$ is determined by $a_{n-1}$. $\blacksquare$

**Proposition 5 (the second series).** For $n \ge 0$ put

$$P_n = \frac{(-1)^n x^{2n} q^{n(5n+1)/2}}{(q)_n\,(xq^{n+1};q)_\infty}, \qquad A = \sum_{n \ge 0} P_n\,(1 - x^2 q^{4n+2}), \qquad B = \sum_{n \ge 0} P_n\,(q^n - x q^{3n+1}).$$

Then $A = \sigma A + xq\,\sigma^2 A$ and $B = \sigma A$. Consequently $A = G$, and $B = \sigma G$, i.e. $B(x) = G(xq)$.

*Proof.* All sums converge, since $P_n$ has order at least $2n$ in $x$, and they lie in $\mathbb Z[x][[q]]$. To compare them, introduce, for $n \ge 0$ and $i \in \{0,1,2\}$,

$$c_n = \frac{(-1)^n x^{2n} q^{n(5n+1)/2}}{(q)_n\,(xq^n;q)_\infty} = \frac{P_n}{1 - xq^n}, \qquad H_i = \sum_{n \ge 0} c_n \bigl(q^{-in} - x^i q^{in}\bigr).$$

(These live in $\mathbb Z[[x,q]]$: the factor $1/(1-x)$ occurs for $n = 0$. The exponent $n(5n+1)/2 - in$ is $\ge 0$, so there are no negative powers.) Note $H_0 = 0$.

*Step 1: differences.* For $i = 1, 2$ one checks the algebraic identity
$$\bigl(q^{-in} - x^i q^{in}\bigr) - \bigl(q^{-(i-1)n} - x^{i-1} q^{(i-1)n}\bigr) = q^{-in}(1 - q^n) + x^{i-1} q^{(i-1)n} (1 - xq^n).$$
Multiply by $c_n$ and sum. The second part gives $\sum_n x^{i-1} q^{(i-1)n} P_n$. In the first part the term $n = 0$ vanishes; for $n \ge 1$ use $(1-q^n)/(q)_n = 1/(q)_{n-1}$ and write $n = m+1$: the term equals $-x^2 q^{(5-i)m + 3 - i} P_m$ (the exponent comes from $\tfrac{(m+1)(5m+6)}{2} - \tfrac{m(5m+1)}{2} - i(m+1) = 5m + 3 - i(m+1)$). Therefore
$$H_i - H_{i-1} = \sum_{m \ge 0} P_m \bigl(x^{i-1} q^{(i-1)m} - x^2 q^{(5-i)m+3-i}\bigr).$$
For $i = 1$ this is $A$, so $H_1 = A$. For $i = 2$ it is $xB$, so $H_2 - H_1 = xB$.

*Step 2: substitution.* Since $\sigma(c_n) = q^{2n} P_n$ (the factor $(xq^n;q)_\infty$ becomes $(xq^{n+1};q)_\infty$ and $x^{2n}$ gains $q^{2n}$),
$$\sigma H_1 = \sum_n q^{2n} P_n (q^{-n} - xq^{n+1}) = B, \qquad \sigma H_2 = \sum_n q^{2n} P_n (q^{-2n} - x^2 q^{2n+2}) = A.$$

*Step 3: conclusion.* From Step 1, $H_2 = H_1 + xB = A + xB$, and from Step 2, $B = \sigma H_1 = \sigma A$. Apply $\sigma$ to $H_2 = A + xB$ and use $\sigma H_2 = A$: $A = \sigma A + xq\,\sigma B = \sigma A + xq\,\sigma^2 A$. This is the equation of Proposition 4. At $x = 0$ only $P_0 = 1/(xq;q)_\infty$ survives, so $a_0 = 1$. By the uniqueness in Proposition 4, $A = G$, and $B = \sigma A = \sigma G$. $\blacksquare$

*In words:* all the work is the identity of Step 1, which is just "add and subtract", plus a shift of the summation index. **[Computed]** $A = G$ and $B = \sigma G$ were checked as series in $x$ and $q$ up to $x^{10}$ and $q^{40}$, together with the intermediate identities $H_1 = A$, $\sigma H_2 = A$, $H_2 - H_1 = xB$.

**Theorem 6 (first Rogers–Ramanujan identity).** $\displaystyle\sum_{n \ge 0} \frac{q^{n^2}}{(q)_n} = \frac{1}{(q;q^5)_\infty (q^4;q^5)_\infty}$.

*Proof.* Both $A$ and $G$ lie in $\mathbb Z[x][[q]]$ and are equal, so we may evaluate at $x = 1$:
$$\sum_{n} \frac{q^{n^2}}{(q)_n} = \sum_{n \ge 0} \frac{(-1)^n q^{n(5n+1)/2}(1 - q^{4n+2})}{(q)_n\,(q^{n+1};q)_\infty} = \frac{1}{(q)_\infty} \sum_{n \ge 0} (-1)^n q^{n(5n+1)/2}\bigl(1 - q^{4n+2}\bigr),$$
because $(q)_n (q^{n+1};q)_\infty = (q)_\infty$. In the second half of the sum put $j = -(n+1)$: then $j(5j+1)/2 = n(5n+1)/2 + 4n + 2$ and $(-1)^j = -(-1)^n$. So the sum over $n \ge 0$ equals the sum over all $j \in \mathbb Z$:
$$(q)_\infty \sum_{n} \frac{q^{n^2}}{(q)_n} = \sum_{j \in \mathbb Z} (-1)^j q^{j(5j+1)/2}.$$
Now (JTP) with $Q = q^5$, $w = q^3$ (note $5 \cdot j(j-1)/2 + 3j = j(5j+1)/2$) turns the right-hand side into $(q^3;q^5)_\infty (q^2;q^5)_\infty (q^5;q^5)_\infty$. Finally $(q)_\infty = \prod_{r=1}^{5} (q^r;q^5)_\infty$, so
$$\sum_n \frac{q^{n^2}}{(q)_n} = \frac{(q^2;q^5)_\infty (q^3;q^5)_\infty (q^5;q^5)_\infty}{(q;q^5)_\infty (q^2;q^5)_\infty (q^3;q^5)_\infty (q^4;q^5)_\infty (q^5;q^5)_\infty} = \frac{1}{(q;q^5)_\infty (q^4;q^5)_\infty}. \qquad \blacksquare$$

**The second identity, by the same argument.** By Proposition 5, $\sum_n q^{n^2+n}/(q)_n = G(q) = B(1)$ (evaluate $\sigma G$ at $x=1$). Exactly as above,
$$B(1) = \frac{1}{(q)_\infty}\sum_{n \ge 0} (-1)^n q^{n(5n+3)/2}\bigl(1 - q^{2n+1}\bigr) = \frac{1}{(q)_\infty} \sum_{j \in \mathbb Z} (-1)^j q^{j(5j+3)/2}$$
(with $j = -(n+1)$: $j(5j+3)/2 = n(5n+3)/2 + 2n + 1$). Now (JTP) with $Q = q^5$, $w = q^4$ gives the product $(q^4;q^5)_\infty (q;q^5)_\infty (q^5;q^5)_\infty$, and the quotient is $1/((q^2;q^5)_\infty (q^3;q^5)_\infty)$. $\blacksquare$

**[Computed]** Both formulas $(q)_\infty \sum q^{n^2}/(q)_n = \sum_j (-1)^j q^{j(5j+1)/2}$ and $(q)_\infty \sum q^{n^2+n}/(q)_n = \sum_j (-1)^j q^{j(5j+3)/2}$ agree to order 40, as do the two products in (RR). *Remark (not used in the proof above).* The same sums are the limit of an identity between polynomials, $\sum_n q^{n^2}\binom{N-n}{n}_q = \sum_j (-1)^j q^{j(5j+1)/2} \binom{N}{\lfloor (N-5j)/2 \rfloor}_q$ (Schur, Andrews); we checked it for $N \le 12$ only by computation. It is proved in Lean (`L0_eq_Fa`, Section G.4), by a route different from G.2; no proof by hand is given here.

### G.3 Ramanujan's congruence $p(5n+4) \equiv 0 \pmod 5$

**Intuition.** Modulo $5$, the fifth power of $(q)_\infty$ collapses to a series in $q^5$. Write $1/(q)_\infty$ as "$(q)_\infty^4$ over a series in $q^5$", and show that $q\,(q)_\infty^4$ has coefficients divisible by $5$ in every position $5m$. Only two classical series are needed.

**Consequences of (JTP).** **[Theorem]** (Euler's pentagonal number theorem.) With $Q = q^3$, $w = q$ in (JTP): $\sum_{j \in \mathbb Z} (-1)^j q^{j(3j-1)/2} = (q;q^3)_\infty (q^2;q^3)_\infty (q^3;q^3)_\infty = (q)_\infty$. **[Theorem]** (Jacobi's cube.) $(q)_\infty^3 = \sum_{k \ge 0} (-1)^k (2k+1) q^{k(k+1)/2}$. *Proof.* In (JTP) pair the term $j$ with the term $1 - j$ ($j \ge 1$): $(-1)^j Q^{j(j-1)/2} (w^j - w^{1-j})$, so the left side of (JTP) equals $\sum_{j \ge 1} (-1)^j Q^{j(j-1)/2}(w^j - w^{1-j}) = (1-w)(wQ;Q)_\infty (Q/w;Q)_\infty (Q;Q)_\infty$. Since $w^j - w^{1-j} = -(1-w)\,w^{1-j}(1 + w + \cdots + w^{2j-2})$ and $\mathbb Z[w,w^{-1}]$ is an integral domain, we may cancel $1 - w$ coefficientwise in $Q$; then set $w = 1$. The right side becomes $(Q;Q)_\infty^3$ and the left side $\sum_{j \ge 1} (-1)^{j+1} (2j-1) Q^{j(j-1)/2}$; put $j = k+1$. $\blacksquare$ **[Computed]** both were checked to order 150.

**Lemma 7 (the Frobenius step).** $(q)_\infty^5 \equiv (q^5;q^5)_\infty \pmod 5$ in $\mathbb Z[[q]]$.

*Proof.* For a prime $p$, $\binom{p}{r}$ is divisible by $p$ for $0 < r < p$, so $(1 - q^k)^5 \equiv 1 - q^{5k} \pmod 5$ for every $k$; multiply over $k$ (coefficientwise stabilisation again). $\blacksquare$ Moreover, if $f \equiv g \pmod 5$ and both have constant term $1$ then $1/f \equiv 1/g$.

**Theorem 8.** $p(5n+4) \equiv 0 \pmod 5$ for every $n \ge 0$.

*Proof.* We have $\sum_{n} p(n) q^{n+1} = \dfrac{q}{(q)_\infty} = \dfrac{q\,(q)_\infty^4}{(q)_\infty^5} \equiv q\,(q)_\infty^4 \cdot \dfrac{1}{(q^5;q^5)_\infty} \pmod 5$ by Lemma 7. Write $q\,(q)_\infty^4 = \sum_N b_N q^N$. *Claim: $b_N \equiv 0 \pmod 5$ whenever $5 \mid N$.* Admitting the claim: $1/(q^5;q^5)_\infty$ contains only powers of $q^5$, so the coefficient of $q^{5m}$ in the product is $\sum_s b_{5(m-s)}\,p_{5}(s)$ (with integers $p_5(s)$), which is $\equiv 0$. The coefficient of $q^{5m}$ on the left is $p(5m-1)$. So $p(5m-1) \equiv 0 \pmod 5$ for all $m \ge 1$, i.e. $p(5n+4) \equiv 0$.

*Proof of the claim.* By Euler and Jacobi, $q\,(q)_\infty^4 = q\,(q)_\infty \cdot (q)_\infty^3 = \sum_{j \in \mathbb Z}\sum_{k \ge 0} (-1)^{j+k} (2k+1)\, q^{N(j,k)}$ with $N(j,k) = 1 + \frac{j(3j-1)}{2} + \frac{k(k+1)}{2}$. Multiply by $24$ and complete squares:
$$24\,N(j,k) = 24 + 12 j(3j-1) + 12 k(k+1) = 20 + (6j-1)^2 + 3(2k+1)^2.$$
If $5 \mid N(j,k)$ then $u^2 + 3v^2 \equiv 0 \pmod 5$ with $u = 6j-1$, $v = 2k+1$, i.e. $u^2 \equiv 2 v^2$. The squares mod $5$ are $0, 1, 4$ and $2$ is not among them, so $v \not\equiv 0$ would make $2v^2 \in \{2, 3\}$ a non-square, which $u^2$ cannot equal; hence $v \equiv 0$, i.e. $5 \mid 2k+1$. So every term contributing to $b_N$ with $5 \mid N$ has a factor $2k+1$ divisible by $5$, and $b_N \equiv 0$. $\blacksquare$

**[Computed]** The identity $24N = 20 + u^2 + 3v^2$ and the implication "$5 \mid N \Rightarrow 5 \mid v$" were checked for $|j| \le 50$, $k < 60$; the coefficients of $q\,(q)_\infty^4$ at $q^{5m}$, $m \le 30$, are divisible by $5$; the first coefficients of $(q)_\infty^4$ are $1, -4, 2, 8, -5, -4, -10, 8, 9, 0, 14$.

**The same congruence on the real table.** Arrange $n = 0, 1, 2, \dots$ in rows of five and reduce $p(n)$ modulo $5$: the last column ($n \equiv 4$) is entirely $0$, while the other columns are not. The cells of that column:

| $n$ | $4$ | $9$ | $14$ | $19$ | $24$ | $29$ |
|---|---|---|---|---|---|---|
| $p(n)$ | $5$ | $30$ | $135$ | $490$ | $1575$ | $4565$ |
| $p(n)/5$ | $1$ | $6$ | $27$ | $98$ | $315$ | $913$ |

**[Computed]** These values, and $5 \mid p(n)$ for all $n \equiv 4 \pmod 5$ up to $119$, were recomputed with exact integers from the product $1/(q)_\infty$ and from the pentagonal recurrence $p(n) = p(n-1) + p(n-2) - p(n-5) - p(n-7) + \cdots$ (Exercise G.5.3). This finite agreement illustrates the theorem; the theorem is what Theorem 8 proves.

**Other primes and the crank.** **[Literature]** Ramanujan also observed $p(7n+5) \equiv 0 \pmod 7$ (for instance $p(5) = 7$, $p(12) = 77$) and $p(11n+6) \equiv 0 \pmod{11}$ ($p(6) = 11$, $p(17) = 297$); we do not prove them here, except that Exercise G.5.2 asks for the mod $7$ case. In 1944 Freeman Dyson [Dyson1944] defined the *rank* of a partition (largest part minus number of parts) and conjectured that it splits the partitions of $5n+4$ and $7n+5$ into equally large classes modulo $5$ and $7$; this was proved by Atkin and Swinnerton-Dyer [AtkinSwinnertonDyer1954]. The rank does not work modulo $11$, and Dyson asked for another statistic, the *crank*, found by Andrews and Garvan [AndrewsGarvan1988] (after the vector crank of [Garvan1988]): if a partition has no part equal to $1$ it is its largest part; otherwise it is $\mu - \omega$, where $\omega$ is the number of $1$'s and $\mu$ the number of parts larger than $\omega$. It splits the partitions of $5n+4$, $7n+5$, $11n+6$ into equal classes mod $5$, $7$, $11$. **[Computed]** we only checked this by enumeration on the cells $n = 4, 9, 14$ (mod $5$), $5, 12$ (mod $7$), $6, 17$ (mod $11$); the general theorem is cited, not proved here.

### G.4 What Lean checked, and what is not claimed

**What Lean checked.**

**[Lean ✓]** Both Rogers–Ramanujan identities are proved in Lean 4, with no `sorry`, no added axiom and no `native_decide`, in the file `Elenchus/LostNotebook/RogersRamanujan.lean` (about 1700 lines, Mathlib only). The theorems `rogers_ramanujan_one` and `rogers_ramanujan_two` are statements in the ring $\mathbb Z[[X]]$ of formal power series with its product topology: the family $X^{n^2}\big/\big((1-X)\cdots(1-X^n)\big)$ (resp. $X^{n^2+n}\big/\big((1-X)\cdots(1-X^n)\big)$) has a sum, and that sum is the limit of the finite products $\prod_{k<N}\big((1-X^{5k+1})(1-X^{5k+4})\big)^{-1}$ (resp. with the residues $2$ and $3$). `rogers_ramanujan_one_tsum` and `rogers_ramanujan_two_tsum` say the same with the notation $\sum'$. These are the identities (RR) of G.1, as identities of formal series; the hypotheses are explicit and the statement is not vacuous (the factors $1/(1-X^m)$ are proved to be inverses of $1-X^m$).

**The proof in Lean is not the proof of G.2.** G.2 is Andrews' proof by functional equations. The Lean file follows the other classical route, through a *finite* identity between polynomials, and passes to the limit once, coefficient by coefficient (congruences modulo $X^N$, no analysis). The chain, with the names of the theorems:

1. Gaussian binomial coefficients $\binom nk_b$ with their two Pascal rules, and the $q$-binomial theorem `qb_thm`, $\prod_{m<N}(u+b^m)=\sum_k b^{\binom{N-k}{2}}\binom Nk_b\,u^k$, over any commutative ring.
2. Schur's finite identity in Andrews' form, `L0_eq_Fa` and `L1_eq_Fa`: for every $M$, $\sum_k b^{k^2}\binom{M-k}{k}_b = \sum_{j\in\mathbb Z}(-1)^j b^{j(5j+1)/2}\binom{M}{\lfloor (M-5j)/2\rfloor}_b$, and the companion with $k^2+k$ and $j(5j+3)/2$. Both sides satisfy the same recurrence $X_{M+2}=X_{M+1}+b^{M+1}X_M$ and the same initial values.
3. A finite Jacobi triple product at modulus 5, `jtp_fin`, derived from `qb_thm`; then its limit `Ainf_mul_Binf5`, the series $\sum_j(-1)^jq^{j(5j+1)/2}=P_3P_2P_5$ (and the companion with $5j+3$), where $P_s=\prod_k(1-q^{5k+s})$, and `Pinf1_eq`, $(q;q)_\infty=P_1P_2P_3P_4P_5$.
4. The limit of step 2, giving `Sinf0_eq_RR1prod` and `Sinf1_eq_RR2prod`, and then the two theorems.

So Lean proves, by a different route, a form of the Jacobi triple product (modulus 5 only) and the Schur–Andrews polynomial identity that G.2 only mentions in a remark.

**[Lean ✓]** The counting side. In Mathlib's `Nat.Partition`: `coeff_RR1prod` says that the coefficient of $q^N$ in the product is the number of partitions of $N$ into parts congruent to $1$ or $4$ modulo $5$ (`coeff_RR2prod`: $2$ or $3$); `coeff_qInvPoch` that the coefficient of $q^m$ in $1/(q)_k$ is the number of partitions of $m$ into parts at most $k$; and `card_mod5_eq_sum_card_le` (and `card_mod5_eq_sum_card_le_two`) combine them into
$$\#\{\text{partitions of }N\text{ with parts}\equiv\pm1\bmod5\}=\sum_{k\le N,\ k^2\le N}\#\{\text{partitions of }N-k^2\text{ into parts}\le k\}.$$
This is the sum-over-$k$ form of the left-hand side of (RR); it is *not* the statement with differences at least $2$ (see below).

**[Lean ✓]** Ramanujan's congruence and the residue tables of the lost notebook (files `PartitionResidues.lean` and `PartitionMod5.lean` in the same folder). (a) `partitionCount_eq_card`: a kernel-computable count `partitionCount n` equals `Fintype.card (Nat.Partition n)` for every $n$. (b) `partRow_250`: the table of $p(0),\dots,p(250)$ is evaluated by the kernel. From it, `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250` and `ramanujan_mod11_upto250` state $5\mid p(5n+4)$, $7\mid p(7n+5)$ and $11\mid p(11n+6)$ for every $n$ with the index at most $250$. (c) `page87_cells`, `page88_cells`, `page89_cells` and `page87_extra_cells` state that each legible cell of the transcription of pages 87 to 89 of the notebook (506 cells in all, $n\le160$, moduli $2,3,5,7,11$ and, in an extra block, $13,17,19,23$) is a true residue of $p(n)$; `lostNotebook_partition_residues_card` repeats this with `Fintype.card (Nat.Partition n)`. A few cells that were left out of the lists (for instance $p(34)\bmod5$, `partitionCount_34_mod_5`) are proved to have their true value; nothing is claimed about what the manuscript shows there. (d) For every $n$: `ramanujan_mod5_of_euler_jacobi` states $5\mid p(5n+4)$ *under two hypotheses*, `hEuler` (the partition series times Euler's series is $1$) and `hJacobi` (Euler's series cubed is Jacobi's series $\sum(-1)^m(2m+1)X^{m(m+1)/2}$); the proof in Lean follows G.3, with `frob5` (the Frobenius step of Lemma 7) and `five_dvd_of_pent_tri` (the congruence $u^2\equiv2v^2$ of the claim). Both hypotheses are theorems proved by hand in G.2 and G.3, but they are *not* proved in Lean here.

**What is not claimed.**

- **Rogers–Ramanujan in Lean is a theorem about formal power series.** The classical combinatorial statement (partitions into parts differing by at least $2$ as many as partitions into parts $\equiv\pm1\bmod5$) is *not* proved in Lean: only the equivalent-in-spirit form `card_mod5_eq_sum_card_le` is. The missing step is the gap-encoding bijection of G.1 (parts $a_1>\cdots>a_k$ with gaps $\ge2$ against partitions of $N-k^2$ into parts $\le k$), which needs sorting and multiset bookkeeping. The analytic statement for $|q|<1$ is not proved either.
- **$p(5n+4)\equiv0\pmod5$ for every $n$ is not unconditional in Lean.** Lean has the finite statements up to index $250$ and the conditional theorem `ramanujan_mod5_of_euler_jacobi`. To assemble `hEuler`, the pieces are in Mathlib (the product form of the partition series, `Nat.Partition.hasProd_genFun`, and Euler's pentagonal theorem for $\prod(1-X^k)$) but have not been put together; `hJacobi` (Jacobi's cube identity) is not in Mathlib and not proved here. The congruences modulo $7$ and $11$ for every $n$ are not treated.
- **The residue tables.** The 506 cells are those *legible in an AI transcription* of pages 87 to 89; nobody has checked that the transcription is faithful. Lean checks the numbers $p(n)\bmod m$, not what the manuscript shows. The tallies of page 87 that were legible (twenty, in two blocks) are checked as exact counts, and nothing more of that page.
- **The modules are not in the build.** `RogersRamanujan.lean`, `PartitionResidues.lean` and `PartitionMod5.lean` are not imported by `DualScale.lean`, so continuous integration does not compile them. They were compiled by hand with `lake env lean`, which takes from one to six minutes for each (the first one was recompiled for this edition, without warning).

- The proofs of G.2 and G.3 are human proofs, written and checked by hand and by exact computation; the exact computations are finite checks and prove nothing about the infinite series. What the Lean files cover is stated in the paragraph above and nowhere else; anything not listed there is not formalised.
- No novelty is claimed: Theorem 6 and its proof are classical (Rogers, Ramanujan, Schur, and the functional-equation proof of Andrews); Theorem 8 is Ramanujan's, and the proof is the classical one via the pentagonal and cube identities. Only the presentation is ours.
- The Jacobi triple product proof of Proposition 3 via Euler and Durfee rectangles is a standard argument; the congruences modulo $7$ and $11$ for every $n$, Dyson's rank theorem and the crank theorem are cited or left as exercises, not proved here. The Schur–Andrews polynomial identity has no proof by hand in this appendix: its proof is the Lean one (`L0_eq_Fa`, `L1_eq_Fa`).
- The historical dates follow standard secondary accounts; some of them (1893 versus 1894 for Rogers, 1916 versus 1917 for MacMahon) differ between sources.
- Nothing here says that Ramanujan anticipated anything in physics. That the Rogers–Ramanujan sums appear in the hard hexagon model [Baxter1980] and as characters in conformal field theory is a fact about mathematics that was later found useful there; string theory, mentioned elsewhere in the book, has no experimental confirmation.

### G.5 Exercises

**Exercise G.5.1 (a bijection that is not a bijection).** For $N = 15$, list all partitions into parts differing by at least $2$ and all partitions into parts congruent to $\pm 1$ modulo $5$ (parts $1, 4, 6, 9, 11, 14$), and check that each list has $14$ elements. Then try to find a rule that maps one list to the other; why is it hard to write it as a simple formula?
*Hint.* Sort the first list by number of parts $n$; the number of partitions with $n$ parts is the coefficient of $q^{15-n^2}$ in $1/(q)_n$, so $n \le 3$. The second list can be sorted by the number of parts equal to $1$.

**Exercise G.5.2 (the case of $7$).** (a) Show $(q)_\infty^7 \equiv (q^7;q^7)_\infty \pmod 7$. (b) Show that $\sum_n p(n) q^{n+2} \equiv q^2 (q)_\infty^6 / (q^7;q^7)_\infty \pmod 7$ and that $q^2(q)_\infty^6 = q^2\,((q)_\infty^3)^2$ has the form $\sum \pm (2k+1)(2l+1)\, q^{2 + k(k+1)/2 + l(l+1)/2}$. (c) Show that if $7 \mid 2 + \frac{k(k+1)}{2} + \frac{l(l+1)}{2}$ then $7 \mid (2k+1)$ and $7 \mid (2l+1)$, and conclude $p(7n+5) \equiv 0 \pmod 7$.
*Hint.* Multiply the exponent by $8$: $8\bigl(2 + \tfrac{k(k+1)}{2} + \tfrac{l(l+1)}{2}\bigr) = 14 + (2k+1)^2 + (2l+1)^2$, so you need $a^2 + b^2 \equiv 0 \pmod 7$; and $-1$ is not a square modulo $7$ (squares: $0, 1, 2, 4$). **[Computed]** the coefficients of $q^{7m}$ in $q^2(q)_\infty^6$ are even divisible by $49$ for $m \le 20$; can you see why from your proof?

**Exercise G.5.3 (computing $p(n)$ by hand).** Multiply $(q)_\infty \cdot \sum p(n) q^n = 1$ and use the pentagonal number theorem to prove $p(n) = p(n-1) + p(n-2) - p(n-5) - p(n-7) + p(n-12) + p(n-15) - \cdots$. Compute $p(0), \dots, 14$ by hand, check $p(9) = 30$ and $p(14) = 135$, and verify that these are divisible by $5$. Why does this recurrence not by itself explain the divisibility?
*Hint.* The exponents are $k(3k \mp 1)/2$ with signs $(-1)^{k+1}$. For the last question: the recurrence mixes all residues; the proof of Theorem 8 works on the series modulo $5$ and not on its values one at a time.

---

## Appendix H — Image credits

Photographs placed in this book (the book itself is CC BY-SA 4.0). Each image keeps its own licence; the credit lines under the figures and the table below must travel with the image. All files come from Wikimedia Commons (which hosts the originals or mirrors of ESO, LIGO, NOIRLab and NASA releases), retrieved on 30 November 2026, resized so that the longest side is at most 1600 px and re-encoded as JPEG; the licence was read in the file page of each image. The figures drawn by code (SVG) are made by the scripts `make_figures.py` and `make_figures2.py` of this repository and carry the licence of the book.

### H.1 Table of credits

| Image | Subject | Author or credit | Licence | Source (Wikimedia Commons file page) |
|---|---|---|---|---|
| `img01_ramanujan_1913.jpg` | Portrait of Ramanujan (before 1920) | Photographer unknown (Oberwolfach Photo Collection) | Public domain | https://commons.wikimedia.org/wiki/File:Srinivasa_Ramanujan_-_OPC_-_1.jpg |
| `img03_trinity_great_court.jpg` | Great Court, Trinity College, Cambridge | Cmglee | CC BY-SA 3.0 | https://commons.wikimedia.org/wiki/File:Cmglee_Cambridge_Trinity_College_Great_Court.jpg |
| `img04_wren_library.jpg` | Wren Library, Trinity College (about 1870) | Photographs for William Winfield; uploaded by Kimberlyblaker | Public domain | https://commons.wikimedia.org/wiki/File:Wren_Library,_Trinity_College,_Cambridge_University.jpg |
| `img05_sarangapani_kumbakonam.jpg` | Sarangapani temple gopuram, Kumbakonam | VasuVR | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:TK26-98-KMU-Sarangapani_temple_gopuram_Kumbakonam.jpg |
| `img06_namakkal_anjaneyar.jpg` | Anjaneyar temple, Namakkal | LakshanaRamasamy | CC0 1.0 | https://commons.wikimedia.org/wiki/File:Namakkal_Anjaneyar_temple.jpg |
| `img07_ramanujan_house_kumbakonam.jpg` | Ramanujan's house, Kumbakonam | Adiswini | Public domain (author's release) | https://commons.wikimedia.org/wiki/File:Ramanujanhome.jpg |
| `img08_m87_eht_2019.jpg` | M87*, Event Horizon Telescope (2019) | EHT Collaboration (ESO release eso1907a) | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:Black_hole_-_Messier_87_crop_max_res.jpg |
| `img09_sgra_eht_2022.jpg` | Sgr A*, Event Horizon Telescope (2022) | EHT Collaboration (ESO release eso2208) | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:EHT_Sagittarius_A_black_hole.tif |
| `img10_gw150914_strain.jpg` | GW150914 strain in the two LIGO detectors | Caltech/MIT/LIGO Laboratory | CC0 1.0 | https://commons.wikimedia.org/wiki/File:GW150914_Strain-diagrams.png |
| `img11_planck_cmb.jpg` | Cosmic microwave background, Planck SMICA map | ESA and the Planck Collaboration | CC BY 4.0 | https://commons.wikimedia.org/wiki/File:Cosmic_Microwave_Background_(Planck-CMB-SMICA).jpg |
| `img12_whirlpool_m51_hubble.jpg` | Whirlpool Galaxy (M51), Hubble | NASA, ESA, S. Beckwith (STScI) and the Hubble Heritage Team (STScI/AURA) | Public domain (NASA/ESA release) | https://commons.wikimedia.org/wiki/File:Messier51_sRGB.jpg |

### H.2 Notes on the images

- **Hardy.** No portrait of G. H. Hardy is used: the two candidates found on Wikimedia Commons had unclear licences (one tagged only as public domain in the European Union with no named author, the other with a Getty source), so they were dropped. A documented, dated portrait can be added later.
- **Ramanujan.** The portrait is dated only "before 1920" on its file page; the book does not give a year.
- **Namakkal.** The photograph shows the Anjaneyar temple (the shrine of Hanuman) in Namakkal, not the shrine of Namagiri; it shows worshippers from behind. It stands for the town only.
- **Planck map.** The Commons copy states CC BY 4.0; the Planck maps are sometimes quoted under another licence (CC BY-SA 3.0 IGO), and the licence of the Commons copy is the one used here.
- **Hubble.** The Whirlpool Galaxy image carries an ESA co-credit; the credit line is kept in full.
- **Trinity Great Court.** CC BY-SA 3.0; it is compatible with the book's CC BY-SA 4.0 only as a separately licensed illustration: keep its own licence line.
- **GW150914.** The labels of the original figure are in English in both editions.
- **Manuscript pages (figure with two excerpts, Chapter 9).** The crops come from reproductions of the Lost Notebook (Narosa 1988 edition, page 13) and of the letters volume (page 75), kept in the repository's input folders. They are reproduced with the explicit authorisation of the author of the repository; they are *not* openly licensed and must not be redistributed separately from the book without checking the rights of the original publishers and archives. The annotations are drawn by code; the readings behind them were made by AI agents.

### H.3 Sources of the numbers in the figures

Constants: $G = 6.67430\times10^{-11}$ m$^3$ kg$^{-1}$ s$^{-2}$ (CODATA 2022); $c$, $\hbar$, $k_B$ exact SI values; the CMB temperature $2.7255$ K (Fixsen 2009, COBE-FIRAS re-analysis, $2.72548\pm0.00057$ K; the figure script uses $2.72548$ K; the earlier Fixsen and Mather 2002 value is $2.725\pm0.001$ K, quoted from memory and not re-checked online). Masses of black holes: Sgr A* $4.30\times10^6\,M_\odot$ (GRAVITY collaboration 2022, arXiv:2112.07478); M87* $6.5\times10^9\,M_\odot$ (EHT 2019, arXiv:1906.11243); GW150914 final $62\,M_\odot$ (LIGO and Virgo 2016, arXiv:1602.03840). The masses of Ceres, the Moon, the Earth and the Sun are standard values, not re-checked online here. The entropy of the Sun is an order of magnitude ($10^{57}$ to $10^{58}\,k_B$), the entropy of the CMB photons is computed (about $5\times10^{89}\,k_B$), and the Casimir figure has no experimental points. All other numbers are recomputed by `make_figures2.py`, which asserts them (for instance $p(100)=190569292$, $p(200)=3972999029388$, the bound $|\tau(p)|\le2p^{11/2}$ for the primes up to 5000, and the equality of the two Rogers–Ramanujan counts up to $n=100$). Two caveats on the figures: the asymptotic formula drawn in the mock-theta figure was checked numerically (ratio within $10^{-5}$ at $n=400$) but its exact published form was not found online, so the text calls it "asymptotic formula of the last letter" and does not claim more; and the Sato–Tate law for $\tau$ (Barnet-Lamb, Geraghty, Harris, Taylor 2011) was confirmed at the level of the abstract only.
