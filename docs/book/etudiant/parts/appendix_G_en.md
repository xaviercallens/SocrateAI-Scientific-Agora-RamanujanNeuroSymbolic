## Appendix G — Rogers–Ramanujan and Ramanujan's congruence, proved by hand

Chapter 7 stated the Rogers–Ramanujan identities and Chapter 4 showed the table of $p(n)$. This appendix proves both from scratch. Level: second or third year of university. Everything is done with formal power series, so no analysis is needed beyond what a first course on series gives. Every displayed identity below was also recomputed with exact integers by `parts/appendix_G_checks.py` ("checked to order 40"); such a check is evidence, never a proof. The proofs are in the text.

Tags used: **[Theorem]** (proved here), **[Literature]** (stated, proved elsewhere), **[Computed]** (finite check with exact integers).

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

**[Computed]** Both formulas $(q)_\infty \sum q^{n^2}/(q)_n = \sum_j (-1)^j q^{j(5j+1)/2}$ and $(q)_\infty \sum q^{n^2+n}/(q)_n = \sum_j (-1)^j q^{j(5j+3)/2}$ agree to order 40, as do the two products in (RR). *Remark (not used, not proved here).* The same sums are the limit of an identity between polynomials, $\sum_n q^{n^2}\binom{N-n}{n}_q = \sum_j (-1)^j q^{j(5j+1)/2} \binom{N}{\lfloor (N-5j)/2 \rfloor}_q$ (Schur, Andrews); we checked it for $N \le 12$ only.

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

<!-- LEAN-RR -->

**What is not claimed.**

- The proofs of G.2 and G.3 are human proofs, written and checked by hand and by exact computation; the exact computations are finite checks and prove nothing about the infinite series. What the Lean files cover is stated in the paragraph above and nowhere else; anything not listed there is not formalised.
- No novelty is claimed: Theorem 6 and its proof are classical (Rogers, Ramanujan, Schur, and the functional-equation proof of Andrews); Theorem 8 is Ramanujan's, and the proof is the classical one via the pentagonal and cube identities. Only the presentation is ours.
- The Jacobi triple product proof of Proposition 3 via Euler and Durfee rectangles is a standard argument; the Schur–Andrews polynomial identity, the congruences modulo $7$ and $11$, Dyson's rank theorem and the crank theorem are cited or left as exercises, not proved here.
- The historical dates follow standard secondary accounts; some of them (1893 versus 1894 for Rogers, 1916 versus 1917 for MacMahon) differ between sources.
- Nothing here says that Ramanujan anticipated anything in physics. That the Rogers–Ramanujan sums appear in the hard hexagon model [Baxter1980] and as characters in conformal field theory is a fact about mathematics that was later found useful there; string theory, mentioned elsewhere in the book, has no experimental confirmation.

### G.5 Exercises

**Exercise G.5.1 (a bijection that is not a bijection).** For $N = 15$, list all partitions into parts differing by at least $2$ and all partitions into parts congruent to $\pm 1$ modulo $5$ (parts $1, 4, 6, 9, 11, 14$), and check that each list has $14$ elements. Then try to find a rule that maps one list to the other; why is it hard to write it as a simple formula?
*Hint.* Sort the first list by number of parts $n$; the number of partitions with $n$ parts is the coefficient of $q^{15-n^2}$ in $1/(q)_n$, so $n \le 3$. The second list can be sorted by the number of parts equal to $1$.

**Exercise G.5.2 (the case of $7$).** (a) Show $(q)_\infty^7 \equiv (q^7;q^7)_\infty \pmod 7$. (b) Show that $\sum_n p(n) q^{n+2} \equiv q^2 (q)_\infty^6 / (q^7;q^7)_\infty \pmod 7$ and that $q^2(q)_\infty^6 = q^2\,((q)_\infty^3)^2$ has the form $\sum \pm (2k+1)(2l+1)\, q^{2 + k(k+1)/2 + l(l+1)/2}$. (c) Show that if $7 \mid 2 + \frac{k(k+1)}{2} + \frac{l(l+1)}{2}$ then $7 \mid (2k+1)$ and $7 \mid (2l+1)$, and conclude $p(7n+5) \equiv 0 \pmod 7$.
*Hint.* Multiply the exponent by $8$: $8\bigl(2 + \tfrac{k(k+1)}{2} + \tfrac{l(l+1)}{2}\bigr) = 14 + (2k+1)^2 + (2l+1)^2$, so you need $a^2 + b^2 \equiv 0 \pmod 7$; and $-1$ is not a square modulo $7$ (squares: $0, 1, 2, 4$). **[Computed]** the coefficients of $q^{7m}$ in $q^2(q)_\infty^6$ are even divisible by $49$ for $m \le 20$; can you see why from your proof?

**Exercise G.5.3 (computing $p(n)$ by hand).** Multiply $(q)_\infty \cdot \sum p(n) q^n = 1$ and use the pentagonal number theorem to prove $p(n) = p(n-1) + p(n-2) - p(n-5) - p(n-7) + p(n-12) + p(n-15) - \cdots$. Compute $p(0), \dots, 14$ by hand, check $p(9) = 30$ and $p(14) = 135$, and verify that these are divisible by $5$. Why does this recurrence not by itself explain the divisibility?
*Hint.* The exponents are $k(3k \mp 1)/2$ with signs $(-1)^{k+1}$. For the last question: the recurrence mixes all residues; the proof of Theorem 8 works on the series modulo $5$ and not on its values one at a time.
