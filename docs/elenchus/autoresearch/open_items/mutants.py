#!/usr/bin/env python3
"""Mutants of the Lean statements of the open items O2, O5, O6, O10.

Each mutant changes a STATEMENT and keeps the proof. The kernel must then refuse the file, and the first
error must fall in the changed declaration. A control without change must compile.
A refusal shows that the proof depends on the changed part; it does not show that the changed statement is
false. The column `why` says why it is false, and names the Lean theorem that refutes it when there is one.

Usage:  python3 mutants.py --package dualscale/lean --out mutants_output.jsonl [--only ID] [--plan]
Options --src, --extra-lean-path and the variable LEAN_WRAP (a command prefix) are for a build tree that is
not the package itself. Exit code 0 only if every expectation holds.
"""
import argparse, json, os, pathlib, re, shlex, subprocess, sys, tempfile, time

NS = "DualScale/Elenchus/Autoresearch"
# id, module, old, new, replace_all, expected ('fail' or 'ok'), why
MUTANTS = [
    ("control", "A2Design", None, None, False, "ok", "no change: the harness must accept the original"),
    ("O6_rank_one", "A2Design",
     "theorem not_four_design {k : ℕ} (hk : 2 ≤ k) (h72", "theorem not_four_design {k : ℕ} (hk : 1 ≤ k) (h72",
     False, "fail", "for k = 1 the fourth moment is 9|x|^4: A2Design.moment_four_rank_one"),
    ("O6_constant", "A2Design",
     "    moment 4 x = 9 * ∑ j, dot3 (x j) (x j) ^ 2 := by", "    moment 4 x = 8 * ∑ j, dot3 (x j) (x j) ^ 2 := by",
     False, "fail", "the constant is 9: for x = (1,-1,0) in one plane the sum is 36 = 9 * 2^2"),
    ("O5_eight_terms", "OddDescent",
     "theorem descent_odd_c {c : ℤ} (hc : c % 2 = 1) {k : ℕ} (hk : k ≤ 7) (n : ℤ) :",
     "theorem descent_odd_c {c : ℤ} (hc : c % 2 = 1) {k : ℕ} (hk : k ≤ 8) (n : ℤ) :",
     False, "fail", "false for c = 1, k = 8, n = 137: Principles.descent_eight_mutant; brute_descent.py"),
    ("O5_factor_eight", "OddDescent",
     "    IsSumOfNormSq c k (16 * n) ↔ IsSumOfNormSq c k n := by\n  constructor\n  · rintro ⟨l, hlen, hl, hsum⟩",
     "    IsSumOfNormSq c k (8 * n) ↔ IsSumOfNormSq c k n := by\n  constructor\n  · rintro ⟨l, hlen, hl, hsum⟩",
     False, "fail", "c = 1, k = 1, n = 2: 16 is the square of the value 4, and 2 is not a square"),
    ("O10_sign", "CatalanInvolution",
     "theorem catalan_relation : X + -X * cat3 R + X ^ 2 * (-X * cat3 R) ^ 2 = (0 : R⟦X⟧) := by",
     "theorem catalan_relation : X + -X * cat3 R - X ^ 2 * (-X * cat3 R) ^ 2 = (0 : R⟦X⟧) := by",
     False, "fail", "the coefficient of X^4 would be -1 - 1 = -2, not 0"),
    ("O10_truncation", "CatalanInvolution",
     "coeff 5 (Dcat R) = 0 ∧ coeff 6 (Dcat R) = -1 ∧", "coeff 5 (Dcat R) = 0 ∧ coeff 6 (Dcat R) = 0 ∧",
     False, "fail", "d6 = -1; the value 0 is that of the truncation 1 - X^3: OddDeterminationChecks.truncation_not_law"),
    ("O10_text_mutant", "CatalanInvolution",
     "theorem d6_mutant :\n    ¬ ∀ D : 𝔅ˣ,", "theorem d6_mutant :\n    ∀ D : 𝔅ˣ,",
     False, "fail", "the statement without its negation is the mutant of the text; refuted by CatalanInvolution.d6_mutant"),
    ("family_power", "SymmetricInvolution",
     "      (D : R⟦X⟧) = 1 + X * A.subst (-X ^ 2 * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)) := by\n  obtain ⟨W, hW⟩ := exists_isFix A",
     "      (D : R⟦X⟧) = 1 + X * A.subst (-X * ((D⁻¹ : R⟦X⟧ˣ) : R⟦X⟧)) := by\n  obtain ⟨W, hW⟩ := exists_isFix A",
     False, "fail", "with A = X it would give d2 = -1, against d2 = 0 (coeff_tower)"),
    ("O2_sign", "OddDetermination",
     "      coeff (2 * m + 1) (Dof A' W' - Dof A W) = (-1) ^ m * coeff m (A' - A) := by",
     "      coeff (2 * m + 1) (Dof A' W' - Dof A W) = coeff m (A' - A) := by",
     False, "fail", "m = 1: A = X gives d3 = -1 (CatalanInvolution.catalan_coeffs), not +1"),
    ("O2_parity", "OddDetermination",
     "    (h : X ^ N ∣ W - W') : (1 + (-1) ^ N) * coeff N (W - W') = 0 := by",
     "    (h : X ^ N ∣ W - W') : (1 - (-1) ^ N) * coeff N (W - W') = 0 := by",
     False, "fail", "N = 1: the affine solutions 1 + yX and 1 + y'X are both involutions and differ in degree 1"),
    ("O2_range", "OddDetermination",
     "    (hodd : ∀ m, m < n → coeff (2 * m + 1) (D : R⟦X⟧) = coeff (2 * m + 1) (D' : R⟦X⟧)) :",
     "    (hodd : ∀ m, m + 1 < n → coeff (2 * m + 1) (D : R⟦X⟧) = coeff (2 * m + 1) (D' : R⟦X⟧)) :",
     False, "fail", "n = 2: d4 = -d1 d3 depends on d3 (OddDeterminationChecks.E_low)"),
    ("O2_ideal", "OddDetermination",
     "theorem E_mem_span (n : ℕ) (hn : 1 ≤ n) :\n    E n ∈ Ideal.span ((MvPolynomial.X : ℕ → MvPolynomial ℕ ℤ) '' {m : ℕ | 1 ≤ m}) := by",
     "theorem E_mem_span (n : ℕ) (hn : 1 ≤ n) :\n    E n ∈ Ideal.span ((MvPolynomial.X : ℕ → MvPolynomial ℕ ℤ) '' {m : ℕ | 2 ≤ m}) := by",
     False, "fail", "E 2 = -x0 x1 is not in (x2, x3, ...): OddDeterminationChecks.E_two_not_mem_span_two"),
    ("O2_low_sign", "OddDeterminationChecks",
     "    E 2 = -(MvPolynomial.X 0 * MvPolynomial.X 1) ∧", "    E 2 = MvPolynomial.X 0 * MvPolynomial.X 1 ∧",
     False, "fail", "d4 = -d1 d3 (H61Coefficients.coeff_tower)"),
    ("O2_no_torsion", "OddDeterminationChecks", "ZMod 4", "ZMod 5", True, "fail",
     "in Z/5 the element 2 is invertible; the counterexample needs 2-torsion (OddDetermination.eq_of_odd_coeffs)"),
]


def decl_at(lines, lineno):
    """Name of the nearest declaration at or above the 1-based line number."""
    for i in range(min(lineno, len(lines)) - 1, -1, -1):
        m = re.match(r"(?:noncomputable )?(?:theorem|def|lemma|abbrev|instance) ([^\s:({\[]+)", lines[i])
        if m:
            return m.group(1)
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--package", required=True)
    ap.add_argument("--src")
    ap.add_argument("--extra-lean-path")
    ap.add_argument("--out", required=True)
    ap.add_argument("--only")
    ap.add_argument("--plan", action="store_true", help="check that every replacement applies, compile nothing")
    a = ap.parse_args()
    package = pathlib.Path(a.package).resolve()
    src = pathlib.Path(a.src).resolve() if a.src else package / NS
    wrap = shlex.split(os.environ.get("LEAN_WRAP", ""))
    env = dict(os.environ)
    if not a.plan:
        lp = subprocess.run(["lake", "env", "printenv", "LEAN_PATH"], cwd=package, capture_output=True, text=True,
                            check=True).stdout.strip()
        env["LEAN_PATH"] = (a.extra_lean_path + ":" if a.extra_lean_path else "") + lp
    bad, rows = 0, []
    work = pathlib.Path(tempfile.mkdtemp(prefix="mutants_"))
    for mid, module, old, new, repl_all, expected, why in MUTANTS:
        if a.only and a.only != mid:
            continue
        text = (src / f"{module}.lean").read_text()
        if old is None:
            mutated, mline = text, None
        else:
            n = text.count(old)
            if n == 0 or (n != 1 and not repl_all):
                print(f"{mid}: the text to replace occurs {n} times", file=sys.stderr)
                bad += 1
                continue
            mutated = text.replace(old, new)
            mline = text[: text.index(old)].count("\n") + 1
        lines = mutated.split("\n")
        row = {"id": mid, "module": module, "expected": expected, "why": why,
               "mutated_declaration": decl_at(lines, mline) if mline else None, "occurrences": 0 if old is None else text.count(old)}
        if a.plan:
            rows.append(row)
            continue
        f = work / f"{mid}__{module}.lean"
        f.write_text(mutated)
        t0 = time.time()
        r = subprocess.run(wrap + ["lean", str(f)], cwd=package, env=env, capture_output=True, text=True)
        out = r.stdout + r.stderr
        errs = [(int(m.group(1)), m.group(2)) for m in re.finditer(r":(\d+):\d+: error: ([^\n]*)", out)]
        row.update(rc=r.returncode, seconds=round(time.time() - t0, 1), errors=len(errs),
                   first_error_line=errs[0][0] if errs else None,
                   first_error=errs[0][1][:160] if errs else None,
                   first_error_declaration=decl_at(lines, errs[0][0]) if errs else None)
        if expected == "ok":
            ok = r.returncode == 0 and not errs
        else:
            ok = r.returncode != 0 and bool(errs) and (repl_all or row["first_error_declaration"] == row["mutated_declaration"])
        row["as_expected"] = ok
        bad += 0 if ok else 1
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
    with open(a.out, "w") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"mutants: {len(rows)} run, {bad} not as expected", file=sys.stderr)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
