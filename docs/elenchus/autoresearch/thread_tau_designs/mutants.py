"""Mutants of the Lean statements of the thread (Niemeier/RootDesign.lean, Niemeier/RootDesignSpherical.lean).

Each mutant changes one STATEMENT, or one DEFINITION, and keeps every proof. Lean must then refuse the file, and
the first error must fall in the declaration named in the column `expected_declaration`: the changed statement
itself, or, for a changed definition, the first declaration whose proof depends on the changed part. A control
without change must compile.
"First" is by position in the file, not by order of printing: Lean checks proofs in parallel and prints out of
order. A docstring belongs to the declaration that follows it.
A refusal shows that the proof depends on the changed part; it does not show that the changed statement is
false. The column `why` says why it is false: it names a row of thread_exact.py (exact arithmetic), a Lean theorem
that contradicts it, or gives a short argument, and then says that it is an argument and not a computation.
The expected declaration of every row was written before the mutant was compiled.

Usage:  NIEMEIER_OUT=<folder of compiled files> python3 mutants.py --package dualscale/lean-niemeier
            --out mutants_output.jsonl [--only ID[,ID]] [--plan]
The modules of the package that the two files import, and Niemeier.RootDesign itself, must be built in
NIEMEIER_OUT first (run_checks.py does it). `lean` is the one of the toolchain of the package; it is called on a
copy of the file, with the search path of `build_local.py` and no output file.
The variable LEAN_WRAP (a command prefix, for instance a lock and a set of cores) is put in front of `lean`.
Exit code 0 only if every expectation holds.
"""
import argparse, glob, hashlib, json, os, pathlib, re, shlex, subprocess, sys, tempfile, time

A, S = "RootDesign", "RootDesignSpherical"
ROOTFORM = ("    (S : Finset V) (hS2 : ∀ v ∈ S, B v v = 2) (hrefl : ∀ a ∈ S, ∀ v ∈ S, rootReflection B a v ∈ S)\n"
            "    {ι : Type*} [Fintype ι] [DecidableEq ι] (e : Module.Basis ι ℚ V) (heS : ∀ i, e i ∈ S)\n")
ROW = ("    ((cs.map Component.rank).sum = 24 ∧\n"
       "        ∃ c : ℚ, ∀ x y, rootSum (sumRootLattice cs) x y = c * (sumRootLattice cs).form x y) ↔\n"
       "      ∃ r : RootfulNiemeierType, (r.components : Multiset Component) = cs := by")
THREE = ("theorem isSphericalDesign_three_unitRoots (hL : L.IsPosDef) (φ : L →ₗ[ℤ] E)\n"
         "    (hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y)\n"
         "    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) {c : ℚ}\n"
         "    (hc : ∀ x y : V, rootSum L x y = c * L.form x y) (hne : (L.vectorsOfNorm 2).Nonempty) :\n"
         "    IsSphericalDesign 3 (unitRoots L hL φ) := by")
CARD = "    (unitRoots r.lattice r.isPosDef_lattice φ).card = 24 * r.coxeterNumber ∧"
A1 = "thread_exact.py: mutant_A1_constants"
# id, module, old, new, expected ('fail' or 'ok'), declaration of the first error (None: the changed one), why
MUTANTS = [
    ("control_root_design", A, None, None, "ok", None, "no change: the harness must accept the original"),
    ("rootform_constant", A,
     "    (Fintype.card ι : ℚ) * ∑ v ∈ S, B v x * B v y = 2 * S.card * B x y := by",
     "    (Fintype.card ι : ℚ) * ∑ v ∈ S, B v x * B v y = S.card * B x y := by", "fail", None,
     "for the two roots of A1, at x = y = the root: n times the sum is 8, and (number of vectors) times the form "
     f"is 4 ({A1})"),
    ("rootform_without_connected", A,
     "    (hconn : ∀ f : ι → ℚ, (∀ i j, B (e i) (e j) = -1 → f i = f j) → ∀ i j, f i = f j)\n    (x y : V) :\n"
     "    (Fintype.card ι : ℚ) * ∑ v ∈ S",
     "    (x y : V) :\n    (Fintype.card ι : ℚ) * ∑ v ∈ S", "fail", None,
     "the 8 roots of A1 + A2 are closed under their reflections and hold a basis pairwise at 0 or -1; n times "
     "the sum is 24 at the root of A1 and 36 at a root of A2, and 2 (number of vectors) (form) is 32 at both "
     "(thread_exact.py: mutant_not_connected_A1_A2)"),
    ("rootform_without_reflections", A, ROOTFORM,
     ROOTFORM.replace(" (hrefl : ∀ a ∈ S, ∀ v ∈ S, rootReflection B a v ∈ S)", ""), "fail", None,
     "the two simple roots of A2 and their opposites are a basis pairwise at -1 with its opposites, not closed "
     "under the reflections; n times the sum at a simple root is 20, and 2 (number of vectors) (form) is 16 "
     "(thread_exact.py: mutant_not_closed_under_reflections)"),
    ("rootform_without_norm", A, ROOTFORM, ROOTFORM.replace(" (hS2 : ∀ v ∈ S, B v v = 2)", ""), "fail", None,
     "in dimension 1 with B(v, v) = 1, the set {0, v, -v} is closed under the maps x -> x - B(x, a) a and holds "
     "the basis v; the sum at v is 2, and 2 (number of vectors) (form) is 6 (thread_exact.py: mutant_norm_not_2)"),
    ("diagram_D_from_two", A,
     "theorem diagramConnected_D (n : ℕ) (hn : 4 ≤ n) : DiagramConnected (CartanMatrix.D n) := by",
     "theorem diagramConnected_D (n : ℕ) (hn : 2 ≤ n) : DiagramConnected (CartanMatrix.D n) := by", "fail", None,
     "Mathlib's matrix D 2 has no entry -1: two points, no edge (thread_exact.py: mutant_small_diagrams, "
     "components_of_D_n). With 3 in place of 2 the statement would be true (D 3 is connected), so 2 is used"),
    ("diagram_E_from_three", A,
     "theorem diagramConnected_E (n : ℕ) (hn : 4 ≤ n) : DiagramConnected (CartanMatrix.E n) := by",
     "theorem diagramConnected_E (n : ℕ) (hn : 3 ≤ n) : DiagramConnected (CartanMatrix.E n) := by", "fail", None,
     "Mathlib's matrix E 3 has the edge 0-2 only: the point 1 is alone (thread_exact.py: mutant_small_diagrams, "
     "components_of_E_n)"),
    ("diagram_without_valid", A,
     "theorem diagramConnected_cartanMatrix (t : DynkinType) (hv : t.Valid) (hs : t.IsSimplyLaced) :",
     "theorem diagramConnected_cartanMatrix (t : DynkinType) (hs : t.IsSimplyLaced) :", "fail", None,
     "the type D 2 is simply laced and not valid (TauCeti: valid from n = 4), and its matrix has two points and "
     "no edge (thread_exact.py: mutant_small_diagrams)"),
    ("rootlattice_constant", A,
     "      2 * t.numRoots * (t.rootLattice hs).form x y := by",
     "      t.numRoots * (t.rootLattice hs).form x y := by", "fail", None,
     f"for A1 at the root: rank times the sum is 8, (number of roots) times the form is 4 ({A1})"),
    ("rootlattice_without_valid", A,
     "theorem rank_mul_rootSum_rootLattice (t : DynkinType) (hv : t.Valid) (hs : t.IsSimplyLaced)",
     "theorem rank_mul_rootSum_rootLattice (t : DynkinType) (hs : t.IsSimplyLaced)", "fail", None,
     "the type D 1 is simply laced and not valid; its matrix is (2), so its lattice has the 2 roots of A1 and "
     "rank times the sum is 8 at the basis vector, while TauCeti's count 2 n (n - 1) is 0 "
     "(thread_exact.py: mutant_D_one)"),
    ("coxeter_constant", A,
     "    rootSum (sumRootLattice cs) x y = 2 * h * (sumRootLattice cs).form x y := by",
     "    rootSum (sumRootLattice cs) x y = h * (sumRootLattice cs).form x y := by", "fail", None,
     f"for the list [A1] and h = 2, at the root: the sum is 8 and h times the form is 4 ({A1})"),
    ("converse_constant", A,
     "    (i : Fin cs.length) : (2 * cs[i].1.numRoots : ℚ) = cs[i].rank * c := by",
     "    (i : Fin cs.length) : (cs[i].1.numRoots : ℚ) = cs[i].rank * c := by", "fail", None,
     f"for the list [A1] the root sum is 4 times the form, so c = 4, and A1 has 2 roots, not 1 * 4 ({A1})"),
    ("row_without_rank", A, ROW, ROW.replace("((cs.map Component.rank).sum = 24 ∧\n        ∃", "(∃"), "fail", None,
     "the list [A1] has a root sum that is a multiple of the form and is not a row: every row has total rank 24 "
     "(RootSystems.components_iff; thread_exact.py: the rows `row`). An argument on the table, with these "
     "computed ranks"),
    ("row_rank_sixteen", A, ROW, ROW.replace(".sum = 24 ∧", ".sum = 16 ∧"), "fail", None,
     "the row E8 E8 E8 is a row and has total rank 24, not 16 (thread_exact.py: the rows `row`)"),
    ("lattice_constant", A,
     "    rootSum r.lattice x y = 2 * r.coxeterNumber * r.lattice.form x y := by",
     "    rootSum r.lattice x y = r.coxeterNumber * r.lattice.form x y := by", "fail", None,
     "for every type of the table the matrix of the root sum is 2 h times the Cartan matrix, not h times "
     "(thread_exact.py: the rows `type`, root_form_eq_2h_form)"),
    ("twelve_constant", A,
     "    12 * rootSum r.lattice x y = r.lattice.representationNumber 2 * r.lattice.form x y := by",
     "    24 * rootSum r.lattice x y = r.lattice.representationNumber 2 * r.lattice.form x y := by", "fail", None,
     "the root sum is 2 h times the form and there are 24 h roots: 12 * 2 h = 24 h, and 24 * 2 h is not 24 h "
     "(thread_exact.py: the rows `row`, twelve_times_constant_eq_roots)"),
    ("tau_identity_sign", A,
     "      ((r.lattice.representationNumber (2 * m) : ℚ) - leechLattice.representationNumber (2 * m)) *\n"
     "        r.lattice.form x y := by",
     "      ((leechLattice.representationNumber (2 * m) : ℚ) - r.lattice.representationNumber (2 * m)) *\n"
     "        r.lattice.form x y := by", "fail", None,
     "at m = 1: tau(1) = 1, and the lattice of a row has 24 h vectors of norm 2 more than the Leech lattice, "
     "not 24 h fewer (thread_exact.py: mutant_constants_at_m_1)"),
    ("tau_identity_constant", A,
     "    12 * (tau m : ℚ) * rootSum r.lattice x y =",
     "    24 * (tau m : ℚ) * rootSum r.lattice x y =", "fail", None,
     "at m = 1 the left side would be 24 * 2 h times the form and the right side is 24 h times the form "
     "(thread_exact.py: mutant_constants_at_m_1)"),
    ("definition_reflection", A,
     "def rootReflection (B : LinearMap.BilinForm ℚ V) (a x : V) : V := x - B x a • a",
     "def rootReflection (B : LinearMap.BilinForm ℚ V) (a x : V) : V := x - (2 * B x a) • a",
     "fail", "rootReflection_rootReflection",
     "with B(a, a) = 2 the changed map sends a to -3a and -3a to 9a: it is not its own inverse, so "
     "rootReflection_rootReflection becomes false. An argument, two lines of arithmetic"),
    ("definition_roots_of_norm_four", A,
     "def rootSet (L : IntegralLattice V) : Set V := (fun x : L => (x : V)) '' L.vectorsOfNorm 2",
     "def rootSet (L : IntegralLattice V) : Set V := (fun x : L => (x : V)) '' L.vectorsOfNorm 4",
     "fail", "mem_rootSet",
     "mem_rootSet says that the vectors of the set have (v, v) = 2: with the vectors of norm 4 it is false as "
     "soon as the lattice has one (A1 has two, twice the roots). An argument"),
    ("control_spherical", S, None, None, "ok", None, "no change: the harness must accept the original"),
    ("integer_inequality_for_rationals", S,
     "theorem int_sq_le_pow_four (k : ℤ) : k ^ 2 ≤ k ^ 4 := by",
     "theorem int_sq_le_pow_four (k : ℚ) : k ^ 2 ≤ k ^ 4 := by", "fail", None,
     "at k = 1/2: 1/4 is more than 1/16 (thread_exact.py: mutant_arithmetic). The scalar products of two "
     "roots are integers, and the statement on the fourth strength uses it"),
    ("definition_scaling", S,
     "  (hL.finite_vectorsOfNorm 2).toFinset.image fun v => (Real.sqrt 2)⁻¹ • φ v",
     "  (hL.finite_vectorsOfNorm 2).toFinset.image fun v => (2 : ℝ)⁻¹ • φ v", "fail", "mem_unitRoots",
     "a root has norm √2 in a realisation, so the changed vectors have norm 1/√2 and norm_of_mem_unitRoots "
     "(the vectors have norm 1) becomes false. An argument"),
    ("general_three_becomes_four", S, THREE, THREE.replace("IsSphericalDesign 3 (", "IsSphericalDesign 4 ("),
     "fail", None,
     "false for the lattice of each row: niemeier_not_isSphericalDesign_four, with a realisation that spans "
     "(niemeier_exists_realisation)"),
    ("three_without_span", S, THREE,
     THREE.replace("    (hspan : Submodule.span ℝ (Set.range φ) = ⊤) {c : ℚ}\n", "    {c : ℚ}\n"), "fail", None,
     "a realisation followed by the inclusion of its space as a hyperplane of a larger one: for a vector a "
     "orthogonal to the hyperplane the sum of the squares of the scalar products is 0, and a 2-design gives "
     "(number of points / dimension) times the squared norm of a (IsSphericalDesign.sum_inner_sq). An argument, "
     "not a computation"),
    ("three_without_a_root", S, THREE, THREE.replace(" (hne : (L.vectorsOfNorm 2).Nonempty)", ""), "fail", None,
     "a positive definite lattice with no vector of norm 2 (the Leech lattice: Bridge.leech_two) has the root "
     "sum 0, which is 0 times its form, and no unit root: the set is empty, and a design is by definition not "
     "empty. An argument"),
    ("three_without_multiple", S, THREE,
     THREE.replace("    (hc : ∀ x y : V, rootSum L x y = c * L.form x y) (hne", "    (hne"), "fail", None,
     "for A1 + A2 in its space of dimension 3 the sum of the squares at the three basis vectors, all of the "
     "same norm, is 8, 12, 12: it is not a function of the norm, so the unit roots are not a 2-design "
     "(thread_exact.py: mutant_not_connected_A1_A2; IsSphericalDesign.sum_inner_sq)"),
    ("not_four_from_dimension_eight", S,
     "(hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y) (hn : 9 < Module.finrank ℝ E) :",
     "(hφ : ∀ x y : L, ⟪φ x, φ y⟫ = L.integralForm x y) (hn : 7 < Module.finrank ℝ E) :", "fail", None,
     "in dimension 8 the 240 roots of E8 satisfy the identities of degree 2 and 4 of a 4-design for all x "
     "(thread_exact.py: degree_four_identity, type E8), and in coordinates they are a 7-design "
     "(E8SphericalDesign.isSphericalDesign_seven_unitRoots of ../lean, on the same 240 vectors up to the "
     "choice of coordinates: that link is an argument, not a Lean statement)"),
    ("niemeier_three_becomes_four", S,
     "    IsSphericalDesign 3 (unitRoots r.lattice r.isPosDef_lattice φ) :=\n"
     "  isSphericalDesign_three_unitRoots r.lattice",
     "    IsSphericalDesign 4 (unitRoots r.lattice r.isPosDef_lattice φ) :=\n"
     "  isSphericalDesign_three_unitRoots r.lattice", "fail", None,
     "false: niemeier_not_isSphericalDesign_four"),
    ("niemeier_not_four_becomes_not_three", S,
     "    ¬ IsSphericalDesign 4 (unitRoots r.lattice r.isPosDef_lattice φ) :=\n"
     "  not_isSphericalDesign_four_unitRoots_of_finrank",
     "    ¬ IsSphericalDesign 3 (unitRoots r.lattice r.isPosDef_lattice φ) :=\n"
     "  not_isSphericalDesign_four_unitRoots_of_finrank", "fail", None,
     "false for a realisation that spans, and one exists: niemeier_isSphericalDesign_three, "
     "niemeier_exists_realisation"),
    ("strength_at_most_two", S,
     "    (h : IsSphericalDesign t (unitRoots r.lattice r.isPosDef_lattice φ)) : t ≤ 3 := by",
     "    (h : IsSphericalDesign t (unitRoots r.lattice r.isPosDef_lattice φ)) : t ≤ 2 := by", "fail", None,
     "false at t = 3 for a realisation that spans: niemeier_isSphericalDesign_three"),
    ("strengths_up_to_four", S,
     "    IsSphericalDesign t (unitRoots r.lattice r.isPosDef_lattice φ) ↔ t ≤ 3 :=",
     "    IsSphericalDesign t (unitRoots r.lattice r.isPosDef_lattice φ) ↔ t ≤ 4 :=", "fail", None,
     "false at t = 4: niemeier_not_isSphericalDesign_four"),
    ("chain_modulus", S,
     "    (691 : ℤ) ∣ tau m - ((ArithmeticFunction.sigma 11 m : ℕ) : ℤ) ∧",
     "    (692 : ℤ) ∣ tau m - ((ArithmeticFunction.sigma 11 m : ℕ) : ℤ) ∧", "fail", None,
     "at m = 2: tau(2) - sigma_11(2) = -2073 = -3 * 691, and 692 does not divide it (thread_exact.py: "
     "mutant_arithmetic)"),
    ("chain_leech_divisor", S,
     "    (65520 : ℤ) ∣ (leechLattice.representationNumber (2 * m) : ℤ) ∧",
     "    (65521 : ℤ) ∣ (leechLattice.representationNumber (2 * m) : ℤ) ∧", "fail", None,
     "at m = 2 the Leech lattice has 196560 = 3 * 65520 vectors of norm 4 (Bridge.leech_four), and 65521 does "
     "not divide it (thread_exact.py: mutant_arithmetic)"),
    ("chain_number_of_roots", S, CARD, CARD.replace("= 24 * r.coxeterNumber", "= 12 * r.coxeterNumber"),
     "fail", None,
     "each row has 24 h roots, and h is not 0 (thread_exact.py: the rows `row`, roots_eq_24h)"),
    ("chain_moment_constant", S,
     "    ∀ a : E, 24 * (tau m : ℝ) * ∑ x ∈ unitRoots r.lattice r.isPosDef_lattice φ, ⟪a, x⟫ ^ 2 =",
     "    ∀ a : E, 12 * (tau m : ℝ) * ∑ x ∈ unitRoots r.lattice r.isPosDef_lattice φ, ⟪a, x⟫ ^ 2 =",
     "fail", None,
     "at m = 1 and a of norm 1: the sum is h, the right side is 24 h (thread_exact.py: "
     "mutant_constants_at_m_1), and 12 h is not 24 h"),
    ("chain_without_m_positive", S,
     "theorem tau_to_root_design (r : RootfulNiemeierType) {m : ℕ} (hm : m ≠ 0) (φ : r.lattice →ₗ[ℤ] E)",
     "theorem tau_to_root_design (r : RootfulNiemeierType) {m : ℕ} (φ : r.lattice →ₗ[ℤ] E)", "fail", None,
     "at m = 0 the second part says that 65520 divides the number of vectors of norm 0 of the Leech lattice, "
     "which is 1 (the zero vector). An argument"),
]


DECL = re.compile(r"(?:(?:private|protected|noncomputable)\s+)*(?:theorem|def|lemma|abbrev|instance)\s+([^\s:({\[]+)")
ERROR = re.compile(r":(\d+):(\d+): error(?:\([^)\n]*\))?: ([^\n]*)")


def declarations(lines):
    """(first line, name) of every declaration, 1-based and in order. The first line is that of the attributes,
    of `open ... in` and of the docstring when the declaration has them."""
    out = []
    for i, line in enumerate(lines):
        m = DECL.match(line)
        if not m:
            continue
        start = i
        while start > 0 and (lines[start - 1].startswith("@[") or re.match(r"open .* in$", lines[start - 1])):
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
    ap.add_argument("--only", help="one id, or several separated by commas: a trial, not the run of the report")
    ap.add_argument("--plan", action="store_true", help="check that every replacement applies, compile nothing")
    a = ap.parse_args()
    package = pathlib.Path(a.package).resolve()
    src = package / "Niemeier"
    wrap = shlex.split(os.environ.get("LEAN_WRAP", ""))
    env = dict(os.environ)
    lean = "lean"
    if not a.plan:
        sys.path.insert(0, str(package))
        import build_local  # the search path and the toolchain of the package
        out_folder = os.path.abspath(os.environ["NIEMEIER_OUT"])
        pkgs = sorted(glob.glob(os.path.join(build_local.TAUCETI, ".lake/packages/*/.lake/build/lib/lean")))
        env["LEAN_PATH"] = ":".join([out_folder] + pkgs)
        lean = os.path.join(build_local.toolchain_bin(), "lean")
    bad, rows = 0, []
    script_sha = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    work = pathlib.Path(tempfile.mkdtemp(prefix="mutants_thread_"))
    for mid, module, old, new, expected, where, why in MUTANTS:
        if a.only and mid not in a.only.split(","):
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
            # the line of the first character that differs
            k = next(i for i, (x, y) in enumerate(zip(text, mutated)) if x != y)
            mline = text[:k].count("\n") + 1
        lines = mutated.split("\n")
        changed = decl_at(lines, mline) if mline else None
        row = {"id": mid, "module": module, "source_sha256": hashlib.sha256(raw).hexdigest(),
               "script_sha256": script_sha,
               "expected": expected, "why": why, "mutated_declaration": changed,
               "expected_declaration": (where or changed) if expected == "fail" else None}
        if a.plan:
            rows.append(row)
            print(json.dumps(row, ensure_ascii=False), flush=True)
            continue
        f = work / f"{mid}__{module}.lean"
        f.write_text(mutated, encoding="utf-8")
        t0 = time.time()
        r = subprocess.run(wrap + [lean, str(f)], cwd=work, env=env, capture_output=True, text=True)
        out = r.stdout + r.stderr
        errs = errors(out)
        row.update(rc=r.returncode, seconds=round(time.time() - t0, 1), errors=len(errs),
                   lines_with_error=sum(1 for line in out.splitlines() if "error" in line.lower()),
                   first_error_line=errs[0][0] if errs else None,
                   first_error=errs[0][2][:160] if errs else None,
                   first_error_declaration=decl_at(lines, errs[0][0]) if errs else None,
                   error_declarations=list(dict.fromkeys(decl_at(lines, e[0]) for e in errs)))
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
