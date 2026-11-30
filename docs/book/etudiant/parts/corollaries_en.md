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

### J.7 Exercises

**Exercise 1 (easy).** Expand $\prod(1-q^m)^3$ to order $q^{10}$ by hand (or with a computer algebra system) and compare with $1-3q+5q^3-7q^6+9q^{10}$. Explain why the exponents $0,1,3,6,10$ are triangular numbers and why only these appear.

**Exercise 2.** Check with the partition table that $p(4)=5$, $p(9)=30$, $p(14)=135$ are divisible by $5$ and that $p(5)=7$, $p(12)=77$, $p(19)=490$ are divisible by $7$. Then explain why the mod 5 proof uses the sum $(6k-1)^2+3(2m+1)^2$ (a pentagonal number against a triangular number) while the mod 7 proof uses $x^2+y^2$ (two triangular numbers). State, in one sentence each, which property of the modulus ($2$ is a non-residue mod $5$; $-1$ is a non-residue mod $7$) each proof uses.

**Exercise 3.** Specialise `H06_euler_unconditional` to $\ell=5$, $j=1$. Show that it says: if $1/E^2=\sum p_2(n)q^n$ counts pairs of partitions, then $5\mid p_2(5n+3)$ (here $8b+1=25$ gives $b=3$). Verify with the values $p_2(3)=10$, $p_2(8)=185$, $p_2(13)=1770$. Then explain why the case $\ell=3$, $j=1$ has $j\ell-3=0$ and gives a vacuous-looking but still true statement.
