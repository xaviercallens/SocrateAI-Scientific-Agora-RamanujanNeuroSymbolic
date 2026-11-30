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
| **[Interpretation]** | A reading or sketch proposed by the author, labelled as such; neither a result nor a proof. |
| **[Established]**, **[Plausible]**, **[Speculation]** | In the interlude on the brain: a result of the scientific literature with its limits; a reason to expect it and no more; an attractive direction resting on analogy. |
| **[Open]** | In the last interlude: a precise question whose answer is not established in this repository. |

References in square brackets, such as [HardyRamanujan1918], point to `dualscale/refs/bib/dualscale.bib`.

One reading rule: **a [Lean ✓] tag applies to the exact mathematical statement, never to the physical interpretation surrounding it.** Lean certifies that $\zeta(-1) = -1/12$; it does not certify that nature regularizes its sums in this way.

**Three ways of reading.** Each idea is presented three times, as Ramanujan, Hardy and the machine would have done:

1. *the intuition* — a diagram, an example, a calculation done by hand;
2. *the human proof* — the one an undergraduate or master's student can write on the blackboard (Appendix E);
3. *the proof in Lean 4* — the one a machine checks step by step (Appendix D, which teaches how to read it).

![From the letter to the theorem](figures/pipeline.svg)

*Figure 2 — The path followed by every formula in this book. Most of the formulas in the letters still stop at the second-to-last box: stated, tested, not yet proved here.*

**A treasure hunt.** After Chapter 11, three interludes change the tone without changing the rules: *The Treasure Hunt of the Lost Notebook* tells what the expedition found, and what it did not find; *How can a human brain see such formulas?* gathers what the sciences of the brain do and do not say about mathematical intuition; the last looks at the corners of the map that are still blank and at what a child can do there. They are interludes, not chapters: the book keeps its eleven chapters, and a reader in a hurry may skip them without losing the thread. They are freer in tone, never in content: every statement carries its tag, the readings of the manuscripts are those of AI agents, and nothing there says that neuroscience explains Ramanujan.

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

**What is established / what is not.** **[Theorem]** the three congruences (Ramanujan) and the crank splitting (Andrews and Garvan 1988). **[Lean ✓]** only finite statements about the crank coefficients (`crank_at_one`, `crank_logDeriv`). Also **[Lean ✓]**, finite: $5\mid p(5n+4)$, $7\mid p(7n+5)$ and $11\mid p(11n+6)$ for every $n$ with the index at most 250 (`ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250`). For every $n$, and without any hypothesis, **[Lean ✓]**: $5\mid p(5n+4)$ and $7\mid p(7n+5)$ (`ramanujan_mod5`, `ramanujan_mod7`, Appendix J), built on Jacobi's cube identity (`jacobi_cube`) and Euler's product (`euler_partSeries_mul`). An older theorem, `ramanujan_mod5_of_euler_jacobi`, assumed these two identities; it is kept as history. Modulo $11$ is **not** proved in Lean for every $n$, only up to index 250. The hand proofs are in Appendices G.3 and J. Computing 1000 values proves nothing about $n = 1001$.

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
| $5\mid p(5n+4)$ and $7\mid p(7n+5)$ for every $n$, no hypothesis | `ramanujan_mod5`, `ramanujan_mod7` (with `jacobi_cube`, `euler_partSeries_mul`) | `Elenchus/Autoresearch/RamanujanCongruences.lean`, `JacobiCube.lean` | [Lean ✓] (Appendix J) |
| $5\mid p(5n+4)$ for every $n$, *assuming* Euler's and Jacobi's cube identities (older, superseded) | `ramanujan_mod5_of_euler_jacobi` (with `frob5`, `five_dvd_of_pent_tri`) | `Elenchus/LostNotebook/PartitionMod5.lean` | [Lean ✓] (conditional; kept as history) |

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
| partitions | 4, 5.2, 7, E.4, App. F | `cardy_c1_eq_hardy_ramanujan`, `crank_at_one`, `rrU_table`, `rogers_ramanujan_one`, `ramanujan_mod5_upto250`, `ramanujan_mod5`, `ramanujan_mod7` (all $n$, App. J) | states of a boson at level $n$; entropy |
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
3. **Modulo $11$ for every $n$** in Lean. The congruences modulo $5$ and $7$ are now proved for every $n$ (Appendix J); modulo $11$ is not: only the finite statement up to index $250$ exists. The by-hand material of Appendix G.3 and J does not extend to $11$.
4. **Rogers–Ramanujan, the combinatorial form.** Prove in Lean that partitions into parts differing by at least $2$ and partitions into parts $\equiv\pm1 \pmod 5$ are equinumerous, by the gap-encoding bijection (the missing step after `card_mod5_eq_sum_card_le`); then the analytic statement for $|q|<1$.
5. **Formalize the Hardy–Ramanujan upper bound**: $\ln p(n) \le \pi\sqrt{2n/3}$. Elementary proof by Erdős using the generating series.
6. **A true micro-macro bridge.** Define the microscopic entropy $\ln p(n)$ and prove $\ln p(n) \sim \pi\sqrt{2n/3}$: this would be the Cardy formula for $c = 1$, proved and no longer defined.
7. **The value $R(e^{-2\pi})$** in Lean: requires the modular transformation of $\eta$.
8. **Link Dedekind sums to Rademacher's formula**: the multiplier of the exact series for $p(n)$.
9. **Connect these results to the same author's other public Lean libraries**: values of $\zeta$ at the even integers and the Bose integral (physics of quantum fluids), $SL_2(\mathbb Z)$ invariance of charge lattices, arithmetic of eta quotients. A common "Casimir – zero-point – Stefan–Boltzmann" package would be its first fruit.

---

## Interlude — The Treasure Hunt of the Lost Notebook

> *A map with no legend, a chest that is sometimes empty, a few coins that turn out to be false: this is how one reads a notebook that a dead man left in a library.*

Every treasure story begins with a map. Ours begins with a pile of loose sheets in a library in Cambridge, and it ends — it does not quite end — with a ledger of 1514 rows, a handful of theorems checked by a machine, and a list of the places where we found nothing. This interlude tells the expedition as it happened: what we carried, what we dug up, what turned out to be gilded lead. It is written like an adventure story, but every claim in it carries a tag, and the tags are the rules of the game (they are explained in the Foreword: **[Lean ✓]**, **[Theorem]**, **[Physics]**, **[Conjecture]**, **[False]**, **[Computed]**).

One warning, before we leave the harbour. The pages were *read* by AI agents, two readers per page, and **no human has read these transcriptions**. Where we say "the page says", we mean "our readers saw". A treasure map copied by a nervous copyist is still a map, but one should not bet one's life on a digit.

> **For Alexis.** A treasure hunter never says "I found it" before digging. And when the chest is open he does not say "it is gold" before biting the coin. This chapter has a rule: we dig, then we bite, and we write down which one we did.

### 1. The map

**The sheets.** In the spring of 1976, the American mathematician George Andrews, visiting Cambridge, found in the Wren Library of Trinity College a bundle of pages in Ramanujan's handwriting, among the papers of G. N. Watson. It had been sent to Cambridge from the papers of Robert Rankin, who had gathered Ramanujan's fragments; the details of how the bundle passed from hand to hand vary slightly between accounts (the Wikipedia article on the notebook and the Springer description of the Andrews–Berndt volumes agree on the essentials; one of them speaks of 138 pages). It is called the *lost notebook*, although it is not a notebook but loose sheets, written in the last year of his life, after his return to India (the standard account, which we did not check against a primary source). Most of what is on them concerns $q$-series and *mock theta functions*. The sheets were published in facsimile by Narosa in 1988 (*The Lost Notebook and Other Unpublished Papers*), and Andrews and Berndt have since devoted a multi-volume commentary to them.

**What we re-read.** We worked from the Narosa facsimile, which in our numbering has **133 pages**, among which letters, loose sheets and a few printed pages (pages 91, 92 and 133 are printed, not handwritten). Alongside them, **eight letter pages** that Ramanujan sent to Hardy. Every page was read by one AI reader, then re-read against the image by a second one, and every statement that could be tested received an exact computation.

*(See Figure 31 above.)*

**The shape of the territory.** The map is a ledger, one row per statement, with a status:

- **verified to $N$**: the two sides, as read, expanded in exact rational arithmetic, agree on their first 60 coefficients;
- **mismatch**: they differ somewhere. Either the reading is wrong or the page is;
- **not checked**: the statement is not a power series identity (a table, a definition, an integral, a scribble) or could not be read well enough.

In figures: **1514 rows — 812 verified, 35 mismatches, 667 not checked.** In 1413 rows the second reader agreed with the first; 68 were corrected, 23 added, 10 disputed. These counts come from the ledger summary generated by our scripts (`LEDGER_SUMMARY`). And the first rule of treasure hunters: *60 matching coefficients support a reading and prove nothing.* Two different series can agree on 60 terms.

*(See Figure 32 above.)*

### 2. The satchel: four tools and four engines

An expedition lives or dies by its equipment. Ours had four tools.

1. **The exact-arithmetic ledger.** Every series is expanded with integers and fractions, never with floating-point numbers. A checked identity is not "numerically close": it is equal, coefficient by coefficient, up to the order tested.
2. **Lean.** Where a statement is finite and precise, we ask a proof assistant to confirm it. The Lean kernel is an incorruptible customs officer: it does not read the ink, it reads the statement we typed, and it agrees or it does not. **[Lean ✓]** always attaches to the exact statement, never to what the statement suggests.
3. **The second reader.** Every mismatch was re-read against the image by a second AI reader, who sometimes corrected the first (68 times) and sometimes disputed it (10 times).
4. **The literature.** Whenever possible, a result was compared with the published source that states it. In the vocabulary of our files: *matched* (we read the formula in the source and compared), *attributed* (we found a source on the very topic but did not compare the formula), *from memory only*.

And the map comes with a legend: *four engines* that explain, on their own, most of the pages (this is the unifying chapter of `MATHEMATICS`).

- **The Jacobi triple product** — a theta series equals a product. It is the engine behind $\varphi$, $\psi$, $f(a,b)$ and the pentagonal number theorem.
- **The quintuple product** — a second product formula, of degree five, which feeds the identities of level 5.
- **Heine's transformation and Bailey pairs** — they exchange a series with a parameter for another series; this is where the families of "two- and three-parameter transformations" of pages 1 to 16 and 30 to 42 are placed (by attribution: no entry was derived from these tools here).
- **Modular transformation — and what fails.** An eta quotient transforms nicely under $\tau\mapsto -1/\tau$. A mock theta function does not: it is almost modular, and the failure is precisely what makes it interesting.

*(See Figure 33 above.)*

### 3. The treasures: ten chests

We opened the chests in the order of the pages. For each: the clue on the page, the key (how we checked it), what was inside, and, when there is one, the trap.

#### Chest 1 — The crank page (page 58)

**The clue.** Page 58 expands the product $\prod_{k\ge1}\frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ up to $q^{21}$. The coefficient of each $q^n$ is a symmetric polynomial in $x$, and Ramanujan writes it as a *product of small factors* in the quantities $a_k = x^k+x^{-k}$. Nobody had yet defined the *crank* of a partition: that came in 1988 (Andrews and Garvan, *Bulletin of the AMS*), after an idea of Dyson in 1944 (*Eureka*). The page contains the generating function of an object that did not exist yet.

**The key.** In Lean, a symmetric polynomial is a list of integers, and the product follows the rule $a_ia_j = a_{i+j}+a_{|i-j|}$.

**Inside.** The theorems `crank_1`, …, `crank_21` say that the coefficient computed from the definition equals the product on the page. Two cross-checks anchor the definition: at $x=1$ the coefficients are the numbers $p(n)$ (`crank_at_one`), and they satisfy the recurrence of the logarithmic derivative (`crank_logDeriv`, for $n\le21$). **[Lean ✓]** (finite statements).

**The trap.** For $n=21$ the page, as inked, is false: `crank_21_inked_false`. On an enlarged crop, the fifth factor is inked $(a_5+a_4+a_2+a_1+1)$, with no $a_3$. With the $a_3$ restored, the identity is exact. A slip of the pen, or a cramped line against the bottom edge of the page? Both are possible; the Lean theorem says only that the line as inked is not the coefficient (the constant terms are 44 and 48). **[False]** for the line as inked.

> **For Alexis.** Imagine that a treasure map has a mistake of one stone: "ten steps from the oak" should have been "eleven". The map is still marvellous. The treasure is still there, one step further. And the machine can say exactly which step was wrong.

*(See Figure 15 above.)*

#### Chest 2 — The tables of page 61: the numbers that were struck out

**The clue.** Page 61 contains nine lists of integers $n$: the values for which the coefficient $\lambda_n$ of the crank series is $0$, $1$, $-1$, … modulo a small polynomial. Ramanujan wrote them without comment. They are rough drafts of nine of the ten tables studied by Berndt, Chan, Chan and Liaw (2005).

**The key.** We computed $\lambda_n$ exactly up to $n=320$ and compared (the published study went to $n=500$). The page's lists carry the conditions modulo $a_2$ and modulo $a_1-1$.

**Inside.** The counts of the lists agree with the published ones (47, 27, 22 and so on), with three exceptions that are the whole interest. First, in the list of the $n$ with $\lambda_n=-1$, **the number 214 is missing** (190 is followed directly by 222), and the published study records the same omission. **[Computed]**

**The gift.** In two of the lists Ramanujan had written numbers, then crossed them out: 115, 123, 139, 155 in one, 17 and 23 in the other. The complete computation shows that **the crossed-out numbers were correct**: they belong in the lists. Ramanujan wrote a true statement, doubted, and struck it out. We do not know why. **[Computed]** (a finding about the ink, not about his mind).

#### Chest 3 — The table of the continued fraction: two wrong cells in two hundred

**The clue.** Page 49 tabulates the coefficients $u_n$ and $v_n$, for $n=1$ to $100$, of the Rogers–Ramanujan continued fraction and of its reciprocal. These are numbers that grow and alternate in sign, and there are two hundred numbers in the table.

**The key.** The coefficients are those of infinite products; in Lean, `rrU_table` and `rrV_table` give all of them for $n\le100$ (the truncation of the product is proved exact).

**Inside.** Every cell is correct except two. The ink has $u_{98}=-59$ where the exact coefficient is $-58$ (a closed loop with a straight descender: not an overwritten digit, our readers say), and $v_{94}=-123$ where the coefficient is $-137$. The theorems `rrU_inked_iff` and `rrV_inked_iff` say that $u_{98}$ and $v_{94}$ are the *only* cells of the table where the inked value differs from the true one. With those two corrected, all 60 coefficients tested agree. **[Lean ✓]** (finite; on the reading of the cells).

**The trap.** A reader who wants to believe that Ramanujan was never wrong would be tempted to "re-read" 59 as 58. Our second reader refused: the ink does not allow it. A reading chosen because it makes the computation agree is not evidence for the glyph.

> **For Alexis.** Two mistakes in two hundred numbers, computed with a pencil and no calculator. If you made two mistakes in two hundred multiplications, your teacher would be amazed.

#### Chest 4 — The two identities that give their name to the fraction

**The clue.** The continued fraction of pages 46 to 50 is built from the two Rogers–Ramanujan functions
$$G(q)=\sum_{n\ge0}\frac{q^{n^2}}{(q;q)_n},\qquad H(q)=\sum_{n\ge0}\frac{q^{n^2+n}}{(q;q)_n}.$$
Their quotient, with the factor $q^{1/5}$, is the continued fraction. The identities $G(q)=1/(q,q^4;q^5)_\infty$ and $H(q)=1/(q^2,q^3;q^5)_\infty$ are the keystone: the entries $B$ and $C$ of page 20 become $f(-q^5)G$ and $f(-q^5)H$.

**The key.** A proof. Appendix G proves the first identity by hand; the repository proves both in Lean.

**Inside.** **[Lean ✓]** `rogers_ramanujan_one` and `rogers_ramanujan_two`, in the ring of formal power series over $\mathbb Z$, with no `sorry`, no added axiom (file `Elenchus/LostNotebook/RogersRamanujan.lean`, about 1700 lines, Mathlib only). The route is the other classical one, through a finite identity between polynomials (the $q$-binomial theorem `qb_thm`, Schur's identity in Andrews's form `L0_eq_Fa`, `L1_eq_Fa`, a finite Jacobi triple product `jtp_fin`), then a limit coefficient by coefficient. The same file counts: the number of partitions of $N$ into parts $\equiv\pm1\pmod5$ equals $\sum_k$ (partitions of $N-k^2$ into parts $\le k$) (`card_mod5_eq_sum_card_le`).

**What the chest does not contain.** The combinatorial form "parts differing by at least 2" is not proved in Lean; neither is the analytic form for $|q|<1$. And the three modules of this edition are not imported by the main file of the library, so the continuous integration does not compile them. They were compiled by hand.

*(See Figure 27 above.)*

#### Chest 5 — The fifth-order mock theta functions (pages 19 to 23)

**The clue.** Page 19 states relations such as
$$\sum_{n\ge0}\frac{q^{n^2}}{(-q;q)_n}=\frac{\sum_{m\in\mathbb Z}(-1)^mq^{5m^2}}{(q,q^4;q^5)_\infty}-2\Phi(q^2),\qquad \Phi(q)=-1+\sum_{n\ge0}\frac{q^{5n^2}}{(q;q^5)_{n+1}(q^4;q^5)_n}.$$
They link a "mock" series to a theta quotient and to a second series $\Phi$ of the same family.

**The key.** Exact expansion to 60 terms (**[Computed]**); comparison with equation (0.1) of Hickerson and Mortenson's 2014 paper, where the same statement appears; and in Lean, equality of the first 60 coefficients (`p019_05_mod_q60`, `p019_06_mod_q60`, `p019_03_mod_q60`, `p019_04_mod_q60`, `p060_03_id_mod_q60`).

**Inside.** The page states what later became known as the *mock theta conjectures*, proved by Hickerson (*Inventiones Mathematicae*, 1988), and by another method by Folsom (2008). The statements were also shown equivalent to one another by Andrews and Garvan (1989). **[Theorem]** (published). In Lean, only the first 60 coefficients: **[Lean ✓]** *(60 terms, not the identity)*.

**The trap.** In this family the symbol $\phi$ names *different functions on different pages*: $\phi_6$ on page 13, $\phi_{10}$ on page 9, $1+\Phi$ on page 18, $\Phi$ on page 20 (the subscripts and the capitals are ours, not the page's). A reader who forgets this proves false theorems with true symbols.

#### Chest 6 — The last letter: order 3, order 7 and the growth law

**The clue.** In the last letter, Ramanujan defines functions such as $f(q)=1+\frac{q}{(1+q)^2}+\frac{q^4}{(1+q)^2(1+q^2)^2}+\cdots$ and states that the coefficient of $q^n$ in $f(q)$ is, up to a smaller exponential,
$$(-1)^{n-1}\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}.$$
He adds relations such as $2\phi(-q)-f(q)=f(q)+4\psi(-q)=$ a theta quotient.

**The key.** Exact expansion of both sides of the relations to 60 terms (`p130-08`, `p130-09`); exact coefficients against the formula (`p130-02`); in Lean, `mock3_f_plus_4psi_neg_eq_eta_16`, `mock3_2phi_neg_minus_f_eq_eta_16`, `mock5_chi0_eq_2F0_sub_phi0_neg_16`, `mock6_phi_psi_rho_sigma_exact_16`, `mock7_F0_F1_F2_exact_16` (first 16 coefficients).

**Inside.** The two sides of the relations agree to 60 terms. The coefficients and the formula: $-18520$ against $-18532.89$ at $n=100$, and $-2660008$ against $-2660175.04$ at $n=200$ **[Computed]**. A sharp exact formula, of Rademacher type, was proved by Bringmann and Ono (*Inventiones*, 2006), after Zwegers (doctoral thesis, Utrecht, 2002) had shown what these functions are: pieces of non-holomorphic modular forms, "completed" by a correction. **[Theorem]** (published).

*(See Figure 28 above.)*

> **For Alexis.** In his last letter Ramanujan said he had found a new kind of function, and he gave examples without a proof of what they were. Nobody could say precisely what they are before the thesis of Zwegers in 2002: a clue can wait more than eighty years for its key.

#### Chest 7 — The coefficients of $1/E_6$ (page 104)

**The clue.** With $E_6=1-504\sum\sigma_5(n)q^n$, Ramanujan studies $\sum p_nq^n=1/E_6$ and, on page 104, tabulates thirteen values, from $p_0=1$, $p_1=504$, $p_2=270648$ up to
$$p_{12}=524663917940510191509934144603104.$$

**The key.** A recurrence, $p_n=504\sum_{k=1}^n\sigma_5(k)p_{n-k}$, and exact evaluation.

**Inside.** **[Lean ✓]** `e6InvCoeff_recurrence`, `e6InvCoeff_table`, `e6InvCoeff_twelve` (finite statements). The thirteen values as read are the exact coefficients; two faint digit groups were read with the computed values in hand, which weakens the evidence about the ink there, not the Lean theorem about the numbers. Below, he adds six terms of a series of exponentials and obtains $p_{12}$ exactly: a numerical test of six terms, not a check of the series. Such series are of the circle-method type of Hardy and Ramanujan (*Proc. London Math. Soc.*, 1918); that the lost-notebook formulas for the coefficients of $1/E_6$ are exact is treated by Berndt, Bialek and Yee (2002), which our files cite but did not open, so we do not assert it here.

#### Chest 8 — The letter on fourth powers: an identity and a number

**The clue.** Pages 93 to 96 propose to replace $1+2x+2x^{16}+2x^{81}+\cdots$ (sums of fourth powers) by a series built on the form $\mu^2+\mu\nu+\nu^2$. The key line is
$$\mu^4+\nu^4+(\mu+\nu)^4=2\bigl(\mu^2+\mu\nu+\nu^2\bigr)^2.$$
Test it at $\mu=\nu=1$: $1+1+16=18=2\cdot9$.

**The key.** The identity is proved in any commutative ring, and a finite search is replaced by an argument.

**Inside.** **[Lean ✓]** `fourth_powers_identity`; and `seventyNine_not_sum_18_fourth_powers`: 79 is not a sum of 18 fourth powers of natural numbers (and `seventyEight_not_sum_le_17_fourth_powers`: 78 is not one of 17). Since $79=4\cdot2^4+15\cdot1^4$ is a sum of 19, this is a small tight corner of Waring's problem. The reduction to the values 0, 1, 2 is proved, not assumed.

**The trap.** The page then states asymptotic terms $T_1,\dots,T_{12}$. The terms $T_2$ to $T_6$ pass a numerical test; $T_{12}$, as read, does not (the page has $(13/48)^{s/2}$ and $\tan^{-1}(2/3)$ where the computation gives $(5/24)^{s/2}$ and $\tan^{-1}(1/3)$). Slip, misreading, or a struck line? Open.

#### Chest 9 — The residue tables (pages 87 to 89) and the congruences

**The clue.** Three pages of a five-column table: $p(n)$ modulo 2, 3, 5, 7, 11, for $n$ up to 200, with tallies. In the columns for 5, 7 and 11, the entries at $n=5k+4$, $7k+5$, $11k+6$ are always 0: Ramanujan's congruences.

**The key.** Every legible cell of the transcription was compared with the exact value of $p(n)$; Lean checks it.

**Inside.** **[Lean ✓]** `page87_cells`, `page88_cells`, `page89_cells`, `lostNotebook_partition_residues_card`: the 506 legible cells are true residues. Also `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250`: the three congruences up to index 250. For all $n$, unconditionally: `ramanujan_mod5` and `ramanujan_mod7` (Appendix J); the older conditional theorem `ramanujan_mod5_of_euler_jacobi` is kept as history. Modulo $11$ remains finite (index at most 250). Hand proofs: Appendix G.3 and J.

**What is not in the chest.** Page 89 has only 27 legible cells out of 250; the column of page 88 was first transcribed with the computed table in view. Lean checks that each listed residue *is* the true one, not that the manuscript *shows* it.

*(See Figure 14 above.)*

#### Chest 10 — The false coins: the letters

**The clue.** The eight letter pages hold identities and asymptotic statements .

**The key.** High-precision numerical evaluation (30 to 50 digits), then, when possible, a statement in Lean.

**Inside.** The items marked "illegible" in the first edition were legible: the errors were ours (a factorial sign read as a digit, a 2 read as a 3). On page 75, item (4), the leading coefficient is $2$, not $3$, so Ramanujan's formula is correct. Item (2) reads $\theta=\tfrac13+\tfrac4{135(x+k)}$ with $k$ between $\tfrac8{45}$ and $\tfrac2{21}$: for each integer $x$ from 1 to 1000 the computed $k(x)$ lies strictly between them, and Lean proves the six first cases (`ono75_item2_case_one` to `ono75_item2_case_six`). **[Lean ✓]** (special cases)

**The false coins.** Four items are legible and false as written: page 73 item (7) (a $\sinh$ where a $\cosh$ gives equality to 40 digits); page 73 item (8) (the right side has the wrong sign: `ramanujan73_item8_literal_false`); page 70/71 item III (3) (an approximation written as an equality); page 75 item (7) (a nearest integer: `ono75_item7_nearest_integer_literal_false`). **[False]** as written, and recorded as written: nobody should correct them silently. That is the whole point of the hunt.

### 4. What the whole map says

When all the clues are laid side by side, a shape appears. That is the work of the unifying chapter: **every family present in the ledger is placed in one framework with one notation**, and the families land under the four engines of section 2 — theta functions and eta quotients; the Rogers–Ramanujan identities and their continued fraction; partial and false theta functions; mock theta functions by order (3, 5, 6, 7, 10); rank and crank; Eisenstein series and the coefficients of $1/E_4$, $1/E_6$; Lambert series; asymptotics and the circle method. A script of 40 coherence tests, each combining statements from at least two pages, gives 40 PASS and 0 FAIL (and 4 negative controls, all rejected). **[Computed]** Those tests also support four of the slips independently ($u_{98}$, $v_{94}$, the $a_3$ of page 58, the denominators of page 53). The word "complete" has exactly one meaning here: every family is placed. It does not mean that anything is proved.

What came next in mathematics (this is **[Theorem]**, published):

- *Mock theta functions.* Zwegers showed, in 2002, that they become real-analytic modular forms of weight $1/2$ after the addition of a non-holomorphic completion; Zagier (2009) named the resulting objects *mock modular forms* (their completions are harmonic Maass forms, a notion due to Bruinier and Funke, quoted from memory); Bringmann and Ono used the theory for exact formulas.
- *Rank and crank.* Dyson asked in 1944 for a statistic that would explain the congruence modulo 11 as the rank explains those modulo 5 and 7; Andrews and Garvan found it in 1988. The tables of pages 58 to 61 concern the generating function of this statistic, written decades earlier. Whether Ramanujan attached a combinatorial meaning to it, the pages do not say. **[Conjecture]**
- *Hardy–Ramanujan–Rademacher.* The series of the lost notebook for the coefficients of $1/E_6$ is of the same family as the exact formula for $p(n)$.

What this means for physics (stated at its true level; this is **[Physics]**, class "mathematics that physicists use", not discoveries about nature):

- **Counting states.** The Cardy formula for the number of states of a two-dimensional conformal field theory has, at central charge $c=1$, exactly the exponent of the Hardy–Ramanujan formula for $p(n)$. In Lean, that is algebra: `cardy_c1_eq_hardy_ramanujan`. **[Lean ✓]** It is a statement about an exponent, not about black holes.
- **Quantum black holes.** In certain string theories with $N=4$ supersymmetry, the indexed degeneracies of quarter-BPS black holes are Fourier coefficients of mock Jacobi forms: this is the result of Dabholkar, Murthy and Zagier (2012). **[Physics]** (derived within string theory, mathematically controlled). **These are not Ramanujan's series**: for prime index, they are built from Hurwitz–Kronecker class numbers. Ramanujan's own functions appear in a closely related family of weight 1, which is not the black-hole count: there, $\mathcal Q_{30}$ and $\mathcal Q_{42}$ are said to be "essentially equal" to the order-5 and order-7 functions of the letter to Hardy. The match with our ledger readings was not computed. **[Interpretation]**
- **Moonshine.** In 2010, Eguchi, Ooguri and Tachikawa observed that the coefficients of the elliptic genus of a K3 surface are dimensions of representations of the Mathieu group $M_{24}$; Gannon proved that they are characters of genuine $M_{24}$-modules (arXiv preprint 2012). This function is not on Ramanujan's pages. In the *umbral* extension, some of his functions (order 3, order 10) are *proposed* to appear for other group elements. **[Conjecture]** (the later existence proof is not in our bibliography).
- **Hard hexagons.** Baxter solved in 1980 a lattice gas using the Rogers–Ramanujan functions; the critical activity is $(11+5\sqrt5)/2$. **[Physics]** (exact solution).

**What we do not say.** That Ramanujan anticipated anything in physics: the pages contain mathematics only; he studied $q$-series for themselves. That astrophysical black holes have had their states counted: they have not. That string theory is experimentally confirmed: it is not. And that the Lean theorems say anything about the physical assumptions that give their equations meaning: they certify arithmetic and algebra.

### 5. The ledger of the expedition

**What we found.**

| | |
|---|---|
| Pages re-read | 133 of 133, and 8 letter pages |
| Ledger rows | 1514: 812 verified to $N$, 35 mismatches, 667 not checked |
| Of the 35 mismatches | 26 judged slips on the page itself, 9 left open |
| Second reader (1514 rows) | 1413 agree, 68 corrected, 23 added, 10 disputed |
| By kind of statement ($q$-series) | 497 verified, 20 mismatches, 102 not checked |
| Sequences compared with the OEIS | 29 matches among 76 lookups |
| Lean | crank to $n=21$; the 200 cells of $u_n,v_n$; $1/E_6$ to $n=12$; $79$ and $78$; 506 residues; Rogers–Ramanujan (formal series); $5\mid p(5n+4)$ and $7\mid p(7n+5)$ for all $n$ (Appendix J) |

**What we did not find.**

- A human reader of our transcriptions: none.
- Any identity of the lost notebook proved in Lean in its full form, as written on its page.
- The congruence modulo 11 for all $n$ in Lean. (Modulo 5 and modulo 7 for all $n$ are now proved in Lean, without hypothesis: Appendix J.)
- The tables of pages 65 to 68, 72, 73, 83, 84 and 86: integers with multiplicities, scribbles. They are probably crank scratch, untested.
- A relation of the seventh order in pages 1 to 88: whether the unfinished series of page 19 was heading toward the seventh-order functions of the letter, as page 20 heads toward the fifth, the pages do not show.
- Any proof that the 667 unchecked rows are right or wrong.
- Anything new. A slip that "is not known to us to have been noted" means only that we could not open the commentaries (most of the Andrews–Berndt volumes were not accessible).

> **For Alexis.** In a treasure hunt, the list "what we did not find" is as important as the list "what we found". It tells the next explorers where to dig. Perhaps you will be one of them.

### 6. Exercises for the explorer

1. **(Page 58, by hand.)** Expand $\prod_{k\ge1}\frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ up to $q^3$ and write each coefficient in the $a_k=x^k+x^{-k}$, using $a_ia_j=a_{i+j}+a_{|i-j|}$. Check that at $x=1$ you find $p(1),p(2),p(3)=1,2,3$.
2. **(The struck numbers.)** By computer, compute $\lambda_n$ for $n\le 320$ and list the $n$ with $\lambda_n\equiv-1\pmod{a_2}$ (take $a_2=x^2+x^{-2}$ and reduce). Find the one that is missing from page 61 between 190 and 222.
3. **(Two cells.)** Compute $u_{98}$ with a program and decide between $-58$ and $-59$. Why can't you "correct" the page by choosing the reading that fits?
4. **(Fourth powers.)** Prove $\mu^4+\nu^4+(\mu+\nu)^4=2(\mu^2+\mu\nu+\nu^2)^2$ by expanding. Then show that 79 needs at least 19 fourth powers *by hand*: why only $0,1,2$ may appear, and how many fours are needed?
5. **(The residue tables.)** Rebuild the first rows of the table of pages 87–89 with the pentagonal recurrence $p(n)=p(n-1)+p(n-2)-p(n-5)-\cdots$ (Exercise G.5.3), and check the zero columns at $5k+4$, $7k+5$, $11k+6$.
6. **(Two faces of the same symbol.)** On pages 9, 13, 18, 20 and 130 the letter $\phi$ names different functions. Write for each page the first four terms of the series named by $\phi$, and show that no two are equal.
7. **(A growth law.)** For $f(q)$ of the last letter, compute the first 50 coefficients and compare $|a_n|$ with $\frac{e^{\pi\sqrt{n/6-1/144}}}{2\sqrt{n-1/24}}$. What is the relative error at $n=50$?
8. **(For the brave, open.)** Page 19 stops in the middle of a series $F(q^{1/7})$. Can you finish it? Does it lead to the seventh-order functions? This is a question about the manuscript, not a known theorem. **[Conjecture]**

> **For Alexis.** A map is not made to be admired. It is made to walk on. Take the exercise that looks easiest and do it with a pencil. If you find a mistake in it, that is how real treasure hunts start.

---

## Interlude — How can a human brain see such formulas?

> *A treasure hunter, before digging, asks a different question from the one a mathematician asks. The mathematician asks: "Is the formula true?" The hunter asks: "Who drew this map, and how did he know where to look?"*

Throughout this book we have followed a trail of formulas that Ramanujan left, some on a slate, some in notebooks, some in letters, some on the loose pages we have called the Lost Notebook. We have checked them, in Lean when we could, in exact numbers when we could not, and we have seen that most are true, a few are false, and a handful are still locked chests. A last question remains, the one a child asks first: *how did he know where to dig?*

This interlude does not answer it. Nobody can. What it does is gather what the sciences of the brain and mind actually say about mathematical intuition in general, say plainly what is solid and what is a guess, and then draw one clearly labelled map, a hypothesis, of how a Ramanujan-like proposal might arise. A map is not the territory. Every statement carries a tag.

### The tags of this interlude

| Tag | Meaning |
|---|---|
| **[Established]** | Reported in a peer-reviewed study or a standard measurement, and checked against the published source for this book. It holds for the people studied, on average, under the conditions of the study. |
| **[Plausible]** | Consistent with several studies, but contested, indirect, or based on small samples. Reasonable to believe, not safe to rely on. |
| **[Speculation]** | A guess that fits the facts and that nobody has tested. Included because treasure hunts need hypotheses, never because it is known. |
| **[Interpretation]** | The author's own synthesis of the above into a story. It is a hypothesis, not a result, and we say what could test it. |

These tags come in addition to the tags of the book ([Lean ✓], [Theorem], [Physics], [Conjecture], [False], [Computed]). Three rules hold for the whole interlude. First, **no neuroscience study ever examined Ramanujan's brain**, and none can: he died in 1920. Second, we make **no medical or psychological diagnosis of anyone, living or dead**. Third, the readings of the manuscripts behind the earlier chapters were made by AI agents, and a finite numerical agreement is evidence, not proof.

---

### 1. The clue in the first chest: what Ramanujan said about himself

Let us start where a hunter starts, with the testimony, and be careful about who is speaking.

**What is documented.** Ramanujan was born in 1887 in southern India. At about fifteen he borrowed from a college library a thick compendium by G. S. Carr, the *Synopsis of Elementary Results in Pure and Applied Mathematics*, published in 1886. Bruce Berndt, who spent decades editing the notebooks, describes it as a book of formulas with very short, sketchy proofs, about 4,865 formulas in some counts (other sources, and Berndt himself, speak of about six thousand theorems, so we take the figure as an order of magnitude), and notes that it contains nothing on functions of a complex variable or on elliptic functions. Ramanujan's later work on elliptic and modular functions is nevertheless profound. [Established, from Berndt's preface to *Ramanujan's Notebooks, Part I* and from standard biographies.] Read that again as a treasure hunter would: his first map was a *list of results*, not a course of proofs. He learned mathematics the way one learns a coastline, by walking along it.

**What he and others reported.** The biographical tradition, with Robert Kanigel's *The Man Who Knew Infinity* (1991) as its main modern source, reports that Ramanujan credited his family goddess Namagiri for his insights; that his mother dreamed of the goddess; and that he described a dream in which a hand wrote elliptic integrals on a red screen, which he wrote down on waking. Paper being expensive, he is thought to have done much of his work on a slate and to have copied only the results into his notebooks. Berndt believed that Ramanujan could prove most of his results but did not record the proofs. [Established that he said such things and that biographers report them; the claim that he could prove most results is Berndt's judgment, not a measurement.] We read these accounts through secondary sources, not from original manuscripts, and we did not have Kanigel's text in front of us for exact wording, so we quote no sentence of it.

**What Hardy reported.** G. H. Hardy, who brought him to Cambridge in 1914, wrote of the first letter that the formulas "defeated me completely; I had never seen anything in the least like them before", and that they "must be true, because, if they were not true, no one would have the imagination to invent them" (as quoted by Kanigel). On his training, Hardy wrote: "The limitations of his knowledge were as startling as its profundity." And Hardy was clear that intuition was not infallibility: in analytic number theory, he said, much of what Ramanujan imagined was wrong. [Established as Hardy's reported judgments; Hardy's later book *Ramanujan: Twelve Lectures* (1940) discusses at length where Ramanujan went astray.]

**What this does and does not tell us.** A man's account of where an idea came from is data about *how it felt*, filtered through his culture and his faith. Ramanujan's devotion was sincere; his own reported attitude was that an equation had no meaning unless it expressed a thought of God. That is a clue about the *experience* of discovery, and humans in many fields describe results arriving whole, unbidden, "from nowhere". But introspection is a poor instrument for finding causes. We do not conclude that the goddess wrote the formulas, nor that she did not; we note only that this is a question science cannot touch. [Established as testimony; any causal reading is outside science.]

So we now put the testimony aside and ask a smaller, answerable question: what does science know about how *any* human brain comes to see a mathematical pattern?

---

### 2. The terrain: what the brain is and what it costs

Figure 34 gives the dimensions of the map-maker.

![The brain's budget](figures/f30_brain_budget.svg)

*Figure 34 — The brain in numbers: share of body weight and of energy use (Raichle and Gusnard, 2002), and the cell counts of Azevedo and colleagues (2009).*

**It is small and costly.** In an average adult, the brain is about 2% of body weight but uses about 20% of the oxygen and calories consumed by the body, a rate that stays remarkably constant whatever one is doing (Raichle and Gusnard, 2002, *PNAS*). [Established.] If a resting body spends about 100 watts, that is about 20 watts, the power of a dim bulb; this last step is our own arithmetic, not a measurement we cite. [Computed, informal.] The point is not the number but the moral: a brain cannot afford to store the world. It must *compress* it.

**It has many parts.** Azevedo and colleagues (2009, *Journal of Comparative Neurology*) counted the cells of adult male brains directly, with a method called the isotropic fractionator, and found on average about 86 billion neurons and about 85 billion non-neuronal cells. The old textbook figure of 100 billion neurons and ten times as many glia had never been counted directly. About 19% of the neurons are in the cerebral cortex, which accounts for about 82% of the brain's mass. [Established; the sample was small, and the study's own conclusion is that the human brain looks like a scaled-up primate brain, not something exceptional in its composition.] So there is no magic cell count to look for.

**What this tells us.** Nothing about Ramanujan, who could have had any brain within the ordinary human range for all we know. It tells us the scale of the problem: tens of billions of neurons, running on a bulb's budget, produce mathematics. Whatever intuition is, it is made of cheap, slow, noisy components that have been taught, by time and practice, to guess very well.

---

### 3. The first key: a number sense we are all born with

Here the science becomes solid.

**Babies and number.** Show a six-month-old infant a stream of arrays of 8 dots, then a new array. If the new one has 16 dots, the baby notices; if it has 12, she does not (Xu and Spelke, 2000, *Cognition*, with size and density controlled). [Established.] The infant is not counting; she is sensing quantity *approximately*, and her sensitivity depends on the **ratio** of the two quantities: 1:2 yes, 2:3 no.

**Weber's law.** The same ratio law governs adults. Psychologists call this the *approximate number system* (ANS), and describe its sharpness by a *Weber fraction* $w$: the smaller $w$, the finer the discrimination. In a model where the internal representation of each quantity is a noisy bell curve, the chance of answering correctly when comparing $n$ and $r\,n$ items is

$$P = 1 - \tfrac12\,\mathrm{erfc}\!\left(\frac{r-1}{\sqrt{2}\,w\,\sqrt{1+r^2}}\right).$$

Halberda and Feigenson (2008, *Developmental Psychology*) estimated $w$ for children aged three to six and for adults and found that acuity improves steadily with age; a later review summarises the change as going from discriminating roughly a 3:4 ratio at age three to roughly a 5:6 ratio at age six. [Established for those samples and that model.] The decimal values of $w$ drawn in Figure 35 (about 0.525 at age three, 0.383 at four, 0.229 at five, 0.179 at six, 0.108 in adults) are **quoted from memory: we could not open the paper's tables in this session and could not confirm them**, so treat the curves as an illustration of the shape of the law, not as data. [Speculation as to the exact decimals; the trend is established.] Figure 35 draws the curves from those numbers. [Computed.]

![The number sense follows a ratio law](figures/f31_number_sense.svg)

*Figure 35 — The number sense follows a ratio law: illustrative curves computed from acuity values $w$ attributed to Halberda and Feigenson (2008) at ages three to six and in adults (decimals quoted from memory, not confirmed; the downward trend with age is established).*

Two further facts. Precision keeps improving into adulthood and peaks around age 30 in a sample of more than 10,000 people online, then declines (Halberda et al., 2012, *PNAS*). And the differences between individuals are large at every age. [Established.]

**Does it matter for mathematics?** In a famous study, Halberda, Mazzocco and Feigenson (2008, *Nature*) found that the acuity of 14-year-olds' number sense correlated with their school mathematics scores from earlier years. [Established as a correlation.] Be careful: later work questioned how strong and how general this link is (a 2011 study by Inglis and colleagues found it in children but not in adults), and a correlation does not say that the number sense *causes* mathematical talent. [Plausible that the two are related; causal direction is open.]

**Where it lives.** The neuroscience of number points to a region around the **intraparietal sulcus**, a fold in the parietal lobe, above and behind the ear. Dehaene, Piazza, Pinel and Cohen (2003, *Cognitive Neuropsychology*) propose three parietal circuits for number: a bilateral intraparietal system for quantity, a left angular-gyrus system tied to verbal number, and a posterior superior parietal system for attention. They argue that the horizontal segment of the intraparietal sulcus is the best candidate for a domain-specific number region, because it responds whenever numbers are manipulated, whatever the notation. [Established as a review of imaging and lesion data; the "three circuits" model is a theory, [Plausible].]

**And the surprise about experts.** If advanced mathematics were built on language, you would expect it to live in the brain's language regions. Amalric and Dehaene (2016, *PNAS*) scanned professional mathematicians and non-mathematician controls of similar academic level while they judged whether statements from analysis, algebra, topology and geometry were true. In the mathematicians, the regions engaged (in a small sample) lay outside the classical language areas, and overlapped with the circuits that respond to numbers and space in everyone; the authors conclude that high-level mathematical expertise and basic number sense share common roots in a non-linguistic circuit. [Established as a finding of that study.] The honest caution, which the authors themselves discuss: the same frontoparietal regions serve many things, such as attention, working memory and effort, so the study does not prove that number sense *produces* advanced mathematics. [Plausible as an interpretation.]

For the hunter, this is the first real key: the sense that lets a baby tell a heap of eight from a heap of sixteen and the sense that lets a mathematician judge a formula are, in a measurable way, neighbours. A formula, to the brain, may not be a sentence. It may be a *shape* that one feels is balanced or lopsided.

---

### 4. The second key: expertise is a library of chunks

A chess master shown a position from a real game for a few seconds can replace most of the pieces; a novice replaces a third. The classical numbers, from Chase and Simon (1973) as summarised by Simon and Chase in *American Scientist*, give novices about 33% (about eight pieces) of a game position of about 25 pieces; the master's figure, which we have seen quoted as about 93%, **could not be confirmed in this session and is quoted from memory**. On boards with pieces placed at random, everyone, master and novice, recalls only about three or four pieces. [Established for the classic study, which had very few players; later work (Gobet and Simon, 1996) found that strong players keep some advantage even on random positions, so the effect is real but less clean than first described. The novice figure and the poor recall on random boards were confirmed through secondary descriptions; none of the figures was checked in the original article.] The explanation, which is the theory of *chunking*, is that experts do not remember more things but bigger things: familiar patterns, estimated at tens of thousands, each recognised at a glance. [Plausible, with a famous number, 50,000 chunks, that is an estimate and not a count.]

![Expertise as chunks, and the limits of practice](figures/f33_expertise_chunks.svg)

*Figure 36 — Left: recall of chess positions by experts and novices (Chase and Simon, from a secondary summary). Right: variance in performance explained by deliberate practice, by domain (Macnamara, Hambrick and Oswald, 2014).*

Does expertise just mean practice? The right-hand panel of Figure 36 is a sobering reply. Macnamara, Hambrick and Oswald (2014, *Psychological Science*) pooled many studies and found that the amount of *deliberate practice* explained about 12% of the variation in performance overall: 26% in games, 21% in music, 18% in sports, but about 4% in education and under 1% in professions. Practice is important, the authors conclude, but not as important as has been argued; starting age, working memory and other factors matter too. [Established as a meta-analysis; the effect sizes are debated, for example in re-analyses of the music studies.]

What follows for us is modest. [Plausible]: a mathematician who has looked at thousands of series, products and fractions has a large library of recognisable shapes, and sees "the same thing again" where a novice sees a thicket of symbols. [Established] that experts in games recall real positions better. [Speculation] that Ramanujan's library was unusually large or unusually organised; we do not know, and talent is not just hours.

---

### 5. The third key: sleeping on it, and the wandering mind

Mathematicians have always told stories of the solution that appears after a walk, or on waking. The laboratory has looked at a tame version of this.

**Sleep and insight.** In the *Nature* paper "Sleep inspires insight" (Wagner, Gais, Haider, Verleger and Born, 2004), volunteers practised a task of number sequences that concealed a shortcut rule. After eight hours of sleep or of wakefulness, they were retested. In the sleep group, 13 of 22 (59.1%) discovered the hidden rule; in each of the two wake groups (nocturnal and daytime) only 5 of 22 (22.7%) did. Sleep gave no benefit if there had been no initial training, and a slowing of reaction times across sleep preceded the insight. [Established as a result of one study with small groups; it needs the replications that the literature has partly given and partly questioned, which we did not review.]

**REM.** Cai, Mednick, Harrison, Kanady and Mednick (2009, *PNAS*) used naps and a test of remote word associations. A nap with REM sleep improved performance on problems whose elements had been primed earlier by almost 40% relative to the morning; quiet rest and non-REM sleep did not. The authors suggest REM helps integrate unassociated information. [Established for that experiment; the sample was small, and the mechanism is a hypothesis, [Speculation].]

![Sleeping on it](figures/f32_insight_timeline.svg)

*Figure 37 — Sleeping on it: the share of participants who found the hidden rule after sleep and after wakefulness (Wagner and colleagues, 2004: 13 of 22 against 5 of 22). A laboratory effect, not a model of research mathematics.*

**The wandering mind.** In 2001 Raichle and colleagues described a "default mode" of brain function: a set of regions more active at rest than during demanding external tasks. Christoff and colleagues (2016, *Nature Reviews Neuroscience*) built a framework treating mind-wandering as one member of a family of spontaneous thoughts, which also includes dreaming and creative thinking, thoughts that arise when automatic and deliberate constraints are weak. [Established that such networks exist and are studied; [Plausible] that spontaneous thought contributes to creative leaps; the exact role of the default network in creativity is not settled.]

These are laboratory tasks with students; none is research mathematics. What they support is only this: the brain keeps working on a problem when we are not working on it, and sleep may help it find a hidden structure. If Ramanujan woke with a formula, this is a *kind* of thing that brains are known to do. It does not tell us *how often, how well, or by what mechanism* in him. [Plausible.]

---

### 6. A theory to hold loosely: the brain as a guessing machine

A broad family of theories, presented in a widely read review by Andy Clark (2013, *Behavioral and Brain Sciences*), says that the brain is a prediction machine: it builds a hierarchy of models that predict the incoming signals, and learns by minimising the *prediction error*. On this view, "intuition" is what a well-trained predictive model feels like from the inside: a prediction that arrives before the proof, because the model is already shaped by thousands of earlier cases. [Plausible as a theory, with open debate about how far it explains and about whether it can be falsified. It is **not** an established fact about mathematicians.]

Why is it tempting for our story? Because it explains something we all know: a good guess comes *first* and is *fast*, and the slow, expensive step is the check. The pipeline of this book, from the letter to the Lean kernel, has exactly that shape: intuition, then numerical test, then statement, then proof.

---

### 7. The prodigies: a word of caution

Some people calculate astonishingly, or can name the weekday of any date, or draw a city from memory. Darold Treffert's overview (2009, *Philosophical Transactions of the Royal Society B*) describes savant syndrome as rare, often linked to autism spectrum conditions or to other developmental or acquired conditions, and the prodigious talents as closely tied to memory (a point we only saw through a secondary citation). Allan Snyder and John Mitchell (1999, *Proceedings of the Royal Society B*) proposed that the machinery for lightning-fast integer arithmetic could be within everyone but not readily accessible. [Established as published reviews and a published hypothesis; the Snyder–Mitchell proposal is [Speculation]; other researchers attribute calendrical and calculating skills mainly to intense practice and special interest.]

We stop here, deliberately. Ramanujan is sometimes compared to these cases in popular writing. There is no evidence that places him in a clinical category, and we offer **no diagnosis, posthumous or otherwise**. His documented abilities include something savants usually do not show: new, deep, original mathematics, including results that took Hardy's generation decades to appreciate. The comparison explains little and risks much.

---

### 8. The map: how might a Ramanujan-like proposal arise? [Interpretation]

Now we draw the map. Everything in the next paragraphs is the author's *synthesis*, a hypothesis assembled from the pieces above and from the biographical record. It is [Interpretation] throughout. Each stage rests on documented elements, tagged separately; the *assembly* is not documented.

**Stage 1. A vast exposure to examples.** He began from Carr's *Synopsis*, a catalogue of results [Established], and biographers describe him as calculating prodigiously (we did not check the passages) [Plausible]. On the cognitive side, patterns are learnt from examples; chunking requires thousands of cases. [Plausible.]

**Stage 2. Compression into patterns.** A brain that has met many partitions, continued fractions and $q$-series may compress them into a few recognisable shapes. This is the chunking story of Section 4 applied to formulas. [Speculation as applied to him.]

**Stage 3. Analogy.** A shape seen in one domain, say a continued fraction, is tried in another, say a $q$-series. The Rogers–Ramanujan identities, the mock theta functions and the partition congruences all live at such meeting points. [Plausible as a general mechanism of mathematical discovery; Speculation about his thinking.]

**Stage 4. Numerical verification by hand.** A candidate is tested to many digits. If it matches, confidence rises; if not, it is dropped or repaired. His reported computational skill makes this stage credible for him. [Plausible.] This is exactly the stage that our repository mechanises, with exact arithmetic, before any Lean statement.

**Stage 5. Conjecture.** The pattern is recorded as a formula. [Established: the notebooks and letters contain formulas with no or little proof.]

**Stage 6. The missing step: proof.** Here, by Hardy's account and by the modern record, the chain breaks in an interesting way. Sometimes the formula is right (the Rogers–Ramanujan identities, which we proved in Lean in an earlier chapter), sometimes it is wrong (Items we mark [False]), sometimes it is right but for reasons he did not give. Intuition produces *candidates*; only proof turns candidates into theorems. [Established as a feature of the record.]

**Where the hypothesis could fail.** It might be wrong that Ramanujan's process had these stages; stages 1 to 5 might be a rationalisation after the fact, as introspective accounts so often are. It might be that his mental imagery or his sense of "beauty" did most of the work, and that is not in the model. It might be that rare genetic or developmental factors played a role that no model of average brains captures. We do not know.

**What experiments could test pieces of it.** Careful: none of these tests the story about *Ramanujan*. They test whether *the pieces are right for living humans and for machines*.

1. *Judgments of plausibility by expert mathematicians.* Show mathematicians true and false identities of similar form, in short timed exposures, and measure whether accuracy exceeds chance, how it depends on experience, and whether it correlates with the speed of the first impression. If experts' fast judgment beats chance on novel identities, "intuition as compressed pattern knowledge" gains support; if not, it loses. [Speculation as a proposal; to our knowledge not done in exactly this form, and we have not searched exhaustively.]
2. *Imaging during formula judgments*, extending Amalric and Dehaene (2016): do number and space regions respond *more* to formulas that are true than to similar false ones? [Speculation.]
3. *Machines as models of conjecture-making.* Two published studies show that machines can generate conjectures that mathematicians then examine. Davies and colleagues (2021, *Nature*) used machine learning to find patterns between mathematical objects and used attribution techniques to suggest conjectures in knot theory and representation theory; a critic, Ernest Davis, argued in an arXiv preprint (2021) that the phrase "guiding intuition" overstates what the network did. [Established as a published work; its significance is debated.] Raayoni and colleagues (2021, *Nature*) built the "Ramanujan Machine", algorithms that search for formulas for fundamental constants, in particular continued fractions, and reported dozens of known formulas and new conjectures, some since proved and some still open. [Established as published work.] These do not show how Ramanujan did it. They show that *parts* of the loop (search for patterns, check numerically, state a conjecture) can be done by algorithms, which is what a hypothesis like ours would predict if the loop is largely a matter of search and compression. [Plausible.]
4. *Lean as a judge.* In this repository, statements of Ramanujan's formulas are tested to many digits and then formalised in Lean 4. This pipeline cannot say how Ramanujan found his formulas, but it measures how many of the *statements we could read and test* survive: a crude quantity that bears on his intuition only loosely, because the sheets are a selection, the readings are by AI agents, many statements cannot be tested, and finite agreement is evidence, not proof. [Computed and Lean ✓ in the chapters concerned.]

---

### 9. What we cannot know

A treasure hunt only works if the map is honest about its blank spaces. We cannot know:

- **What his brain was like.** There is no scan and no way to obtain one. [Unknowable.]
- **Whether he was a statistical outlier of an ordinary kind or of an unusual kind.** Genius is a label, not a measurement.
- **What fraction of his results came by dreams, by calculation, or by slow thought.** Only his own reports remain.
- **Whether any cause can be put on the feeling that a formula "must be true".** Hardy's remark about imagination is a testimony of awe, not a theory.
- **Whether a diagnosis would add anything.** It would not, and it is not ours to make.

What we *can* say is smaller and, we think, beautiful: Ramanujan's gifts were *human* gifts. The ingredients that science can name (a number sense, a library of patterns, an appetite for examples, sleep, spontaneous thought) are shared by every brain. What is exceptional is their *combination and intensity*, in a person who was given a book of formulas, a slate, and a reason to keep going.

---

### 10. Open chests: what remains to be found

Every one of these is a proposal for research, not a result.

- **Study what experts feel when a formula "looks right".** Careful experiments on speed and accuracy of mathematicians' first impressions of identities, controlled for the difficulty of the notation. [Speculation, testable.]
- **Compare notebooks with machine searches.** How many of the formulas in the notebooks could a Ramanujan Machine-style search have found, and which ones lie beyond it? [Speculation, testable using published formulas.]
- **Compression and proof.** Do formulas that Ramanujan found *without* proof turn out to have unusually short formal proofs? A corpus of Lean statements, such as the one this book builds, could answer, with the caveat that the length of a Lean proof depends on the library. [Speculation, testable.]
- **Teach pattern-hunting early.** Since number sense is present in infancy and improves for decades, and since games and music show larger effects of practice than professions do, one can test whether *playful* numerical activity improves approximate number acuity and later symbolic skill. Some trial work exists, and the results are mixed; we did not review it, so we make no claim. [Speculation as a research direction.]

---

> **For Alexis.** Here is a secret that the scientists agree on: babies are born with a number sense. In a famous experiment, babies of six months could tell a heap of eight dots from a heap of sixteen without counting, and you were once one of those babies. Your brain is good, right now, at three things that mathematicians need.
>
> **Curiosity.** Your brain loves surprises: it is built to notice when the world does something it did not expect. A mathematician's job is to feel that tiny shock ("wait, why is that equal to that?") and not to look away.
>
> **Play.** The best way to build a library of patterns is to play with examples: draw the partitions of 6 on paper, try the same game with 7, with 8, and watch the shapes repeat. Nobody asked Ramanujan to love numbers; he borrowed a book and could not stop.
>
> **Pattern-hunting.** Look for the thing that stays the same while other things change. Then do what Hardy did: ask "is it *always* true?" and "how would I convince a very stubborn friend?" The stubborn friend is a computer in this book, and the stubborn friend can also be you.
>
> Sleep helps. Not because sleep is magic, but because a tired brain is a brain that cannot compare and compress. And remember that practice is *not* everything: you are allowed to be different, as the dedication of this book says. Hunt for treasure in your own way. The map will be yours.
>
> A last, honest thing: nobody knows how Ramanujan did it. When the clue is missing from the map, the hunt is not over. It is yours.

---

### Summary of the interlude

| Question | Answer in one line | Tag |
|---|---|---|
| Is there a brain sense of number? | Yes: babies and adults compare quantities by ratio; acuity changes with age. | [Established] |
| Does advanced mathematics use the language regions? | In a 2016 study of professional mathematicians, mostly no; it recruits number and space circuits. | [Established] |
| Do experts see bigger patterns? | In chess, yes (chunking); the exact numbers and the role of practice are debated. | [Established] / [Plausible] |
| Does sleep help insight? | In two laboratory studies, yes, with small samples. | [Established] / [Plausible] |
| Is intuition a predictive model? | A leading theory; not proved for mathematics. | [Plausible] |
| How did Ramanujan do it? | Unknown. The six-stage map is a hypothesis. | [Interpretation] / [Speculation] |
| Was he a "savant" or did he have a condition? | No evidence; we make no diagnosis. | — |

---

## Interlude — Where the next treasures may lie, and how a child can be the compass

Every treasure map ends with a blank corner. In Appendix F we drew what the maps of the lost notebook contain: 133 pages, 812 statements verified to 60 coefficients, 35 mismatches, 667 statements that are not power-series identities. Here we draw the corner that is still blank. The chapter has two halves. The first is for students with a laptop and some stubbornness: a ladder of concrete directions, from the first rung (which an afternoon can climb) to the last (which may take a career). The second is for a young traveller: how an eleven-year-old like Alexis can learn mathematics in a way that Ramanujan would have recognised, and how to steer him without ever steering too hard.

Three tags, new in this chapter, mark the honesty of each direction.

| Tag | Meaning |
|---|---|
| **[Open]** | A precise question whose answer is not established in this repository; it may be known in the literature, and we say when we do not know. |
| **[Plausible]** | There is a reason, stated in the text, to expect a positive result; no more than that. |
| **[Speculation]** | A direction that is attractive but rests on analogy; it may lead nowhere. |

The usual tags ([Lean ✓], [Theorem], [Computed], ...) keep their meaning. Two reminders before we set off. The readings of the manuscripts were made by AI agents, and no human has read them; finite agreement is evidence, not proof. And nothing below says that Ramanujan anticipated physics: string theory, mentioned in places, has no experimental confirmation.

### Half 1 — What can still be found

**The trap that comes with every rung.** A student who computes a coincidence to 1000 digits feels something close to certainty. It is not a proof. Here is the sharpest warning we know, and it comes from the notebook itself: an expression on page 48 (an algebraic expression with square roots, tied to the continued fraction; its layout is ambiguous and the reading adopted is the one that fits) agrees with the exact coefficients for ten terms ($1,-1,2,-6,21,-79,311,-1266,5289,-22553,97760$) and then differs at the eleventh ($97760$ against $97763$) (ledger row `p048-06`). A reading can agree to ten terms and still be wrong. Every direction below ends on the same rule: **agreement raises a conjecture, a proof closes it, and Lean is a proof only for the exact statement it was given.**

#### Rung 1 — The partition corollary with differences at least 2 · [Open] for Lean · difficulty: grad student

*The question.* Prove in Lean that the number of partitions of $N$ into parts differing by at least $2$ equals the number of partitions of $N$ into parts $\equiv\pm1 \pmod 5$.

*Why it is plausible.* It is a classical theorem (Rogers–Ramanujan; Appendix G.1 gives the proof by hand and the example $N=10$, six partitions on each side). What exists in Lean is the formal power-series version, `rogers_ramanujan_one` and `rogers_ramanujan_two`, and the counting identity `card_mod5_eq_sum_card_le`, which counts partitions into parts $\equiv\pm1$ as a sum over $k$ of partitions of $N-k^2$ into parts $\le k$. So the analytic work is done. What is missing is a bijection: a partition $a_1>\dots>a_k$ with gaps $\ge2$ is sent to a partition of $N-k^2$ into at most $k$ parts (parts $\le k$ after conjugation) obtained by subtracting $2(k-i)+1$ from $a_i$. This needs sorting and multiset bookkeeping, not new mathematics.

*Tools.* Lean 4, Mathlib's `Nat.Partition`, the exact counting script of Appendix G.

*Success.* A theorem with no `sorry` and no added axiom, whose statement a skeptical reader can read in one line, followed by `#print axioms` showing only `propext`, `Classical.choice`, `Quot.sound`.

*False alarm.* A proof of a statement that is subtly easier, for example with the wrong bound on $k$, or with "parts $\ge 1$" where the second identity needs "parts $\ge 2$". Test the Lean statement on $N=10$ before trusting it.

#### Rung 2 — $p(5n+4)\equiv 0 \pmod 5$ for every $n$, without hypotheses · [Lean ✓] (done, Appendix J) · difficulty: student to grad

*Status.* **Done** (this edition's appendix): `ramanujan_mod5` proves $5\mid p(5n+4)$ for every $n$ with no hypothesis, using `jacobi_cube` and `euler_partSeries_mul`; see Appendix J. The text below is kept as it was written before the proof.

*The question.* Remove the two hypotheses of `ramanujan_mod5_of_euler_jacobi`: the product form of the generating series, and Jacobi's cube identity $(q)_\infty^3=\sum_{k\ge0}(-1)^k(2k+1)q^{k(k+1)/2}$.

*Why it is plausible.* The deduction is already formal: in $\mathbb Z/5$, $(q)^5_\infty\equiv(q^5;q^5)_\infty$ and the rest is an arithmetic argument about $24N=20+u^2+3v^2$ (Appendix G.3). The book says where the pieces are: the product form lives in Mathlib (`Nat.Partition.hasProd_genFun`), and so does Euler's pentagonal theorem for $\prod(1-X^k)$. They have to be assembled. Jacobi's cube is, to our knowledge, not in Mathlib (we did not search it exhaustively); one route is to derive it from a Jacobi triple product, and the repository already has `jtp_fin` at modulus 5, which is a hint rather than a shortcut.

*Success.* A theorem `p(5n+4) ≡ 0 [MOD 5]` for every `n`, with `#print axioms` clean.

*False alarm.* Proving only the finite statement again at a larger bound. `ramanujan_mod5_upto250` is already a finite statement, and a bigger bound adds nothing mathematically; it only makes the kernel slower. [Computed] checks up to any bound are evidence, never the theorem.

#### Rung 3 — Modulo 7 and modulo 11, for all $n$ · [Open] for Lean (modulo 11 only; modulo 7 done) · difficulty: grad

*Status.* Modulo $7$ is **done** (`ramanujan_mod7`, Appendix J.4). Modulo $11$ is still open in Lean beyond index $250$. The text below is kept as written before the proof.

*The question.* Prove $7\mid p(7n+5)$ and $11\mid p(11n+6)$ for every $n$.

*Why it is plausible.* They are classical theorems; the repository has Lean statements up to index $250$ (`ramanujan_mod7_upto250`, `ramanujan_mod11_upto250`) and by-hand material only for $5$ (Exercise G.5.2 asks for the $7$ case). The modulo $7$ proof is harder than the modulo $5$ one because one needs a combination of Jacobi's cube with a further identity; modulo $11$ is harder still. *We are quoting from memory that classical proofs exist, and which ones; the reader should check them in the literature before depending on them.*

*Tools.* The same machinery as Rung 2; the Lean ledger of $p(n)$ mod $m$ as a test bench.

*Success.* The same.

*False alarm.* Believing that the pattern "$p(\ell n+r)\equiv0$" extends to every prime $\ell$. It does not; for $13$, $17$, $19$ and $23$ no residue $r$ gives $\ell\mid p(\ell n+r)$ for the first forty values of $n$ ([Computed] for this book, exact integers). That is a finite check, so it refutes the guess for those primes and says nothing about primes in general; that $5$, $7$, $11$ are the only primes with a congruence of this simple shape is a theorem we quote from memory. A laptop shows the first part in a minute, which is exactly the point of keeping a laptop open.

#### Rung 4 — The pages not yet read, and the nine open mismatches · [Open] · difficulty: student to research

*The question.* The ledger lists 35 mismatches. `IDENTIFICATIONS.md` judges 26 to be slips on the page and leaves 9 as unsettled readings; among them are `p017-04` (third-order type identities at fractional exponents), `p018-05` and `p018-06` (scratch lines on the fifth-order dissection), `p060-01`, and `p044-14`, a continued fraction that expands as $1-x+x^3-x^6+x^8-x^9-\cdots$ and departs from the triangular-number series at $x^8$. Which are slips of the page, which are misreadings of the ink, and which, if any, are true statements we have not yet written correctly?

Also: of the 667 "not checked" statements, many are prose, tables or asymptotics; some are not. The tables of pages 65 to 68, 72, 73, 83, 84 and 86 are unidentified; the exponential series on pages 97 to 101 and 132 (the number of terms needed to give the nearest integer) are not checked; and `MATHEMATICS.md` records that most of the Andrews–Berndt volumes were not opened, so "attributed" in the notebook ledger means attributed from memory.

*Why it is plausible.* A mismatch has only three explanations: Ramanujan slipped, the transcription is wrong, or the statement is a true one in a form nobody has found. Past experience of the field says the first two dominate. The ledger's own count says the same: 26 of 35.

*Tools.* The ledger (`python3 tools/lost_notebook/validate_ledger.py p017 p018`), a person with access to the published facsimile, and the Andrews–Berndt volumes. A human reader is exactly what the ledger lacks.

*Success.* A mismatch reclassified with a reason, an unread page turned into a checked statement, or a known source cited that already settles the case.

*False alarm.* The classic one, flagged on every row: **a reading chosen because it makes the computation agree is not evidence for that reading.** The ledger lists those (`p009-05` to `-11`, `p013-05`, `p020-14`, ...). A student who "fixes" an exponent until the series matches has measured their own cleverness, not Ramanujan's.

#### Rung 5 — Mock theta functions of order 5 and 7, and mock modularity · [Plausible] · difficulty: grad to research

*The question.* The last letter of 1920 lists mock theta functions of orders 3, 5 and 7; page 19 of the notebook starts an $F(q^{1/7})$ that is left unfinished. Is there a relation at order 7 that plays for $F(q^{1/7})$ the role that page 20 plays for order 5? The ledger holds no seventh-order relation, and `MATHEMATICS.md` records this as a **[Conjecture]** about the manuscript, not a mathematical claim.

*Why it is plausible.* In 2002, Sander Zwegers, in his Utrecht thesis supervised by Don Zagier, showed that Ramanujan's mock theta functions are the holomorphic parts of real-analytic modular forms of weight $1/2$ (confirmed online). In 2010, Kathrin Bringmann and Ken Ono, in the *Annals of Mathematics*, showed that Dyson's rank generating function specialised at roots of unity is the holomorphic part of a weak Maass form (confirmed online). That is a framework in which statements of the notebook's kind can be understood and proved, and an unfinished page is a question the framework can answer.

*Tools.* Exact $q$-series arithmetic (the ledger's `qcheck.py`), the order-5 results of Lean (`p019_05_mod_q60`, ...) as a model, and the literature on Zwegers completions.

*Success.* A seventh-order relation, proved in the literature or by hand, that matches the unfinished expansion; or a precise statement that no such relation of the expected shape exists.

*False alarm.* A coincidence in the first sixty coefficients of two series with a common growth rate. Series with a common growth rate and structured coefficients can agree for a long stretch without being equal. Always compare with a control, as the book did for the crank at modulus $5$ with `neg_ctrl_crank_nonuniform_mod5_p3`.

#### Rung 6 — Mathieu moonshine, quantum black holes, and exact formulas of Rademacher type · [Speculation] for any new result; the surrounding facts are literature · difficulty: research

*The question.* The mock modular forms of Ramanujan are close relatives of two things in modern theory. First, in 2010 Tohru Eguchi, Hirosi Ooguri and Yuji Tachikawa observed that the elliptic genus of a K3 surface decomposes into dimensions of irreducible representations of the Mathieu group $M_{24}$, and they wrote that the reason is a mystery (confirmed online: *Experimental Mathematics* 2011). Second, in 2012 Atish Dabholkar, Sameer Murthy and Don Zagier, in "Quantum black holes, wall crossing and mock modular forms" (arXiv 1208.4074), showed that generating functions of the degeneracies of certain quantum black holes are mock modular, and noted that the family of mock modular forms they study includes many known ones (confirmed at abstract level; the black-hole series themselves are not Ramanujan's, as Section 4 of the first interlude says). Is there, for such functions, an exact formula of Rademacher type, a convergent series for the coefficients, as there is for $p(n)$?

*Why it is speculative.* Because every step beyond "these are relatives" is a research programme, not a lemma. The partition-function story of Chapter 5 is a count of states for a toy case; the Dabholkar–Murthy–Zagier story is a count for specific supersymmetric black holes inside string theory, which is unconfirmed by experiment. **We do not claim that Ramanujan anticipated any of it.** He was counting integers.

*Tools.* Reading, first: the three papers above, Zagier's survey on mock modular forms, Chapter 8 of this book. Computation second.

*Success.* For a student: reproducing a numerical table from the paper and understanding why the coefficients grow as they do (Chapter 8's explainer). For a researcher: whatever the field can use.

*False alarm.* Pretending that a physical word, "entropy", "black hole", in a title gives a mathematical statement a physical meaning. A Lean theorem about $\ln p(n)$ says nothing about nature.

#### Rung 7 — A Ramanujan Machine, with a proof attached · [Plausible] · difficulty: student to grad

*The question.* In 2021 Gal Raayoni and colleagues at the Technion, in *Nature* (vol. 590), described the Ramanujan Machine: algorithms (a meet-in-the-middle search and a gradient-descent search) that generate conjectured continued-fraction formulas for fundamental constants. Some conjectures were later proved, some remain open (confirmed online). What happens if we add a final stage that the original does not have: take a formula the machine proposes, and try to turn it into a Lean statement with an exact proof? For a continued fraction $b_0+\cfrac{a_1}{b_1+\cfrac{a_2}{b_2+\cdots}}$ with polynomial $a_n,b_n$, the convergents $p_n/q_n$ satisfy a linear recurrence, and Lean can check the recurrence and the rate of convergence exactly. The limit's identification with the constant is the hard part.

*Why it is plausible.* The repository already has the kind of statement to imitate: `rr_cf_6_matches_H_over_G_16`, a finite check of the Rogers–Ramanujan continued fraction, and the whole notebook has continued fractions on pages 27, 43 to 49.

*Tools.* The public code of the Ramanujan Machine, `mpmath` for 1000 digits, Lean for the recurrence.

*Success.* A conjecture of the Machine proved or refuted in a form that a Lean kernel accepts.

*False alarm.* A match of 100 digits on a family searched among millions of candidates. With enough candidates, a coincidence at 20 or 30 digits is expected by chance. Raise the bar to 1000 digits, and then, because digits are not proofs, ask for the proof.

#### Rung 8 — A public library · [Plausible] · difficulty: student, team

*The question.* Could the formalised pieces (Rogers–Ramanujan as formal series, the $q$-binomial theorem, the finite Jacobi triple product, the partition tables) become a library that others can import? Right now `RogersRamanujan.lean`, `PartitionResidues.lean` and `PartitionMod5.lean` are compiled by hand and are not in the build of `DualScale.lean` (Appendix G.4). Adding them to continuous integration, documenting each theorem in plain words, and proposing the general lemmas to Mathlib would be a real contribution and mostly engineering.

*Success.* The files in the build, green; a README that a first-year student can follow; a pull request that Mathlib's maintainers accept.

*False alarm.* A library whose theorems are true and whose statements nobody can read. In Appendix D, we asked that every statement be readable in a minute. The same rule applies here.

#### Rung 9 — What a student can do with a laptop this week · [Open] in the best sense · difficulty: student

Here is a short programme, with no prerequisite but patience.

1. **Reproduce the ledger for one page.** `python3 tools/lost_notebook/validate_ledger.py p087` re-checks the page of residues of $p(n)$ (the README says a run over all pages takes about 25 minutes; a single page is much shorter). Read the transcription in `pages/p087.md` next to the check in `checks/p087.py`, and ask: which line would I doubt?
2. **Find a new numerical coincidence.** Take any two $q$-series that you build yourself, with exponents from a family such as triangular numbers or $n^2$, and compare them to 60 coefficients. Write down what you tried, including the failures.
3. **Check it to 1000 digits** if it involves real numbers, or **to 2000 coefficients** if it is a series, with exact integers (Python's `int` is exact; `fractions.Fraction` is exact; `float` is not).
4. **Try to prove it.** Even if you fail, you will learn why the theorem you were hoping to rediscover is known.
5. **Look it up.** The OEIS lookups in `SEQUENCES.md` record what we found when we did this for pages 1 to 88. A coincidence that is already in the literature is not a failure; it is a successful reconstruction of a known result, which is exactly what Ramanujan did when he rediscovered Rogers' identities without having seen Rogers' paper.
6. **Write down the trap.** One sentence: what finite check did I make, and what would the infinite statement need?

*Success* for a student is not a discovery. It is a clean notebook, with the failures in it.

#### A summary ladder

| Rung | Direction | Tag | Level |
|---|---|---|---|
| 1 | Differences $\ge2$ bijection, in Lean | [Open] | grad |
| 2 | $p(5n+4)\equiv0$ mod 5, unconditional, in Lean (done, App. J) | [Lean ✓] | student–grad |
| 3 | Mod 7 (done, App. J) and mod 11, all $n$ | [Open] for 11 | grad |
| 4 | Nine unsettled mismatches, unread pages | [Open] | student–research |
| 5 | Order 5 and 7 mock theta, mock modularity | [Plausible] | grad–research |
| 6 | Moonshine, quantum black holes, exact formulas | [Speculation] | research |
| 7 | Ramanujan Machine plus Lean | [Plausible] | student–grad |
| 8 | A public library | [Plausible] | student, team |
| 9 | Your own notebook | [Open] | student |

### Half 2 — The child as compass

We now turn to the reason this book exists. Alexis is eleven. We would like to say what a good adult can do for a child like him, and we owe the reader a precaution first.

**What this half is, and is not.** It is advice, assembled from published studies and from the biographies, with each study named and each limit stated. It is not a claim about how Ramanujan's mind worked, and nothing in neuroscience *explains* Ramanujan; no one has data on a man who died in 1920, and we make no posthumous diagnosis of anyone. It is not a medical or psychological claim about Alexis or about any child. **Every child is different.** If something here does not suit your child, it is the advice that is wrong.

#### What the research says (and how far to trust it)

- **Spacing.** Nicholas Cepeda and colleagues (*Psychological Bulletin*, 2006) pooled 839 assessments from 317 experiments in 184 articles and found that the best gap between study sessions grows with the time one wants to remember: a longer horizon calls for a longer gap. *Practical reading:* a little, again after a few days, beats one long evening. *Limit:* the studies are mostly of verbal material and mostly of adults and students.
- **Retrieval practice.** Henry Roediger and Jeffrey Karpicke (*Psychological Science*, 2006) found that testing oneself helps long-term retention more than re-reading, although re-reading feels better; the advantage showed up after two days and after a week. *Practical reading:* close the book and write what you remember. *Limit:* experiments used prose passages and university students.
- **Curiosity.** Matthias Gruber, Bernard Gelman and Charan Ranganath (*Neuron*, 2014) showed with brain imaging in adults that information people were curious about was remembered better, including incidental material learned in the same state, and that the effect involved the reward circuitry. *Practical reading:* let the question come before the answer. *Limit:* adult volunteers, trivia questions, a one-day delay; it does not show that curiosity can be manufactured in a child, and it is not an explanation of a mathematician.
- **Sleep.** Susanne Diekelmann and Jan Born (*Nature Reviews Neuroscience*, 2010) reviewed evidence that sleep supports the consolidation of memory. *Practical reading:* a child who has been working at a hard idea should sleep on it, not stay up with it.
- **Mindset.** Victoria Sisk and colleagues (*Psychological Science*, 2018) analysed 273 studies on the link between growth mindset and achievement (weak overall) and 43 studies of interventions (small overall effect, perhaps larger for children at risk). *Practical reading:* do not rely on slogans. A sentence such as "you can get better at this" is kind; it is not a method. The method is the practice, spaced, retrieved and curious.
- **A child's number sense.** Stanislas Dehaene's *The Number Sense* (1997; edition details from memory) describes an approximate sense of quantity that humans share with animals and that school mathematics builds on; the lecture material we checked describes it as ratio-governed. In *How We Learn* (2020) he names four pillars of learning: attention, active engagement, error feedback and consolidation. *Practical reading:* these four words are a good checklist for any session. *Limit:* these are syntheses by one author, and reasonable people debate how much classrooms can use them.

And three non-experimental books, which one reads as essays and not as evidence.

- **George Pólya, *How to Solve It*** (Princeton, 1945), has four phases: understand the problem, make a plan, carry it out, look back. Its best advice for a child: *if you cannot solve the problem, solve an easier related one first.*
- **Paul Lockhart, "A Mathematician's Lament"**, written in 2002 and published in 2009 as a book, argues that school teaches mathematics as rules and not as a creative art. Many mathematicians admire it; reviewers also criticise the practical side of its proposals. Read it as a provocation.
- **Robert Kanigel, *The Man Who Knew Infinity*** (1991), tells how the young Ramanujan found G. S. Carr's compendium of results and became so absorbed in mathematics that he neglected his other subjects and lost his scholarship at the Government College in Kumbakonam (as reported by secondary sources; we did not reread Kanigel for this passage). It is a warning as much as an inspiration: a gift without a mentor nearly vanished. The mentor was Hardy.

Add Hardy's lesson, which is the book's lesson: guess, then prove. The value of being wrong and the value of proof are the same value seen from two sides.

#### A twelve-month path for a curious eleven-year-old

This is a suggestion, not a syllabus. One session of 30 to 45 minutes, two or three times a week, is plenty. Skip a month; swap two; stop one that bores. Every month ends with one page in **the notebook**, because Ramanujan's notebooks were the place where a mind could be messy without penalty. The rule of the notebook: **crossings-out are kept.**

1. **Month 1 — Numbers as people.** Write 100 numbers, each with one thing you notice (the way Ramanujan "knew" 1729). 36 is a square and a triangle; 28 is the sum of its divisors; 64 is a square and a cube. *Exact task:* find three numbers that are both squares and triangular numbers. (Answer: $1, 36, 1225$.)
2. **Month 2 — Partitions by hand.** With sweets or coins, list all ways to write $4$ as a sum: $4,\ 3{+}1,\ 2{+}2,\ 2{+}1{+}1,\ 1{+}1{+}1{+}1$. So $p(4)=5$. Then $p(5)=7$, $p(6)=11$. *Exact task:* build the table $p(1),\dots,p(8)$, and check against $1,2,3,5,7,11,15,22$. Do not look at the formula yet; look at the pattern of the differences.
3. **Month 3 — Estimation and drawing.** Before any calculation, guess: how many grains in a cup, how many steps to school. Then check. *Drawing before proving:* draw $1+3+5+7$ as nested L-shapes and see that the sum of the first $n$ odd numbers is $n^2$.
4. **Month 4 — Pentagonal and triangular numbers.** Draw triangles of dots ($1,3,6,10,\dots$) and pentagons ($1,5,12,22,\dots$). *Exact task:* continue both lists to ten terms. Then, as a game, compute the number of partitions with Euler's recurrence $p(n)=p(n-1)+p(n-2)-p(n-5)-p(n-7)+\cdots$ for $n$ up to $10$, and compare with Month 2. (The recurrence is the one in Appendix G, Exercise G.5.3.)
5. **Month 5 — First programs.** A parent or teacher sits beside the child. *Exact task:* write a Python program that prints the first twenty triangular numbers, then one that counts partitions of $n\le 30$ by the recurrence. The screen is a *tool for checking what the hand has guessed*; it is not the lesson.
6. **Month 6 — A taxicab search.** $1729=1^3+12^3=9^3+10^3$ is the smallest number that is a sum of two positive cubes in two ways. *Exact task:* write a program that searches for such numbers up to $20000$ (the next is $4104$). Then ask the child to guess before running: will there be many? (Hardy's famous reply to the taxi story belongs in the notebook, with the date.)
7. **Month 7 — Collatz, with a warning.** Take a number; if even halve it, if odd triple and add one. Does it always reach $1$? Nobody knows. *Exact task:* tabulate the number of steps for $n\le 50$ and draw the pattern. *Warning for the adult:* this is an open problem. Say so, and say that finding nothing is the usual outcome. It is a lesson about what a finite check cannot do.
8. **Month 8 — Magic squares.** Build a $3\times3$ square with every row, column and diagonal summing to $15$. *Exact task:* find all the solutions with $1$ to $9$ (they are rotations and reflections of one). Why must the centre be $5$? Aim for an argument, not a lucky guess.
9. **Month 9 — A first proof by induction.** Show that $1+2+\cdots+n=n(n+1)/2$ using dominoes falling: the base case, and "if $n$ falls then $n+1$ falls". *Exact task:* prove, in the notebook, that the sum of the first $n$ odd numbers is $n^2$ by induction, and compare with the drawing of Month 3. Two proofs of one fact is already mathematics.
10. **Month 10 — A mini-Lean game.** The Natural Number Game, by Kevin Buzzard and Mohammad Pedramfar, is a browser puzzle in which the natural numbers are built from scratch and one proves $a+b=b+a$ by induction; there is now a Lean 4 version (confirmed online). Buzzard himself says it is a gentle introduction, not a path to fluency. *Exact task:* the first world only, in two or three sittings. Let the machine say "no" and let the child discover that "no" is information.
11. **Month 11 — Be Ramanujan, then be Hardy.** Choose one pattern from the notebook (for instance the last column of the partition table mod $5$, Appendix G.3). *Be Ramanujan:* write down the observation, with no proof. *Be Hardy:* ask "why?" and write one honest sentence that begins "I do not know yet why". Resist the adult's urge to supply the proof. The proof can come later.
12. **Month 12 — Show someone.** Teach the child's favourite discovery to a friend, a sister, a grandparent. Explaining is retrieval practice in disguise. Then look back through the notebook (Pólya's last phase: *look back*) and mark three things that changed.

Spacing is built in: return in month 12 to something from month 2 and see what remains.

#### For parents and teachers: what to do

- **Ask more than tell.** The best question is "what did you notice?" The second best is "how could we check?"
- **Do the work with the child, and make your own mistakes aloud.** Say "I got that wrong; look how I found out."
- **Keep the sessions short and regular**, and stop while the child still wants more (spacing and curiosity both favour this).
- **Close the book, then ask.** Retrieval before re-reading, at the start of the next session: "what do you remember of last time?"
- **Protect sleep and playtime.** Consolidation happens when the child is not working.
- **Welcome the wrong answer.** It is the cheapest information in the house.
- **Keep one thing outside mathematics.** Ramanujan's failure at college is a reminder that a single obsession can cost something.

#### What not to do

- **No pressure and no comparison.** Not with other children, not with Ramanujan.
- **No "genius" label.** It makes the next mistake frightening. Praise the specific thing the child did.
- **No screens only.** A screen is excellent for checking and poor for noticing. Pencil, paper, sweets, and a ruler.
- **No race ahead.** A concept that is understood slowly is better than three that are performed quickly.
- **No hidden curriculum.** If the project is the parent's dream and not the child's interest, the child will feel it.
- **No carrying on against the child's wishes.** If a session brings tears, boredom or dread more than once or twice, stop, change the activity, or take a break of weeks. The path is there to serve the child, not the reverse.
- **Do not generalise from one child.** A path that suits one eleven-year-old can be wrong for the next.

### Letter to Alexis, part two

Alexis,

I told you in the first letter what I do in front of my screens. Now I would like to tell you what I hope you will do, and I will start by saying what I do *not* hope.

I do not hope that you will become a mathematician. You will be whoever you want to be, and I will be proud of you in all those cases. I do not hope that you will be better than anyone. Ramanujan was not better than other people; he was different, and his difference was useful because he did not hide it.

What I hope is simpler. That you will keep a notebook, and write in it what you notice, even when it seems silly. That you will check what you notice with a pencil, and then perhaps with a computer, and that you will like the moment when the number comes out the way you did not expect. That you will say "I was wrong" without feeling smaller. That when something works to ten digits, you will say "nice" and ask "but why?" That you will tell me when something is boring.

There is a hidden thing in this book that you may have found already, and another that you may not. The one you did not find is this: in the corner of the map that is still blank, there is a place for you, not because you are special but because every map needs people who go and look. I do not know what you will find. I know it will be yours.

You do not have to hurry. The formulas have waited a hundred years. They can wait for you to finish your breakfast.

Your father

### What this interlude does not claim

- It does not claim that any of the nine directions will succeed, or that none has been done in the literature: we did not open most of the published volumes, and the reader should look before investing.
- It does not claim that Ramanujan anticipated physics, that string theory is confirmed, or that neuroscience explains Ramanujan's mind.
- It does not make a medical or psychological statement about Alexis or about anyone, living or dead.
- Every study cited in Half 2 was confirmed by a web search in the course of writing, and is listed with its journal and year in Appendix I; where only a secondary source was seen, or the detail comes from memory, the text says so.

---

## Epilogue — Eternity and the universe

Ramanujan sought formulas that were true and beautiful; he never claimed to describe the physical world. That his "impossible" sums fix the coefficient of a force measured between two metal plates; that his asymptotics of partitions became the tool with which the states of a black hole are counted; that the functions of his last letter, written by a dying man, are exactly those the theorists needed ninety years later — none of this was foreseeable. The Casimir force is a measurement; the counts of black-hole states are theoretical results inside string theory, which has no experimental confirmation; the mathematics is established.

![The Whirlpool Galaxy, Hubble](../images/img12_whirlpool_m51_hubble.jpg)

*Figure 38 — The Whirlpool Galaxy (M51) photographed by the Hubble Space Telescope: a spiral of the kind whose central black holes are measured. Credit: NASA, ESA, S. Beckwith (STScI) and the Hubble Heritage Team (STScI/AURA), public domain, via Wikimedia Commons.*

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
| $5\mid p(5n+4)$ and $7\mid p(7n+5)$ for every $n$, no hypothesis | `ramanujan_mod5`, `ramanujan_mod7` (with `jacobi_cube`, `euler_partSeries_mul`) | `Elenchus/Autoresearch/RamanujanCongruences.lean`, `JacobiCube.lean` | [Lean ✓] (Appendix J) |
| $5\mid p(5n+4)$ for every $n$, *assuming* Euler's and Jacobi's cube identities (older, superseded) | `ramanujan_mod5_of_euler_jacobi` (with `frob5`, `five_dvd_of_pent_tri`) | `Elenchus/LostNotebook/PartitionMod5.lean` | [Lean ✓] (conditional; kept as history) |

To check: from `dualscale/lean`, `lake env lean DualScale/Elenchus/LostNotebook/<file>.lean`, then `#print axioms` on a theorem. One should read only `propext`, `Classical.choice`, `Quot.sound`. The evaluations by the kernel are long (minutes) for the larger tables.

### F.3 How to read these theorems (a worked example)

*The crank page.* Ramanujan writes the coefficient of $q^n$ in $\prod_{k\ge1} \frac{1-q^k}{(1-xq^k)(1-q^k/x)}$ as a product of small polynomials in $a_k = x^k + x^{-k}$. Lean represents such a symmetric polynomial as a list of integers (the coefficients of $1, a_1, a_2, \dots$), with multiplication following the rule $a_i a_j = a_{i+j} + a_{|i-j|}$. The theorem `crank_k` says: the coefficient computed from the definition equals the product on the page. For $n = 21$ the page leaves out one factor; `crank_21_inked_false` says that the product as inked is *not* the coefficient (constant terms $44$ and $48$). Two cross-checks tie the definition to something independent: at $x = 1$ the coefficients must be the partition numbers $p(n)$ (`crank_at_one`), and they must satisfy the recurrence given by the logarithmic derivative (`crank_logDeriv`).

*What it does not say.* That the infinite product has these coefficients for all $n$; that the page is complete; or anything about the crank as a statistic on partitions.

### F.4 What is not proved

- Any Lost Notebook identity **in full**, as written on its page. Only finite statements (60 coefficients, $n \le 21$, $n \le 100$, residue cells) and special cases are in Lean. The Rogers–Ramanujan identities, which are not specific to the notebook, are now proved in Lean as formal power series (Appendix G.4); the equality of the page's continued fraction with the product whose coefficients are tabulated is not, nor is the analytic form, nor the combinatorial form with differences at least $2$.
- Page 75 item (2) for every $x$; items (3), (4), (6) of the same page are stated as candidates, not proved.
- The congruence $p(5n+4) \equiv 0 \pmod 5$ and $p(7n+5)\equiv0 \pmod 7$ for all $n$ were open in Lean when this appendix was first written (only finite statements up to index $250$ and the conditional `ramanujan_mod5_of_euler_jacobi`). They are now proved without hypothesis (`ramanujan_mod5`, `ramanujan_mod7`): see Appendix J. **Modulo 11 for all $n$ is still not proved in Lean**; only the finite statement up to index $250$ exists.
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

**Other primes and the crank.** **[Literature]** Ramanujan also observed $p(7n+5) \equiv 0 \pmod 7$ (for instance $p(5) = 7$, $p(12) = 77$) and $p(11n+6) \equiv 0 \pmod{11}$ ($p(6) = 11$, $p(17) = 297$); we do not prove them here, except that Exercise G.5.2 asks for the mod $7$ case; Appendix J proves the mod $7$ case by hand and in Lean. In 1944 Freeman Dyson [Dyson1944] defined the *rank* of a partition (largest part minus number of parts) and conjectured that it splits the partitions of $5n+4$ and $7n+5$ into equally large classes modulo $5$ and $7$; this was proved by Atkin and Swinnerton-Dyer [AtkinSwinnertonDyer1954]. The rank does not work modulo $11$, and Dyson asked for another statistic, the *crank*, found by Andrews and Garvan [AndrewsGarvan1988] (after the vector crank of [Garvan1988]): if a partition has no part equal to $1$ it is its largest part; otherwise it is $\mu - \omega$, where $\omega$ is the number of $1$'s and $\mu$ the number of parts larger than $\omega$. It splits the partitions of $5n+4$, $7n+5$, $11n+6$ into equal classes mod $5$, $7$, $11$. **[Computed]** we only checked this by enumeration on the cells $n = 4, 9, 14$ (mod $5$), $5, 12$ (mod $7$), $6, 17$ (mod $11$); the general theorem is cited, not proved here.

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

**[Lean ✓]** Ramanujan's congruence and the residue tables of the lost notebook (files `PartitionResidues.lean` and `PartitionMod5.lean` in the same folder). (a) `partitionCount_eq_card`: a kernel-computable count `partitionCount n` equals `Fintype.card (Nat.Partition n)` for every $n$. (b) `partRow_250`: the table of $p(0),\dots,p(250)$ is evaluated by the kernel. From it, `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250` and `ramanujan_mod11_upto250` state $5\mid p(5n+4)$, $7\mid p(7n+5)$ and $11\mid p(11n+6)$ for every $n$ with the index at most $250$. (c) `page87_cells`, `page88_cells`, `page89_cells` and `page87_extra_cells` state that each legible cell of the transcription of pages 87 to 89 of the notebook (506 cells in all, $n\le160$, moduli $2,3,5,7,11$ and, in an extra block, $13,17,19,23$) is a true residue of $p(n)$; `lostNotebook_partition_residues_card` repeats this with `Fintype.card (Nat.Partition n)`. A few cells that were left out of the lists (for instance $p(34)\bmod5$, `partitionCount_34_mod_5`) are proved to have their true value; nothing is claimed about what the manuscript shows there. (d) For every $n$: `ramanujan_mod5_of_euler_jacobi` states $5\mid p(5n+4)$ *under two hypotheses*, `hEuler` (the partition series times Euler's series is $1$) and `hJacobi` (Euler's series cubed is Jacobi's series $\sum(-1)^m(2m+1)X^{m(m+1)/2}$); the proof follows G.3, with `frob5` and `five_dvd_of_pent_tri`. *This is the earlier, conditional version.* Both hypotheses have since been proved in Lean (`euler_partSeries_mul`, `jacobi_cube`) and the congruences modulo $5$ and $7$ now hold for every $n$ without hypothesis (`ramanujan_mod5`, `ramanujan_mod7`): see Appendix J.

**What is not claimed.**

- **Rogers–Ramanujan in Lean is a theorem about formal power series.** The classical combinatorial statement (partitions into parts differing by at least $2$ as many as partitions into parts $\equiv\pm1\bmod5$) is *not* proved in Lean: only the equivalent-in-spirit form `card_mod5_eq_sum_card_le` is. The missing step is the gap-encoding bijection of G.1 (parts $a_1>\cdots>a_k$ with gaps $\ge2$ against partitions of $N-k^2$ into parts $\le k$), which needs sorting and multiset bookkeeping. The analytic statement for $|q|<1$ is not proved either.
- **Modulo 11 for every $n$ is not proved in Lean.** The congruences modulo $5$ and $7$ for every $n$ are unconditional in Lean (Appendix J); the file of this appendix has only the finite statements up to index $250$ and the earlier conditional theorem `ramanujan_mod5_of_euler_jacobi`. Modulo $11$ has only the finite statement `ramanujan_mod11_upto250`.
- **The residue tables.** The 506 cells are those *legible in an AI transcription* of pages 87 to 89; nobody has checked that the transcription is faithful. Lean checks the numbers $p(n)\bmod m$, not what the manuscript shows. The tallies of page 87 that were legible (twenty, in two blocks) are checked as exact counts, and nothing more of that page.
- **The modules are not in the build.** `RogersRamanujan.lean`, `PartitionResidues.lean` and `PartitionMod5.lean` are not imported by `DualScale.lean`, so continuous integration does not compile them. They were compiled by hand with `lake env lean`, which takes from one to six minutes for each (the first one was recompiled for this edition, without warning).

- The proofs of G.2 and G.3 are human proofs, written and checked by hand and by exact computation; the exact computations are finite checks and prove nothing about the infinite series. What the Lean files cover is stated in the paragraph above and nowhere else; anything not listed there is not formalised.
- No novelty is claimed: Theorem 6 and its proof are classical (Rogers, Ramanujan, Schur, and the functional-equation proof of Andrews); Theorem 8 is Ramanujan's, and the proof is the classical one via the pentagonal and cube identities. Only the presentation is ours.
- The Jacobi triple product proof of Proposition 3 via Euler and Durfee rectangles is a standard argument; the congruence modulo $11$ for every $n$ (modulo $7$ is proved in Lean in Appendix J), Dyson's rank theorem and the crank theorem are cited or left as exercises, not proved here. The Schur–Andrews polynomial identity has no proof by hand in this appendix: its proof is the Lean one (`L0_eq_Fa`, `L1_eq_Fa`).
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

---

## Appendix I — Sources for the interludes

This appendix lists the works cited in the three interludes. Each line says whether the existence of the paper, its authors, journal, year and the statement used were **confirmed by an online search** while writing (public titles only), were **seen only through a secondary source**, or are **quoted from memory**. "Confirmed" most often means: read at the level of the abstract; it is not a check of every detail of the paper. The numbers in the text that come from this repository (ledger counts, Lean names) are not external facts: they come from `docs/elenchus/lost_notebook/` and from Appendices F and G. The readings of the manuscripts were made by AI agents; no human has read them.

### I.1 Interlude "How can a human brain see such formulas?"

| No. | Reference | Status of the check |
|---|---|---|
| 1 | Raichle, M. E. and Gusnard, D. A. (2002). Appraising the brain's energy budget. *PNAS* 99, 10237-10239. | confirmed online (abstract level unless noted) |
| 2 | Azevedo, F. A. C. et al. (2009). Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain. *J. Comp. Neurol.* (pages not rechecked). | confirmed online (abstract level unless noted) |
| 3 | Xu, F. and Spelke, E. S. (2000). Large number discrimination in 6-month-old infants. *Cognition* 74, B1-B11. | confirmed online (abstract level unless noted) |
| 4 | Halberda, J. and Feigenson, L. (2008). Developmental change in the acuity of the "number sense". *Dev. Psychol.* 44(5). | confirmed online (abstract level unless noted) |
| 5 | Halberda, J., Ly, R., Wilmer, J. B., Naiman, D. Q. and Germine, L. (2012). Number sense across the lifespan as revealed by a massive Internet-based sample. *PNAS* 2012 (volume and pages not rechecked). | confirmed online (abstract level unless noted) |
| 6 | Halberda, J., Mazzocco, M. M. M. and Feigenson, L. (2008). Individual differences in non-verbal number acuity correlate with maths achievement. *Nature* 455, 665-668. | confirmed online (abstract level unless noted) |
| 7 | Inglis, M., Attridge, N., Batchelor, S. and Gilmore, C. (2011). Non-verbal number acuity correlates with symbolic mathematics achievement: but only in children. *Psychon. Bull. Rev.* 18 (pages not rechecked). | seen through a secondary source only |
| 8 | Dehaene, S., Piazza, M., Pinel, P. and Cohen, L. (2003). Three parietal circuits for number processing. *Cognitive Neuropsychology* 20, 487-506. | confirmed online (abstract level unless noted) |
| 9 | Amalric, M. and Dehaene, S. (2016). Origins of the brain networks for advanced mathematics in expert mathematicians. *PNAS* 113, 4909-4917. | confirmed online (abstract level unless noted) |
| 10 | Chase, W. G. and Simon, H. A. (1973). Perception in chess. *Cognitive Psychology* 4, 55-81; and Simon, H. A. and Chase, W. G. (1973). Skill in chess. *American Scientist* (volume and pages not rechecked). | seen through a secondary source only |
| 11 | Gobet, F. and Simon, H. A. (1996). Recall of rapidly presented random chess positions is a function of skill. *Psychon. Bull. Rev.* (volume and pages not rechecked). | seen through a secondary source only |
| 12 | Macnamara, B. N., Hambrick, D. Z. and Oswald, F. L. (2014). Deliberate practice and performance in music, games, sports, education, and professions: a meta-analysis. *Psychol. Sci.* 25 (2014) (pages not rechecked). | confirmed online (abstract level unless noted) |
| 13 | Wagner, U., Gais, S., Haider, H., Verleger, R. and Born, J. (2004). Sleep inspires insight. *Nature* 427, 352-355. | confirmed online (abstract level unless noted) |
| 14 | Cai, D. J., Mednick, S. A., Harrison, E. M., Kanady, J. C. and Mednick, S. C. (2009). REM, not incubation, improves creativity by priming associative networks. *PNAS* 106, 10130-10134. | confirmed online (abstract level unless noted) |
| 15 | Raichle, M. E. et al. (2001). A default mode of brain function. *PNAS* 98, 676-682. | confirmed online (abstract level unless noted) |
| 16 | Christoff, K., Irving, Z. C., Fox, K. C. R., Spreng, R. N. and Andrews-Hanna, J. R. (2016). Mind-wandering as spontaneous thought: a dynamic framework. *Nat. Rev. Neurosci.* 17, 718-731. | confirmed online (abstract level unless noted) |
| 17 | Clark, A. (2013). Whatever next? Predictive brains, situated agents, and the future of cognitive science. *Behav. Brain Sci.* 36, 181-204. | confirmed online (abstract level unless noted) |
| 18 | Treffert, D. A. (2009). The savant syndrome: an extraordinary condition. A synopsis. *Phil. Trans. R. Soc. B* 364, 1351-1357. | confirmed online (abstract level unless noted) |
| 19 | Snyder, A. W. and Mitchell, D. J. (1999). Is integer arithmetic fundamental to mental processing? The mind's secret arithmetic. *Proc. R. Soc. B* 266, 587-592. | confirmed online (abstract level unless noted) |
| 20 | Davies, A. et al. (2021). Advancing mathematics by guiding human intuition with AI. *Nature* 600, 70-74. | confirmed online (abstract level unless noted) |
| 21 | Raayoni, G. et al. (2021). Generating conjectures on fundamental constants with the Ramanujan Machine. *Nature* 590, 67-73. | confirmed online (abstract level unless noted) |
| 22 | Kanigel, R. (1991). *The Man Who Knew Infinity: A Life of the Genius Ramanujan.* Scribner. | seen through a secondary source only |
| 23 | Berndt, B. C. (1985). *Ramanujan's Notebooks, Part I*, Springer (preface); and Berndt (2005) cited for slate/paper cost and "could prove most results". | seen through a secondary source only |
| 24 | Hardy, G. H. (1940). *Ramanujan: Twelve Lectures on Subjects Suggested by His Life and Work.* Cambridge UP. | seen through a secondary source only |
| 25 | Carr, G. S. (1886). *A Synopsis of Elementary Results in Pure and Applied Mathematics.* | seen through a secondary source only |
| 26 | Dehaene, S. (1997; 2nd ed. 2011). *The Number Sense.* Oxford UP. | NOT confirmed: quoted from memory or background only |
| 27 | Pica, P., Lemer, C., Izard, V. and Dehaene, S. (2004). Exact and approximate arithmetic in an Amazonian indigene group. *Science* 306, 499-503. | confirmed online (abstract level unless noted) |

Limits to keep in mind: the value of about 20 W for the brain is not taken from a source (it is our own arithmetic, flagged in the text); to our knowledge there is no measurement of a "Weber fraction" specific to exceptional mathematicians; the figures of Chase and Simon come from a secondary summary and the master's recall figure was not confirmed; the decimal Weber fractions of Halberda and Feigenson (2008) used in Figure 35 are quoted from memory (only the trend with age was confirmed).

### I.2 Interlude "Where the next treasures may lie, and how a child can be the compass"

| Reference | Year, venue | Status of the check |
|---|---|---|
| Cepeda, Pashler, Vul, Wixted, Rohrer, "Distributed practice in verbal recall tasks" | 2006, Psychological Bulletin 132(3) 354-380 | confirmed online (abstract level unless noted) |
| Roediger, Karpicke, "Test-enhanced learning" | 2006, Psychological Science 17(3) 249-255 | confirmed online (abstract level unless noted) |
| Gruber, Gelman, Ranganath, curiosity and hippocampus-dependent learning | 2014, Neuron 84(2) 486-496 | confirmed online (abstract level unless noted) |
| Sisk, Burgoyne, Sun, Butler, Macnamara, growth mind-sets meta-analyses | 2018, Psychological Science | confirmed online (abstract level unless noted) |
| Diekelmann, Born, "The memory function of sleep" | 2010, Nature Reviews Neuroscience 11(2) 114-126 | confirmed online (abstract level unless noted) |
| Dehaene, The Number Sense | 1997 (Oxford UP) | seen through a secondary source only |
| Dehaene, How We Learn | 2020 | confirmed online (abstract level unless noted) |
| Lockhart, "A Mathematician's Lament" | essay 2002, book 2009 | confirmed online (abstract level unless noted) |
| Polya, How to Solve It | 1945, Princeton UP | confirmed online (abstract level unless noted) |
| Kanigel, The Man Who Knew Infinity | 1991 | seen through a secondary source only |
| Natural Number Game (Buzzard, Pedramfar) | Lean 3 original, Lean 4 version now | confirmed online (abstract level unless noted) |
| Zwegers, thesis "Mock Theta Functions" | 2002, Utrecht (arXiv 0807.4834 in 2008) | confirmed online (abstract level unless noted) |
| Bringmann, Ono, "Dyson's ranks and Maass forms" | 2010, Annals of Mathematics 171(1) 419-449 | confirmed online (abstract level unless noted) |
| Eguchi, Ooguri, Tachikawa, K3 and M24 | 2010 arXiv 1004.0956; Experimental Mathematics 20(1) 2011 | confirmed online (abstract level unless noted) |
| Dabholkar, Murthy, Zagier, "Quantum black holes, wall crossing and mock modular forms" | 2012 arXiv 1208.4074 | confirmed online (abstract level unless noted) |
| Raayoni et al., Ramanujan Machine | 2021, Nature 590, 67-73 | confirmed online (abstract level unless noted) |

Quoted from memory, not confirmed in this session: the existence of classical proofs of $p(7n+5)\equiv0 \pmod 7$ and $p(11n+6)\equiv0\pmod{11}$ for all $n$; the fact that 5, 7 and 11 are the only primes $\ell$ for which a congruence of the form $p(\ell n+r)\equiv 0 \pmod \ell$ is known; the date and edition of Dehaene's 1997 book; the publication year of *How We Learn*. The exact-integer computation for $\ell = 13, 17, 19, 23$ and $n<40$ (no $r$ works) is a finite computation: evidence, not proof. [Computed]

### I.3 Interlude "The Treasure Hunt of the Lost Notebook"

Confirmed online (public titles): the finding of the manuscript by Andrews in spring 1976 in the Wren Library of Trinity College (among Watson's papers; accounts of the route of the papers vary; a publisher's description speaks of 138 pages, while our facsimile is numbered up to 133); the Narosa facsimile of 1988; Andrews and Garvan, "Dyson's crank of a partition", *Bulletin of the AMS* 18 (1988); Garvan, "The crank of partitions mod 8, 9 and 10", *Transactions of the AMS* 322 (1990); Hickerson, *Inventiones Mathematicae* 94 (1988), 639-660; Zwegers's thesis, Utrecht, 2002; Eguchi, Ooguri and Tachikawa (2010); Gannon, preprint of 2012; Dabholkar, Murthy and Zagier, preprint of 2012 (abstract only).

Quoted from the repository's own documents and not re-confirmed online: Hardy and Ramanujan (1918); Berndt, Bialek and Yee (2002); Bringmann and Ono (2006); Zagier (2009); Baxter (1980); Dyson (1944); Folsom (2008). The statement that the last letter was written in the last year of Ramanujan's life, after his return to India, is the usual account, quoted from memory.

The sense of what we write does not hang on any single one of these points. No claim of novelty is made; no claim that Ramanujan anticipated physics; string theory remains unconfirmed; and neuroscience does not explain Ramanujan.

## Appendix J — From the Lean proofs to corollaries: what we can now state for all $n$

Appendix G proved Ramanujan's congruence $p(5n+4)\equiv 0 \pmod 5$ by hand, and an earlier Lean file proved it *conditionally*: it assumed two classical identities. Those two assumptions have now been removed. This appendix states exactly what the computer has checked, sketches the human proof of each piece, and says clearly what the computer has **not** checked. Nothing here is new mathematics: every statement is classical (Euler, Jacobi, Ramanujan 1919, Kiming–Olsson 1992). What is new is that, in this project, they are theorems of Lean 4 with Mathlib, for every $n$ and not only for the values we computed. Level: second or third year of university.

Tags: **[Lean]** (compiled, kernel-checked), **[Hand]** (human proof sketch), **[Computed]** (finite exact check, evidence only).

### J.1 What the machine checked

Notation. $E(q)=\prod_{m\ge1}(1-q^m)=\sum_{k\in\mathbb Z}(-1)^k q^{k(3k-1)/2}$ (Euler's pentagonal theorem), $P(q)=\sum p(n)q^n$, and $J(q)=\sum_{m\ge0}(-1)^m(2m+1)q^{m(m+1)/2}$. In Lean, $p(n)$ is `Fintype.card (Nat.Partition n)`, $E$ is Mathlib's `PowerSeries.pentagonalSeries ℤ`, and all identities live in the ring of formal power series $\mathbb Z[[q]]$.

| Lean name | In words |
|---|---|
| `jacobi_cube` | $E^3 = J$ in $\mathbb Z[[q]]$. No hypothesis. |
| `jacobi_cube_tprod` | the same with $E$ written as the infinite product $\prod_{n}(1-q^{n+1})$ |
| `coeff_jacobi_cube` | the coefficient of $q^N$ in $E^3$ is $\sum (-1)^m(2m+1)$ over the $m$ with $m(m+1)/2=N$ |
| `euler_partSeries_mul` | $P\cdot E = 1$ in $\mathbb Z[[q]]$ (Euler's product for partitions) |
| `ramanujan_mod5` | for every $n$, $5 \mid p(5n+4)$ |
| `ramanujan_mod7` | for every $n$, $7 \mid p(7n+5)$ |
| `jacobi_cube_zmod` | Jacobi's identity over $\mathbb Z/\ell$, for every $\ell$ |
| `H06_euler_unconditional` | for a prime $\ell$, an integer $j$ with $j\ell\ge3$, and $b$ with $8b+1\equiv0 \pmod\ell$: the coefficient of $q^{\ell n+b}$ in $E^{-(j\ell-3)}$, computed in $\mathbb Z/\ell$, is $0$, for every $n$ |

**The hypotheses.** None of these theorems has a hypothesis other than its explicit variables ($n$, $\ell$, $j$, $b$ and the primality of $\ell$). The compiler reports that each depends only on the three standard logical axioms of Lean (`propext`, `Classical.choice`, `Quot.sound`): no extra axiom, no `sorry`, no `native_decide`.

The last theorem is the "$\eta^{-k}$ with $k\equiv-3 \pmod\ell$" family of Kiming and Olsson (1992) for $j=1$. For $\ell=5$, $j=1$ it says: the number of bipartitions of $5n+3$ is divisible by $5$ (see Exercise 3).

### J.2 Jacobi's cube identity

**[Theorem]** (Jacobi). $\displaystyle\prod_{m\ge1}(1-q^m)^3=\sum_{m\ge0}(-1)^m(2m+1)\,q^{m(m+1)/2}.$

*Human proof sketch (the one the Lean file follows).* Start from a finite version of the Jacobi triple product: for $N\ge1$ and an indeterminate $z$, the polynomial identity (the finite $q$-binomial/triple-product identity already in our Rogers–Ramanujan files, applied with $b=q$, $z=1+y$, $u=-zq^N$ in a polynomial ring over $\mathbb Z[[q]]$; we state its shape, not its exact form)
$$\prod_{i=0}^{2N-1}\bigl(q^i-z\bigr)\;\;\text{is a signed sum of}\;\;z^k\,q^{\,\cdot}\,\binom{2N}{k}_q .$$
The factor $i=0$ is $1-z$, so putting $z=1+y$ the whole left side is divisible by $y$. Comparing the coefficients of $y^0$ and $y^1$ gives two relations among the terms. The second one is, after reindexing $j=k-N$,
$$\sum_{j=-N}^{N}(-1)^j\,j\,q^{j(j+1)/2}\binom{2N}{N+j}_q=(q)_N\,(q)_{N-1}.$$
This is a finite identity, an exact equality of polynomials, with no analysis. Now let $N\to\infty$ in the $q$-adic sense: $\binom{2N}{N+j}_q\to 1/(q)_\infty$ coefficient by coefficient, and the left side, after pairing $j$ with $-1-j$, becomes $\frac{1}{(q)_\infty}\sum_m(-1)^m(2m+1)q^{m(m+1)/2}$ while the right side tends to $(q)_\infty^2$. Multiplying by $(q)_\infty$ gives $E^3=J$. Lean's version does the limit through the congruences "equal modulo $q^{M}$ for all $M$" that were already built for the Rogers–Ramanujan proof (Appendix G), and it checked the finite identity first for $N=1,\dots,5$ by computer algebra, then proved it for all $N$.

**[Computed]** $E^3=1-3q+5q^3-7q^6+9q^{10}-\cdots$ (check the first terms in Exercise 1).

### J.3 $p(5n+4)\equiv0 \pmod 5$

**[Theorem]** (Ramanujan, 1919). $5\mid p(5n+4)$ for all $n\ge0$.

*Human proof sketch.* Work in $\mathbb F_5[[q]]$.
1. *Frobenius.* In characteristic $5$, $(a+b)^5=a^5+b^5$, hence $f(q)^5=f(q^5)$ for every series $f$ with coefficients in $\mathbb F_5$. In Lean this is `frob5`, proved by truncating $f$ and using Mathlib's `ZMod.expand_card`.
2. *Reduce.* Since $P\,E=1$, we get $P\,E(q^5)=P\,E^5=E^4$ in $\mathbb F_5[[q]]$.
3. *Arithmetic heart.* $E^4=E\cdot E^3=E\cdot J$. A term of $E\cdot J$ at exponent $5n+4$ pairs a pentagonal number $a=k(3k-1)/2$ with a triangular number $b=m(m+1)/2$, $a+b=5n+4$. Then $(6k-1)^2+3(2m+1)^2=24(a+b)+4\equiv 24\cdot4+4=100\equiv0 \pmod 5$. As $2$ is not a square modulo $5$ ($0,1,4$ are the only squares), this forces $5\mid 2m+1$, so $5$ divides the coefficient $(-1)^m(2m+1)$. Hence the coefficient of $q^{5n+4}$ in $E^4$ vanishes in $\mathbb F_5$.
4. *Induction.* Writing $E(q^5)=\sum e_tq^{5t}$ and taking the coefficient of $q^{5n+4}$ in $P\,E(q^5)=E^4$ gives $p(5n+4)+\sum_{t\ge1}e_t\,p(5(n-t)+4)\equiv0$. Strong induction on $n$ finishes.

In Lean, steps 3 and 4 were already proved before; the missing inputs were $P\,E=1$ (`euler_partSeries_mul`, from Mathlib's product formula for restricted partitions and its pentagonal theorem) and $E^3=J$ (`jacobi_cube`).

### J.4 $p(7n+5)\equiv0 \pmod 7$

**[Theorem]** (Ramanujan, 1919). $7\mid p(7n+5)$ for all $n\ge0$.

*Human proof sketch.* The same framework with $\ell=7$: in $\mathbb F_7[[q]]$, $P\,E(q^7)=P\,E^7=E^6$, and by Jacobi $E^6=J\cdot J$. A coefficient of $q^{7n+5}$ in $J^2$ is a sum of products $c_a c_b$ with $a+b=7n+5$, $a=m(m+1)/2$, $b=m'(m'+1)/2$, where $c_a=(-1)^m(2m+1)$. The key computation:
$$(2m+1)^2+(2m'+1)^2=4m(m+1)+4m'(m'+1)+2=8(a+b)+2=8(7n+5)+2=7(8n+6).$$
So $x^2+y^2\equiv0 \pmod 7$ with $x=2m+1$, $y=2m'+1$. Because $-1$ is not a square modulo $7$ (squares are $0,1,2,4$, and $-1\equiv6$), this forces $x\equiv y\equiv0 \pmod 7$. Thus $7\mid c_ac_b$, each coefficient of $J^2$ at $7n+5$ is $\equiv 0$, and the strong induction of J.3 finishes. In Lean the "non-residue" fact is `∀ x y : ZMod 7, x^2 + y^2 = 0 → x = 0`, proved by `decide` (49 cases).

The same method does not extend to $11$: $E^{10}$ is not a product of two Jacobi cubes, so the two-triangular-numbers argument has no analogue. Whether a similar elementary argument exists we did not investigate.

### J.5 Why the general statement, and what it adds

The earlier conditional Lean file proved: "if $PE=1$ and $E^3=J$, then $5\mid p(5n+4)$". Now both hypotheses are theorems, so the conclusion stands alone. For $\ell=7$ and the general $\ell$ family there was no earlier Lean statement at all. In particular the statement is for **all** $n$; a computer table can only ever say "for $n<10^6$".

**Why a proof for all $n$ is different in kind.** A table of $p(n)$ up to $n=10^6$ can be extended, but it never covers $n=10^6+1$. The Lean proof works in the ring of formal power series, where an identity such as $E^3=J$ means equality of *every* coefficient at once, and where the congruence is derived by an induction that the kernel checks line by line. The price is that the proof needs a precise statement: each definition (what "a partition" is, what the series $E$ is) must be the one we mean. That is why the table of J.6 separates "the theorem is true" from "the theorem says what we intend". The second part is a reading task for humans, and it has not yet been independently done.

### J.6 What Lean checks, and what it does not

| Question | Answer |
|---|---|
| Is each theorem above true for every $n$, assuming Lean's kernel and Mathlib are correct? | Yes, kernel-checked, three standard axioms only |
| Do the statements say what the book says? | Partly a human matter: the definitions of `partSeries`, `eulerSeries`, `jacobiCube` and the exponents were read by the authors of the files only; no independent review yet. A mistyped definition would give a true but irrelevant theorem |
| Is $p(n)$ in Lean the usual number of partitions? | It is `Fintype.card (Nat.Partition n)` (Mathlib's definition); the link to $P$ is the theorem `euler_partSeries_mul`, which is proved |
| Does Lean prove $p(5n+4)\equiv0$ is the *only* such pattern? | No. Ahlgren–Boylan type results (classification of congruences) are not formalised |
| Is anything here new? | No. These are classical. The loop that produced them found no new mathematics (see `DISCOVERIES.md`) |
| Does the Lean file prove the $\ell=11$ case? | No |
| Did an AI prover (JEPA-LeanLM, DeepSeek-Prover) help? | No: the retest returned unrelated lemmas; every proof was written by hand and judged by the kernel |
| Is the code in the main build? | These files are not imported by the top-level `DualScale.lean`; each was compiled alone |
| Do the experiments "$p(5n+4)$ is divisible by 5 for $n<10^4$" count as proofs? | No: finite agreement is evidence, not proof. They are consistent with, but logically independent of, the theorems |

**Other Lean files of the same loop.** The same search also produced `H27.lean` (for every $d$ divisible by $5$ and every $k$, the cyclotomic polynomial $\Phi_d$ divides the finite Rogers–Ramanujan polynomials $L_0(kd+d-1)$ and $L_1(kd)$: proved; the converse and the other residues of $M$ are not proved, and a specialist may regard the divisibility as folklore), `H45.lean` (an ordering $a_0\le a_1\le a_2$ for three order-7 mock theta quantities: proved for all $n$, but the file itself calls it a three-line corollary of the definitions, hence mathematically trivial), and `H26.lean`/`H42.lean` (a skeleton and a few lemmas; the rank–crank inequality of H42 is only checked numerically, with 0 violations in 362 442 cases, and is not proved). None of these is claimed as new mathematics; the status is the one listed in `DISCOVERIES.md`.

### J.7 Exercises

**Exercise 1 (easy).** Expand $\prod(1-q^m)^3$ to order $q^{10}$ by hand (or with a computer algebra system) and compare with $1-3q+5q^3-7q^6+9q^{10}$. Explain why the exponents $0,1,3,6,10$ are triangular numbers and why only these appear.

**Exercise 2.** Check with the partition table that $p(4)=5$, $p(9)=30$, $p(14)=135$ are divisible by $5$ and that $p(5)=7$, $p(12)=77$, $p(19)=490$ are divisible by $7$. Then explain why the mod 5 proof uses the sum $(6k-1)^2+3(2m+1)^2$ (a pentagonal number against a triangular number) while the mod 7 proof uses $x^2+y^2$ (two triangular numbers). State, in one sentence each, which property of the modulus ($2$ is a non-residue mod $5$; $-1$ is a non-residue mod $7$) each proof uses.

**Exercise 3.** Specialise `H06_euler_unconditional` to $\ell=5$, $j=1$. Show that it says: if $1/E^2=\sum p_2(n)q^n$ counts pairs of partitions, then $5\mid p_2(5n+3)$ (here $8b+1=25$ gives $b=3$). Verify with the values $p_2(3)=10$, $p_2(8)=185$, $p_2(13)=1770$. Then explain why the case $\ell=3$, $j=1$ has $j\ell-3=0$ and gives a vacuous-looking but still true statement.
