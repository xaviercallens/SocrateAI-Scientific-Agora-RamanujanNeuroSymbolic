#!/usr/bin/env python3
"""Mutants of the Lean statements of the open item O6b (SphericalDesign.lean, A2SphericalDesign.lean).

Each mutant changes one STATEMENT, or one DEFINITION, and keeps every proof. Lean must then refuse the file, and
the first error must fall in the declaration named in the column `expected_declaration`: the changed statement
itself, or, for a changed definition, the first statement that depends on the changed part. A control without
change must compile.
"First" is by position in the file, not by order of printing: Lean checks proofs in parallel and prints out of
order. A docstring belongs to the declaration that follows it, since Lean reports a time limit at the first line
of the whole declaration.
A refusal shows that the proof depends on the changed part; it does not show that the changed statement is
false. The column `why` says why it is false, and names the Lean theorem that refutes it when there is one.

Usage:  python3 mutants.py --package dualscale/lean --out mutants_output.jsonl [--only ID] [--plan]
The two modules, and A2Design, must be built first: a mutant of A2SphericalDesign.lean imports them.
The variable LEAN_WRAP (a command prefix, for instance a lock and a set of cores) is put in front of `lean`.
Exit code 0 only if every expectation holds.
"""
import argparse, hashlib, json, os, pathlib, re, shlex, subprocess, sys, tempfile, time

NS = "DualScale/Elenchus/Autoresearch"
G, R = "SphericalDesign", "A2SphericalDesign"
DEFINITION = "  (∀ x ∈ X, ‖x‖ = 1) ∧ X.Nonempty ∧ ∀ f ∈ polyFun E t, (∑ x ∈ X, f x) / X.card = sphereMean f\n"
NOT_FOUR = "theorem not_isSphericalDesign_four_unitRoots {k : ℕ} (hk : 2 ≤ k) : ¬ IsSphericalDesign 4 (unitRoots k) := by"
HEXAGON = "theorem isSphericalDesign_five_hexagon : IsSphericalDesign 5 (unitRoots 1) := by"
CLASSIFICATION = "    IsSphericalDesign t (unitRoots k) ↔ (k = 1 ∧ t ≤ 5) ∨ (2 ≤ k ∧ t ≤ 3) := by"
# id, module, old, new, expected ('fail' or 'ok'), declaration of the first error (None: the changed one), why
MUTANTS = [
    ("control_general", G, None, None, "ok", None, "no change: the harness must accept the original"),
    ("sphere_second_moment", G,
     "    sphereMean (fun x => ⟪a, x⟫ ^ 2) = ‖a‖ ^ 2 / Module.finrank ℝ E := by",
     "    sphereMean (fun x => ⟪a, x⟫ ^ 2) = ‖a‖ ^ 2 / (Module.finrank ℝ E + 1) := by",
     "fail", None,
     "over an orthonormal basis the n averages add up to the average of |x|^2 = 1: each is 1/n, not 1/(n+1)"),
    ("sphere_fourth_moment", G,
     "      3 * ‖a‖ ^ 4 / (Module.finrank ℝ E * (Module.finrank ℝ E + 2)) := by",
     "      2 * ‖a‖ ^ 4 / (Module.finrank ℝ E * (Module.finrank ℝ E + 2)) := by",
     "fail", None,
     "on the circle the average of cos^4 is 3/8, not 2/8; the hexagon gives (9/4)/6 = 3/8: "
     "A2SphericalDesign.sum_unitRoots_pow_four_one"),
    ("three_without_symmetry", G,
     "theorem isSphericalDesign_three_iff_of_symmetric {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty)\n"
     "    (hsym : ∀ x ∈ X, -x ∈ X) :\n    IsSphericalDesign 3 X ↔ ∀ a",
     "theorem isSphericalDesign_three_iff_of_symmetric {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty) :\n"
     "    IsSphericalDesign 3 X ↔ ∀ a",
     "fail", None,
     "one unit vector of a line has the second moment a^2 = (1/1) a^2 and is not a 1-design: "
     "not_isSphericalDesign_one_singleton"),
    ("five_iff_constant", G,
     "      ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 4 =\n"
     "        (3 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2))) * ‖a‖ ^ 4 :=\n  ⟨fun h =>",
     "      ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 4 =\n"
     "        (X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2))) * ‖a‖ ^ 4 :=\n  ⟨fun h =>",
     "fail", None,
     "the hexagon is a 5-design with fourth moment (9/4)|a|^4 = (3*6/(2*4))|a|^4, not (6/(2*4))|a|^4: "
     "A2SphericalDesign.isSphericalDesign_five_hexagon, sum_unitRoots_pow_four_one"),
    ("five_from_three", G,
     "theorem IsSphericalDesign.five_of_four_of_symmetric {X : Finset E} (h : IsSphericalDesign 4 X)",
     "theorem IsSphericalDesign.five_of_four_of_symmetric {X : Finset E} (h : IsSphericalDesign 3 X)",
     "fail", None,
     "the 12 roots of two copies are their own opposite and a 3-design, not a 5-design: "
     "A2SphericalDesign.isSphericalDesign_unitRoots_iff"),
    ("singleton_zero", G,
     "theorem not_isSphericalDesign_one_singleton (e : E) : ¬ IsSphericalDesign 1 {e} := by",
     "theorem not_isSphericalDesign_one_singleton (e : E) : ¬ IsSphericalDesign 0 {e} := by",
     "fail", None, "one unit vector is a 0-design: isSphericalDesign_zero"),
    ("necessary_condition_one_degree_more", G,
     "    (hj : j ≤ t) {a b : E} (hab : ‖a‖ = ‖b‖) : ∑ x ∈ X, ⟪a, x⟫ ^ j = ∑ x ∈ X, ⟪b, x⟫ ^ j := by",
     "    (hj : j ≤ t + 1) {a b : E} (hab : ‖a‖ = ‖b‖) : ∑ x ∈ X, ⟪a, x⟫ ^ j = ∑ x ∈ X, ⟪b, x⟫ ^ j := by",
     "fail", None,
     "the 12 roots of two copies are a 3-design and their fourth moment is not a function of the norm: "
     "A2Design.moment_four_not_radial_real"),
    ("definition_sum_for_average", G, DEFINITION, DEFINITION.replace("(∑ x ∈ X, f x) / X.card", "(∑ x ∈ X, f x)"),
     "fail", "isSphericalDesign_iff",
     "with the sum in place of the average the constant 1 asks for |X| = 1; isSphericalDesign_iff, the first "
     "statement that writes the average, is then false for two opposite unit vectors of a line and t = 0"),
    ("definition_degree_zero", G, DEFINITION, DEFINITION.replace("polyFun E t", "polyFun E 0"),
     "fail", "isSphericalDesign_iff",
     "with degree 0 in the definition every finite non-empty set of unit vectors would be a t-design for every t; "
     "isSphericalDesign_iff is then false for one point and t = 1: not_isSphericalDesign_one_singleton"),
    ("control_roots", R, None, None, "ok", None, "no change: the harness must accept the original"),
    ("three_becomes_four", R,
     "theorem isSphericalDesign_three_unitRoots {k : ℕ} (hk : 1 ≤ k) : IsSphericalDesign 3 (unitRoots k) := by",
     "theorem isSphericalDesign_three_unitRoots {k : ℕ} (hk : 1 ≤ k) : IsSphericalDesign 4 (unitRoots k) := by",
     "fail", None, "false for k >= 2: not_isSphericalDesign_four_unitRoots"),
    ("four_for_one_copy", R, NOT_FOUR, NOT_FOUR.replace("(hk : 2 ≤ k)", "(hk : 1 ≤ k)"),
     "fail", None, "false for k = 1, where the six roots are a 5-design: isSphericalDesign_five_hexagon"),
    ("not_three", R, NOT_FOUR, NOT_FOUR.replace("¬ IsSphericalDesign 4", "¬ IsSphericalDesign 3"),
     "fail", None, "false: isSphericalDesign_three_unitRoots"),
    ("second_moment_constant", R,
     "theorem sum_unitRoots_sq {k : ℕ} (a : rootSpace k) : ∑ x ∈ unitRoots k, ⟪a, x⟫ ^ 2 = 3 * ‖a‖ ^ 2 := by",
     "theorem sum_unitRoots_sq {k : ℕ} (a : rootSpace k) : ∑ x ∈ unitRoots k, ⟪a, x⟫ ^ 2 = 6 * ‖a‖ ^ 2 := by",
     "fail", None,
     "6 is the constant of the roots of squared norm 2 (A2Design.moment_two); for the unit roots it is 6/2 = 3"),
    ("normalisation", R,
     "  ⟨(Real.sqrt 2)⁻¹ • ofCoords (A2Design.rootAt ℝ j r), (rootSpace k).smul_mem _ (inSpan_rootAt j r)⟩",
     "  ⟨(2 : ℝ)⁻¹ • ofCoords (A2Design.rootAt ℝ j r), (rootSpace k).smul_mem _ (inSpan_rootAt j r)⟩",
     "fail", "coe_unitRoot",
     "a root has squared norm 2 (dot_rootAt_self): divided by 2 it is not a unit vector; coe_unitRoot, which "
     "names the factor, is then false"),
    ("hexagon_two_copies", R, HEXAGON, HEXAGON.replace("(unitRoots 1)", "(unitRoots 2)"),
     "fail", None, "false: for two copies the strength is 3 (isSphericalDesign_unitRoots_iff)"),
    ("hexagon_six", R, HEXAGON, HEXAGON.replace("IsSphericalDesign 5", "IsSphericalDesign 6"),
     "fail", None, "false: not_isSphericalDesign_six_hexagon"),
    ("hexagon_fourth_moment", R,
     "theorem sum_unitRoots_pow_four_one (a : rootSpace 1) : ∑ x ∈ unitRoots 1, ⟪a, x⟫ ^ 4 = 9 / 4 * ‖a‖ ^ 4 := by",
     "theorem sum_unitRoots_pow_four_one (a : rootSpace 1) : ∑ x ∈ unitRoots 1, ⟪a, x⟫ ^ 4 = 9 * ‖a‖ ^ 4 := by",
     "fail", None,
     "9 is the constant of the roots of squared norm 2 (A2Design.moment_four_rank_one); for the unit roots it is "
     "9/4"),
    ("classification_strength_four", R, CLASSIFICATION, CLASSIFICATION.replace("t ≤ 3", "t ≤ 4"),
     "fail", None, "false for k = 2 and t = 4: not_isSphericalDesign_four_unitRoots"),
    ("classification_strength_six", R, CLASSIFICATION, CLASSIFICATION.replace("t ≤ 5", "t ≤ 6"),
     "fail", None, "false for k = 1 and t = 6: not_isSphericalDesign_six_hexagon"),
    ("span_is_zero", R,
     "theorem span_unitRoots (k : ℕ) : Submodule.span ℝ (unitRoots k : Set (rootSpace k)) = ⊤ := by",
     "theorem span_unitRoots (k : ℕ) : Submodule.span ℝ (unitRoots k : Set (rootSpace k)) = ⊥ := by",
     "fail", None,
     "false for k = 1: the set is not empty (unitRoots_nonempty) and its vectors have norm 1 "
     "(norm_of_mem_unitRoots), so the span is not zero"),
    ("dimension", R,
     "theorem finrank_rootSpace (k : ℕ) : Module.finrank ℝ (rootSpace k) = 2 * k := by",
     "theorem finrank_rootSpace (k : ℕ) : Module.finrank ℝ (rootSpace k) = 3 * k := by",
     "fail", None,
     "each block is a plane: 6k unit vectors with second moment 3|a|^2 give the dimension 6k/3 = 2k "
     "(SphericalDesign.card_eq_of_second_moment)"),
]


DECL = re.compile(r"(?:(?:private|protected|noncomputable)\s+)*(?:theorem|def|lemma|abbrev|instance)\s+([^\s:({\[]+)")
ERROR = re.compile(r":(\d+):(\d+): error(?:\([^)\n]*\))?: ([^\n]*)")


def declarations(lines):
    """(first line, name) of every declaration, 1-based and in order. The first line is that of the attributes
    and of the docstring when the declaration has them."""
    out = []
    for i, line in enumerate(lines):
        m = DECL.match(line)
        if not m:
            continue
        start = i
        while start > 0 and lines[start - 1].startswith("@["):
            start -= 1
        if start > 0 and lines[start - 1].rstrip().endswith("-/"):
            j = start - 1
            while j > 0 and not lines[j].lstrip().startswith("/-"):
                j -= 1
            if lines[j].lstrip().startswith("/--"):
                start = j
        out.append((start + 1, m.group(1)))
    return out


def decl_at(lines, lineno):
    """Name of the declaration that holds the 1-based line number (None above the first one)."""
    name = None
    for start, n in declarations(lines):
        if start > lineno:
            break
        name = n
    return name


def errors(out):
    """(line, column, message) of every error that Lean printed, in the order of the file."""
    return sorted((int(m.group(1)), int(m.group(2)), m.group(3)) for m in ERROR.finditer(out))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--package", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--only")
    ap.add_argument("--plan", action="store_true", help="check that every replacement applies, compile nothing")
    a = ap.parse_args()
    package = pathlib.Path(a.package).resolve()
    src = package / NS
    wrap = shlex.split(os.environ.get("LEAN_WRAP", ""))
    env = dict(os.environ)
    if not a.plan:
        env["LEAN_PATH"] = subprocess.run(["lake", "env", "printenv", "LEAN_PATH"], cwd=package,
                                          capture_output=True, text=True, check=True).stdout.strip()
    bad, rows = 0, []
    work = pathlib.Path(tempfile.mkdtemp(prefix="mutants_o6b_"))
    for mid, module, old, new, expected, where, why in MUTANTS:
        if a.only and a.only != mid:
            continue
        raw = (src / f"{module}.lean").read_bytes()
        text = raw.decode("utf-8")
        if old is None:
            mutated, mline = text, None
        else:
            n = text.count(old)
            if n != 1 or old == new:
                print(f"{mid}: the text to replace occurs {n} times, or the replacement changes nothing", file=sys.stderr)
                bad += 1
                continue
            mutated = text.replace(old, new)
            mline = text[: text.index(old)].count("\n") + 1
        lines = mutated.split("\n")
        changed = decl_at(lines, mline) if mline else None
        row = {"id": mid, "module": module, "source_sha256": hashlib.sha256(raw).hexdigest(),
               "expected": expected, "why": why, "mutated_declaration": changed,
               "expected_declaration": (where or changed) if expected == "fail" else None}
        if a.plan:
            rows.append(row)
            print(json.dumps(row, ensure_ascii=False), flush=True)
            continue
        f = work / f"{mid}__{module}.lean"
        f.write_text(mutated, encoding="utf-8")
        t0 = time.time()
        r = subprocess.run(wrap + ["lean", str(f)], cwd=package, env=env, capture_output=True, text=True)
        out = r.stdout + r.stderr
        errs = errors(out)
        row.update(rc=r.returncode, seconds=round(time.time() - t0, 1), errors=len(errs),
                   lines_with_error=sum(1 for line in out.splitlines() if "error" in line.lower()),
                   first_error_line=errs[0][0] if errs else None,
                   first_error=errs[0][2][:160] if errs else None,
                   first_error_declaration=decl_at(lines, errs[0][0]) if errs else None)
        if expected == "ok":
            ok = r.returncode == 0 and not errs
        else:
            ok = r.returncode != 0 and bool(errs) and row["first_error_declaration"] == row["expected_declaration"]
        row["as_expected"] = ok
        bad += 0 if ok else 1
        rows.append(row)
        print(json.dumps(row, ensure_ascii=False), flush=True)
    with open(a.out, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"mutants: {len(rows)} listed, {bad} not as expected", file=sys.stderr)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
