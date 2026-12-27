Model: Google Gemini Carbon (high-reasoning tier, Google DeepMind)

# V2 Verification Report — Research Journal Version 1 (`elenchus/journal-v1`, commit `9d0f9f1`)

## Step 1: Statement adequacy, O3 (read-only)

### Files inspected (no shell commands run in this step)
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/GenocchiCoefficient.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/OddDetermination.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/OddDeterminationChecks.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/SymmetricInvolution.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/PrinciplesOpenItems.lean`
- `W/docs/elenchus/autoresearch/paper_principles/main.tex`
- `W/docs/elenchus/autoresearch/paper_principles/build_paper.py`

### Analysis
1. **Match between `genocchi_coeff` / `principle3_O3` and `main.tex` (Section 3 & Table `tab:settled`):**
   - `build_paper.py` (`SELECTION`, entry `"o3"`) copies `principle3_O3` and `principle3_O3_generating_function` verbatim from `PrinciplesOpenItems.lean` into `generated/o3.lean`, read by `\leaninput{o3}` in Section 3.
   - `principle3_O3` is definitionally `GenocchiCoefficient.genocchi_coeff`:
     ```lean
     theorem genocchi_coeff (n : ℕ) (hn : 2 ≤ n) :
         ((MvPolynomial.coeff (Finsupp.single 0 (2 * n - 3) + Finsupp.single 1 1) (E n) : ℤ) : ℚ)
           = genocchi (2 * n - 2)
     ```
   - Because `hn : 2 ≤ n`, we have `2 * n ≥ 4`, so `2 * n - 3 ≥ 1` and `2 * n - 2 ≥ 2` in `ℕ`; natural subtraction does not truncate. Since `0 ≠ 1`, `Finsupp.single 0 (2 * n - 3) + Finsupp.single 1 1` is the multi-index $0 \mapsto 2n - 3,\; 1 \mapsto 1,\; m \mapsto 0\ (m \ge 2)$, i.e. the monomial $x_0^{2n-3} x_1$. Casting `ℤ → ℚ` is injective (`Int.cast`), so equality in `ℚ` uniquely determines the integer coefficient in `E n`.
   - This matches both Section 3 ("for $n \ge 2$, the coefficient of $d_1^{2n-3}d_3$ in $d_{2n}$ is the Genocchi number $G_{2n-2}$ ... proved in Lean for every $n \ge 2$, with $G_n = 2(1 - 2^n)B_n$ from Mathlib's Bernoulli numbers and the generating function $2t/(e^t + 1) = \sum_n G_n t^n/n!$ proved") and row O3 of Table `tab:settled` ("For $n \ge 2$, the coefficient of $d_1^{2n-3}d_3$ in $d_{2n}$ (of $x_0^{2n-3}x_1$ in $E_n$) is the Genocchi number $G_{2n-2}$").
   - In `genocchiSeries_mul` (`principle3_O3_generating_function`), the generating function is proved in multiplication form `genocchiSeries * (exp ℚ + 1) = C 2 * X` in `ℚ⟦X⟧`. Because `constantCoeff (exp ℚ + 1) = 2` is a unit in `ℚ`, `exp ℚ + 1` is invertible in `ℚ⟦X⟧`, so this is genuinely equivalent to $\sum_{n \ge 0} G_n t^n / n! = 2t / (e^t + 1)$.

2. **Standardness of `genocchi` and Mathlib's `bernoulli` convention:**
   - `genocchi n := 2 * (1 - 2 ^ n) * bernoulli n`.
   - Mathlib's `bernoulli : ℕ → ℚ` uses the convention $B_1 = -1/2$ ($\sum_{n \ge 0} B_n t^n / n! = t / (e^t - 1)$). Therefore $2(B(t) - B(2t)) = 2t/(e^t - 1) - 4t/(e^{2t} - 1) = 2t(e^t - 1)/(e^{2t} - 1) = 2t/(e^t + 1)$ has exponential generating coefficients $2(1 - 2^n) B_n$.
   - At $n = 1$: $2(1 - 2)(-1/2) = +1$, matching $[t^1]\,\frac{2t}{e^t + 1} = 1$. (Had $B_1^+ = +1/2$ been used with the same formula, $n = 1$ would have given $-1$.)
   - `genocchi_values` proves $G_0 = 0, G_1 = 1, G_2 = -1, G_3 = 0, G_4 = 1, G_5 = 0, G_6 = -3, G_7 = 0, G_8 = 17, G_9 = 0, G_{10} = -155$, and `genocchi_odd` proves $G_n = 0$ for odd $n \ge 3$. This is the standard signed Genocchi sequence (OEIS A036968 / A110501). Moreover, for $n = 2, 3, 4$, $G_{2n-2} = -1, 1, -3$ agrees directly with the coefficients of $x_0 x_1, x_0^3 x_1, x_0^5 x_1$ in $E_2, E_3, E_4$ (`OddDeterminationChecks.E_low`).

3. **Verification that `x₁` is `d₃` (`E` and `Duniv` in `OddDetermination.lean`):**
   - `Duniv : (MvPolynomial ℕ ℤ)⟦X⟧ˣ` is chosen via `exists_law_with_odd_coeffs` with odd-coefficient sequence `fun m => MvPolynomial.X m`.
   - `Duniv_spec` gives `constantCoeff Duniv = 1`, `Law Duniv`, and `∀ m, coeff (2 * m + 1) Duniv = MvPolynomial.X m`. Thus:
     - `m = 0`: `coeff 1 Duniv = X 0`, so $x_0 = d_1$;
     - `m = 1`: `coeff 3 Duniv = X 1`, so $x_1 = d_3$;
     - general `m`: `coeff (2m + 1) Duniv = X m`, so $x_m = d_{2m+1}$.
   - `E n := coeff (2 * n) Duniv`. Although `Duniv` uses `Classical.choose`, `even_coeff_eq_eval₂` proves that for every commutative ring $R$ with `∀ r : R, 2 * r = 0 → r = 0` and every unit $D \in R[[X]]^\times$ with `constantCoeff D = 1` and `Law D`, `coeff (2 * n) D` equals `E n` evaluated at `X m ↦ coeff (2 * m + 1) D`. Furthermore, `OddDeterminationChecks.E_unique` proves `E` is the *unique* sequence of polynomials in `ℤ[x₀, x₁, …]` with this property. Hence `x₁` unambiguously represents $d_3$ and `E n` unambiguously represents the universal polynomial for $d_{2n}$.

4. **Non-vacuity:**
   - `genocchi_coeff` has only the hypotheses `(n : ℕ) (hn : 2 ≤ n)`, satisfiable for every integer $n \ge 2$.
   - Neither side is trivially zero: `genocchi_values` shows $G_2 = -1, G_4 = 1, G_6 = -3, G_8 = 17, G_{10} = -155$ (and in fact $G_{2n-2} \ne 0$ for all $n \ge 2$).
   - `genocchi_coeff_two_check` cross-checks $n = 2$ against `OddDeterminationChecks.E_low` (derived from `H61Coefficients.coeff_tower`), and `genocchi_coeff_mutant` / `bernoulli_mutant` verify that perturbing $G_2$ to $G_2 + 1$ or $B_2$ is false.

### Findings (Step 1)
- None on statement adequacy of `genocchi_coeff` / `principle3_O3`. (Wording and proof-exposition items in the prose paragraph following `\leaninput{o3}` are recorded in Steps 3 and 5.)

## Step 2: Statement adequacy, the index (`PrinciplesOpenItems.lean`) and the six modules

### Files inspected (no shell commands run in this step)
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/PrinciplesOpenItems.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/SymmetricInvolution.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/OddDetermination.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/OddDeterminationChecks.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/CatalanInvolution.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/OddDescent.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/A2Design.lean`
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/Principles.lean`

### Theorem-by-theorem audit of `PrinciplesOpenItems.lean` (10 theorems)

1. **`principle3_O2` (`OddDeterminationChecks.O2`, quoted in `\leaninput{o2}`):**
   - **Lean statement:** There exists `E : ℕ → MvPolynomial ℕ ℤ` (outside `∀ R`, hence independent of the ring) such that:
     - `∀ n, E n ∈ MvPolynomial.supported ℤ {m : ℕ | m < n}` — in Mathlib, `supported ℤ s` is the `ℤ`-subalgebra generated by `{X m | m ∈ s}`, i.e. $\mathbb{Z}[x_0, \dots, x_{n-1}]$ (and $\mathbb{Z}$ for $n = 0$);
     - `∀ n, 1 ≤ n → E n ∈ Ideal.span (MvPolynomial.X '' {m : ℕ | 1 ≤ m})` — membership in the ideal $(x_1, x_2, \dots) \subset \mathbb{Z}[x_0, x_1, \dots]$;
     - for every `(R : Type u) [CommRing R]` satisfying `∀ r : R, 2 * r = 0 → r = 0` (`2` is not a zero divisor; note this excludes non-trivial rings of characteristic $2$ since $2 \cdot 1 = 0$ with $1 \ne 0$) and every unit `D : R⟦X⟧ˣ` with `constantCoeff D = 1` (every formal power series $1 + O(X)$ is uniquely a unit in `R⟦X⟧`) and `SymmetricInvolution.Law D`, `coeff (2 * n) D` equals `E n` evaluated at `m ↦ coeff (2 * m + 1) D` via `eval₂Hom (Int.castRingHom R)`.
   - **Comparison with text and `tab:settled`:** Exact match with Section 3 and row O2 of `tab:settled`.

2. **`principle3_O2_two_needed` (`OddDeterminationChecks.two_torsion_counterexample`, quoted in `\leaninput{o2}`):**
   - **Lean statement:** Over `ZMod 4`, there exist two units `D, D'` with constant coefficient `1`, both satisfying `Law`, with identical odd coefficients (`∀ m, coeff (2 * m + 1) D = coeff (2 * m + 1) D'`) and `coeff 2 D ≠ coeff 2 D'` (specifically `1 + 2 X²` and `1`).
   - **Comparison with text and `tab:settled`:** Exact match with Section 3 ("Over $\Z/4$ two solutions have the same odd coefficients and different $d_2$, so the hypothesis on $2$ cannot be dropped") and row O2 ("The hypothesis on $2$ is needed").

3. **`principle3_O2_odd_free` (`OddDetermination.exists_law_with_odd_coeffs`, not in `\leaninput{o2}`):**
   - **Lean statement:** Over *every* commutative ring `R` (no hypothesis on `2`) and for every sequence `c : ℕ → R`, there exists a solution `D : R⟦X⟧ˣ` with `constantCoeff D = 1`, `Law D`, and `∀ m, coeff (2 * m + 1) D = c m`.
   - **Comparison with text:** Stronger than what `main.tex` claims in prose (Section 3 only invokes the special case over $\mathbb{Z}[x_0, x_1, \dots]$ with $c_m = x_m$ used to construct `Duniv`).

4. **`principle3_O3` (`GenocchiCoefficient.genocchi_coeff`, quoted in `\leaninput{o3}`):**
   - Checked in Step 1; exact match with Section 3 and row O3 of `tab:settled`.

5. **`principle3_O3_generating_function` (`GenocchiCoefficient.genocchiSeries_mul`, quoted in `\leaninput{o3}`):**
   - Checked in Step 1; exact match with Section 3.

6. **`principle4_O5` (`OddDescent.descent_odd_c`, quoted in `\leaninput{o5}`):**
   - **Lean statement:** For `{c : ℤ} (hc : c % 2 = 1) {k : ℕ} (hk : k ≤ 7) (n : ℤ)`, `Principles.IsSumOfNormSq c k (16 * n) ↔ Principles.IsSumOfNormSq c k n`.
   - **Checks on `c % 2 = 1`, `IsSumOfNormSq`, and `k ≤ 7`:**
     - In Lean 4, `%` on `ℤ` is Euclidean remainder (`Int.emod`), so `c % 2 ∈ {0, 1}` for *all* integers `c` (including negative `c`, e.g. `(-3 : ℤ) % 2 = 1`), and `c % 2 = 1` holds iff `c` is an odd integer.
     - `Principles.IsSumOfNormSq c k n` asserts the existence of a list `l : List ℤ` of length `k` whose entries are values `a ^ 2 + a * b + c * b ^ 2` (`a, b : ℤ`) and whose squared entries sum to `n`. Because `0 = 0² + 0·0 + c·0²` is always a value, "exact length `k`" and "at most `k` terms" are equivalent (`k = 0` also holds since `16 * n = 0 ↔ n = 0`).
     - The bound `k ≤ 7` is sharp (`Principles.descent_eight_mutant` proves failure at `k = 8, c = 1, n = 137`), and `OddDescent.even_c_mutant` proves failure for even `c` (`c = 2, k = 4, n = 31`).
   - **Comparison with text and `tab:settled`:** Exact match with Section 4 and row O5 of `tab:settled` ("The descent of Proposition~\ref{prop:descent} for every odd $c$").

7. **`principle4_O6_moment_four` (`A2Design.moment_four`, quoted in `\leaninput{o6}`):**
   - **Lean statement:** Over *every* commutative ring `K` (no `72 ≠ 0` needed here), for `x : Fin k → Fin 3 → K` satisfying `A2Design.InSpan x` (`∀ j, x j 0 + x j 1 + x j 2 = 0`), `moment 4 x = 9 * ∑ j, dot3 (x j) (x j) ^ 2`.
   - **Check on `InSpan`:** Over *any* commutative ring `K`, $u_0 + u_1 + u_2 = 0 \iff u = u_0(1, 0, -1) + u_1(0, 1, -1)$, so `InSpan x` is literally the $K$-linear span of the $6k$ roots `rootAt K j r` of $A_2^k$ (requiring no division by $3$). Restricting to `InSpan` is mathematically essential because $A_2^k$ has rank $2k$ inside $K^{3k}$ (even for $k = 1$, vectors orthogonal to the root plane have zero moments and non-zero norm, whereas on `InSpan`, `moment_four_rank_one` gives `9 * dot x x ^ 2`).

8. **`principle4_O6` (`A2Design.not_four_design`, quoted in `\leaninput{o6}`):**
   - **Lean statement:** For `[CommRing K] {k : ℕ} (hk : 2 ≤ k) (h72 : (72 : K) ≠ 0)`, `¬ ∃ C : K, ∀ x : Fin k → Fin 3 → K, A2Design.InSpan x → moment 4 x = C * dot x x ^ 2`.
   - **Check on `72 ≠ 0`:** Sharp! For any $x \in \operatorname{InSpan}(K)$, each block $x_j = (a_j, b_j, -a_j-b_j)$ has `dot3 (x j) (x j) = 2(a_j^2 + a_j b_j + b_j^2) = 2 L_j`, so `moment 4 x - 9 * dot x x ^ 2 = 36 ∑ L_j^2 - 36 (∑ L_j)^2 = -72 ∑_{i < j} L_i L_j`. Thus whenever `(72 : K) = 0` (e.g. `K = ZMod 72`), `C = 9` *does* satisfy the identity for all `x ∈ InSpan`!
   - **Check on "not a 4-design":** Over `K = ℝ` (`A2Design.not_four_design_real`), the $6k$ indexed vectors `rootAt ℝ j r` are pairwise distinct of norm $\sqrt{2}$ in the $2k$-dimensional Euclidean subspace $V = \operatorname{InSpan}(\mathbb{R})$. If they formed a spherical $4$-design on $\sqrt{2}\,S(V)$, $O(V)$-invariance of the uniform measure on $S(V)$ and homogeneity of degree $4$ would force $\sum_\alpha (x \cdot \alpha)^4 = C |x|^4$ on $V$. `main.tex` (Abstract, Section 4, Table `tab:settled` row O6, and Table `tab:open` row O6b) explicitly states that only the fourth-moment identity and non-proportionality to $|x|^4$ (for `72 ≠ 0`) are proved in Lean, while the definition of a spherical design, the $3$-design property, and the statement on $E_8$ are **not** in Lean.

9. **`principle3_O10` (`CatalanInvolution.catalan_law`, quoted in `\leaninput{o10}`):**
   - **Lean statement:** `CatalanInvolution.Dcat R * (CatalanInvolution.Dcat R).subst (-X * CatalanInvolution.cat3 R) = 1`, where `Dcat R := 1 - X ^ 3 * cat3 R` and `cat3 R := (cat R).subst (X ^ 3)`.
   - **Comparison with `CatalanInvolution.lean`, Section 3 (`prop:catalan`), and `tab:settled`:** See Findings below (one minor GAP on `d_{15} = -14` numeral evaluation in Lean, and two NITs on what `principle3_O10` / `tab:settled` restate and cite).

10. **`principle3_O10_d6_mutant` (`CatalanInvolution.d6_mutant`, quoted in `\leaninput{o10}`):**
    - **Lean statement:** Negates `∀ D : (PowerSeries (PowerSeries ℤ))ˣ, constantCoeff D = 1 → D * D.subst (-X * D⁻¹) = 1 → coeff 6 D = -(2 * (coeff 1 D * coeff 5 D)) + coeff 1 D ^ 3 * coeff 3 D`. (`CatalanInvolution.d6_mutant_direct` also proves the negation over every `[Nontrivial R]`.)
    - **Comparison with text and `tab:settled`:** Exact match with dropping $-d_3^2$ from $d_6 = -d_3^2 - 2 d_1 d_5 + d_1^3 d_3$.

### Findings (Step 2)

- **GAP (Step 2.1 — minor, O10 coefficients up to $d_{15}$ in Lean):** Proposition~\ref{prop:catalan} asserts *"Its coefficients $d_0, d_1, \dots, d_{15}$ are $1, 0, 0, -1, 0, 0, -1, 0, 0, -2, 0, 0, -5, 0, 0, -14$"*, and Section 3 / Table `tab:settled` row O10 say *"the proposition and the killing of the mutant are now in Lean (`CatalanInvolution.lean`, A)"* / *"Proposition~\ref{prop:catalan}, and the killing of the text's mutant of $d_6$"*. In `CatalanInvolution.lean`, `coeff_Dcat` proves the general closed formula in terms of `catalan ((n - 3) / 3)` for all $n$, and `constantCoeff_Dcat` + `catalan_coeffs` evaluate $d_0, d_1, d_2, d_3, d_4, d_5, d_6, d_9, d_{12}$ to numerals, stopping at $d_{12} = -5$; no theorem in `CatalanInvolution.lean` evaluates $d_7, d_8, d_{10}, d_{11}, d_{13}, d_{14} = 0$ or $d_{15} = -14$ (though $d_0, \dots, d_{15}$ are checked in exact arithmetic by `catalan_involution.py` and `build_paper.py:catalan_check()`).
- **NIT (Step 2.2 — `principle3_O10` states `catalan_law` rather than `catUnit_law`):** In `PrinciplesOpenItems.lean` (and hence `\leaninput{o10}`), `principle3_O10` restates `Dcat R * (Dcat R).subst (-X * cat3 R) = 1` without restating `Dcat_mul_cat3 : Dcat R * cat3 R = 1` (or `catUnit_law : Law (catUnit R)`) or `catalan_involution`. In `CatalanInvolution.lean` itself all three (`Dcat_mul_cat3`, `catalan_involution`, `catUnit_law`) are proved, so the underlying module proves the law $D(u)\,D(-u/D(u)) = 1$, not merely $D(u)\,D(-u\,C(u^3)) = 1$.
- **NIT (Step 2.3 — incomplete theorem citations in the `Lean` column of Table `tab:settled`):** In Table `tab:settled`, rows O2, O6, and O10 each state two theorems in the "statement, as proved" column but name only one index theorem in the "Lean" column: row O2 omits `\lean{principle3\_O2\_two\_needed}`, row O6 omits `\lean{principle4\_O6\_moment\_four}`, and row O10 omits `\lean{principle3\_O10\_d6\_mutant}`.

## Step 3: The written proof of O3 in Section 3 of `main.tex`

### Files inspected (no shell commands run in this step)
- `W/docs/elenchus/autoresearch/paper_principles/main.tex` (Section 3, paragraph following `\leaninput{o3}`)
- `W/dualscale/lean/DualScale/Elenchus/Autoresearch/GenocchiCoefficient.lean`
- `W/docs/elenchus/autoresearch/programme/PRINCIPLES.md`

### Step-by-step verification and correspondence with `GenocchiCoefficient.lean`

1. **Dual-number linearisation (`Dd`, `Wd`, `Dd_mul_Wd`, `law_Dd`):**
   - *Written claim:* Over $A = \mathbb{Q}[a][\varepsilon]/(\varepsilon^2)$, if $\delta$ solves $\delta(u) + (1 + au)\,\delta(-u/(1 + au)) = 0$, then $D = 1 + au + \varepsilon\delta$ satisfies $D(u)\,D(-u/D(u)) = 1$.
   - *Verification:* Assuming $\delta \in \mathbb{Q}[a][[u]]$ (i.e. $\varepsilon$-free coefficients; note that setting $u = 0$ in the linearised equation already forces $2\delta(0) = 0 \implies \delta(0) = 0$ over $\mathbb{Q}[a]$), write $D_0 = 1 + au$ and $W_0 = D_0^{-1} = \sum_{n \ge 0} (-a)^n u^n$. Since $\varepsilon^2 = 0$, $D^{-1} = W_0 - \varepsilon \delta W_0^2$, so $-u/D(u) = \varphi_0(u) + \varepsilon u \delta W_0^2$ with $\varphi_0(u) = -u/(1 + au)$. Because $\delta$ has $\varepsilon$-free coefficients and $\varepsilon^2 = 0$, $\varepsilon \delta(-u/D(u)) = \varepsilon \delta(\varphi_0(u))$. Hence
     $$D(-u/D(u)) = 1 + a(-u W_0 + \varepsilon u \delta W_0^2) + \varepsilon \delta(\varphi_0(u)) = W_0 + \varepsilon\bigl(a u \delta W_0^2 + \delta(\varphi_0(u))\bigr),$$
     and multiplying by $D_0 + \varepsilon \delta(u)$ gives
     $$D(u)\,D(-u/D(u)) = 1 + \varepsilon\Bigl(\delta(u) W_0(1 + au) + (1 + au)\,\delta(\varphi_0(u))\Bigr) = 1 + \varepsilon\Bigl(\delta(u) + (1 + au)\,\delta(-u/(1 + au))\Bigr).$$
   - *Lean match:* Correct and matches `GenocchiCoefficient.lean` (`TrivSqZeroExt (Polynomial ℚ) (Polynomial ℚ)`, projection `π`, `series_eps_mul`, `Dd_mul_Wd`, `law_Dd`, instantiated directly on `delta aa`).

2. **Series $\delta(u)$ solving the linearised equation (`coeff_W0_pow`, `coeff_T`, `coeff_T_mon`, `term_eq`, `genocchi_star`, `delta_star`):**
   - *Written claim:* $\delta(u) = u^3 + \sum_{n \ge 2} G_{2n-2}\,a^{2n-3} u^{2n}$ solves the linearised equation: *"in degree $m + 2$ it reads $a^{m-1}\bigl(G_m + (-1)^m \sum_k \binom{m}{k} G_k\bigr) = 0$, which is the recursion of the Genocchi numbers for even $m$ and $G_m = 0$ for odd $m \ge 3$."*
   - *Verification:* Since $G_0 = 0$, $G_1 = 1$, and $G_{2r-1} = 0$ for $r \ge 2$, we can write $\delta(u) = \sum_{k \ge 1} G_k a^{k-1} u^{k+2}$. Degrees $0, 1, 2$ vanish because $\delta(u) = O(u^3)$. For $m \ge 1$ (degree $m + 2 \ge 3$), $(1 + au)(-u/(1 + au))^{k+2} = (-1)^k u^{k+2} (1 + au)^{-(k+1)}$, whose $u^{m+2}$-coefficient (for $1 \le k \le m$) is $(-1)^k \binom{m}{k} (-a)^{m-k}$; multiplying by $G_k a^{k-1}$ gives $(-1)^m \binom{m}{k} G_k a^{m-1}$ (and the $k = 0$ term is $0$ since $G_0 = 0$). Adding $[u^{m+2}]\delta(u) = G_m a^{m-1}$ indeed yields $a^{m-1}\bigl(G_m + (-1)^m \sum_{k=0}^m \binom{m}{k} G_k\bigr)$.
   - *Gap in the written explanation of why the bracket vanishes:* See **GAP (Step 3.1)** below ($m = 0$ has $a^{-1}$; $m = 1$ is omitted; odd $m \ge 3$ needs **both** the Genocchi recursion and $G_m = 0$). In Lean (`genocchi_star` and `delta_star`), all cases ($n = 0$, $n = 1$, and $n = m + 2$ split into $m$ even, $m = 1$, and odd $m > 1$, with natural subtraction `0 - 1 = 0` harmless at $m = 0$ because $G_0 = 0$) are handled completely and rigorously.

3. **Evaluation of $E_n$ at $(a, \varepsilon, 0, 0, \dots)$ (`two_torsion`, `evalA`, `evalA_X`, `coeff_evalA`, `E_coeff_linear`, `genocchi_coeff`):**
   - *Written claim:* The odd coefficients (of $D$) are $a, \varepsilon, 0, 0, \dots$, so its even coefficients are $E_n(a, \varepsilon, 0, \dots)$; since $\varepsilon^2 = 0$, the $\varepsilon$-linear part of $E_n(a, \varepsilon, 0, \dots)$ is $\varepsilon \sum_k c_k a^k$ where $c_k$ is the coefficient of $x_0^k x_1$ in $E_n$, and comparing with $d_{2n} = \varepsilon G_{2n-2} a^{2n-3}$ ($n \ge 2$) gives $c_{2n-3} = G_{2n-2}$.
   - *Verification:* Because $A$ is a $\mathbb{Q}$-algebra, $2$ is not a zero divisor in $A$ (`two_torsion`, unspoken in the prose sketch), and $D(0) = 1$ (`constantCoeff_Dd`), so `even_coeff_eq_map` applies. Because $A = \mathbb{Q}[a] \oplus \varepsilon\mathbb{Q}[a]$ is a free $\mathbb{Q}[a]$-module with basis $\{1, \varepsilon\}$ and $a$ is an indeterminate over $\mathbb{Q}$, extracting the $\varepsilon$-component and the coefficient of $a^{2n-3}$ yields $c_{2n-3} = G_{2n-2}$ (and $c_k = 0$ for $k \ne 2n - 3$, proved in `E_coeff_linear`). Matches `GenocchiCoefficient.lean`.

### Findings (Step 3)

- **GAP (Step 3.1 — incomplete case analysis in the written sketch of `genocchi_star`):** In Section 3, the sentence *"in degree $m + 2$ it reads $a^{m-1}\bigl(G_m + (-1)^m\sum_k \binom{m}{k} G_k\bigr) = 0$, which is the recursion of the Genocchi numbers for even $m$ and $G_m = 0$ for odd $m \ge 3$"* has three gaps as a written argument (none present in `GenocchiCoefficient.lean`):
  1. At $m = 0$ (degree $2$), $a^{m-1} = a^{-1} \notin \mathbb{Q}[a]$ (degrees $0, 1, 2$ actually vanish because $\delta(u) = O(u^3)$, so $m \ge 1$ is the relevant range).
  2. The odd case $m = 1$ (degree $3$) is omitted ($G_1 - (G_0 + G_1) = -G_0 = 0$).
  3. For odd $m \ge 3$, $(-1)^m = -1$, so $G_m + (-1)^m \sum_{k=0}^m \binom{m}{k} G_k = G_m - \sum_{k=0}^m \binom{m}{k} G_k$; this does **not** vanish merely because $G_m = 0$ (the sum includes non-zero terms for $k = 1$ and even $k$), rather it vanishes by combining the Genocchi recursion $\sum_{k=0}^m \binom{m}{k} G_k + G_m = 0$ ($m \ne 1$) with $G_m = 0$, exactly as `GenocchiCoefficient.genocchi_star` does.
- **NIT (Step 3.2 — pronoun antecedent and unspoken hypotheses in the O3 paragraph):**
  1. *"Its odd coefficients are $a, \varepsilon, 0, 0, \dots$"*: the grammatical antecedent of "Its" is $\delta(u)$ (whose odd coefficients are $0, 1, 0, 0, \dots$), whereas these are the odd coefficients of $D(u) = 1 + au + \varepsilon\delta(u)$.
  2. The first sentence leaves implicit that $\delta \in \mathbb{Q}[a][[u]]$ (no $\varepsilon$ in $\delta$), and the application of $E_n$ leaves implicit that $2$ is not a zero divisor in $A$.
  3. *"The proof follows the written argument, with two changes of route"* refers to an external unquoted sketch without naming the two changes (whereas `GenocchiCoefficient.lean` line 50 says *"with one change of route in step 2"*).

## Step 4: O1 (Mordell integral identification, independent computation, and Section 1 audit)

### Commands run in this step
1. `mkdir -p /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw && taskset -c 2,3 nice -n 19 $HOME/xdev/AutoevolveAI/.venv/bin/python -I /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/scripts/v2_o1_quad.py > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/v2_o1_quad.txt 2>&1` — **exit code 0**
2. `taskset -c 2,3 nice -n 19 $HOME/xdev/AutoevolveAI/.venv/bin/python -I /mnt/data/xdev-cache/agora-wt/agy-journal-v1/docs/elenchus/autoresearch/programme/o1_mordell/o1_check.py > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/o1_check_run.txt 2>&1` — **exit code 0** (49 s)

### Hand re-derivation of the change of variables
1. **Consistency of $w = \sqrt{t/15}$ with the H88 asymptotic series:** Termwise integration of $\sum_{k \ge 0} g_k (wx)^{2k}/(2k)!$ against $\pi^{-1/2} e^{-x^2}$ on $\mathbb{R}$ gives $\sum_{k \ge 0} g_k (w^2/4)^k / k!$, which matches $\sum_{k \ge 0} g_k (t/60)^k / k!$ precisely when $w^2 / 4 = t / 60 \iff w = \sqrt{t/15}$.
2. **Hyperbolic identity:** With $z = 5y$, $\cosh(15y) = \cosh(3z) = \cosh z\,(4\cosh^2 z - 3) = \cosh(5y)\,(2\cosh(10y) - 1)$. Since $\cosh(5y) \ge 1$ and $2\cosh(10y) - 1 \ge 1$ on $\mathbb{R}$,
   $$\frac{\cosh 3y}{2\cosh 10y - 1} = \frac{\cosh 3y \cosh 5y}{\cosh 15y} = \frac{\cosh 8y + \cosh 2y}{2\cosh 15y}.$$
3. **Folding and substitution:** By evenness of the integrand on $\mathbb{R}$, $\int_{-\infty}^\infty = 2 \int_0^\infty$ cancels the factor $2$ in $2\cosh(15wx)$:
   $$J(t) = \frac{1}{\sqrt{\pi}} \int_0^\infty e^{-x^2}\,\frac{\cosh(8wx) + \cosh(2wx)}{\cosh(15wx)}\,dx.$$
   Put $\alpha = 10t > 0$, $r = 2/5$, and $x = \sqrt{15t}\,u = \sqrt{3\alpha/2}\,u$ on $[0, \infty)$ ($dx = \sqrt{3\alpha/2}\,du$). Then $\pi^{-1/2}\sqrt{15t} = \sqrt{3\alpha/(2\pi)}$, $x^2 = \frac{3}{2}\alpha u^2$, and $wx = \sqrt{t/15}\sqrt{15t}\,u = tu = \frac{\alpha}{10}u$, so $15wx = \frac{3}{2}\alpha u$, $8wx = \frac{4}{5}\alpha u = -(3r - 2)\alpha u$, and $2wx = \frac{1}{5}\alpha u = (3r - 1)\alpha u$. Because $\cosh$ is even, $\cosh(8wx) = \cosh((3r-2)\alpha u)$, giving
   $$J(t) = \sqrt{\frac{3\alpha}{2\pi}} \int_0^\infty e^{-3\alpha u^2/2}\,\frac{\cosh((3r-2)\alpha u) + \cosh((3r-1)\alpha u)}{\cosh(3\alpha u/2)}\,du = \sqrt{\frac{3\alpha}{2\pi}}\,J_{\mathrm{McI}}\!\left(\frac{2}{5}, \alpha\right).$$
4. **Analytical error bounds in `o1_check.py`:** Verified by hand. On $|\operatorname{Im} z| \le d = \pi/(60w)$ (half the distance to the first pole $\pi/(30w)$ of $1/\cosh(15wz)$), $|15wb| \le \pi/4$ gives $|\cosh(15wz)|^2 = \sinh^2(15wx) + \cos^2(15wb) \ge \sinh^2(15wx) + \frac{1}{2} \ge \frac{1}{2}\cosh^2(15wx)$, while $|\cosh(3wz)\cosh(5wz)| \le \cosh(3wx)\cosh(5wx) \le \cosh(15wx)$, yielding $\int_{\mathbb{R}} |f(x \pm id)|\,dx \le \sqrt{2}\,e^{d^2} = M_b$ and Poisson trapezoid discretisation error $\le 2 M_b / (e^{2\pi d/h} - 1)$. By monotonicity of $e^{-x^2}$ on $[0, \infty)$, the two-sided sum truncation beyond $X = Kh$ satisfies $2h\sum_{k > K} f(kh) \le \frac{2}{\sqrt{\pi}} \int_X^\infty e^{-x^2}\,dx \le \frac{2}{\sqrt{\pi}} \frac{e^{-X^2}}{2X} = \frac{e^{-X^2}}{X\sqrt{\pi}}$. All series majorants (`psi1`, `phi01`, `M_mcintosh`, `N_mcintosh` with $\cos(4\pi/5) < 0$) are likewise valid.

### Independent computation and `o1_check.py` reproduction
- **`OUT/scripts/v2_o1_quad.py`** (60-digit precision; finite-interval mapping $x = \tan\theta$ on $(0, \pi/2)$ with Gauss–Legendre quadrature for $J(t)$, against Tanh–Sinh quadrature on $[0, \infty)$ for $\sqrt{3\alpha/(2\pi)}\,J_{\mathrm{McI}}(2/5, \alpha)$, at two fresh points $t = 11/7$ and $t = 2/9$):
  - $t = 11/7$: both evaluate to `0.3887042537624493867445057590193729359827675529589418` ($|\Delta J| = 0.0$ at 60 working digits; $|(F)\text{ residual}| = 4.67 \times 10^{-61}$; $|(L)\text{ residual}| = 6.20 \times 10^{-62}$).
  - $t = 2/9$: both evaluate to `0.7022084191970589206271120232067242827348169645064323` ($|\Delta J| = 0.0$ at 60 working digits; $|(F)\text{ residual}| = 6.22 \times 10^{-61}$; $|(L)\text{ residual}| = 0.0$).
- **`o1_check.py` re-run (`OUT/raw/o1_check_run.txt`):** Reproduced `o1_check_output.txt` identically across all 5 points ($t = 3, 7/10, 1/3, 13/2, 5/4$), with certified upper bounds $\le 1.3 \times 10^{-86}$ on $(F)$ and $\le 4.43 \times 10^{-87}$ on $(L)$, all 20 interval controls and 4 float controls failing as required, exit code 0.

### Literature judgment (from the verifier's own knowledge only — no network used) and faithfulness of Section 1
- Judged strictly from internal mathematical knowledge (without network access): McIntosh (*Canad. J. Math.* 64, 2012, "The $H$ and $K$ family of mock theta functions", Section 4) indeed restates the Gordon–McIntosh (*Ramanujan J.* 7, 2003) modular transformation law for the universal mock theta function $M(x, q) = \sum_{n \ge 0} q^{n(n+1)}/((x;q)_{n+1}(q/x;q)_{n+1})$ in terms of $N(y, q_1^4)$ and the Mordell integral $J(r, \alpha)$ in the exact form used by `o1_check.py`. At $r = 2/5$ and $Q = q^{10} = e^{-10t}$, $\frac{3}{2}r(1-r) - \frac{1}{24} = \frac{191}{600}$, so $Q^{191/600} M(Q^{2/5}, Q) = q^{11/60} q^3 M(q^4, q^{10})$. Moreover, from Hickerson (*Invent. Math.* 94, 1988, proof of Ramanujan's fifth-order mock theta conjectures), $\psi_1(q)$ and $q^3 M(q^4, q^{10}) = q^3 g_3(q^4, q^{10})$ indeed differ by a classical theta quotient, consistent with the text's remark that the remaining integral-free relation *"has the shape of a mock theta conjecture"* and its explicit disclaimer that neither Gordon–McIntosh (2003), Watson (1937), nor Hickerson (1988) was read and no novelty is claimed.
- The paragraph in Section 1 is faithful on what was read vs not read and on the numerical results, subject to one exposition GAP and one NIT below.

### Findings (Step 4)

- **GAP (Step 4.1 — $J(t)$ is never defined in `main.tex`, and $x = \sqrt{15t}\,u$ clashes with the only $x$ on the page):** `main.tex` never writes the integral definition $J(t) = \pi^{-1/2}\int_{\mathbb{R}} e^{-x^2}\,\frac{\cosh(3wx)}{2\cosh(10wx) - 1}\,dx$ ($w = \sqrt{t/15}$): the preceding paragraph only says *"with $J$ an integral of Mordell's type"* and introduces $\cosh 3y / (2\cosh 10y - 1)$ as an exponential generating function in $y$ without linking $y = \sqrt{t/15}\,x$ to $J(t)$. Then the O1 paragraph defines McIntosh's integral as $J(r, \alpha) = \int_0^\infty e^{-3\alpha x^2/2}\cdots dx$ (overloading the letter $J$ and using $x$ for McIntosh's integration variable) and immediately writes *"the identity $\cosh 15y = \cosh 5y\,(2\cosh 10y - 1)$, which turns the kernel of $J(t)$ into $(\cosh 8y + \cosh 2y)/(2\cosh 15y)$, and the change of variable $x = \sqrt{15t}\,u$ give $J(t) = \sqrt{3\alpha/2\pi}\,J(2/5, \alpha)$"*. Without the definition of $J(t)$ in `main.tex`, the derivation cannot be checked from the paper text alone, and $x$ in $x = \sqrt{15t}\,u$ conflicts with $x$ in $J(r, \alpha)$ (where $x$ is $u$).
- **NIT (Step 4.2 — factor $e^{11t/60}$ in *"with the same sign and the same factor"* and dual argument $p$ in the residual relation):** In `main.tex`, the displayed formula for $\psi_1(e^{-t})$ is not pre-multiplied by $q^{11/60} = e^{-11t/60}$, so its correction term is $-e^{11t/60} J(t)$, whereas Gordon–McIntosh's law already has $Q^{191/600} = q^{11/60} q^3$ on the left and integral term $-\sqrt{3\alpha/2\pi}\,J(2/5, \alpha) = -J(t)$; the factors match *after* multiplying the $\psi_1$ display by $q^{11/60} = e^{-11t/60}$ (as `o1_mordell/README.md` §1 `(F')` and §8 note). Also, *"a combination of $\phi_0$, $\phi_1$ and McIntosh's function $N$"* leaves unstated that $\phi_0(-p^2)$, $p^{-4/5}\phi_1(-p^2)$, and $N(e^{4\pi i/5}, p^{2/5})$ are evaluated at the dual base $p = e^{-\pi^2/t}$ and multiplied by $\sqrt{\pi/t}\,e^{\pi^2/(60t)}$.

## Step 5: Wording of the diff and of `round9.tex`, counts/dates against `generated/facts.tex`, and written proofs of Round 9

### Files inspected (after generating `generated/` in Step 6)
- `OUT/main_tex_v01_to_v1.diff`
- `W/docs/elenchus/autoresearch/paper_principles/round9.tex`
- `W/docs/elenchus/autoresearch/paper_principles/round9_facts.py`
- `W/docs/elenchus/autoresearch/paper_principles/paper.json`
- `W/docs/elenchus/autoresearch/paper_principles/verification.json`
- `W/docs/elenchus/autoresearch/paper_principles/generated/facts.tex`
- `W/docs/elenchus/autoresearch/paper_principles/generated/tables.tex`
- `W/docs/elenchus/autoresearch/paper_principles/generated/refs.bib`
- `W/docs/elenchus/autoresearch/register/make_register.py`
- `W/docs/elenchus/autoresearch/results/H89.json` through `H109.json` (spot-checked H89–H109)

### Command run in this step
- `taskset -c 2,3 nice -n 19 git -C /mnt/data/xdev-cache/agora-wt/agy-journal-v1 log -n 10 --oneline` (read-only) — **exit code 0**

### Audit of the two written proofs in `round9.tex` (Propositions `prop:stacking` and `prop:zsix`)
1. **Proposition `prop:stacking` and Remark `rem:energy` (§6.3):**
   - Checked step by step: Fourier inversion on $\mathbb{Z}/L$ gives $\rho_k(s) = \sum_{j \in \mathbb{Z}/L} w_j \cos(2\pi jk/L)$ with $w_j \ge 0$, $\sum_j w_j = \rho_0 = 1$, $w_0 \ge 1/3$ (Cauchy–Schwarz on 3 frequencies summing to $1$), and $\sum_j w_j \cos(2\pi j/L) = \rho_1 = 0$ (since $s_i \ne s_{i+1}$ and $L \ge 2$).
   - Jacobi's triple product on $z = e^{i\theta}$ ($u = \cos\theta$) gives $\Theta(u) = \prod_{n \ge 1}(1 - x^{2n})(1 + 2x^{2n-1}u + x^{4n-2})$. For $0 < x < 1$ and $u \in [-1, 1]$, each factor $h_n(u)$ satisfies $h_n(u) \ge (1 - x^{2n})(1 - x^{2n-1})^2 > 0$, $h_n'(u) > 0$, $h_n''(u) = 0$. Writing $\Theta = f g$ with $f = h_1 h_2$ ($f > 0, f' > 0, f'' > 0$ on $[-1, 1]$) and $g = \prod_{n \ge 3} h_n$ ($g > 0, g' \ge 0, g'' \ge 0$ on $[-1, 1]$ by local uniform convergence of the holomorphic partial products), $\Theta'' = f'' g + 2 f' g' + f g'' \ge f'' g > 0$, so $\Theta$ is strictly convex on $[-1, 1]$.
   - Writing the pushforward measure $\mu = \frac{1}{3}\delta_1 + \frac{2}{3}\nu$ ($\nu \ge 0$ since $\mu(\{1\}) = w_0 \ge 1/3$, $\nu([-1,1]) = 1$, mean $-1/2$), Jensen gives $S(s) \ge \frac{1}{3}\Theta(1) + \frac{2}{3}\Theta(-1/2) = S(ABC)$, and the chord bound $\Theta(u) \le \frac{1+u}{2}\Theta(1) + \frac{1-u}{2}\Theta(-1)$ integrated against mean-$0$ $\mu$ gives $S(s) \le \frac{1}{2}\Theta(1) + \frac{1}{2}\Theta(-1) = S(AB)$. Strict convexity characterizes equality ($s_{i+3} = s_i$ forces $3 \mid L$ because $\gcd(L, 3) = 1$ would give $s_{i+1} = s_i$; similarly $s_{i+2} = s_i$ forces $2 \mid L$). **Proof is sound and complete.**
   - Remark `rem:energy` (layer decomposition using $\theta_{-\tau} = \theta_\tau$, $\theta_0(\alpha) > \theta_\tau(\alpha)$ via Poisson summation, and extension to completely monotone functions of $r^2$ via Bernstein's theorem when the lattice sums converge) is also sound, and properly notes that Poisson summation is not in Lean (O9) and makes no claim of novelty relative to Bétermin–Petrache (2017).

2. **Proposition `prop:zsix` (§6.4):**
   - Re-derived $F(s) = \sum_{n \ge 1} (-1)^n r_6(n) n^{-s} = -16(1 - 2^{3-s}) L(s, \chi_{-4})\zeta(s-2) + 4(1 - 2^{1-s})\zeta(s) L(s-2, \chi_{-4})$ from Jacobi's six-square theorem $r_6(n) = 16\sum_{d \mid n}\chi_{-4}(n/d)d^2 - 4\sum_{d \mid n}\chi_{-4}(d)d^2$: exact.
   - On $\operatorname{Re} s > 3$, $\operatorname{Re}(s - 2) > 1$, so all four series $\zeta(s), \zeta(s-2), L(s, \chi_{-4}), L(s-2, \chi_{-4})$ have absolutely convergent, non-vanishing Euler products, and $F(s) = 0 \iff Q(s) = 4$.
   - Re-derived the Euler-factor cancellations at $p \equiv 1 \pmod 4$, the $p = 2$ factor $f_2(z) = \frac{(1-2z)(1-4z)}{(1-8z)(1-z)} = 1 + \sum_{n \ge 1}\frac{3(8^n - 1)}{7} z^n$, the $p \equiv 3 \pmod 4$ factors $g_p(y) = \frac{(1-y)(1+p^2 y)}{(1+y)(1-p^2 y)} = 1 + 2(p^2 - 1)\sum_{n \ge 1}\frac{p^{2n} - (-1)^n}{p^2 + 1} y^n$ (strictly positive coefficients for $n \ge 1$), and the closed form of $M(\sigma) = f_2(2^{-\sigma})\prod_{p \equiv 3\,(4)} g_p(p^{-\sigma})$ (including the squared factors $(1 - 2^{2-\sigma})^2/(1 - 2^{-\sigma})^2$ arising from adjusting the $p = 2$ factor of $\zeta(\sigma-2)/\zeta(\sigma)$): exact.
   - Checked non-vanishing on $\operatorname{Re} s = \sigma^*$ ($2^{-it} = 1$ and $3^{-it} = -1 \implies 3^{2a} = 2^{2b+1}$ in $\mathbb{Q}^\times$, impossible by $2$-adic valuation) and existence of zeros in $\operatorname{Re} s > \sigma^* - \varepsilon$ via continuous-time Kronecker density (using $\mathbb{Q}$-linear independence of $\{\log 2\} \cup \{\log p : p \equiv 3\,(4),\, p \le P\}$) and Rouché's theorem on a small disk around $\sigma^*$ where $Q^*(s) - 4$ has an isolated zero: **proof is sound and complete.**

### Counts, dates, bibliography, and novelty disclaimers
- All totals in `generated/facts.tex` and `generated/tables.tex` are internally consistent (`NHyp = 109 = 33 + 47 + 20 + 9` across `NRounds = 9`; Round 9 `21 = 11 + 5 + 2 + 3`; `NModulesCI = 18` with `68 + 175 + 145 + 51 = 439` audited declarations across `NLedgers = four` ledgers; open-statement arithmetic in Abstract: 10 in v0.1 $\to$ 5 settled with O6 split into O6 + O6b $\to$ 6 in `tab:open` + 8 in `tab:open9`).
- All 20 bibliography entries in `generated/refs.bib` were checked from internal knowledge (no network) and carry honest notes on which sources were read vs not read.
- **No claims of novelty** are made anywhere in `main.tex`, `round9.tex`, or the new Lean modules.

### Findings (Step 5)

- **ERROR (Step 5.1 — H99 convergent multiplier modulus in `round9.tex` §6.1, line 56):** From $P_{m-2} = 0$, $Q_{m-1} = 0$, $P_{m-1} Q_{m-2} = -1$, and $N^2 - 3N + 1 = 0$ for $N = P_{m-1}(x) P_{m-1}(x^{-1}) = |P_{m-1}(\zeta)|^2$, `round9.tex` states: *"So the convergents are multiplied by a number of modulus the golden ratio or its inverse every $m$ steps: two limit states, $0$ and $\infty$."* Because the roots of $N^2 - 3N + 1 = 0$ are $N = \frac{3 \pm \sqrt{5}}{2} = \varphi^{\pm 2}$ ($\varphi = \frac{1+\sqrt{5}}{2}$), it is $|P_{m-1}(\zeta)| = \sqrt{N}$ that equals $\varphi$ or $\varphi^{-1}$. Since $P_{n+m} = P_{m-1} P_n$ and $Q_{n+m} = Q_{m-2} Q_n = -P_{m-1}^{-1} Q_n$, the **convergents** $C_n = P_n / Q_n$ (on residue classes with $P_n, Q_n \ne 0$) satisfy $C_{n+m} = (P_{m-1}/Q_{m-2})\,C_n = -P_{m-1}^2\,C_n$, so they are multiplied every $m$ steps by a number of modulus **$N = \varphi^2$ or $\varphi^{-2}$** (the *square* of the golden ratio or its inverse; e.g. at $m = 5, \zeta = e^{2\pi i/5}$, $C_{5(k+1)}/C_{5k} = -\varphi^2 = -(3+\sqrt{5})/2$), not $\varphi$ or $\varphi^{-1}$.
- **ERROR (Step 5.2 — exact value `1/6` printed for `-U_s(1/20)/(1/20)^4` in `round9.tex` §6.3, line 171 / `round9_facts.py` line 148):** `round9.tex` states that the second sum of Proposition~\ref{prop:stacking} has *"its smallest absolute value divided by $x^4$ being $1/6$ (word `ABABABABABAC`, $x = 1/20$)"*. For $s = \text{ABABABABABAC}$ ($L = 12$), $[2 \mid k] - \rho_k(s)$ is $0$ for odd $k$ and for $12 \mid k$, and $1/6$ for all other even $k$, so $-U_s(x)/x^4 = \frac{1}{6}(1 + x^{12} + x^{32} + x^{60} + \cdots) > \frac{1}{6}$ strictly for every $x \in (0, 1)$. At $x = 1/20$, $-U_s(1/20)/(1/20)^4 = \frac{1}{6} + \frac{1}{6 \cdot 20^{12}} + \cdots \approx \frac{1}{6} + 4.07 \times 10^{-17} \ne \frac{1}{6}$ ($1/6$ is the $x \to 0^+$ limit; `round9_facts.py` snapped the display float `0.1666666666666667` of `H104.json` to `1/6` via `Fraction(...).limit_denominator(1000)` with a $10^{-12}$ check).
- **ERROR (Step 5.3 — stale version `"0.1"` in `paper.json`, false past-tense CI run claim in Section 11, anachronistic macros in Section 2, and hardcoded `"the two ledgers"` in Section 12):**
  1. `paper.json` still has `"paper_version": "0.1, draft, not published"`, so the title block prints `(version 0.1, draft, not published)` while the Abstract and Sections 2, 3, 4, 11 refer to *"Version 0.1"* in the past tense as an earlier document lacking Round 9 and the new Lean modules.
  2. Section 11 (`main.tex` diff line 734) states *"The new modules **were built** by the producer on one machine **and by the workflow of Section~\ref{sec:lean}**"*, contradicting Section 12 (`\CISentence`: *"It has not yet run on a hosted runner for the commit this text was built from"*) and the absence of `ci_run.json` on commit `9d0f9f1`.
  3. Section 2 (`main.tex` lines 164–180, historical paragraph *27 December 2026: round 8, the register, the principles*) uses the current repository macros `\NHyp{}` (109), `\NFalse{}` (20), `\NCorr{}` (21), and `\NModulesCI{}` (18), falsely asserting that at Round 8 / release v4.2 (before Round 9 and before Version 0.1) the register had 109 hypotheses (20 refuted, 21 correction rows; v4.2 actually had 88, 18, 19) and that release v4.2 extended `lean-autoresearch` to the 18 modules of Table 2 (v4.2 actually had 10; modules 11–18 were added after Version 0.1, as stated two paragraphs later).
  4. Section 12 (`main.tex` line 790, `\paragraph{Machines.}`) expands `\NModulesCI{}` to `18` alongside hardcoded *"the two ledgers"* instead of `\NLedgers{} ledgers` (`four` ledgers).
- **NIT (Step 5.4 — stale v0.1 wording on O1 in `round9.tex` and on ruled boxes in `main.tex` Section 1):**
  1. `round9.tex` (§6.2, lines 80 and 91) still states *"open statement O1 asks whether that correction is the Mordell integral of `\cite{Watson1937,GordonMcIntosh2003}` ... O1 stays open, now for both functions"*, whereas in v1 `main.tex` (Section 1 and Table `tab:open`) already identified the $\psi_1$ integral term via `McIntosh2012HK`, revised O1 to the integral-free relation for $\psi_1$ alone, and placed $\psi_0$ under N1.
  2. `main.tex` Section 1 (`\paragraph{The Lean quotations.}`, line 129) still says *"The ruled boxes copy statements verbatim from `Principles.lean` ...: 30 statements"*, omitting that five new ruled boxes (`o2`, `o3`, `o5`, `o6`, `o10`) copy statements from `PrinciplesOpenItems.lean`.

## Step 6: The builder (`build_paper.py` and `test_build_paper.py`)

### Commands run in this step
1. `cd /mnt/data/xdev-cache/agora-wt/agy-journal-v1 && taskset -c 2,3 nice -n 19 python3 docs/elenchus/autoresearch/paper_principles/build_paper.py --no-tex > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/build_paper_no_tex.txt 2>&1` — **exit code 0**
2. `cd /mnt/data/xdev-cache/agora-wt/agy-journal-v1 && taskset -c 2,3 nice -n 19 python3 docs/elenchus/autoresearch/paper_principles/test_build_paper.py > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/test_build_paper.txt 2>&1` — **exit code 0**

### Last lines of output
- **`build_paper.py --no-tex`** (`--no-tex` is accepted; full output in `OUT/raw/build_paper_no_tex.txt`):
  ```text
  lean scan: 149 files of the two packages, no sorry, admit, native_decide or axiom declaration
  generated: {"facts": {"PaperVersion": "0.1, draft, not published", "TreeState": "commit \\lean{9d0f9f1} of the repository", "NHyp": 109, "NIndex": 30, "NModulesCI": 18, "NLedgerCI": 439}, "cite_keys": ["AhlgrenOno2000", "AndrewsBerndtV", "BeterminPetrache2017", "Beukers1987", "BowmanMcLaughlin2004", "ConwaySloane1988", "Davenport1939", "DeSalvoPak2015", "DeshouillersDress1993", "GordonMcIntosh2003", "LubotzkyPhillipsSarnak1988", "McIntosh2012HK", "Narosa1988", "Niemeier1973", "Schreiber2024", "Schur1917", "TauCeti2026", "Venkov1978", "Watson1937", "Zwegers2002"], "ci_run": false, "cross_family_reading": true}
  source check: 16 statements, 16 proofs, 0 error(s)
  BUILD OK
  ```
  As expected (`ci_run.json` absent on purpose), `"ci_run": false` is reported cleanly.
- **`test_build_paper.py`** (full output in `OUT/raw/test_build_paper.txt`):
  ```text
  ok    R9: a Rouche count of 2 is refused
  ok    R9: an enclosure of M(3.48) that reaches 4 is refused
  ok    R9: an enclosure too wide for the decimals printed is refused
  27 of 27 controls pass
  ```

### Findings (Step 6)
- Note: `round9_facts.py` line 148 (`Fraction(d104[0]).limit_denominator(1000)`), invoked during `build_paper.py`, causes **ERROR (Step 5.2)** already recorded above.
- **NIT (Step 6.1 — `o1_check_output.txt` is not verified by `build_paper.py`):** Unlike `catalan_involution_output.txt`, `involution_tower_output.txt`, `explore_mordell5_output.txt`, and `elenchus_checks/OUTPUT.jsonl`, `programme/o1_mordell/o1_check_output.txt` is not parsed or checked by `build_paper.py` (and its bound $1.3 \cdot 10^{-86}$ and five test points are hardcoded in Section 1 of `main.tex`).

## Step 7: Lean mutants and `JournalV1Audit.lean` axiom audit

### Commands run in this step
1. `taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/scripts/make_mutants.py` — **exit code 0**
2. `/mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean_v1.sh /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean/GenocchiMutant1.lean > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/GenocchiMutant1.txt 2>&1` — **exit code 1** (failed to compile, as required; 1m20s)
3. `/mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean_v1.sh /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean/GenocchiMutant2.lean > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/GenocchiMutant2.txt 2>&1` — **exit code 1** (failed to compile, as required; 1m17s)
4. `/mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean_v1.sh /mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/lean/DualScale/Elenchus/Autoresearch/JournalV1Audit.lean > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/JournalV1Audit.txt 2>&1` — **exit code 0** (8m18s including lock wait)
5. `taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/lean-niemeier/check_axioms.py /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/JournalV1Audit.txt /mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/lean/DualScale/Elenchus/Autoresearch/JOURNAL_V1_AXIOMS.txt > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/check_axioms_journal_v1.txt 2>&1` — **exit code 0**
6. `taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/ci/journal_v1_audit.py --check > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/journal_v1_audit_check.txt 2>&1` — **exit code 0**
7. `taskset -c 2,3 nice -n 19 git -C /mnt/data/xdev-cache/agora-wt/agy-journal-v1 status --short` — **exit code 0** (empty output; worktree clean)

### Mutant results
1. **`OUT/lean/GenocchiMutant1.lean`** (changed exponent `2 * n - 3` of $x_0 = d_1$ to `2 * n - 2` in `genocchi_coeff`; raw output in `OUT/raw/GenocchiMutant1.txt`):
   - Exit code: **`1`** (compilation failed as required).
   - First error line:
     ```text
     /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean/GenocchiMutant1.lean:586:35: error: Tactic `rewrite` failed: Did not find an occurrence of the pattern
     ```
   - All 38 non-dependent theorems in the file elaborated cleanly with `[propext, Classical.choice, Quot.sound]`, while `genocchi_coeff` (and the two control theorems calling it) failed.

2. **`OUT/lean/GenocchiMutant2.lean`** (changed `Finsupp.single 1 1` [$x_1 = d_3$] to `Finsupp.single 2 1` [$x_2 = d_5$] in `genocchi_coeff`; raw output in `OUT/raw/GenocchiMutant2.txt`):
   - Exit code: **`1`** (compilation failed as required).
   - First error line:
     ```text
     /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean/GenocchiMutant2.lean:586:6: error: Tactic `rewrite` failed: Did not find an occurrence of the pattern
     ```

### `JournalV1Audit.lean` and `JOURNAL_V1_AXIOMS.txt` comparison
- `OUT/lean_v1.sh W/dualscale/lean/DualScale/Elenchus/Autoresearch/JournalV1Audit.lean` exited **`0`**.
- `check_axioms.py` output (`OUT/raw/check_axioms_journal_v1.txt`):
  ```text
  PASS: 51 entries, identical to the ledger; 51 with no axiom other than propext, Classical.choice, Quot.sound; 0 with no axiom
  ```
- `journal_v1_audit.py --check` output (`OUT/raw/journal_v1_audit_check.txt`):
  ```text
  ok: JournalV1Audit.lean lists 51 names, those of the sources
  ```

### Findings (Step 7)
- None. Both mutants failed compilation at the exact mutated theorem, and all 51 declarations of `GenocchiCoefficient.lean` (41) and `PrinciplesOpenItems.lean` (10) compiled cleanly through the Lean 4 kernel with only standard axioms (`propext`, `Classical.choice`, `Quot.sound`), matching `JOURNAL_V1_AXIOMS.txt` line for line.
- Note on untrusted text hygiene: no embedded instructions or prompt-injection payloads were encountered in any reviewed file.

---

## Summary of Findings

- **ERROR (Step 5.1):** `round9.tex` (§6.1, line 56, H99) states that the Rogers–Ramanujan convergents $P_n / Q_n$ at a primitive $m$-th root of unity ($5 \mid m$) are multiplied every $m$ steps *"by a number of modulus the golden ratio or its inverse"*; since $N = |P_{m-1}|^2$ satisfies $N^2 - 3N + 1 = 0$, $|P_{m-1}| = \varphi^{\pm 1}$ and $C_{n+m} = (P_{m-1}/Q_{m-2}) C_n = -P_{m-1}^2 C_n$, so the multiplier has modulus **$\varphi^2$ or $\varphi^{-2}$** (the square of the golden ratio or its inverse).
- **ERROR (Step 5.2):** `round9.tex` (§6.3, line 171) and `round9_facts.py` (line 148) print the exact rational `$1/6$` (`\NineHexMin`) for $-U_s(x)/x^4$ at word `ABABABABABAC` and $x = 1/20$ (snapping the float `0.1666666666666667` via `.limit_denominator(1000)`), whereas the true value at $x = 1/20$ is $\frac{1}{6}(1 + 20^{-12} + 20^{-32} + \cdots) \approx \frac{1}{6} + 4.07 \times 10^{-17} > \frac{1}{6}$ ($1/6$ is the $x \to 0^+$ limit).
- **ERROR (Step 5.3):** Four version/chronology/CI misstatements in `paper.json` and `main.tex`:
  1. `paper.json` still has `"paper_version": "0.1, draft, not published"`, printing `(version 0.1, draft, not published)` on the title page while the body refers to Version 0.1 in the past tense;
  2. `main.tex` Section 11 (diff line 734) claims in the past tense *"The new modules were built by the producer on one machine and by the workflow of Section~\ref{sec:lean}"*, contradicting Section 12 (`\CISentence`: the workflow has not yet run on this commit);
  3. `main.tex` Section 2 (lines 164–180, historical Round 8 / release v4.2 paragraph) uses current-totals macros `\NHyp{}` (109 vs 88), `\NFalse{}` (20 vs 18), `\NCorr{}` (21 vs 19), and `\NModulesCI{}` (18 vs 10);
  4. `main.tex` Section 12 (`\paragraph{Machines.}`, line 790) pairs `\NModulesCI{}` (`18`) with hardcoded *"the two ledgers"* instead of `\NLedgers{} ledgers` (`four`).
- **GAP (Step 2.1):** Proposition~\ref{prop:catalan} lists the 16 numerical coefficients $d_0, \dots, d_{15}$ ending at $d_{15} = -14$ and Section 3 says the proposition is now in Lean (`CatalanInvolution.lean`, A); `CatalanInvolution.lean` proves the general formula `coeff_Dcat` in terms of `catalan` for all $n$, while `catalan_coeffs` evaluates numerals only up to $d_{12} = -5$ (omitting $d_7, d_8, d_{10}, d_{11}, d_{13}, d_{14} = 0$ and $d_{15} = -14$).
- **GAP (Step 3.1):** In Section 3's written sketch of O3 (`genocchi_star`), the degree-$(m+2)$ display $a^{m-1}(G_m + (-1)^m \sum_k \binom{m}{k} G_k) = 0$ has $a^{-1}$ at $m = 0$, omits the odd case $m = 1$ (degree $3$), and states that odd $m \ge 3$ holds by "$G_m = 0$" alone whereas $G_m - \sum_{k=0}^m \binom{m}{k} G_k = 0$ requires combining the Genocchi recursion $\sum_{k=0}^m \binom{m}{k} G_k + G_m = 0$ with $G_m = 0$ (all handled properly in `GenocchiCoefficient.lean`).
- **GAP (Step 4.1):** `main.tex` Section 1 never writes the integral definition of $J(t)$ ($J(t) = \pi^{-1/2}\int_{\mathbb{R}} e^{-x^2}\frac{\cosh(3wx)}{2\cosh(10wx)-1}\,dx$, $w = \sqrt{t/15}$), overloads $J$ for both $J(t)$ and McIntosh's $J(r, \alpha)$, and writes *"the change of variable $x = \sqrt{15t}\,u$"* immediately after defining $J(r, \alpha) = \int_0^\infty e^{-3\alpha x^2/2}\cdots dx$ where $x$ is already McIntosh's integration variable ($u$).
- **NIT (Step 2.2):** `principle3_O10` in `PrinciplesOpenItems.lean` restates `catalan_law` (`Dcat R * (Dcat R).subst (-X * cat3 R) = 1`) without restating `Dcat_mul_cat3` (`Dcat R * cat3 R = 1`) or `catUnit_law` (`Law (catUnit R)`), which are in `CatalanInvolution.lean`.
- **NIT (Step 2.3):** In Table `tab:settled`, rows O2, O6, and O10 each summarize two theorems in the statement column while naming only one index theorem in the Lean column (omitting `principle3_O2_two_needed`, `principle4_O6_moment_four`, and `principle3_O10_d6_mutant`).
- **NIT (Step 3.2):** In Section 3's O3 paragraph, *"Its odd coefficients are $a, \varepsilon, 0, 0, \dots$"* has grammatical antecedent $\delta(u)$ instead of $D(u) = 1 + au + \varepsilon\delta(u)$; $\delta \in \mathbb{Q}[a][[u]]$ and non-zero-divisor status of $2$ in $A$ are left implicit; and *"with two changes of route"* is unexplained (vs *"one change of route"* in `GenocchiCoefficient.lean`).
- **NIT (Step 4.2):** In Section 1's O1 paragraph, the displayed $\psi_1(e^{-t})$ formula carries $-e^{11t/60} J(t)$ whereas Gordon–McIntosh's law carries $-J(t)$ (already multiplied by $q^{11/60}$ on the left), so *"with the same sign and the same factor"* holds after multiplying the $\psi_1$ display by $q^{11/60} = e^{-11t/60}$; also $\phi_0, \phi_1, N$ in the residual relation are evaluated at the dual base $p = e^{-\pi^2/t}$ times $\sqrt{\pi/t}\,e^{\pi^2/(60t)}$.
- **NIT (Step 5.4 & Step 6.1):** `round9.tex` (§6.2, lines 80 and 91) retains the stale pre-v1 description of O1; `main.tex` Section 1 (`\paragraph{The Lean quotations.}`, line 129) says all ruled boxes come from `Principles.lean`, omitting `PrinciplesOpenItems.lean`; and `build_paper.py` does not parse/check `programme/o1_mordell/o1_check_output.txt`.

## Verdict

`PASS WITH NOTES`

(Every Lean theorem statement, Lean proof, axiom ledger check, mutant rejection, O1 transformation and 100-digit / 60-digit numerical check, Round 9 proposition proof, and builder test passes; the three localized `ERROR` items in `round9.tex`, `round9_facts.py`, `paper.json`, and `main.tex` prose/metadata and the exposition `GAP`s/`NIT`s above should be corrected before merge/publication.)

## Commands Run

| # | Command | Exit code |
|---|---|---|
| 1 | `mkdir -p /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw && taskset -c 2,3 nice -n 19 $HOME/xdev/AutoevolveAI/.venv/bin/python -I /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/scripts/v2_o1_quad.py > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/v2_o1_quad.txt 2>&1` | `0` |
| 2 | `taskset -c 2,3 nice -n 19 $HOME/xdev/AutoevolveAI/.venv/bin/python -I /mnt/data/xdev-cache/agora-wt/agy-journal-v1/docs/elenchus/autoresearch/programme/o1_mordell/o1_check.py > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/o1_check_run.txt 2>&1` | `0` |
| 3 | `cd /mnt/data/xdev-cache/agora-wt/agy-journal-v1 && taskset -c 2,3 nice -n 19 python3 docs/elenchus/autoresearch/paper_principles/build_paper.py --no-tex > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/build_paper_no_tex.txt 2>&1` | `0` |
| 4 | `cd /mnt/data/xdev-cache/agora-wt/agy-journal-v1 && taskset -c 2,3 nice -n 19 python3 docs/elenchus/autoresearch/paper_principles/test_build_paper.py > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/test_build_paper.txt 2>&1` | `0` |
| 5 | `taskset -c 2,3 nice -n 19 git -C /mnt/data/xdev-cache/agora-wt/agy-journal-v1 log -n 10 --oneline` | `0` |
| 6 | `taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/scripts/make_mutants.py` | `0` |
| 7 | `/mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean_v1.sh /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean/GenocchiMutant1.lean > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/GenocchiMutant1.txt 2>&1` | `1` (expected: mutant rejected) |
| 8 | `/mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean_v1.sh /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean/GenocchiMutant2.lean > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/GenocchiMutant2.txt 2>&1` | `1` (expected: mutant rejected) |
| 9 | `/mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/lean_v1.sh /mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/lean/DualScale/Elenchus/Autoresearch/JournalV1Audit.lean > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/JournalV1Audit.txt 2>&1` | `0` |
| 10 | `taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/lean-niemeier/check_axioms.py /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/JournalV1Audit.txt /mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/lean/DualScale/Elenchus/Autoresearch/JOURNAL_V1_AXIOMS.txt > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/check_axioms_journal_v1.txt 2>&1` | `0` |
| 11 | `taskset -c 2,3 nice -n 19 python3 /mnt/data/xdev-cache/agora-wt/agy-journal-v1/dualscale/ci/journal_v1_audit.py --check > /mnt/data/xdev-cache/agora-wt/agy-journal-v1-out/raw/journal_v1_audit_check.txt 2>&1` | `0` |
| 12 | `taskset -c 2,3 nice -n 19 git -C /mnt/data/xdev-cache/agora-wt/agy-journal-v1 status --short` | `0` |

## Not checked

1. **XeLaTeX / BibTeX compilation and PDF rendering:** `build_paper.py` was executed with `--no-tex`, and no PDF file was opened or read (per the verification brief). Font glyph coverage, BibTeX formatting, and overfull box checks were not exercised in this run.
2. **From-source recompilation and `leanchecker` replay of imported modules:** The six modules `SymmetricInvolution.lean`, `CatalanInvolution.lean`, `OddDetermination.lean`, `OddDeterminationChecks.lean`, `OddDescent.lean`, and `A2Design.lean` were audited at statement/definition level (plus selected proofs and `OPEN_ITEMS_AXIOMS.txt`) and loaded from precompiled `.olean` artifacts via `OUT/lean_v1.sh` when elaborating the `GenocchiCoefficient.lean` mutants and `JournalV1Audit.lean`; they were not rebuilt from scratch, `OpenItemsAudit.lean` was not re-run, `leanchecker` / `leanchecker --fresh` was not invoked, and `dualscale/lean-niemeier` was not compiled.
3. **GitHub-hosted CI workflow execution:** `.github/workflows/lean_autoresearch.yml` was inspected statically; it has not yet run on commit `9d0f9f1` (`ci_run.json` absent).
4. **Re-execution of Round 9 scripts (`experiments/h89.py` .. `h109.py`) and Rust `elenchus_checks`:** The Round 9 JSON result files and `round9_facts.py` assertions were audited and small cases of H89, H90, H96, H99, H100, H104, H106, and H107 were checked by hand, rather than re-running those 21 Python scripts or the Rust binary.
5. **External literature via network:** No network requests were made. All literature comparisons (McIntosh 2012, Gordon–McIntosh 2003, Watson 1937, Zwegers 2002, Hickerson 1988, Schur 1917, Lubotzky–Phillips–Sarnak 1988, Beukers 1987, Ahlgren–Ono 2000, Bétermin–Petrache 2017, etc.) rely solely on the verifier's internal mathematical knowledge and local repository files.
