# Cross-Family Adversarial Verification Report (Pieces A, B, C)

- **Date:** 2026-12-27
- **Verifier:** Antigravity (Google DeepMind / Gemini model family)
- **Work under review:** Uncommitted additions/edits on `main` in `/mnt/data/xdev-cache/agora-wt/agy/SocrateAI-Scientific-RajMathRecovery/thread-e8-h45-review`:
  - **Piece A:** Thread from congruences of $\tau$ to spherical 3-designs of the 23 rootful Niemeier lattices (`dualscale/lean-niemeier`, Lean v4.36.0)
  - **Piece B:** The 240 roots of $E_8$ are a spherical 7-design and not an 8-design (`dualscale/lean`, Lean v4.34.0-rc2)
  - **Piece C:** Hypothesis H45 on three seventh-order mock theta functions (`dualscale/lean`, Lean v4.34.0-rc2)
- **Prompt-injection check (running):** No instructions addressed to the verifier were found in any file read so far.

---

## Step 1 — Wording against outputs (Piece A)

### Files read and checked
- `docs/elenchus/autoresearch/thread_tau_designs/README.md` (lines 1–246, read in full)
- `dualscale/lean-niemeier/Niemeier/RootDesign.lean` (lines 1–639)
- `dualscale/lean-niemeier/Niemeier/RootDesignSpherical.lean` (lines 1–402)
- `dualscale/lean-niemeier/Niemeier/RootDesignAudit.lean` (lines 1–74) and `dualscale/lean-niemeier/ROOT_DESIGN_AXIOMS.txt` (lines 1–86)
- `dualscale/ci/root_design_audit.py` (lines 1–70)
- Imported statements referenced in the 8-step table: `dualscale/lean/DualScale/Elenchus/Autoresearch/Tau691Unconditional.lean`, `dualscale/lean-niemeier/Niemeier/Bridge.lean`, `dualscale/lean-niemeier/Niemeier/Rootful.lean`, `dualscale/lean-niemeier/Niemeier/RootSystems.lean`, `dualscale/lean/DualScale/Elenchus/Autoresearch/SphericalDesign.lean`, `dualscale/lean/DualScale/Elenchus/Autoresearch/A2SphericalDesign.lean`
- Integration diff and cross-references: `git status --short`, `git diff` (`.github/workflows/lean_niemeier.yml`, `dualscale/lean-niemeier/lakefile.toml`, `dualscale/lean-niemeier/README.md`), `docs/elenchus/autoresearch/REGISTER.md` (row H70), `docs/elenchus/autoresearch/programme/PRINCIPLES.md` (section 1), `dualscale/refs/bib/dualscale.bib` (all 7 cited bib keys)
- Existing outputs in `docs/elenchus/autoresearch/thread_tau_designs/outputs/`: `steps.jsonl`, `lake_route.jsonl`, `thread_exact_output.jsonl`, and `make_report.py` / `run_checks.py` / `lake_route.py` / `mutants.py`. (As noted in the review brief, the mutant run for Piece A was still in progress when this review started, so `outputs/mutants_output.jsonl` and `RESULTS.md` are not yet present on disk.)

### Agreement check
1. **Table of the eight steps (`thread_tau_designs/README.md:25-34`):**
   - **Step 1 (`ramanujan_tau_691`):** Matches `Tau691Unconditional.lean:315-316` (`(691 : ℤ) ∣ tau n - ((ArithmeticFunction.sigma 11 n : ℕ) : ℤ)` for every `n : ℕ`).
   - **Step 2 (`int_representationNumber`, `int_sub_dvd`, `leech_dvd`):** Matches `Bridge.lean:87-112, 179-184` (for rational `IntegralLattice V` positive definite, even, unimodular, `finrank ℤ M = 24`, and `hm : m ≠ 0`).
   - **Step 3 (`rootCount_eq`, `niemeier_representationNumber`):** Substantively matches `Rootful.lean:29-30, 94-103`, with one minor naming precision noted below (M1).
   - **Step 4 (`card_mul_rootForm`, `rank_mul_rootSum_rootLattice`):** Matches `RootDesign.lean:152-158, 383-386`, with unmentioned `B.IsSymm` and `B.Nondegenerate` hypotheses on the abstract bilinear form over `ℚ` noted below (M2) and `t.Valid` explained later at lines 90 and 140.
   - **Step 5 (`rootSum_sumRootLattice_iff`, `rootSum_sumRootLattice_iff_row`, `components_iff`):** Matches `RootDesign.lean:558-595` and `RootSystems.lean:348-356` (comparison of the component list `cs` with a row `r.components` is as a `Multiset Component`, i.e., up to permutation of summands, which is mathematically required).
   - **Step 6 (`rootSum_lattice`, `tau_mul_rootSum_lattice`):** Matches `RootDesign.lean:613-637` (holds for all `m : ℕ`). Note `dualscale/lean-niemeier/README.md:406` writes "for `m ≥ 1`", which slightly understates `tau_mul_rootSum_lattice` (no `m ≠ 0` hypothesis is needed or present in `RootDesign.lean:628`).
   - **Step 7 (`niemeier_isSphericalDesign_three`, `niemeier_not_isSphericalDesign_four`, `niemeier_isSphericalDesign_iff`, `niemeier_exists_design`):** Matches `RootDesignSpherical.lean:314-340, 394-399` (note `niemeier_not_isSphericalDesign_four` does not even need `hspan`, and `niemeier_exists_realisation` at line 387 explicitly includes the spanning condition alongside `niemeier_exists_design` at line 394). See M3 below on `make_report.py`'s `STATEMENTS` list.
   - **Step 8 (`tau_to_root_design`) and quoted block (`thread_tau_designs/README.md:43-58`):** Lines 44–55 match `RootDesignSpherical.lean:355-366` character-for-character, and line 57 accurately paraphrases lines 367–368. Note that "Steps 1, 2, 3, 6 and 7 in one statement" includes only the Leech divisibility clause (`leech_dvd`) from Step 2 (not the general-lattice `int_representationNumber` / `int_sub_dvd`), the product identity of Step 6 (from which the second-moment constant `h` is recoverable at `m = 1`), and the fixed-`φ` design clauses of Step 7 (existence of `φ` is separate in `niemeier_exists_realisation` / `niemeier_exists_design`).
2. **"What links τ to the designs here, and what does not" (`thread_tau_designs/README.md:61-80`):**
   - Honest and admirably direct: it explicitly states that `tau_to_root_design` multiplies two independently proved identities without deriving the design from `τ` or `τ` from the design, that Venkov's weight-14 harmonic theta series argument is **not** formalised, and that both the analytic half of Venkov's lemma and the fact that the roots of an even lattice form an orthogonal sum of ADE root lattices are missing.
   - One minor inaccuracy in a sentence of this section is listed below (M4).
3. **"What is not in Lean" (`thread_tau_designs/README.md:132-142`) and "What must be trusted" (`lines 144-156`):**
   - Accurate: covers Venkov's modular-form proof, higher shells (`norm ≥ 4`), ADE decomposition of lattice roots, uniqueness of glued lattices and `AtMost 24`, dimension 9 (`594 > 242`, matching `thread_exact_output.jsonl:117`), TauCeti's `numRoots` formula table bridged via `representationNumber_rootLattice_two`, and the `finsum` convention on `rootSum`.
4. **Outputs and integration checks (`thread_tau_designs/README.md:158-246`):**
   - `outputs/steps.jsonl`: all 20 module builds, `exact` (125 rows: 111 checks, 14 controls, 0 failures), `audit_check` (59 names), `audit_lean` (59 entries, 0 non-standard axioms), `ledger`, 3 negative ledger controls (`rc=1`), and 3 `leanchecker` replays (`SphericalDesign`, `RootDesign`, `RootDesignSpherical`) match the text.
   - `outputs/lake_route.jsonl`: all 9 offline `lake` workflow steps (`rc=0`, 19,598 jobs, 169 main ledger entries + 59 thread ledger entries, `audit_lean.py` on 18 files) match the text.
   - `ROOT_DESIGN_AXIOMS.txt`: 59 entries (36 in `RootDesign.lean`, 23 in `RootDesignSpherical.lean`), all using subsets of `{propext, Classical.choice, Quot.sound}` (`exists_numRoots_eq` uses `[propext]`; the other 58 use all three).
   - All 7 bib keys resolve in `dualscale/refs/bib/dualscale.bib`; `REGISTER.md:174` (H70) and `PRINCIPLES.md:113-115` match the descriptions at lines 218–225.

### Mismatches and minor inaccuracies found in Step 1
- **M1 (minor wording vs Lean declaration, `thread_tau_designs/README.md:29` vs `dualscale/lean-niemeier/Niemeier/Rootful.lean:29-30, 94-96`):** Row 3 attributes "`N` has `24 h` roots and `r_N(2m) = r_Λ(2m) + 24 h τ(m)`" to `rootCount_eq` and `niemeier_representationNumber`. In `Rootful.lean`, `rootCount_eq` proves `r.rootCount = 24 * r.coxeterNumber` (an equality of enum fields, not yet `r.lattice.representationNumber 2 = 24 * r.coxeterNumber`, which additionally uses TauCeti's `r.representationNumber_lattice_two`, as done in `RootDesignSpherical.lean:375`), and `niemeier_representationNumber` writes `(r.rootCount : ℤ) * tau m` on the right-hand side.
- **M2 (omitted standard hypotheses in prose summary, `thread_tau_designs/README.md:30` and `dualscale/lean-niemeier/README.md:397` vs `dualscale/lean-niemeier/Niemeier/RootDesign.lean:152`):** `card_mul_rootForm` is stated for a bilinear form `B : LinearMap.BilinForm ℚ V` assuming `(hB : B.IsSymm)` and `(hnd : B.Nondegenerate)`, which are not mentioned in the one-line summary (though implicit in writing `(v, x)` as an inner product, and automatically discharged when applied to `L.IsPosDef`).
- **M3 (mismatch between README table and `make_report.py` statement copier, `thread_tau_designs/README.md:33, 40-41` vs `docs/elenchus/autoresearch/thread_tau_designs/make_report.py:59-63`):** Line 33 names `niemeier_isSphericalDesign_iff` for Step 7 ("they are a `t`-design exactly for `t ≤ 3`") and line 40 says "The statements, copied from the sources by the script, are in the section 'Statements' of `RESULTS.md`." However, `STATEMENTS` in `make_report.py:62` lists `niemeier_strength_le_three` instead of `niemeier_isSphericalDesign_iff` (and omits `niemeier_exists_realisation`, which carries the `Submodule.span ℝ (Set.range φ) = ⊤` clause of "Such a realisation exists").
- **M4 (minor over-broad sentence, `thread_tau_designs/README.md:32, 71-72` vs `dualscale/lean-niemeier/Niemeier/RootDesign.lean:628-637`):** Line 71–72 says "No modular form is used in steps 4 to 7." That is true for Steps 4, 5, 7 and the first theorem of Step 6 (`rootSum_lattice`) — i.e., for the entire proof of the spherical design property (as `dualscale/lean-niemeier/README.md:424` accurately phrases it) — **except** that the table (line 32) places `tau_mul_rootSum_lattice` in Step 6, and `tau_mul_rootSum_lattice` invokes `niemeier_representationNumber`, which depends on the modularity of the rank-24 theta series and `qExpansion_discriminant_coeff`.
- **M5 (slight overstatement of quote checker, `thread_tau_designs/README.md:186-188` vs `make_report.py:275-282`):** Line 188 says `make_report.py` checks that "each block of Lean quoted in this file is in the sources line for line", whereas `make_report.py:277-281` actually checks each stripped line independently as a substring (`line.strip() in src`) across any of the 20 chain files (including comments), without checking multi-line adjacency.
- **M6 (unfinished run artifacts at review start, `thread_tau_designs/README.md:4, 41, 160, 246`):** `RESULTS.md` and `outputs/mutants_output.jsonl` are not yet on disk (per the review prompt, `mutants.py` was still running), and line 246 holds the placeholder `REPLACE_CROSS_FAMILY`.

---

## Step 2 — Adequacy of the Lean statements (Piece A)

Each of the 17 named declarations in `dualscale/lean-niemeier/Niemeier/RootDesign.lean` and `dualscale/lean-niemeier/Niemeier/RootDesignSpherical.lean` was audited against its surrounding section variables and imported definitions (`TauCeti.IntegralLattice`, `SphericalDesign.lean`, `Bridge.lean`, `Rootful.lean`, `RootSystems.lean`) for vacuity, unsatisfiable hypotheses, junk values (`finsum`, truncated `ℕ` subtraction, division by zero), empty types, and unmentioned/missing hypotheses.

### Declaration-by-declaration audit
1. **`rootReflection` (`RootDesign.lean:59`):** `x - B x a • a`. Division-free; equals the standard orthogonal reflection $x - \frac{2 B(x,a)}{B(a,a)} a$ whenever $B(a,a) = 2$. Every theorem using it as an involution supplies `B a a = 2` (or membership in `rootSet L`).
2. **`rootForm` (`RootDesign.lean:88-89`):** Finite sum `∑ v ∈ S, LinearMap.BilinForm.linMulLin (B v) (B v)` over `S : Finset V`; evaluates to `∑ v ∈ S, B v x * B v y` (`rootForm_apply`). No infinite sum or division; furthermore `card_mul_rootForm` states its conclusion directly with `∑ v ∈ S, B v x * B v y` without mentioning `rootForm`.
3. **`card_mul_rootForm` (`RootDesign.lean:152-158`):** Non-vacuous (instantiated for all valid simply-laced Dynkin types in `rank_mul_rootSum_rootLattice`). Written multiplicatively `(Fintype.card ι : ℚ) * ∑ v ∈ S, B v x * B v y = 2 * S.card * B x y`, avoiding division by zero even when `ι` is empty (when `ι` is empty, `V = {0}` and `S = ∅` because `B 0 0 = 0 ≠ 2`, giving `0 = 0`). Connectedness is encoded as `∀ f : ι → ℚ, (∀ i j, B (e i) (e j) = -1 → f i = f j) → ∀ i j, f i = f j`, which is equivalent to graph connectedness since `ℚ` has `0 ≠ 1` and `B` is symmetric. As noted in M2, `(hB : B.IsSymm)` and `(hnd : B.Nondegenerate)` are present in Lean and omitted in the one-line README table summary.
4. **`DiagramConnected` (`RootDesign.lean:226-227`):** `∀ f : Fin n → ℚ, (∀ i j, C i j = -1 → f i = f j) → ∀ i j, f i = f j`. On symmetric Cartan matrices of types A, D ($n \ge 4$), E ($n \ge 4$), the `-1` entries are exactly the Dynkin diagram edges, and `0 ≠ 1` in `ℚ` ensures equivalence with graph connectedness (disconnected cases like `D 2` and `E 3` fail it).
5. **`rootSet` (`RootDesign.lean:314`):** `(fun x : L => (x : V)) '' L.vectorsOfNorm 2`. Equivalent to `v ∈ L.carrier ∧ L.form v v = 2` (`mem_rootSet`), with cardinality `L.representationNumber 2` (`ncard_rootSet`). Note TauCeti's `IntegralLattice` also carries `isFullLattice` (the carrier spans `V` over `ℚ`).
6. **`rootSum` (`RootDesign.lean:337-338`):** Defined via `∑ᶠ v ∈ rootSet L, L.form v x * L.form v y`. While Mathlib's `finsum` defaults to `0` on infinite support, **no theorem in either file relies on this junk fallback**: every nontrivial theorem using `rootSum` is on a positive definite lattice (`hL : L.IsPosDef`, `Component.rootLattice`, `sumRootLattice cs`, `r.rootLattice`, or `r.lattice`), where `rootSet_finite` proves `rootSet` is finite and `rootSum_eq_sum` equates `rootSum` to the ordinary `Finset.sum`. (The only theorem without `IsPosDef` is `rootSum_zero : rootSum L 0 0 = 0`, where every summand is `0`.) The README (`lines 150-153`) explicitly explains this.
7. **`sumRootLattice` (`RootDesign.lean:492-494`):** `pi fun i => cs[i].rootLattice`, the orthogonal direct sum over `cs : List Component`, where each `Component` bundles `t : DynkinType` with `t.Valid ∧ t.IsSimplyLaced`.
8. **`rootSum_sumRootLattice_iff` (`RootDesign.lean:558-560`):** Non-vacuous and sound for all `cs : List Component`. (For `cs = []`, both sides hold trivially; for `cs ≠ []`, every component has `rank ≥ 1` and positive definite form, uniquely pinning `c = 2 * h`.) "One Coxeter number" is expressed via `k.1.numRoots = k.rank * h`, as documented in the README.
9. **`rootSum_sumRootLattice_iff_row` (`RootDesign.lean:589-592`):** Non-vacuous (`cs = []` is excluded by `(cs.map Component.rank).sum = 24`; 23 multisets satisfy both sides, while e.g. `[A23, A1]` has rank 24 and fails both). Note `(r.components : Multiset Component) = cs` compares `cs` to a row up to permutation of components, which is mathematically necessary since permuting orthogonal summands preserves both rank and the root-sum identity.
10. **`rootSum_lattice` (`RootDesign.lean:613-614`):** Non-vacuous (`RootfulNiemeierType` has 23 constructors, each a positive definite rank-24 lattice with `24 h ≥ 48` roots). Exact match to README Step 6.
11. **`tau_mul_rootSum_lattice` (`RootDesign.lean:628-631`):** Subtraction `((r.lattice.representationNumber (2 * m) : ℚ) - leechLattice.representationNumber (2 * m))` is performed in `ℚ` **after** casting from `ℕ`, avoiding the truncated `Nat.sub` trap when `tau m < 0` (e.g. `m = 2`, `tau 2 = -24`, where `r_N(4) < r_Λ(4)`). Holds for all `m : ℕ` (`0 = 0` at `m = 0`; nontrivial for `m ≥ 1`).
12. **`unitRoots` (`RootDesignSpherical.lean:63-64`):** `(hL.finite_vectorsOfNorm 2).toFinset.image fun v => (Real.sqrt 2)⁻¹ • φ v`. Requires `hL : L.IsPosDef` in its signature so finiteness is proved, not defaulted; `(Real.sqrt 2)⁻¹ ≠ 0`. Under `hφ`, every element has norm `1` and the cardinality is `L.representationNumber 2`.
13. **`isSphericalDesign_three_unitRoots` (`RootDesignSpherical.lean:236-240`):** Non-vacuous; every explicit hypothesis (`hL`, `hφ`, `hspan`, `hc`, `hne`) is necessary and jointly satisfiable. Section variables include `[FiniteDimensional ℝ E] [MeasurableSpace E] [BorelSpace E]`; although `[MeasurableSpace E] [BorelSpace E]` are not mentioned in README prose, `BorelSpace E` forces `‹MeasurableSpace E› = borel E` (so no degenerate $\sigma$-algebra can be passed), and `EuclideanSpace ℝ (Fin n)` carries these instances in Mathlib.
14. **`not_isSphericalDesign_four_unitRoots` (`RootDesignSpherical.lean:257-259`):** `hn : 9 < Module.finrank ℝ E` over `ℕ` means `dim E ≥ 10`. Does not even need `hspan` or `hne` (if `L` has no roots, `unitRoots` is `∅`, and `IsSphericalDesign` requires `X.Nonempty`). Note `thread_tau_designs/README.md:111` writes "roots of an integral lattice" where `hL : L.IsPosDef` is an argument (automatic whenever an isometric Euclidean realisation `hφ` exists; `dualscale/lean-niemeier/README.md:416` explicitly says "positive definite integral lattice").
15. **`niemeier_isSphericalDesign_iff` (`RootDesignSpherical.lean:337-340`):** Non-vacuous (hypotheses witnessed for every `r` by `niemeier_exists_realisation`), exact match to README Step 7 (`IsSphericalDesign t (unitRoots ...) ↔ t ≤ 3`).
16. **`niemeier_exists_design` (`RootDesignSpherical.lean:394-398`):** Takes only `(r : RootfulNiemeierType)` with **no** typeclass or realisation hypotheses, constructing `φ` into `EuclideanSpace ℝ (Fin (Module.finrank ℤ r.lattice))` and proving `hφ`, `IsSphericalDesign 3`, and `¬ IsSphericalDesign 4`. This unconditionally proves non-vacuity of the design theorems. (The companion `niemeier_exists_realisation` at line 387 also includes `Submodule.span ℝ (Set.range φ) = ⊤` explicitly, witnessing all hypotheses of `niemeier_isSphericalDesign_iff` and `tau_to_root_design`.)
17. **`tau_to_root_design` (`RootDesignSpherical.lean:355-368`):**
    - **Not vacuous or trivial:** `r` ranges over 23 types; `hm : m ≠ 0` holds for all `m ≥ 1`; `(E, φ, hφ, hspan)` is witnessed for every `r` by `niemeier_exists_realisation r`; subtraction `(r_N(2m) : ℝ) - r_Λ(2m)` is in `ℝ` (not `ℕ`).
    - **Hypotheses vs README:** Every explicit hypothesis (`r`, `hm`, `φ`, `hφ`, `hspan`) is shown verbatim in `thread_tau_designs/README.md:44-46`; only the standard ambient section typeclasses on `E` (including `[MeasurableSpace E] [BorelSpace E]`) are implicit and summarized at line 58.
    - **Is `tau_to_root_design` more than the conjunction of earlier theorems, and does the README say so correctly?** No, it is **not** more than the conjunction of earlier theorems (its first six conjuncts are direct restatements of `ramanujan_tau_691`, `leech_dvd`, `niemeier_representationNumber` + `rootCount_eq`, `card_unitRoots` + `representationNumber_lattice_two` + `rootCount_eq`, `niemeier_isSphericalDesign_three`, and `niemeier_not_isSphericalDesign_four`; its seventh conjunct is the real-space transport of `tau_mul_rootSum_lattice`, obtained by multiplying Conjunct 3 by `sum_unitRoots_inner_sq` + `rootSum_lattice`). **Both the docstring (`RootDesignSpherical.lean:353-354`) and `thread_tau_designs/README.md:65-69` state this explicitly and accurately.**

---

## Step 3 — Independent exact recomputation (no Lean, clean-room Python)

### Script and saved outputs
- Script written from scratch using only Python `int`, `fractions.Fraction`, and `itertools` (neither `thread_exact.py` nor `e8_exact.py` was imported, copied, or even opened):
  - `agy_review/recompute_step3.py`
  - `agy_review/recompute_step3_output.txt`
  - `agy_review/recompute_step3_output.json`

### What was recomputed and compared
- **(a) Irreducible root systems $A_3, D_4, E_6, E_8$:** Constructed in two independent ways — (i) Weyl reflection closure of simple roots from the Cartan matrices, and (ii) explicit rational Euclidean coordinates ($e_i - e_j \in \mathbb{Q}^4$ for $A_3$; $\pm e_i \pm e_j \in \mathbb{Q}^4$ for $D_4$; $\{x \in E_8 : x_6 = x_7 = x_8\}$ for $E_6$; half-integer/integer coordinates for $E_8$).
  - Counts and constants:
    - $A_3$: rank $3$, $h = 4$, $12$ roots, $\sum_{v} (v,x)(v,y) = 8(x,y) = 2h(x,y)$ (verified on full Cartan basis and Euclidean spanning pairs).
    - $D_4$: rank $4$, $h = 6$, $24$ roots, $\sum_{v} (v,x)(v,y) = 12(x,y) = 2h(x,y)$.
    - $E_6$: rank $6$, $h = 12$, $72$ roots, $\sum_{v} (v,x)(v,y) = 24(x,y) = 2h(x,y)$.
    - $E_8$: rank $8$, $h = 30$, $240$ roots ($112 + 128$), $\sum_{v} (v,x)(v,y) = 60(x,y) = 2h(x,y)$.
  - Agreement: 100% match with `thread_tau_designs/README.md` and `outputs/thread_exact_output.jsonl` (rows `A3`, `D4`, `E6`, `E8`).
- **(b) Reducible root system $A_1 + A_2$ (rank 3, $2 + 6 = 8$ roots):**
  - Form matrix $B = \mathrm{diag}([2], [[2,-1],[-1,2]])$; root-sum matrix $Q = \mathrm{diag}([8], [[12,-6],[-6,12]])$.
  - Diagonal ratios $Q_{ii} / B_{ii} = [4, 6, 6]$, so $Q$ is **not** a scalar multiple of $B$. Furthermore $3 Q_{ii} = [24, 36, 36]$ whereas $2 |S| B_{ii} = [32, 32, 32]$, matching `thread_exact_output.jsonl:119` (`mutant_not_connected_A1_A2`).
- **(c) $\tau(m)$ for $1 \le m \le 20$ from $q \prod_{n \ge 1} (1 - q^n)^{24}$:**
  - $\tau(1\dots 10) = [1, -24, 252, -1472, 4830, -6048, -16744, 84480, -113643, -115920]$ (exact match with `thread_exact_output.jsonl:81`).
  - $\tau(11\dots 20) = [534612, -370944, -577738, 401856, 1217160, 987136, -6905934, 2727432, 10661420, -7109760]$.
  - $691 \mid (\tau(m) - \sigma_{11}(m))$ holds for every $m \in \{1, \dots, 20\}$.
  - Modulus $692$ fails already at $m = 2$ (and at every $2 \le m \le 20$): $\tau(2) - \sigma_{11}(2) = -24 - 2049 = -2073 = -3 \times 691 \equiv 3 \pmod{692}$ (exact match with `thread_exact_output.jsonl:124`).
  - Derived norm-4 vector counts: $r_\Lambda(4) = 196560$, $r_{E_8^3}(4) = 179280$, $r_{D_{24}}(4) = 170064$ (exact match with `thread_exact_output.jsonl:85-87` and `dualscale/lean-niemeier/README.md`).
- **(d) Moments of the 240 unit roots $x = v / (2\sqrt{2})$ of $E_8$:**
  - Exhaustive box search over $\{-2, \dots, 2\}^8$ found $3409$ vectors in `InE8` and $240$ with $\sum v_i^2 = 8$, identical to the $112 + 128$ construction (exact match with `open_item_o6b_e8/RESULTS.md:58`).
  - Tested on six integer vectors $a$ of squared norms $1, 2, 8, 8, 36, 69$: in all six cases $\sum \langle a, x \rangle^2 = 30 |a|^2$, $\sum \langle a, x \rangle^4 = 9 |a|^4$, and $\sum \langle a, x \rangle^6 = \frac{15}{4} |a|^6$ in exact rational arithmetic.
  - Degree 8 is **not** a multiple of $|a|^8$: for $w_A = (2,2,0,0,0,0,0,0)$ and $w_B = (2,1,1,1,1,0,0,0)$, both have $|a|^2 = 8$, yet $\sum \langle w_A, x \rangle^8 = 9984$ (doubled: $40894464$) and $\sum \langle w_B, x \rangle^8 = 7464$ (doubled: $30572544$), whereas a spherical 8-design of $240$ points in $\mathbb{R}^8$ would give $7680$ (exact match with `open_item_o6b_e8/README.md:107-109` and `RESULTS.md:69`).
- **(e) Niemeier row $A_{11} D_7 E_6$ (and full 23-row enumeration):**
  - Ranks $11 + 7 + 6 = 24$; single common Coxeter number $h = 12$ ($11+1 = 2(7-1) = 12$); root counts $132 + 84 + 72 = 288 = 24 \times 12$.
  - Constructed all $288$ roots in $\mathbb{Z}^{24}$ and verified the full $24 \times 24$ bilinear identity $\sum_{v} (v,x)(v,y) = 24 (x,y) = 2h(x,y)$.
  - Degree-4 ratio $\sum (v,x)^4 / (x,x)^2$ is $18$ at a simple root and $9$ at the sum of two simple roots from distinct components (matching `thread_exact_output.jsonl:68`).
  - Independent partition enumeration of all rank-24 single-$h$ ADE multisets yielded $23$ rows across $18$ distinct Coxeter numbers (matching `thread_exact_output.jsonl:51`).

---

## Step 4 — Lean v4.36.0 checks on Piece A (`lean436.py`, run sequentially one at a time)

Helper used (strictly sequentially, one job at a time):
`python3 -I /mnt/data/xdev-cache/tmp/claude-1000/s/685842956958/scratchpad/thread/agy/tools/lean436.py /absolute/path/File.lean`

All files and captured outputs are saved in `agy_review/lean/`.

### (a) Unchanged control
- **File:** `agy_review/lean/Control_RootDesignSpherical.lean` (exact copy of `dualscale/lean-niemeier/Niemeier/RootDesignSpherical.lean`)
- **Result:** `rc=0 21s`, zero errors, zero warnings (`agy_review/lean/Control_RootDesignSpherical.lean.out.txt`).

### (b) Independent mutants (all distinct from the 38 rows of `thread_tau_designs/mutants.py`)
1. **`agy_review/lean/Mutant1_RootDesign_drop_heS.lean`** (copy of `RootDesign.lean`, dropping `(heS : ∀ i, e i ∈ S)` from `card_mul_rootForm` at line 154):
   - **Lean result:** Refused with `rc=1 26s`. First errors inside `card_mul_rootForm` (`lines 151, 153, 162, 165, 167: Unknown identifier 'heS'`), followed by type mismatch and unsolved goals in `card_mul_rootSum` (`lines 380, 387`).
   - **Why the changed statement is false:** Take $V = \mathbb{Q}^2$ with the $A_2$ bilinear form $B(e_1,e_1)=B(e_2,e_2)=2$, $B(e_1,e_2)=-1$ (symmetric, nondegenerate, connected graph on $\{e_1,e_2\}$), and take $S = \{e_1, -e_1\}$ (norm 2, closed under its own reflections $s_{\pm e_1}$, $|S| = 2$, $n = 2$, but $e_2 \notin S$). At $x = y = e_1$, the left-hand side is $2 \cdot (2^2 + (-2)^2) = 16$, whereas the right-hand side is $2 \cdot 2 \cdot 2 = 8 \neq 16$.
2. **`agy_review/lean/Mutant2_RootDesign_quantifier_swap.lean`** (copy of `RootDesign.lean`, weakening `∃ h : ℕ, ∀ k ∈ cs, k.1.numRoots = k.rank * h` to `∀ k ∈ cs, ∃ h : ℕ, k.1.numRoots = k.rank * h` in `rootSum_sumRootLattice_iff` at line 560):
   - **Lean result:** Refused with `rc=1 26s`. First errors inside `rootSum_sumRootLattice_iff` (`lines 560, 570, 571, 578`), followed by type mismatch in `rootSum_sumRootLattice_iff_row` (`line 588`).
   - **Why the changed statement is false:** Every valid simply-laced component individually has an integer Coxeter number (`exists_numRoots_eq`), so the weakened right-hand side `∀ k ∈ cs, ∃ h, ...` holds for **every** list `cs`. For `cs = [A1, A2]`, however, Step 3(b) showed that the root sum of `A1 ⊕ A2` is $4 B_{A_1} \oplus 6 B_{A_2}$, which is **not** a scalar multiple of $B_{A_1} \oplus B_{A_2}$; thus the mutated equivalence asserts `False ↔ True`.
3. **`agy_review/lean/Mutant3_RootDesignSpherical_second_moment_c.lean`** (copy of `RootDesignSpherical.lean`, changing `(c / 2) * ‖a‖ ^ 2` to `c * ‖a‖ ^ 2` in `sum_unitRoots_inner_sq` at line 219):
   - **Lean result:** Refused with `rc=1 29s`. First error inside `sum_unitRoots_inner_sq` (`line 186`: unsolved goal `↑c * ‖a‖ ^ 2 * (1 / 2) = ↑c * ‖a‖ ^ 2`), followed by `isSphericalDesign_three_unitRoots` (`line 215`) and `tau_to_root_design` (`line 369`: unsolved goal `↑r.coxeterNumber * ‖a‖ ^ 2 * 2 = ↑r.coxeterNumber * ‖a‖ ^ 2`).
   - **Why the changed statement is false:** Because unit roots divide norm-$\sqrt{2}$ lattice roots by $\sqrt{2}$, the second moment scales by $1/2$. For any rootful Niemeier lattice $N$ of Coxeter number $h \ge 2$ in a spanning 24-dimensional realisation, `rootSum` has $c = 2h$, whereas $\sum_{x \in \text{unitRoots}} \langle a, x \rangle^2 = \frac{24h}{24} \|a\|^2 = h \|a\|^2 \neq 2h \|a\|^2$ for any $a \neq 0$.

### (c) `#print axioms` check (`agy_review/lean/Axioms_PieceA.lean`)
File importing `Niemeier.RootDesignSpherical` with `open DualScale.Niemeier.RootDesign`:
- **Lean result:** `rc=0 20s`
- **Exact Lean output:**
  ```text
  'DualScale.Niemeier.RootDesign.tau_to_root_design' depends on axioms: [propext, Classical.choice, Quot.sound]
  'DualScale.Niemeier.RootDesign.niemeier_isSphericalDesign_iff' depends on axioms: [propext,
   Classical.choice,
   Quot.sound]
  ```
  Both depend on the three standard Lean axioms only.

---

## Step 5 — Lean v4.34.0-rc2 checks on Piece B (`lean434.sh`, run sequentially one at a time)

Helper used (strictly sequentially, one job at a time):
`/mnt/data/xdev-cache/tmp/claude-1000/s/685842956958/scratchpad/thread/agy/tools/lean434.sh /absolute/path/File.lean`

### (a) `#print axioms` check (`agy_review/lean/Axioms_PieceB.lean`)
File importing `DualScale.Elenchus.Autoresearch.E8SphericalDesign` and printing the axioms of `isSphericalDesign_unitRoots_iff` and three lattice theorems (`mem_rootsDoubled_iff_minimal`, `latticeE8_eq_closure_simpleRoots`, `gram_simpleRoots`):
- **Lean result:** `rc=0 207s (wait for the lock included)` (`agy_review/lean/Axioms_PieceB.lean.out.txt`).
- **Exact Lean output:**
  ```text
  'DualScale.Elenchus.Autoresearch.E8SphericalDesign.isSphericalDesign_unitRoots_iff' depends on axioms: [propext,
   Classical.choice,
   Quot.sound]
  'DualScale.Elenchus.Autoresearch.E8SphericalDesign.mem_rootsDoubled_iff_minimal' depends on axioms: [propext,
   Classical.choice,
   Quot.sound]
  'DualScale.Elenchus.Autoresearch.E8SphericalDesign.latticeE8_eq_closure_simpleRoots' depends on axioms: [propext,
   Classical.choice,
   Quot.sound]
  'DualScale.Elenchus.Autoresearch.E8SphericalDesign.gram_simpleRoots' depends on axioms: [propext,
   Classical.choice,
   Quot.sound]
  ```
  All depend on the three standard Lean axioms only.

### (b) Independent mutant of `E8SphericalDesign.lean` (`agy_review/lean/Mutant_E8_fourth_moment.lean`)
- **Change (not among the 46 rows of `open_item_o6b_e8/mutants.py`, which has no mutant on `sum_unitRoots_pow_four` or `moment_four`):** In `sum_unitRoots_pow_four` (`E8SphericalDesign.lean:549`), changed `9 * ‖a‖ ^ 4` to `10 * ‖a‖ ^ 4`.
- **Why the changed statement is false:** At $a = (1, 0, 0, 0, 0, 0, 0, 0)$ ($\|a\| = 1$), $\sum_{x \in \text{unitRoots}} \langle a, x \rangle^4 = 576 / 64 = 9 = \frac{3 \cdot 240}{8 \cdot 10} \neq 10$ (recomputed in Step 3(d)).
- **Lean result:** Refused with `rc=1 265s (wait for the lock included)` (`agy_review/lean/Mutant_E8_fourth_moment.lean.out.txt`). First error inside `sum_unitRoots_pow_four` (`line 551:91`: unsolved goal `(∑ x, a.ofLp x ^ 2) ^ 2 * 9 = (∑ x, a.ofLp x ^ 2) ^ 2 * 10`), followed by `isSphericalDesign_seven_unitRoots` (`line 576:2`: unsolved goal `a = 0`), with `sorryAx` propagating into `sum_unitRoots_pow_four`, `isSphericalDesign_seven_unitRoots`, `unitRoots_seven_not_eight`, and `isSphericalDesign_unitRoots_iff`.

---

## Step 6 — Piece B wording and statement adequacy (`open_item_o6b_e8`)

### Files read and checked
- `docs/elenchus/autoresearch/open_item_o6b_e8/README.md` (lines 1–453) and `RESULTS.md` (lines 1–203)
- `dualscale/lean/DualScale/Elenchus/Autoresearch/SphericalDesignSeven.lean` (lines 1–288)
- `dualscale/lean/DualScale/Elenchus/Autoresearch/E8SphericalDesign.lean` (lines 1–1208)
- `dualscale/lean/DualScale/Elenchus/Autoresearch/E8SphericalDesignAudit.lean` (125 `#print axioms` lines) and `E8_SPHERICAL_DESIGN_AXIOMS.txt` (125 entries: 121 using subsets of `{propext, Classical.choice, Quot.sound}`, 4 using no axioms at all)
- `docs/elenchus/autoresearch/open_item_o6b_e8/outputs/lake_steps.jsonl` and `e8_exact_output.jsonl`

### Adequacy and wording check
1. **Are the 240 vectors of the Lean file the roots of $E_8$ (both families, the sign condition)?**
   - **Yes.** `rootsDoubled : Finset (Fin 8 → ℤ)` (`E8SphericalDesign.lean:226`) is the disjoint image (`doubled_injective`) of:
     - `vecA` over `IndexA = {p : Fin 8 × Fin 8 // p.1 < p.2} × Bool × Bool` ($28 \times 4 = 112$ vectors): two entries $\pm 2$ at $i < j$ and six entries $0$ (i.e., $2(\pm e_i \pm e_j)$).
     - `vecB` over `IndexB = Bool × (Bool × Bool × Bool) × (Bool × Bool × Bool)` ($2 \times 8 \times 8 = 128$ vectors): eight entries $\pm 1$ where entry $3$ is `sgn p * s0 * s1 * s2` and entry $7$ is `sgn p * s4 * s5 * s6`, so coordinates $0,1,2,4,5,6$ and the half-product `sgn p = s0*s1*s2*s3` range freely over $(\pm 1)^7$ while the total product of all eight signs is `(sgn p)^2 = +1` (an even number of $-1$s).
   - Furthermore, `mem_rootsDoubled_iff` (`line 895`) proves `v ∈ rootsDoubled ↔ InE8 v ∧ ∑ i, v i ^ 2 = 8` where `InE8 v` requires all coordinates even or all odd and `4 ∣ ∑ i, v i`; `mem_rootsDoubled_iff_minimal` (`line 994`) proves they are the shortest nonzero vectors of the subgroup `latticeE8`; and `simpleRoots_mem`, `gram_simpleRoots`, `det_gram_simpleRoots`, `latticeE8_eq_closure_simpleRoots`, `linearIndependent_simpleRoots` prove that eight of these roots form a $\mathbb{Z}$-basis of `latticeE8` with Gram matrix `4 • CartanMatrix.E 8` (determinant $4^8$).
2. **Is `IsSphericalDesign 7` stated for the unit vectors in the right space?**
   - **Yes.** `Space` (`line 84`) is `EuclideanSpace ℝ (Fin 8)` ($\mathbb{R}^8$ with its standard Euclidean inner product, norm, and Borel measure, `finrank_space : Module.finrank ℝ Space = 8`). `toSpace v = (2 * Real.sqrt 2)⁻¹ • WithLp.toLp 2 fun k => (v k : ℝ)` (`line 239`) equals `(Real.sqrt 2)⁻¹ • halfVec v` (`toSpace_eq_smul_halfVec`, `line 700`), dividing each norm-$\sqrt{2}$ root $v/2$ by $\sqrt{2}$. `unitRoots : Finset Space` has cardinality `240` (`card_unitRoots`), every element has norm `1` (`norm_of_mem_unitRoots`), `unitRoots` spans `Space` (`span_unitRoots`), and `isSphericalDesign_seven_unitRoots : IsSphericalDesign 7 unitRoots` (`line 572`) uses `SphericalDesign.IsSphericalDesign` unchanged.
3. **Is "not an 8-design" proved for the same set?**
   - **Yes.** `not_isSphericalDesign_eight_unitRoots : ¬ IsSphericalDesign 8 unitRoots` (`line 644`), `unitRoots_seven_not_eight` (`line 652`), and `isSphericalDesign_unitRoots_iff (t : ℕ) : IsSphericalDesign t unitRoots ↔ t ≤ 7` (`line 656`) all refer to the exact same `unitRoots : Finset Space`.
4. **Wording vs `README.md` and `RESULTS.md`:**
   - `SphericalDesignSeven.lean` includes `[Nontrivial E]` on `sphereMean_inner_pow_six` (avoiding `0 / 0 = 0` in dimension 0) and `hX`, `hne`, `hsym` on `isSphericalDesign_seven_of_symmetric` / `isSphericalDesign_seven_iff_of_symmetric` (non-vacuous). Its discussion of Nossek (2013) Lemma 3.1 vs Theorem 2.2's `n - 2k` misprint is accurate and transparent.
   - **Minor remark (M7, `open_item_o6b_e8/README.md:168-169` and `E8SphericalDesign.lean:64-65, 1020, 1027` vs `1022-1031`):** `README.md:149` states "Every statement of the file on the lattice is written in doubled coordinates", and lines 168–169 summarize `control_parity` and `control_norm` in halved coordinates `(½, ½, ½, ½, ½, ½, ½, −½)` and `(1, 1, 1, 1, 0, 0, 0, 0)` without noting there that the Lean theorems `control_parity` and `control_norm` are themselves written in doubled coordinates (`![1, 1, 1, 1, 1, 1, 1, -1]` and `![2, 2, 2, 2, 0, 0, 0, 0]`).

---

## Step 6b — Piece C wording, definitions, and independent recomputation (`hypothesis_h45`)

### Files read and checked
- `docs/elenchus/autoresearch/hypothesis_h45/README.md` (lines 1–166)
- `dualscale/lean/DualScale/Elenchus/Autoresearch/H45.lean` (lines 1–201)
- `dualscale/lean/DualScale/Elenchus/Autoresearch/H45Complete.lean` (lines 1–462)
- `dualscale/lean/DualScale/Elenchus/Autoresearch/H45CompleteAudit.lean` (43 `#print axioms` lines), `H45_COMPLETE_AXIOMS.txt` (43 entries, all using `[propext, Classical.choice, Quot.sound]`), `dualscale/ci/h45_complete_audit.py`
- Existing outputs in `docs/elenchus/autoresearch/hypothesis_h45/outputs/`: `lake_steps.jsonl` and `h45_exact_output.jsonl` (`RESULTS.md` and `mutants_output.jsonl` were not yet on disk per the review brief).

### Adequacy of `P`, `Q`, `T0`, `T1`, `T2`, `a0`, `a1`, `a2` (`H45.lean`) and `H45Complete.lean`
- `P k : PowerSeries ℚ := PowerSeries.mk fun m => if k ∣ m then 1 else 0` (`H45.lean:10`): for every `k ≥ 1`, this is $\sum_{j \ge 0} X^{kj} = (1 - X^k)^{-1}$ (`one_sub_X_pow_mul_P`).
- `Q lo hi : PowerSeries ℚ := ∏ k ∈ Ico lo hi, P k` (`H45.lean:52`): product over integers $k$ with $\text{lo} \le k < \text{hi}$.
  - `T0 n = X ^ (n * n) * Q (n + 1) (2 * n + 1)`: at `n = 0`, `Ico 1 1 = ∅` gives `1`; for `n ≥ 1`, `Ico (n+1) (2n+1)` has $n$ factors $k = n+1, \dots, 2n$ (all $k \ge 2$), giving $q^{n^2} / (q^{n+1}; q)_n$.
  - `T1 n = X ^ (n * n) * Q n (2 * n)`: at `n = 0`, `Ico 0 0 = ∅` (so `P 0` is never used!) gives `T1 0 = 1`; for `n ≥ 1`, `Ico n (2n)` has $n$ factors $k = n, \dots, 2n-1$ (all $k \ge 1$), giving $q^{n^2} / (q^n; q)_n$.
  - `T2 n = X ^ (n * (n + 1)) * Q (n + 1) (2 * n + 2)`: for every `n ≥ 0`, `Ico (n+1) (2n+2)` has $n+1$ factors $k = n+1, \dots, 2n+1$ (all $k \ge 1$), giving $q^{n^2+n} / (q^{n+1}; q)_{n+1}$.
- `a0 m`, `a1 m`, `a2 m` (`H45.lean:71-73`) sum `coeff m (T* n)` over `n ∈ range (m + 1)`. Because $n^2 > m$ and $n(n+1) > m$ for all $n > m$ (`T0_coeff_eq_zero`, `T1_coeff_eq_zero`, `T2_coeff_eq_zero`), truncating the infinite sums at $n \le m$ is **exact** for every $m \in \mathbb{N}$ (no analytic convergence or topological `tsum` junk value is involved).
- **`F1` convention at `m = 0`:** Because `a1 m` sums from `n = 0`, `a1 0 = coeff 0 (T1 0) = 1` (`a1_zero`), whereas for every `m ≥ 1`, `coeff m (T1 0) = 0` (`a1_eq_sum_succ`), so `a1 m` agrees for all `m ≥ 1` with the standard $F_1(q) = \sum_{n \ge 1} q^{n^2}/(q^n; q)_n$ (OEIS A053276, which has constant term $0$). Both `H45Complete.lean:14-18` and `hypothesis_h45/README.md:54-62` explain this accurately, including that under the usual $n \ge 1$ convention `a1(0) = 0 < a0(0) = a2(0) = 1` so `0` drops out of both equality sets and the ordering fails at `m = 0` only.
- **Note on `a1_sub_a0` and `a2_sub_a1` (`H45Complete.lean:133, 145`):** Both theorems operate over `ℚ` (`a0, a1, a2 : ℕ → ℚ`), avoiding truncated `ℕ` subtraction; their upper summation bounds (`range m` and `range j` for `m = j + 1`) omit only terms of degree $n^2 + n > m$, matching the infinite series stated in `README.md:45-46`. The quoted `h45_complete` block (`README.md:34-40`) matches `H45Complete.lean:432-437` character-for-character.

### Independent recomputation (`0 ≤ m ≤ 300`)
- **Script and outputs:** `agy_review/recompute_step6b_h45.py`, `agy_review/recompute_step6b_h45_output.txt`, `agy_review/recompute_step6b_h45_output.json` (clean-room Python; `h45_exact.py` was not read).
- Computed `a0(m)`, `a1(m)` (both Lean $n \ge 0$ and usual $n \ge 1$ conventions), and `a2(m)` for $0 \le m \le 300$ by two independent methods (direct $q$-Pochhammer power-series division and partition-counting dynamic programming), plus the difference series `D1` and `D2`:
  - Both methods agreed at every term and every $0 \le m \le 300$.
  - First 20 values match OEIS A053275, A053276 (for $m \ge 1$; at $m = 0$, Lean `1` vs OEIS `0`), A053277; at $m = 2$, $(a_0, a_1, a_2) = (0, 1, 2)$; at $m = 300$, $(262692, 471799, 595015)$.
  - `a0(m) ≤ a1(m) ≤ a2(m)` holds for all $0 \le m \le 300$.
  - $\{m \le 300 : a_0(m) = a_1(m)\} = \{0, 1, 3, 5, 7, 11\}$.
  - $\{m \le 300 : a_1(m) = a_2(m)\} = \{0, 1, 3, 4, 7, 9, 13\}$.
  - $\{m \le 300 : a_0(m) = 0\} = \{2, 6\}$.
  - $\min_{0 \le m \le 300} a_1(m) = 1$ and $\min_{0 \le m \le 300} a_2(m) = 1$.

### Literature caution check
- `hypothesis_h45/README.md:5, 86-105` makes **no novelty claim**, separates what was read in full (OEIS A053275–A053277, Sharma 2025, arXiv:2402.17551) from what was only skimmed by title/abstract or not opened at all (Andrews 1986, Hickerson 1988, Selberg 1938, Andrews 2009, Brietzke–Santos–Silva 2013, Garvan arXiv:1907.04803), and explicitly notes that the statement is elementary enough that it may already be known or considered too easy to state. This is worded with the right caution.
- **Lean `#print axioms` check (`agy_review/lean/Axioms_PieceC.lean`):** Ran via `lean434.sh`; exited with `rc=0 204s (wait for the lock included)` (`agy_review/lean/Axioms_PieceC.lean.out.txt`) and printed:
  ```text
  'DualScale.Elenchus.Autoresearch.H45.h45_complete' depends on axioms: [propext, Classical.choice, Quot.sound]
  ```
  confirming `h45_complete` depends on the three standard Lean axioms only.

---

## Step 7 — Audit of `make_report.py` and `run_checks.py` (with isolated copy tests)

### Scripts read
- `docs/elenchus/autoresearch/thread_tau_designs/make_report.py` and `run_checks.py` (plus `lake_route.py`)
- `docs/elenchus/autoresearch/open_item_o6b_e8/make_report.py` and `run_checks.py`
- `docs/elenchus/autoresearch/hypothesis_h45/make_report.py` and `run_checks.py`

### Answer: **YES** — a failed check, a missing output, and a stale output can each lead to `make_report.py` exiting with code `0`.

Five distinct flaws were demonstrated empirically on isolated copies inside `agy_review/step7_copies/` (invoking the **copy's** `make_report.py --root <copy_root>`, because `make_report.py` resolves `outputs/` and writes `RESULTS.md` relative to `HERE = Path(__file__).resolve().parent` rather than `--root`! Zero files outside `agy_review/` were touched; summary saved in `agy_review/step7_results.json`):

1. **Stale or foreign `*_exact_output.jsonl` (`agy_review/step7_copies/case1_stale_foreign_exact_output`, `rc = 0`):**
   - **Why (all three `make_report.py` scripts):** `run_checks.py` records `script_sha256`, `rows`, `checks`, and `controls` in the `"exact"` row of `lake_steps.jsonl` / `steps.jsonl`, **but `make_report.py` neither hashes `*_exact_output.jsonl` nor compares its row/check/control counts against the `"exact"` step in `lake_steps.jsonl` / `steps.jsonl`** (and in `open_item_o6b_e8/make_report.py:164-166` and `hypothesis_h45/make_report.py:225-227`, `summary_ok` does not even compare `summary[0]["checks"]` or `summary[0]["controls"]` against `n_checks` / `n_controls`).
   - **Demonstration:** Overwriting `open_item_o6b_e8/outputs/e8_exact_output.jsonl` in the copy with `hypothesis_h45/outputs/h45_exact_output.jsonl` (a completely different experiment with 40 rows instead of 37) and running `python3 -I <copy>/docs/elenchus/autoresearch/open_item_o6b_e8/make_report.py --root <copy>` exited with **`rc = 0`** (`wrote RESULTS.md; 0 thing(s) not as expected`), producing a `RESULTS.md` that claims `37 lines` in Section 2 and lists `40 lines` of H45 mock-theta checks in Section 3.
2. **Missing raw output logs (`agy_review/step7_copies/case2_missing_raw_outputs`, `rc = 0`):**
   - **Why (all three `make_report.py` scripts):** `run_checks.py` (and `lake_route.py`) writes raw logs `build_*_output.txt`, `audit_output.txt`, `ledger_output.txt`, `replay_*_output.txt`, `lake_build_output.txt`, etc., into `outputs/`, but `make_report.py` never checks the existence or hash of any `*_output.txt` file.
   - **Demonstration:** Deleting all 12 `outputs/*_output.txt` files in the copy and running `make_report.py` exited with **`rc = 0`**.
3. **Failed check in `lake_steps.jsonl` / `steps.jsonl` / `mutants_output.jsonl` masked by unverified `"as_expected": true` (`agy_review/step7_copies/case3_failed_build_trusted_flag`, `rc = 0`):**
   - **Why (all three `make_report.py` scripts):** `make_report.py` trusts the boolean `"as_expected"` in every JSONL row without re-checking `rc == 0`, `lines_with_sorry == 0`, `lines_with_error == 0`, `entries_with_another_axiom == 0`, `success_line == True`, or (for mutants) `rc != 0` and `first_error_declaration == expected_declaration`.
   - **Demonstration:** Altering `build_E8SphericalDesign` in `<copy>/.../outputs/lake_steps.jsonl` to `"rc": 1, "lines_with_sorry": 2, "lines_with_error": 4, "entries_with_another_axiom": 1, "success_line": false` (keeping `"as_expected": true`) and running `make_report.py` exited with **`rc = 0`**, writing `2 mention sorry ... 4 an error ... Lake's success line is MISSING` alongside `Every step ... as expected: yes`.
4. **Stale outputs when an imported local Lean file changes (`agy_review/step7_copies/case4_stale_imported_SphericalDesign`, `rc = 0`), or stale `lake_route.jsonl` in Piece A:**
   - **Why:**
     - `open_item_o6b_e8/run_checks.py:87` and `make_report.py:72` hash only `SphericalDesignSeven.lean` and `E8SphericalDesign.lean`, **not** `SphericalDesign.lean` (which defines `IsSphericalDesign`).
     - `hypothesis_h45/run_checks.py:92` and `make_report.py:110` hash and scan for `sorry`/`axiom` only in `H45Complete.lean`, **not** `H45.lean` (which defines `P, Q, T0, T1, T2, a0, a1, a2` and from which `hypothesis_h45/make_report.py:32-34` copies 9 statements into `RESULTS.md`).
     - `thread_tau_designs/make_report.py:220` checks only `lakefile_sha256` on `outputs/lake_route.jsonl` (not `manifest_sha256` or the sha256 of `RootDesign.lean` / `RootDesignSpherical.lean`), so `lake_route.jsonl` can be stale from an earlier revision of the Lean files while `make_report.py` exits with `0`.
   - **Demonstration:** Appending `theorem broken : False := by sorry` to `<copy>/dualscale/lean/DualScale/Elenchus/Autoresearch/SphericalDesign.lean` without regenerating `outputs/` and running `make_report.py` exited with **`rc = 0`**.
5. **Stale/corrupted axiom ledger accepted by unanchored regex (`agy_review/step7_copies/case5_unanchored_ledger_parse`, `rc = 0` vs `check_axioms.py` `rc = 1`):**
   - **Why (all three `make_report.py` scripts):** `make_report.py` neither hashes `LEDGER` / `AUDIT` against `lake_steps.jsonl` nor invokes `check_axioms.py`; instead it uses `ENTRY.finditer(...)` (`open_item_o6b_e8/make_report.py:31, 139`), which silently ignores lines not matching `ENTRY` (such as truncated entries) and trailing text after `]`.
   - **Demonstration:** Appending `'DualScale.Fake.bad' depends on axioms: [sorryAx` to `<copy>/.../E8_SPHERICAL_DESIGN_AXIOMS.txt` was rejected by `check_axioms.py` with **`rc = 1`**, yet `make_report.py` exited with **`rc = 0`**.

*(Additional script note: `make_report.py` in all three folders resolves `HERE = Path(__file__).resolve().parent` for `outputs/` and `RESULTS.md` while taking `--root` only for repository sources, and writes `RESULTS.md` unconditionally before returning `1 if bad else 0`.)*

---

## Step 8 — Verdict, Findings List, and What Was Not Checked

### Verdict: **accept with notes**

No mathematical error, false theorem statement, vacuous hypothesis, hidden custom axiom, `sorry`, or junk-value exploit (`finsum` over an infinite set, division by zero, truncated `ℕ` subtraction, or degenerate `MeasurableSpace`) was found in any of the Lean files of Pieces A, B, or C. All Lean theorems say what the three README files claim they say, depend only on subsets of the three standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), and withstood independent clean-room exact Python recomputations and independent statement-mutation tests. The notes below concern minor prose/table imprecisions in the READMEs and validation gaps in `make_report.py`.

### Consolidated list of findings

1. **Weakness — `make_report.py` accepts stale or foreign `*_exact_output.jsonl` files (`rc = 0`)**
   - **Files & lines:** `docs/elenchus/autoresearch/open_item_o6b_e8/make_report.py:105-108, 149-167`; `docs/elenchus/autoresearch/hypothesis_h45/make_report.py:143-146, 210-228`; `docs/elenchus/autoresearch/thread_tau_designs/make_report.py:175-179, 286-306`.
   - **Command / computation showing it:** Isolated copy test `case1_stale_foreign_exact_output` in `agy_review/step7_results.json`: overwriting `<copy>/.../open_item_o6b_e8/outputs/e8_exact_output.jsonl` with `h45_exact_output.jsonl` and running `python3 -I <copy>/docs/elenchus/autoresearch/open_item_o6b_e8/make_report.py --root <copy>` exited with `rc = 0`.

2. **Weakness — `make_report.py` does not check local Lean dependencies (`SphericalDesign.lean`, `H45.lean`) or Lean source hashes in `lake_route.jsonl` for staleness (`rc = 0`)**
   - **Files & lines:** `docs/elenchus/autoresearch/open_item_o6b_e8/run_checks.py:87`, `make_report.py:72, 102`; `docs/elenchus/autoresearch/hypothesis_h45/run_checks.py:92`, `make_report.py:32-34, 110, 140`; `docs/elenchus/autoresearch/thread_tau_designs/lake_route.py:78-84`, `make_report.py:219-221`.
   - **Command / computation showing it:** Isolated copy test `case4_stale_imported_SphericalDesign` in `agy_review/step7_results.json`: appending `theorem broken : False := by sorry` to `<copy>/dualscale/lean/DualScale/Elenchus/Autoresearch/SphericalDesign.lean` and running `python3 -I <copy>/.../open_item_o6b_e8/make_report.py --root <copy>` exited with `rc = 0`.

3. **Weakness — `make_report.py` ignores missing raw `*_output.txt` logs, blindly trusts `"as_expected": true` over failed step fields, and re-parses axiom ledgers with an unanchored regex (`rc = 0`)**
   - **Files & lines:** `docs/elenchus/autoresearch/open_item_o6b_e8/make_report.py:31, 97-144`; `docs/elenchus/autoresearch/hypothesis_h45/make_report.py:30, 135-180`; `docs/elenchus/autoresearch/thread_tau_designs/make_report.py:31, 151-196, 247-253`.
   - **Command / computation showing it:** Isolated copy tests `case2_missing_raw_outputs`, `case3_failed_build_trusted_flag`, and `case5_unanchored_ledger_parse` in `agy_review/step7_results.json` — all three exited with `rc = 0` (while `check_axioms.py` exited with `rc = 1` on `case5`).

4. **Error in the text (minor) — Over-broad sentence "No modular form is used in steps 4 to 7"**
   - **Files & lines:** `docs/elenchus/autoresearch/thread_tau_designs/README.md:32, 71-72` vs `dualscale/lean-niemeier/Niemeier/RootDesign.lean:628-637`.
   - **Inspection showing it:** Step 6 in the table (`README.md:32`) includes `tau_mul_rootSum_lattice`, whose proof (`RootDesign.lean:632`) calls `niemeier_representationNumber` (`Rootful.lean:94`), which depends on the modularity of the rank-24 lattice theta series and `qExpansion_discriminant_coeff`. (No modular form is used in Steps 4, 5, 7, or `rootSum_lattice`, i.e., in the proof of the spherical design property, as `dualscale/lean-niemeier/README.md:424` accurately states.)

5. **Weakness (minor) — `thread_tau_designs/make_report.py` omits `niemeier_isSphericalDesign_iff` from `STATEMENTS` and checks quoted Lean blocks line-by-line as unanchored substrings**
   - **Files & lines:** `docs/elenchus/autoresearch/thread_tau_designs/README.md:33, 40-41, 186-188` vs `docs/elenchus/autoresearch/thread_tau_designs/make_report.py:59-63, 275-282` (and `hypothesis_h45/make_report.py:201-208`).
   - **Inspection showing it:** `README.md:33` names `niemeier_isSphericalDesign_iff` in Step 7, whereas `make_report.py:62` copies `niemeier_strength_le_three` instead; and `make_report.py:277-281` tests `any(line.strip() in src for src in sources)` independently per line (including comments) rather than multi-line contiguous matching.

6. **Remark — Minor omitted/slightly imprecise details in README summaries**
   - **Files & lines:**
     - `docs/elenchus/autoresearch/thread_tau_designs/README.md:29` vs `dualscale/lean-niemeier/Niemeier/Rootful.lean:29-30, 94-96`: `rootCount_eq` proves `r.rootCount = 24 * r.coxeterNumber` on enum fields; linking to `r.lattice.representationNumber 2` additionally uses TauCeti's `r.representationNumber_lattice_two`.
     - `docs/elenchus/autoresearch/thread_tau_designs/README.md:30, 111` vs `RootDesign.lean:152` and `RootDesignSpherical.lean:257`: `card_mul_rootForm` explicitly assumes `B.IsSymm` and `B.Nondegenerate`; `not_isSphericalDesign_four_unitRoots` takes `hL : L.IsPosDef` (and `dualscale/lean-niemeier/README.md:406` writes `m ≥ 1` for `tau_mul_rootSum_lattice`, which actually holds for all `m : ℕ`).
     - `docs/elenchus/autoresearch/open_item_o6b_e8/README.md:168-169` vs `E8SphericalDesign.lean:1022-1031`: `control_parity` and `control_norm` are described in halved coordinates in prose while stated on doubled integer vectors in Lean.
     - `docs/elenchus/autoresearch/thread_tau_designs/README.md:4, 41, 160, 246` and `docs/elenchus/autoresearch/hypothesis_h45/README.md:4, 49, 109, 166`: `RESULTS.md` and `outputs/mutants_output.jsonl` were not yet generated for A and C (mutant runs in progress at review start), and `REPLACE_CROSS_FAMILY` placeholders remain at the bottom of both READMEs.

### What was NOT checked
- **Unfinished mutant outputs and `RESULTS.md` for Pieces A and C:** Per the review instructions, `outputs/mutants_output.jsonl` and `RESULTS.md` did not yet exist in `thread_tau_designs/` and `hypothesis_h45/`, and the full mutant suites were not run here.
- **Line-by-line proof scripts inside the Lean files:** Per Step 2, theorem statements, definitions, and `#print axioms` were audited (and tested via the Lean kernel and statement mutants), rather than reading every tactic line of every proof; `leanchecker --fresh` (replaying Mathlib and TauCeti from scratch) was not run.
- **Full `lake build` / `lake update` and GitHub Actions CI workflows:** Prohibited by the review rules (`lake build` and network use were not run; `.github/workflows/lean_niemeier.yml` was inspected statically via `git diff` only).
- **Third-party TauCeti library internals and pre-existing `main`-branch theorems:** TauCeti's definitions (`RootfulNiemeierType.lattice`, `leechLattice`, glue codes, modularity of rank-24 theta series) and `SphericalDesign.lean`'s measure-theoretic proofs (`toSphere` Haar invariance) were read at the definition/signature level as part of the trusted base, not re-verified from Mathlib primitives.
- **Primary printed literature:** No external network or printed papers (Ramanujan 1916, Niemeier 1973, Venkov 1978/2001, Conway & Sloane 1988, Nossek 2013, Andrews 1986, Hickerson 1988, Sharma 2025, OEIS) were fetched or opened.
