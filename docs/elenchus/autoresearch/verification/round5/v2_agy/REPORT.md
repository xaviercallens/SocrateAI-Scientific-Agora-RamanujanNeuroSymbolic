Model: Google Gemini Carbon (High)
Date: 2026-12-26
Commit checked: `3a4377e228c504beeede5e96cfe749ef4bed0379` (PR 13, branch `elenchus/tau-prime-powers-niemeier-zeros`)

## Overall Verdict

`PASS WITH NOTES` — Every Lean theorem across all five modules (`H61`, `H62`/`LevelTwoTrace`, `H65`, `H71`/`RealZeroIntervals`, `H76`) and `Niemeier/Audit.lean` compiles with exit code `0`, zero warnings, and depends strictly on subsets of `{propext, Classical.choice, Quot.sound}`; no Lean statement is false or vacuous, and all five independent exact Python recomputations (`integers` and `fractions` only) passed (`rc=0`, 0.95 s). Notes concern two parser-bypass bugs (`ERROR`) in the CI ledger script `dualscale/lean-niemeier/check_axioms.py`, one minor Laurent-ring omission (`GAP`) in the written proof `deep/H61.md`, minor declaration-count / definite-article `NIT`s in prose/comments, and the explicit partial scope of `H61.lean` and `H76.lean`.

### Per-Hypothesis Verdicts (Step 6)

- **H61**: `CONFIRMED WITH REMARKS` (Lean proves only the finite-window functional equation `G_symm`, as disclosed; written proof `deep/H61.md:67` omits passing through $\mathbb{Z}((x))$ when substituting $z = x^{-m}$, and $y_3$'s closed form remains unproved).
- **H62**: `CONFIRMED` (Proved in Lean over $\mathbb{Z}[[X]]$ for every $n \ge 0$ and every $k \ge 0$; 3/3 mutants strictly killed; independent exact series check to $n \le 60$ passed).
- **H65**: `CONFIRMED WITH REMARKS` (Both identities proved in Lean over any characteristic-0 field and over $\mathbb{R}$, and $4^{1/3}$ ink reading refuted over $\mathbb{R}$; independent exact norm/trace computation in $\mathbb{Q}(\sqrt{5})(c)$ and $\mathbb{Q}(\sqrt{5})(t)$ passed; Run 1's 0-byte `mut_H65_1.txt` was confirmed cut by timeout and fails `ring` at line 141 in Run 2, though Run 2's minimized imports triggered an earlier `NeZero 2` error so the 3 `H65` mutants are not counted as strict first-line kills).
- **H71**: `CONFIRMED WITH REMARKS` (All sign equivalences and unit-interval real-zero existence theorems proved in Lean for all $h \in \mathbb{N}$ and any analytic continuation $G$; 3/3 mutants strictly killed; independent exact rational enclosures confirmed all signs and table bounds; minor definite-article `NIT` at `dualscale/lean-niemeier/README.md:322`).
- **H76**: `CONFIRMED` (Proved in Lean for the claimed lower-bound/"if" direction across all $j \ge 0$ and exact values for $16^j \cdot 121$, $137$, $16^{j+1} \cdot 137$, with the open Waring upper bound honestly disclosed; 3/3 mutants strictly killed; independent brute-force check up to $10^4$ passed).
- **Overall**: `PASS WITH NOTES` (all proved mathematical and Lean claims confirmed; CI script `check_axioms.py` has two confirmed parser bypasses requiring a one-line regex/filter fix).

---

## Step 1: Compile Results, Warnings, and Exhaustive Axiom Lists (from Run 1 `raw/`)

All module compilations and `#print axioms` outputs below come from **Run 1** in `/mnt/data/xdev-cache/agora-wt/agy-ram-h61-h76-out/raw/` and were re-parsed in Run 2 across multi-line wraps and primed identifiers (empty 0-byte files are flagged and **not** used as evidence):

| Hypothesis | Lean file (relative to `W`) | Toolchain | Non-empty compile + `#print axioms` evidence (`raw/`) | Exit code | Warnings | Decls in file (`theorem` + `lemma`) | Decls checked via `#print axioms` | All axioms $\subseteq \{\texttt{propext}, \texttt{Classical.choice}, \texttt{Quot.sound}\}$? |
|---|---|---|---|---:|---:|---:|---:|---|
| **H61** | `dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean` | A (`v4.34.0-rc2`) | `raw/axioms_H61.txt` (850 B, from verbatim `H61.lean` + 8 `#print axioms` in `lean/H61_axioms.lean`; `raw/compile_H61.txt` is 0 B because warning-free `H61.lean` has no `#print`, not used) | 0 | 0 | 8 (7 thm, 1 lem, 0 private) | **8 / 8** | **YES** (1 uses `{propext, Quot.sound}`; 7 use all 3) |
| **H62** | `dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean` | B (`v4.36.0`) | `raw/compile_H62_LevelTwoTrace.txt` (1,896 B, 19 in-file `#print axioms`) + `raw/axioms_ToolchainB_all.txt` (10,642 B) | 0 | 0 | 73 (14 thm, 59 lem, 0 private) | **73 / 73** | **YES** (all 73 use `{propext, Classical.choice, Quot.sound}`, including `coeff_zero_mul'`, `coeff_one_mul'`, `coeff_two_mul'`) |
| **H65** | `dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean` | A (`v4.34.0-rc2`) | `raw/axioms_H65.txt` (3,059 B, from verbatim `H65.lean` + 28 `#print axioms` in `lean/H65_axioms.lean`; `raw/compile_H65.txt` is 0 B, not used) | 0 | 0 | 28 (26 thm, 2 lem, 0 private) | **28 / 28** | **YES** (3 use `{propext, Quot.sound}`; 25 use all 3) |
| **H71** | `dualscale/lean-niemeier/Niemeier/RealZeroIntervals.lean` | B (`v4.36.0`) | `raw/compile_H71_RealZeroIntervals.txt` (2,172 B, 21 in-file `#print axioms`, wrapping across 3 lines on `niemeier_any_continuation_real_zero_interval`) + `raw/axioms_ToolchainB_all.txt` | 0 | 0 | 34 (30 thm, 4 lem, 0 private) | **34 / 34** | **YES** (all 34 use `{propext, Classical.choice, Quot.sound}`) |
| **H76** | `dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean` | A (`v4.34.0-rc2`) | `raw/axioms_H76.txt` (3,264 B, from verbatim `H76.lean` + 32 `#print axioms` in `lean/H76_axioms.lean`; `raw/compile_H76.txt` is 0 B, not used) | 0 | 0 | 32 (32 thm, 0 lem, 0 private) | **32 / 32** | **YES** (14 use `{propext}`; 2 use `{propext, Quot.sound}`; 16 use all 3) |
| **Pkg B Audit** | `dualscale/lean-niemeier/Niemeier/Audit.lean` vs `AXIOMS.txt` | B (`v4.36.0`) | `raw/axioms_AuditCopy.txt` (17,142 B) + `raw/check_axioms_audit.txt` (128 B) | 0 | 0 | 169 audited package names | **169 / 169** | **YES** (168 use standard axioms; `row_components` uses no axiom; matches `AXIOMS.txt`) |

---

## Per-Hypothesis Audit (Steps 2, 3, 4, 5)

### H61 — `dualscale/lean/DualScale/Elenchus/Autoresearch/H61.lean`

- **Verdict**: `CONFIRMED WITH REMARKS` · **Fidelity to frozen statement (`hypotheses/H61.md`)**: **`weaker`** (openly disclosed).
- **Statement adequacy (Step 3)**: The frozen statement (`hypotheses/H61.md:12-13`) asserts that the formal series solution $D(u) = 1 - \sum_{k \ge 1} y_k u^k \in \mathbb{Z}[[x]][[u]]$ of $G(D, u) := \sum_{j \in \mathbb{Z}} (-D)^j x^{j(j+1)} (u x^{j+1}; x)_\infty = 0$ satisfies $D(u) D(-u/D(u)) = 1$, implies $y_2 = 0$, $y_4 = y_1 y_3$, $y_6 = 2 y_1 y_5 + y_3^2 - y_1^3 y_3$, matches Ramanujan's closed forms for $y_1$ and $y_3$, and specializes at $u = x^n$ ($n \ge 1$) to give the $n$-th zero $a_n = -D(x^n) x^{-(2n-1)}$ of $\sum_{k \ge 0} a^k x^{k^2}/(x;x)_k$. The Lean file `H61.lean` proves only Step 1 (the functional equation on finite windows $-1 - k - M \le j \le M$, $0 \le k < K$ stable under $j \mapsto -1 - j - k$) over any `CommRing R` with $D \in R^\times$ and an arbitrary coefficient sequence $p : \mathbb{N} \to R$: `G_symm` proves $G(x, p, D^{-1}, -u D^{-1}, K, M) = -D \cdot G(x, p, D, u, K, M)$, `c_zero_neg_one` proves $c(x, -1, 0, M) = 0$ (so $(D, u) = (1, 0)$ lies on every truncated curve), and `c_symm_ne_of_shift` shows the shifted window $-k - M \le j \le M$ fails ($35 \ne 5$). All definitions are sound: `e_nonneg` proves $0 \le e(j, k)$ for all $(j, k) \in \mathbb{Z} \times \mathbb{N}$, ensuring `(e j k).toNat` in `def c` (line 79) never clamps a negative integer to $0$, and `two_mul_choose_two` verifies `k.choose 2 = k(k-1)/2`. What `H61.lean` does **not** prove: convergence of the infinite bilateral sum as $M, K \to \infty$ in $\mathbb{Z}[[x]][[u]]$, existence/uniqueness of the root $D(u)$, the involution law $D(u)D(-u/D(u)) = 1$ itself, the relations for $y_2, y_4, y_6$, the closed forms of $y_1$ and $y_3$ ($y_3$ is unproved on paper as well), and the specialization $u = x^n$ to the zeros.
- **Independent exact recomputation (Step 4)**: `scripts/v2_independent_recompute.py` (`raw/v2_independent_recompute.txt`, `rc=0`) verified $G(1/D, -v/D) = -D \cdot G(D, v)$, $G(1, 0) = 0$, failure of $+v/D$, and the shifted-window values $35 \ne 5$ in exact `Fraction` arithmetic on finite windows, and independently solved the double series in $\mathbb{Z}[[x]][[u]] / (u^7, x^{30})$, confirming $D(u)D(-u/D(u)) = 1$, $y_1 = 1/((1-x)\psi(x)^2)$, $y_2 = 0$, $y_4 = y_1 y_3$, and $y_6 = 2 y_1 y_5 + y_3^2 - y_1^3 y_3$.
- **Findings (Step 5)**:
  1. `GAP` — `docs/elenchus/autoresearch/deep/H61.md:67`: Section 6 ("Zeros") justifies vanishing for $n + j + 1 \le 0$ by writing `"formally, S(z) = sum_k (-z)^k x^(k(k-1)/2)/(x;x)_k satisfies S(z) = (z;x)_(m+1) S(z x^(m+1)), and z = x^(-m) can be substituted"`. At $z = x^{-m}$ ($m \ge 1$), terms $(-1)^k x^{k(k-1)/2 - mk}/(x;x)_k$ of $S(x^{-m})$ have negative $x$-exponents for $1 \le k \le 2m$, so $S(x^{-m})$ does not live in $A = \mathbb{Z}[[x]]$ (Section 1), though it converges $x$-adically in the Laurent series ring $\mathbb{Z}((x))$ and lands back in $\mathbb{Z}[[x]]$ once multiplied by $x^{j(j+1)}$ ($j = -n - 1 - m$). *Fix*: state that the substitution $z = x^{-m}$ into $S(z)$ takes place in $\mathbb{Z}((x))$ (or multiply by $x^{j(j+1)}$ prior to substituting).
  2. `NIT` — `docs/elenchus/autoresearch/deep/H61.md:55`: States that $u \mapsto v$ `"commutes with the two infinite sums of G"`, whereas for $j < 0$, $(-D(u))^j = (-1)^j (1 - w)^{-|j|}$ involves a third infinite $u$-adic expansion; commutation applies cleanly to the summable $(k, i)$-expansion $G(1 - w, u) = \sum_{k,i \ge 0} A_{k,i} u^k w^i$ of Section 4. *Fix*: apply $u \mapsto v$ directly to Section 4's $\sum_{k,i} A_{k,i} u^k w^i = 0$.
  3. `NIT` — `docs/elenchus/autoresearch/DISCOVERIES.md:273` and `docs/elenchus/autoresearch/deep/H61.md:89`: Reports `"#print axioms on every theorem (7, 26, 32)"`, omitting the helper `lemma two_mul_choose_two` (`H61.lean:55`, 8 declarations total; checked in `raw/axioms_H61.txt`). *Fix*: write `"7 theorems and 1 lemma"`.
- **Mutants (Step 2 — 3/3 strictly killed)**:
  - `lean/mut_H61_1.lean` (`raw/mut_H61_1.txt`, Run 1): Dropped `-` sign on RHS of `G_symm` (`-(D : R) * G ...` $\to$ `(D : R) * G ...`). Failed (`rc=1`, **KILLED**). First error line: `mut_H61_1.lean:136:6: error: Tactic rewrite failed: Did not find an occurrence of the pattern -↑D * Gam x p (-D) (-u) K M in the target expression Gam x p (-D⁻¹) (-(-u * ↑D⁻¹)) K M = ↑D * Gam x p (-D) (-u) K M`.
  - `lean/mut_H61_2.lean` (`raw/mut_H61_2.txt`, Run 1): Flipped `-u * ((D⁻¹ : Rˣ) : R)` to `u * ((D⁻¹ : Rˣ) : R)` in `G_symm`. Failed (`rc=1`, **KILLED**). First error line: `mut_H61_2.lean:131:71: error: unsolved goals ... ⊢ -(u * ↑D⁻¹) = u * ↑D⁻¹`.
  - `lean/mut_H61_3.lean` (`raw/mut_H61_3.txt`, Run 1): Changed `(-1 : Rˣ)` to `(1 : Rˣ)` in `c_zero_neg_one`. Failed (`rc=1`, **KILLED**). First error line: `mut_H61_3.lean:152:12: error: Tactic rewrite failed: Did not find an occurrence of the pattern (-1) ^ (-1 - j) in the target expression ↑(1 ^ j) * x ^ (e j 0).toNat + ↑(1 ^ (-1 - j)) * x ^ (e j 0).toNat = 0`.

---

### H62 — `dualscale/lean-niemeier/Niemeier/LevelTwoTrace.lean`

- **Verdict**: `CONFIRMED` · **Fidelity to frozen statement (`hypotheses/H62.md`)**: **`same`** (strictly stronger: proved over $\mathbb{Z}[[X]]$ for all $n \ge 0$ and generalized to all $k \ge 0$).
- **Statement adequacy (Step 3)**: The frozen statement (`hypotheses/H62.md:11-13`) asserts for $Q = 1 + 240 \sum k^3 x^k/(1-x^k)$, $R = 1 - 504 \sum k^5 x^k/(1-x^k)$, and $\phi = 1 + 24 \sum_{k \text{ odd}} k x^k/(1-x^k)$ that for all $n \ge 0$: (i) $3[x^n](Q/R) + [x^n](1/\phi) = 4[x^{2n}](1/\phi)$; (ii) $9[x^n](Q^2/R^2) = [x^n](1/\phi^2) + 8[x^{2n}](1/\phi^2)$; and (iii) for $k \in \{3, 4, 5, 6\}$ there is a weight-$4k$ polynomial $G_k$ in $Q, R$ over $\mathbb{Q}$ such that $(-1)^k [x^n]\phi^{-k} + 2^{k+1}[x^{2n}]\phi^{-k} = [x^n](G_k/R^k)$. `LevelTwoTrace.lean` proves `h62_i` and `h62_ii` for all $n : \mathbb{N}$, `trace_coeff` for all $k, n : \mathbb{N}$, and explicit integer-coefficient weight-$4k$ expressions `G_three`, `G_four`, `G_five`, `G_six` giving part (iii). All definitions (`E4`, `E6` in `Tau691.lean`, `phi = 2 * V E₂ - E₂` verified against the odd-divisor sum by `phi_c0` and `coeff_phi`, true power-series inverses `invPhi` and `invE6` verified by `phi_mul_invPhi` and `E6_mul_invE6`, and unconditional differential equations `ram_P`, `ram_Q`, `ram_R` from `Congruences.lean`) are exact and non-vacuous. What `LevelTwoTrace.lean` does **not** prove: modularity of $\phi$ for $\Gamma_0(2)$ and the analytic trace interpretation from $\Gamma_0(2)$ to $\mathrm{SL}_2(\mathbb{Z})$.
- **Independent exact recomputation (Step 4)**: `scripts/v2_independent_recompute.py` (`raw/v2_independent_recompute.txt`, `rc=0`) verified $\phi = 2P(x^2) - P(x)$, the three level-2 relations (A), (B), (C) to $x^{120}$ (including $b_2 = 1800 - 792 - 1008 = 0$), both displayed identities (i) and (ii) for all $0 \le n \le 60$, and $G_3 \dots G_6$ plus the general trace formula for $k = 0 \dots 6$, $0 \le n \le 60$ using Python integers only.
- **Findings (Step 5)**: None on `deep/H62.md` or `LevelTwoTrace.lean`.
- **Mutants (Step 2 — 3/3 strictly killed)**:
  - `lean/mut_H62_1.lean` (`raw/mut_H62_1.txt`, Run 1): Changed `3` to `2` in `h62_i`. Failed (`rc=1`, 94 s, **KILLED**). First error line: `mut_H62_1.lean:12:2: error: linarith failed to find a contradiction`.
  - `lean/mut_H62_2.lean` (`raw/mut_H62_2.txt`, Run 1): Flipped `+ 48 * E6 ^ 4` to `- 48 * E6 ^ 4` in `G_six`. Failed (`rc=1`, 18 s, **KILLED**). First error line: `mut_H62_2.lean:7:82: error: unsolved goals ⊢ -(E4 ^ 3 * E6 ^ 2 * 648) + E4 ^ 6 * 729 + E6 ^ 4 * 48 = -(E4 ^ 3 * E6 ^ 2 * 648) + E4 ^ 6 * 729 - E6 ^ 4 * 48`.
  - `lean/mut_H62_3.lean` (`raw/mut_H62_3.txt`, Run 1 rebuild completed at 15:49:53): Changed `2 ^ (k + 1)` to `2 ^ k` in `trace_coeff`. Failed (`rc=1`, 499 s, **KILLED**). First error line: `mut_H62_3.lean:9:35: error: unsolved goals ... ⊢ (-1) ^ k * (coeff n) (invPhi ^ k) + 2 ^ k * (coeff (2 * n)) (invPhi ^ k) = (-1) ^ k * (coeff n) (invPhi ^ k) + 2 ^ (k + 1) * (coeff (2 * n)) (invPhi ^ k)`.

---

### H65 — `dualscale/lean/DualScale/Elenchus/Autoresearch/H65.lean`

- **Verdict**: `CONFIRMED WITH REMARKS` · **Fidelity to frozen statement (`hypotheses/H65.md`)**: **`same`** (positive identities proved over any characteristic-0 field with $s^2=5, c^3=2, t^3=10$ and over $\mathbb{R}$; $4^{1/3}$ ink reading refuted over $\mathbb{R}$, into which $\mathbb{Q}(\sqrt{5}, 2^{1/3})$ embeds).
- **Statement adequacy (Step 3)**: The frozen statement (`hypotheses/H65.md:11-13`) asserts $\alpha(1-\alpha) = \frac{1}{5}\left(\frac{c-1}{c^2+1}\right)^8$ in $\mathbb{Q}(\sqrt{5}, c)$ ($c^3 = 2$), falsity when $c$ is replaced by $c^2$ inside $(1 + gc)$, and $\beta(1-\beta) = \frac{1}{125}\left(\frac{t-1}{1+t^2/5}\right)^8$ in $\mathbb{Q}(\sqrt{5}, t)$ ($t^3 = 10$). `H65.lean` proves `alpha_identity` and `beta_identity` in any `[Field K] [CharZero K]`, proves every denominator nonzero (`s_ne_zero`, `sq_add_one_ne_zero`, `den_ne_zero`, `sq_div_add_one_ne_zero`, `den_t_ne_zero`, ruling out Lean `x / 0 = 0` artifacts), instantiates both unconditionally over $\mathbb{R}$ (`alpha_identity_real`, `beta_identity_real`), and proves `ink_reading_ne` over $\mathbb{R}$. What `H65.lean` does **not** prove: that $\alpha$ and $\beta$ are singular moduli of degree 9.
- **Independent exact recomputation (Step 4)**: `scripts/v2_independent_recompute.py` (`raw/v2_independent_recompute.txt`, `rc=0`) implemented exact arithmetic and relative norms $N_{\mathbb{Q}(\sqrt{5})(r)/\mathbb{Q}(r)}(u + v\sqrt{5}) = u^2 - 5v^2$ in $\mathbb{Q}(\sqrt{5})(c)$ ($c^3 = 2$) and $\mathbb{Q}(\sqrt{5})(t)$ ($t^3 = 10$) using `fractions.Fraction`, confirming $N(1 + gc) = 1 + c - c^2 = (c-1)(c^2+1)$, $N(1 + \kappa t) = (t-1)(1 + t^2/5)$, all reduced 8th powers in `deep/H65.md`, $\alpha + \alpha' = 1$, $\alpha(1-\alpha) = \text{RHS}$, $\beta + \beta' = 1$, $\beta(1-\beta) = \text{RHS}$, and $\alpha_{\text{ink}}(1 - \alpha_{\text{ink}}) < \text{RHS}$ via certified rational intervals.
- **Findings (Step 5)**:
  1. `NIT` — `docs/elenchus/autoresearch/deep/H65.md:67,75,83` and `docs/elenchus/autoresearch/DISCOVERIES.md:266,273`: States `"26 theorems"`, while line 75's table lists `s_ne_zero` (a `lemma` at `H65.lean:115`; the file contains 26 `theorem`s and 2 `lemma`s, `s_ne_zero` and `mul_one_sub_lt`, 28 declarations total, all verified in `raw/axioms_H65.txt`). *Fix*: write `"26 theorems and 2 lemmas"`.
- **Mutants (Step 2 — Run 1 cut resolved; none compiled; import caveat noted per strict rule)**:
  - **Resolution of `raw/mut_H65_1.txt` (0 B in Run 1)**: Run 1 was cut by the 40m0s wall-clock timeout 144 s into compiling `mut_H65_1.lean` (`stderr_run1.txt`). In Run 2 (`raw/mut_H65_1_run2.txt`), `mut_H65_1.lean` **failed to compile (`rc=1`, 318 s)** and reached the mutated `alpha_identity` proof at line 141 where Lean emitted `mut_H65_1.lean:141:2: error: ring failed, ring expressions not equal` (leaving nonzero residual `(1 + c ^ 2)⁻¹ ^ 16 * (4 / 25) + ... = 0` from `1/5 - 1/25 = 4/25`), confirming `mut_H65_1` does **not** survive.
  - **Strict first-error-line accounting**: Because V2 replaced `import Mathlib.Tactic` in `mut_H65_1..3.lean` during Run 2 with 5 narrower imports that omitted `CharZero`'s `NeZero 2` instance, all three Run 2 outputs emitted an import-related `NeZero 2` error before reaching the mutated theorem's tactic failure; per Step 2's rule (*"A mutant counts as killed only if the failure is on the mutated mathematical claim, not on a syntax, import or line-offset error"*), these three are **not** counted as strict kills, though both their mathematical tactic failures on lines 141/131/155 are present in `raw/mut_H65_*_run2.txt`:
    - `lean/mut_H65_1.lean` (`raw/mut_H65_1_run2.txt`, Run 2): Changed `1 / 5` to `1 / 25` on RHS of `alpha_identity`. Failed (`rc=1`, 318 s). First error line: `mut_H65_1.lean:109:48: error(lean.synthInstanceFailed): failed to synthesize instance of type class NeZero 2` (import-induced); mathematical failure on mutated claim at `mut_H65_1.lean:141:2: error: ring failed, ring expressions not equal`. *(Invalidated: not a strict first-line kill.)*
    - `lean/mut_H65_2.lean` (`raw/mut_H65_2_run2.txt`, Run 2): Replaced `c` with `c ^ 2` inside `1 + (1 + s) / 2 * c` in `alpha_identity`. Failed (`rc=1`, 256 s). First error line: `mut_H65_2.lean:109:48: error(lean.synthInstanceFailed): failed to synthesize instance of type class NeZero 2` (import-induced); mathematical failure on mutated claim at `mut_H65_2.lean:131:6: error: Tactic rewrite failed: Did not find an occurrence of the pattern (c - 1) / (1 + (1 + s) / 2 * c)`. *(Invalidated: not a strict first-line kill.)*
    - `lean/mut_H65_3.lean` (`raw/mut_H65_3_run2.txt`, Run 2): Flipped `1 + t ^ 2 / 5` to `1 - t ^ 2 / 5` on RHS of `beta_identity`. Failed (`rc=1`, 110 s). First error line: `mut_H65_3.lean:106:34: error(lean.synthInstanceFailed): failed to synthesize instance of type class NeZero 2` (import-induced); mathematical failure on mutated claim at `mut_H65_3.lean:155:10: error: Tactic rewrite failed: Did not find an occurrence of the pattern (t - 1) / (1 + t ^ 2 / 5)`. *(Invalidated: not a strict first-line kill.)*

---

### H71 — `dualscale/lean-niemeier/Niemeier/RealZeroIntervals.lean`

- **Verdict**: `CONFIRMED WITH REMARKS` · **Fidelity to frozen statement (`hypotheses/H71.md`)**: **`same`** (generalized to all natural $h \in \mathbb{N}$ and to any analytic continuation $G$ of the lattice Dirichlet series).
- **Statement adequacy (Step 3)**: The frozen statement (`hypotheses/H71.md:11-14`) asserts for $Z_h(s) = \frac{65520}{691}\zeta(s)\zeta(s-11) + (24h - \frac{65520}{691})L(\Delta, s)$ on $(7, 12)$ that $Z_h(10) < 0 \iff h \le 4$ and $Z_h(11) < 0 \iff h \le 5$, giving a real zero in $(9, 10)$ for $h = 4$, $(10, 11)$ for $h = 5$, and $(11, 12)$ for $h \ge 6$, and $Z_h(8), Z_h(9), Z_h(10), Z_h(11) < 0$ for $h \in \{0, 2, 3\}$. `RealZeroIntervals.lean` proves all of these for every $h : \mathbb{N}$ (`zExt_ten_neg_iff`, `zExt_eleven_neg_iff`, `zExt_neg_of_le_three`, `zExt_four_real_zero`, `zExt_five_real_zero`, `zExt_ge_six_real_zero`) plus `niemeier_any_continuation_real_zero_interval` for any analytic continuation $G$ on $\{\operatorname{Re} s > 7, s \ne 12\}$. Definitions (`zExt` in `RealZeros.lean:73`, `frustrated_tau`, `riemannZeta_nat_re_bounds` with `3 ≤ k` guarding `k - 2` and `k - 3`, full complex zero `zExt h (x : ℂ) = 0` via `zExt_ofReal_im`) are exact and non-vacuous. What `RealZeroIntervals.lean` does **not** prove: uniqueness of the real zero in its unit interval or in $(7, 12)$, existence or absence of real zeros for $h \in \{0, 2, 3\}$, or anything for $\operatorname{Re} s \le 7$.
- **Independent exact recomputation (Step 4)**: `scripts/v2_independent_recompute.py` (`raw/v2_independent_recompute.txt`, `rc=0`) computed $\tau(1)\dots\tau(200)$ in integer arithmetic, verified Hecke's bound, decided all signs at $s = 8, 9, 10, 11$ for $h \in \{0, 2, 3, 4, 5, 6, 30\}$ via certified rational intervals (`h=4: [+,+,-,-]`, `h=5: [+,+,+,-]`, `h=6,30: [+,+,+,+]`), and verified every constant and table bound in `deep/H71.md`.
- **Findings (Step 5)**:
  1. `NIT` — `dualscale/lean-niemeier/README.md:322`: Heading reads `### Niemeier/RealZeroIntervals.lean (one unit interval for the real zero; hypothesis H71; added 2026-12-26)`, retaining `"the real zero"` (definite article) after `README.md:21` and `hypotheses/H71.md:37` noted replacing `"the real zero"` with `"a real zero"` because uniqueness is unproved. *Fix*: change `"for the real zero"` to `"for a real zero"`.
- **Mutants (Step 2 — 3/3 strictly killed)**:
  - `lean/mut_H71_1.lean` (`raw/mut_H71_1.txt`, Run 1): Relaxed `h ≤ 4` to `h ≤ 5` in `zExt_ten_neg`. Failed (`rc=1`, 83 s, **KILLED**). First error line: `mut_H71_1.lean:11:29: error: mod_cast has type h ≤ 5 but is expected to have type h ≤ 4`.
  - `lean/mut_H71_2.lean` (`raw/mut_H71_2_run2.txt`, Run 2): Shifted zero interval for $h = 5$ from `(10, 11)` to `(9, 10)` in `zExt_five_real_zero`. Failed (`rc=1`, 54 s, **KILLED**). First error line: `mut_H71_2.lean:8:28: error: linarith failed to find a contradiction`.
  - `lean/mut_H71_3.lean` (`raw/mut_H71_3.txt`, Run 1): Lowered `6 ≤ h` to `5 ≤ h` in `zExt_ge_six_real_zero`. Failed (`rc=1`, 15 s, **KILLED**). First error line: `mut_H71_3.lean:8:73: error: Application type mismatch: The argument hh has type 5 ≤ h but is expected to have type 6 ≤ h in the application zExt_eleven_pos hh`.

---

### H76 — `dualscale/lean/DualScale/Elenchus/Autoresearch/H76.lean`

- **Verdict**: `CONFIRMED` · **Fidelity to frozen statement (`hypotheses/H76.md`)**: **`weaker`** (proves the lower-bound/"if" direction for all $j \ge 0$ without $n \le 4 \cdot 10^7$ and exact values for $16^j \cdot 121$, $137$, $16^{j+1} \cdot 137$, while leaving the Waring upper bound and family completeness open, as disclosed).
- **Statement adequacy (Step 3)**: The frozen statement (`hypotheses/H76.md:11-13`) asserts for $1 \le n \le 4 \cdot 10^7$ that the least number $w(n)$ of squares of Loeschian numbers summing to $n$ is $\le 8$ except $w(137) = 9$, and is $\ge 8 \iff n = 16^j m$ with $m \equiv 8 \pmod{16}$ or $m \in \{121, 137\}$. `H76.lean` defines `IsLoeschian` over $\mathbb{Z}$ (proved equivalent to $\mathbb{N}$ in `isLoeschian_iff_nat`) and `IsSumOfLoeschSq k n` allowing $0 \in L$ (so `¬ IsSumOfLoeschSq 7 n` genuinely means $w(n) \ge 8$), and proves `sixteen_mul_iff` ($k \le 7$), `family_mod_sixteen`, `family_121`, `family_137`, `not_eight_137`, and `nine_137` for all $j \in \mathbb{N}$. What `H76.lean` does **not** prove: $w(n) \le 8$ for all $n \ne 137$ (even on $n \le 4 \cdot 10^7$), $w(16^j m) \le 8$ for $m \equiv 8 \pmod{16}$, or that no $n$ outside the three families has $w(n) \ge 8$.
- **Independent exact recomputation (Step 4)**: `scripts/v2_independent_recompute.py` (`raw/v2_independent_recompute.txt`, `rc=0`) verified by exact brute force for all $1 \le n \le 10^4$ that $w(137) = 9$, $w(n) \le 8$ for all $n \ne 137$, $w(n) \ge 8 \iff n$ belongs to the three families (670 values $\le 10^4$), and $16n \in S_k \iff n \in S_k$ holds for $k \le 7$ and fails at $(k = 8, n = 137)$.
- **Findings (Step 5)**: None.
- **Mutants (Step 2 — 3/3 strictly killed)**:
  - `lean/mut_H76_1.lean` (`raw/mut_H76_1.txt`, Run 1): Relaxed `k ≤ 7` to `k ≤ 8` in `sixteen_mul_iff`. Failed (`rc=1`, **KILLED**). First error line: `mut_H76_1.lean:233:43: error: omega could not prove the goal: a possible counterexample may satisfy the constraints a ≥ 0`.
  - `lean/mut_H76_2.lean` (`raw/mut_H76_2.txt`, Run 1): Changed `8` to `9` in `not_eight_137`. Failed (`rc=1`, **KILLED**). First error line: `mut_H76_2.lean:296:65: error: omega could not prove the goal: No usable constraints found`.
  - `lean/mut_H76_3.lean` (`raw/mut_H76_3.txt`, Run 1): Changed `m % 16 = 8` to `m % 16 = 4` in `family_mod_sixteen`. Failed (`rc=1`, **KILLED**). First error line: `mut_H76_3.lean:342:33: error: Application type mismatch: The argument hm has type m % 16 = 4 but is expected to have type m % 16 = 8 in the application not_seven_of_mod_sixteen hm`.

---

## Cross-Cutting CI & Package Findings (Step 5 / Brief Item 8)

1. `ERROR` (CI axiom-checker bypass on primed Lean names) — `dualscale/lean-niemeier/check_axioms.py:26-30`: `ENTRY` uses `'(?P<name>[^'\n]+)' `, which fails to match any Lean declaration containing a prime `'` (e.g. `DualScale.Niemeier.LevelTwo.coeff_zero_mul'`), and unmatched lines are silently ignored. Appending `'DualScale.Niemeier.LevelTwo.coeff_zero_mul'' depends on axioms: [sorryAx]` to `audit.out` passes with `rc=0` (`PASS: 169 entries, identical to the ledger`)! Confirmed: `scripts/v2_check_axioms_test.py` (`raw/v2_check_axioms_test.txt`, `raw/ci_mut2_primed_sorry_audit.txt`). *Fix*: use `'(?P<name>[^\n]+?)' (?:depends on axioms:|does not depend)` and reject any non-empty, non-comment line not matched by `ENTRY`.
2. `ERROR` (CI axiom-checker bypass in advertised `build.log` mode) — `dualscale/lean-niemeier/check_axioms.py:37-39,60` and `dualscale/lean-niemeier/README.md:497`: `parse(handle.read(), "Niemeier/Audit.lean")` drops `#print axioms` lines from non-`Audit.lean` modules before checking `STANDARD` axioms, so `'DualScale.Niemeier.LevelTwo.bad_thm' depends on axioms: [sorryAx]` printed by another module in `build.log` passes `check_axioms.py` with `rc=0` (`raw/v2_check_axioms_test.txt`, `raw/ci_mut3_buildlog_other_file_sorry.txt`). *Fix*: validate `STANDARD` axioms on all `#print axioms` entries before filtering to `Niemeier/Audit.lean`.
3. `NIT` — `dualscale/lean-niemeier/Niemeier/Audit.lean:155,191`: Headers say `Congruences.lean (17 names)` (actually 19) and `ComplexZero.lean (11 names)` (actually 14). *Fix*: update header counts to `19` and `14`.

---

## Commands Run

| # | Run | What | Exit code | Seconds | Output file |
|---|---|---|---:|---:|---|
| R1-1 | Run 1 | `lean_main.sh .../H61.lean` (0 B output; superseded by R1-3) | 0 | 40.5 | `raw/compile_H61.txt` (0 B — not used) |
| R1-2 | Run 1 | `python3 scripts/make_axiom_files.py` (v1) | 0 | <1 | `raw/make_axiom_files.txt` |
| R1-3 | Run 1 | `lean_main.sh lean/H61_axioms.lean` | 0 | ~14 | `raw/axioms_H61.txt` |
| R1-4 | Run 1 | `lean_main.sh .../H76.lean` (0 B output; superseded by R1-5) | 0 | <1 | `raw/compile_H76.txt` (0 B — not used) |
| R1-5 | Run 1 | `lean_main.sh lean/H76_axioms.lean` | 0 | ~60 | `raw/axioms_H76.txt` |
| R1-6 | Run 1 | `lean_niemeier.py lean/LevelTwoTraceCopy.lean` | 0 | 81 | `raw/compile_H62_LevelTwoTrace.txt` |
| R1-7 | Run 1 | `lean_niemeier.py lean/RealZeroIntervalsCopy.lean` | 0 | 43 | `raw/compile_H71_RealZeroIntervals.txt` |
| R1-8 | Run 1 | `lean_niemeier.py lean/AuditCopy.lean` | 0 | 13 | `raw/axioms_AuditCopy.txt` |
| R1-9 | Run 1 | `python3 scripts/make_axiom_files.py` (v2) | 0 | <1 | `raw/make_axiom_files_v2.txt` |
| R1-10 | Run 1 | `lean_niemeier.py lean/AuditToolchainBAll.lean` (all 107 decls in H62 + H71) | 0 | 13 | `raw/axioms_ToolchainB_all.txt` |
| R1-11 | Run 1 | `check_axioms.py` on `AuditCopy` output vs `AXIOMS.txt` | 0 | <1 | `raw/check_axioms_audit.txt` |
| R1-12 | Run 1 | `lean_main.sh lean/H65_axioms.lean` | 0 | ~378 | `raw/axioms_H65.txt` |
| R1-13 | Run 1 | `python3 scripts/make_mutants.py` (v1) | 0 | <1 | `raw/make_mutants.txt` |
| R1-14 | Run 1 | `lean_main.sh lean/mut_H61_1.lean` | 1 | ~21 | `raw/mut_H61_1.txt` |
| R1-15 | Run 1 | `lean_main.sh lean/mut_H61_2.lean` | 1 | ~12 | `raw/mut_H61_2.txt` |
| R1-16 | Run 1 | `lean_main.sh lean/mut_H61_3.lean` | 1 | ~12 | `raw/mut_H61_3.txt` |
| R1-17 | Run 1 | `lean_niemeier.py lean/mut_H62_1.lean` | 1 | 94 | `raw/mut_H62_1.txt` |
| R1-18 | Run 1 | `lean_niemeier.py lean/mut_H62_2.lean` | 1 | 18 | `raw/mut_H62_2.txt` |
| R1-19 | Run 1 | `lean_main.sh lean/mut_H65_2.lean` (v1 — line-offset syntax error, invalid) | 1 | ~18 | `raw/mut_H65_2.txt` |
| R1-20 | Run 1 | `lean_main.sh lean/mut_H65_3.lean` (v1 — line-offset syntax error, invalid) | 1 | ~18 | `raw/mut_H65_3.txt` |
| R1-21 | Run 1 | `lean_niemeier.py lean/mut_H71_1.lean` | 1 | 83 | `raw/mut_H71_1.txt` |
| R1-22 | Run 1 | `lean_niemeier.py lean/mut_H71_2.lean` (v1 — `isDefEq` timeout) | 1 | 83 | `raw/mut_H71_2.txt` |
| R1-23 | Run 1 | `lean_niemeier.py lean/mut_H71_3.lean` | 1 | 15 | `raw/mut_H71_3.txt` |
| R1-24 | Run 1 | `lean_main.sh lean/mut_H76_1.lean` | 1 | ~61 | `raw/mut_H76_1.txt` |
| R1-25 | Run 1 | `lean_main.sh lean/mut_H76_2.lean` | 1 | ~32 | `raw/mut_H76_2.txt` |
| R1-26 | Run 1 | `lean_main.sh lean/mut_H76_3.lean` | 1 | ~92 | `raw/mut_H76_3.txt` |
| R1-27 | Run 1 | `python3 scripts/make_mutants.py` (v2) | 0 | <1 | `raw/make_mutants_v2.txt` |
| R1-28 | Run 1 | `lean_niemeier.py lean/mut_H62_3.lean` (v2) | 1 | 499 | `raw/mut_H62_3.txt` |
| R1-29 | Run 1 | `lean_main.sh lean/mut_H65_1.lean` (cut mid-run by 40m0s timeout) | timeout | ~144 | `raw/mut_H65_1.txt` (0 B — cut) |
| R2-1 | Run 2 | `taskset -c 2,3 nice -n 19 python3 scripts/fix_remaining_mutants.py` | 0 | <1 | `raw/fix_remaining_mutants.txt` |
| R2-2 | Run 2 | `taskset -c 2,3 nice -n 19 python3 scripts/v2_independent_recompute.py` (self-test fail-closed check) | 1 | 1.85 | `raw/v2_independent_recompute.txt` (overwritten by R2-4) |
| R2-3 | Run 2 | `taskset -c 2,3 nice -n 19 python3 scripts/v2_check_axioms_test.py` | 0 | 0.65 | `raw/v2_check_axioms_test.txt` |
| R2-4 | Run 2 | `taskset -c 2,3 nice -n 19 python3 scripts/v2_independent_recompute.py` (all 5 hypotheses) | 0 | 0.95 | `raw/v2_independent_recompute.txt` |
| R2-5 | Run 2 | `lean_niemeier.py lean/mut_H71_2.lean` | 1 | 54 | `raw/mut_H71_2_run2.txt` |
| R2-6 | Run 2 | `lean_main.sh lean/mut_H65_1.lean` | 1 | 318 | `raw/mut_H65_1_run2.txt` |
| R2-7 | Run 2 | `lean_main.sh lean/mut_H65_2.lean` | 1 | 256 | `raw/mut_H65_2_run2.txt` |
| R2-8 | Run 2 | `lean_main.sh lean/mut_H65_3.lean` | 1 | 110 | `raw/mut_H65_3_run2.txt` |

---

## Not Checked

- Re-running the three `H65` mutants with full `import Mathlib.Tactic` so their first error line is the mathematical failure at lines 141/131/155 rather than the missing `NeZero 2` instance (omitted due to the 35-minute time budget; their mathematical failures at lines 141/131/155 are present in `raw/mut_H65_{1,2,3}_run2.txt`).
- Executing the producer's experiment scripts (`docs/elenchus/autoresearch/experiments/h61.py`, `h61_consequences.py`, `h62.py`, `h62_proof.py`, `h65.py`, `h71.py`, `h76.py`): read in full, not re-run (prioritized V2's own independent exact Python recomputations per `brief2.md` Step 4).
- Closed form of $y_3$ on page 57 of Ramanujan's lost notebook (unproved in `H61.lean` and `deep/H61.md`), and the open Waring upper bound of `H76` beyond $n \le 10^4$.
- Upstream precompiled libraries mounted read-only in Toolchain B (`TauCeti` lattice constructions, `FrustratedOptimality` `norm_tau_le` and M3 Leech zero certificate, Mathlib `RamanujanFormula`), `leanchecker --fresh`, networked `lake build`, and live execution of `.github/workflows/lean_niemeier.yml`.
- External published literature (`Andrews 2005`, `Huber 2007`, `Berndt–Bialek 2005`, `Andrews–Berndt` volumes): no network access in the verification sandbox.
