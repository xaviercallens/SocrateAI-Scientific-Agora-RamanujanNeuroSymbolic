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

**The trap that comes with every rung.** A student who computes a coincidence to 1000 digits feels something close to certainty. It is not a proof. Here is the sharpest warning we know, and it comes from the notebook itself: the continued-fraction expression of page 48 agrees with the truth for ten coefficients ($1,-1,2,-6,21,-79,311,-1266,5289,-22553,97760$) and then differs at the eleventh ($97760$ against $97763$) (ledger row `p048-06`). A reading can agree to ten terms and still be wrong. Every direction below ends on the same rule: **agreement raises a conjecture, a proof closes it, and Lean is a proof only for the exact statement it was given.**

#### Rung 1 — The partition corollary with differences at least 2 · [Open] for Lean · difficulty: grad student

*The question.* Prove in Lean that the number of partitions of $N$ into parts differing by at least $2$ equals the number of partitions of $N$ into parts $\equiv\pm1 \pmod 5$.

*Why it is plausible.* It is a classical theorem (Rogers–Ramanujan; Appendix G.1 gives the proof by hand and the example $N=10$, six partitions on each side). What exists in Lean is the formal power-series version, `rogers_ramanujan_one` and `rogers_ramanujan_two`, and the counting identity `card_mod5_eq_sum_card_le`, which counts partitions into parts $\equiv\pm1$ as a sum over $k$ of partitions of $N-k^2$ into parts $\le k$. So the analytic work is done. What is missing is a bijection: a partition $a_1>\dots>a_k$ with gaps $\ge2$ is sent to the partition of $N-k^2$ into parts $\le k$ obtained by subtracting $2(k-i)+1$ from $a_i$. This needs sorting and multiset bookkeeping, not new mathematics.

*Tools.* Lean 4, Mathlib's `Nat.Partition`, the exact counting script of Appendix G.

*Success.* A theorem with no `sorry` and no added axiom, whose statement a skeptical reader can read in one line, followed by `#print axioms` showing only `propext`, `Classical.choice`, `Quot.sound`.

*False alarm.* A proof of a statement that is subtly easier, for example with the wrong bound on $k$, or with "parts $\ge 1$" where the second identity needs "parts $\ge 2$". Test the Lean statement on $N=10$ before trusting it.

#### Rung 2 — $p(5n+4)\equiv 0 \pmod 5$ for every $n$, without hypotheses · [Open] for Lean · difficulty: student to grad

*The question.* Remove the two hypotheses of `ramanujan_mod5_of_euler_jacobi`: the product form of the generating series, and Jacobi's cube identity $(q)_\infty^3=\sum_{k\ge0}(-1)^k(2k+1)q^{k(k+1)/2}$.

*Why it is plausible.* The deduction is already formal: in $\mathbb Z/5$, $(q)^5_\infty\equiv(q^5;q^5)_\infty$ and the rest is an arithmetic argument about $24N=20+u^2+3v^2$ (Appendix G.3). The book says where the pieces are: the product form lives in Mathlib (`Nat.Partition.hasProd_genFun`), and so does Euler's pentagonal theorem for $\prod(1-X^k)$. They have to be assembled. Jacobi's cube is not in Mathlib; one route is to derive it from a Jacobi triple product, and the repository already has `jtp_fin` at modulus 5, which is a hint rather than a shortcut.

*Success.* A theorem `p(5n+4) ≡ 0 [MOD 5]` for every `n`, with `#print axioms` clean.

*False alarm.* Proving only the finite statement again at a larger bound. `ramanujan_mod5_upto250` is already a finite statement, and a bigger bound adds nothing mathematically; it only makes the kernel slower. [Computed] checks up to any bound are evidence, never the theorem.

#### Rung 3 — Modulo 7 and modulo 11, for all $n$ · [Open] for Lean · difficulty: grad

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

*False alarm.* A coincidence in the first sixty coefficients of two series with a common growth rate. Mock theta coefficients are slowly varying, and slowly varying sequences agree more often than one expects. Always compare with a control, as the book did for the crank at modulus $5$ with `neg_ctrl_crank_nonuniform_mod5_p3`.

#### Rung 6 — Mathieu moonshine, quantum black holes, and exact formulas of Rademacher type · [Speculation] for any new result; the surrounding facts are literature · difficulty: research

*The question.* The mock modular forms of Ramanujan are close relatives of two things in modern theory. First, in 2010 Tohru Eguchi, Hirosi Ooguri and Yuji Tachikawa observed that the elliptic genus of a K3 surface decomposes into dimensions of irreducible representations of the Mathieu group $M_{24}$, and they wrote that the reason is a mystery (confirmed online: *Experimental Mathematics* 2011). Second, in 2012 Atish Dabholkar, Sameer Murthy and Don Zagier, in "Quantum black holes, wall crossing and mock modular forms" (arXiv 1208.4074), showed that generating functions of the degeneracies of certain quantum black holes are mock modular, and listed Ramanujan's mock theta functions among the class they cover (confirmed online). Is there, for such functions, an exact formula of Rademacher type, a convergent series for the coefficients, as there is for $p(n)$?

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

1. **Reproduce the ledger for one page.** `python3 tools/lost_notebook/validate_ledger.py p087` re-checks the page of residues of $p(n)$; a full run takes about 25 minutes. Read the transcription in `pages/p087.md` next to the check in `checks/p087.py`, and ask: which line would I doubt?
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
| 2 | $p(5n+4)\equiv0$ mod 5, unconditional, in Lean | [Open] | student–grad |
| 3 | Mod 7 and mod 11, all $n$ | [Open] | grad |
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

- **Spacing.** Nicholas Cepeda and colleagues (*Psychological Bulletin*, 2006) pooled 839 measurements from 317 experiments in 184 articles and found that the best gap between study sessions grows with the time one wants to remember: a longer horizon calls for a longer gap. *Practical reading:* a little, again after a few days, beats one long evening. *Limit:* the studies are mostly of verbal material and mostly of adults and students.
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
- Every study cited in Half 2 was confirmed by a web search in the course of writing, and is listed with its journal and year in `parts/next_checks.md`; where only a secondary source was seen, or the detail comes from memory, the text says so.
