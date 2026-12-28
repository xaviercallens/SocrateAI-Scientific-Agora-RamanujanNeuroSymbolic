"""Mutants of the Lean statements on E8 (SphericalDesignSeven.lean, E8SphericalDesign.lean).

Each mutant changes one STATEMENT, or one DEFINITION, and keeps every proof. Lean must then refuse the file, and
the first error must fall in the declaration named in the column `expected_declaration`: the changed statement
itself, or, for a changed definition, the first declaration whose proof depends on the changed part. A control
without change must compile.
"First" is by position in the file, not by order of printing: Lean checks proofs in parallel and prints out of
order. A docstring belongs to the declaration that follows it, since Lean reports a time limit at the first line
of the whole declaration.
A refusal shows that the proof depends on the changed part; it does not show that the changed statement is
false. The column `why` says why it is false, and names the Lean theorem or the check of e8_exact.py that
refutes it. For a changed definition, the declaration of the first error may be one whose statement stays true
and whose proof no longer applies; the column `why` then names the statement that becomes false, and the row
lists every declaration in which Lean found an error (`error_declarations`).
Changes that leave a statement true are not in the list: the README names those that a reading found.

Usage:  python3 mutants.py --package dualscale/lean --out mutants_output.jsonl [--only ID] [--plan]
The two modules, and SphericalDesign, must be built first: a mutant of E8SphericalDesign.lean imports them.
The variable LEAN_WRAP (a command prefix, for instance a lock and a set of cores) is put in front of `lean`.
Exit code 0 only if every expectation holds.
"""
import argparse, hashlib, json, os, pathlib, re, shlex, subprocess, sys, tempfile, time

NS = "DualScale/Elenchus/Autoresearch"
G, R = "SphericalDesignSeven", "E8SphericalDesign"
SIXTH = "      15 * ‖a‖ ^ 6 / (Module.finrank ℝ E * (Module.finrank ℝ E + 2) * (Module.finrank ℝ E + 4)) := by"
IFF_SIX = ("        (15 * X.card / (Module.finrank ℝ E * (Module.finrank ℝ E + 2) * (Module.finrank ℝ E + 4))) * "
           "‖a‖ ^ 6 :=\n  ⟨fun h =>")
CRITERION = ("theorem isSphericalDesign_seven_of_symmetric {X : Finset E} (hX : ∀ x ∈ X, ‖x‖ = 1) (hne : X.Nonempty)\n"
             "    (hsym : ∀ x ∈ X, -x ∈ X)\n    (h2 :")
CLASSIFICATION = "theorem isSphericalDesign_unitRoots_iff (t : ℕ) : IsSphericalDesign t unitRoots ↔ t ≤ 7 := by"
PARITY = ("theorem control_parity : (∑ k, (![1, 1, 1, 1, 1, 1, 1, -1] : Fin 8 → ℤ) k ^ 2 = 8) ∧\n"
          "    (![1, 1, 1, 1, 1, 1, 1, -1] : Fin 8 → ℤ) ∉ rootsDoubled := by")
# id, module, old, new, expected ('fail' or 'ok'), declaration of the first error (None: the changed one), why
MUTANTS = [
    ("control_general", G, None, None, "ok", None, "no change: the harness must accept the original"),
    ("sphere_sixth_moment_constant", G, SIXTH, SIXTH.replace("15 * ‖a‖", "14 * ‖a‖"), "fail", None,
     "on the circle the average of cos^6 is 5/16 = 15/(2*4*6), not 14/48 (e8_exact.py: "
     "sphere_constant_in_dimensions_1_2_3); the 240 roots of E8, a 7-design, give (15/4)/240 = 15/(8*10*12): "
     "E8SphericalDesign.sum_unitRoots_pow_six"),
    ("sphere_sixth_moment_dimension", G, SIXTH, SIXTH.replace("(Module.finrank ℝ E + 4)) := by",
                                                              "(Module.finrank ℝ E + 3)) := by"), "fail", None,
     "the same values: 5/16 on the circle is 15/(2*4*6), not 15/(2*4*5)"),
    ("mixed_moment_constant", G,
     "        30 * sphereMean (fun x => ⟪a, x⟫ ^ 6) + 96 * sphereMean (fun x => ⟪e, x⟫ ^ 6)) := by",
     "        30 * sphereMean (fun x => ⟪a, x⟫ ^ 6) + 95 * sphereMean (fun x => ⟪e, x⟫ ^ 6)) := by",
     "fail", None,
     "at a = 0 the left side is 0 and the right side is (16 + 16 - 64 - 64 + 95)/360 = -1/360 times the average "
     "of ⟪e, x⟫^6, which is not 0 for e ≠ 0 (sphereMean_inner_pow_six); with 96 the two sides agree as "
     "polynomials (e8_exact.py: polarisation_6_terms)"),
    ("seven_iff_constant", G, IFF_SIX, IFF_SIX.replace("(15 * X.card / ", "(X.card / "), "fail", None,
     "the 240 roots of E8 are a 7-design with sixth moment (15/4)|a|^6 = (15*240/(8*10*12))|a|^6, not "
     "(240/(8*10*12))|a|^6: E8SphericalDesign.isSphericalDesign_seven_unitRoots, sum_unitRoots_pow_six"),
    ("seven_from_five", G,
     "theorem IsSphericalDesign.seven_of_six_of_symmetric {X : Finset E} (h : IsSphericalDesign 6 X)",
     "theorem IsSphericalDesign.seven_of_six_of_symmetric {X : Finset E} (h : IsSphericalDesign 5 X)",
     "fail", None,
     "the hexagon is its own opposite and a 5-design, not a 6-design: "
     "A2SphericalDesign.isSphericalDesign_hexagon_iff"),
    ("seven_without_symmetry", G, CRITERION, CRITERION.replace("    (hsym : ∀ x ∈ X, -x ∈ X)\n", ""), "fail", None,
     "120 roots of E8, one of each pair of opposite roots: the moments of degree 2, 4, 6 are those of the sphere "
     "for 120 points and the sum of the vectors is not zero, so the set is not even a 1-design (e8_exact.py: "
     "half_of_the_roots_without_symmetry)"),
    ("seven_without_sixth_moment", G,
     "‖a‖ ^ 4)\n    (h6 : ∀ a : E, ∑ x ∈ X, ⟪a, x⟫ ^ 6 =\n      (15 * X.card / (Module.finrank ℝ E * "
     "(Module.finrank ℝ E + 2) * (Module.finrank ℝ E + 4))) * ‖a‖ ^ 6) :\n    IsSphericalDesign 7 X := by",
     "‖a‖ ^ 4) :\n    IsSphericalDesign 7 X := by", "fail", None,
     "the hexagon is its own opposite and a 5-design, so its moments of degree 2 and 4 are those of the "
     "hypotheses (A2SphericalDesign.isSphericalDesign_five_hexagon, "
     "SphericalDesign.isSphericalDesign_five_iff_of_symmetric), and it is not a 6-design "
     "(A2SphericalDesign.not_isSphericalDesign_six_hexagon), so not a 7-design"),
    ("sixth_moment_one_degree_less", G,
     "theorem IsSphericalDesign.sum_inner_pow_six {t : ℕ} {X : Finset E} (h : IsSphericalDesign t X) (ht : 6 ≤ t)",
     "theorem IsSphericalDesign.sum_inner_pow_six {t : ℕ} {X : Finset E} (h : IsSphericalDesign t X) (ht : 5 ≤ t)",
     "fail", None,
     "the hexagon is a 5-design and its sixth moment is not a function of the norm: "
     "A2SphericalDesign.isSphericalDesign_five_hexagon, moment_six_not_radial"),
    ("seven_from_six_without_symmetry", G,
     "(h : IsSphericalDesign 6 X)\n    (hsym : ∀ x ∈ X, -x ∈ X) : IsSphericalDesign 7 X :=",
     "(h : IsSphericalDesign 6 X) : IsSphericalDesign 7 X :=",
     "fail", None,
     "the seven vertices of the regular heptagon are a 6-design of the circle, are not their own opposite and "
     "are not a 7-design: x^7 has the average 1/64 over them and 0 over the circle (e8_exact.py: "
     "heptagon_six_not_seven)"),
    ("seven_without_unit_norm", G, CRITERION, CRITERION.replace(" (hX : ∀ x ∈ X, ‖x‖ = 1)", ""), "fail", None,
     "false in a space of dimension 0 with X = {0}: X is not empty and is its own opposite, the three hypotheses "
     "on the moments read 0 = 0 (every scalar product and every norm is 0), and a design is by definition a set "
     "of vectors of norm 1. A reasoning, not a computation; in dimension at least 1 the hypotheses of degree 2 "
     "and 4 give the norm 1"),
    ("seven_without_nonempty", G, CRITERION, CRITERION.replace(" (hne : X.Nonempty)", ""), "fail", None,
     "false for the empty set: the hypotheses on its vectors are empty, the three hypotheses on the moments "
     "read 0 = 0 (the number of points is 0), and a design is by definition not empty. A reasoning, not a "
     "computation"),
    ("control_roots", R, None, None, "ok", None, "no change: the harness must accept the original"),
    ("seven_becomes_eight", R,
     "theorem isSphericalDesign_seven_unitRoots : IsSphericalDesign 7 unitRoots := by",
     "theorem isSphericalDesign_seven_unitRoots : IsSphericalDesign 8 unitRoots := by",
     "fail", None, "false: not_isSphericalDesign_eight_unitRoots"),
    ("not_eight_becomes_not_seven", R,
     "theorem not_isSphericalDesign_eight_unitRoots : ¬ IsSphericalDesign 8 unitRoots := by",
     "theorem not_isSphericalDesign_eight_unitRoots : ¬ IsSphericalDesign 7 unitRoots := by",
     "fail", None, "false: isSphericalDesign_seven_unitRoots"),
    ("classification_eight", R, CLASSIFICATION, CLASSIFICATION.replace("t ≤ 7", "t ≤ 8"),
     "fail", None, "false for t = 8: not_isSphericalDesign_eight_unitRoots"),
    ("classification_six", R, CLASSIFICATION, CLASSIFICATION.replace("t ≤ 7", "t ≤ 6"),
     "fail", None, "false for t = 7: isSphericalDesign_seven_unitRoots"),
    ("second_moment_constant", R,
     "theorem sum_unitRoots_sq (a : Space) : ∑ x ∈ unitRoots, ⟪a, x⟫ ^ 2 = 30 * ‖a‖ ^ 2 := by",
     "theorem sum_unitRoots_sq (a : Space) : ∑ x ∈ unitRoots, ⟪a, x⟫ ^ 2 = 240 * ‖a‖ ^ 2 := by",
     "fail", None,
     "240 is the constant of the doubled roots (moment_two); for the unit roots it is 240/8 = 30 (e8_exact.py: "
     "constants_of_the_unit_roots)"),
    ("sixth_moment_constant", R,
     "theorem sum_unitRoots_pow_six (a : Space) : ∑ x ∈ unitRoots, ⟪a, x⟫ ^ 6 = 15 / 4 * ‖a‖ ^ 6 := by",
     "theorem sum_unitRoots_pow_six (a : Space) : ∑ x ∈ unitRoots, ⟪a, x⟫ ^ 6 = 15 / 8 * ‖a‖ ^ 6 := by",
     "fail", None,
     "the constant is 1920/512 = 15/4 (moment_six, scale_pow_six; e8_exact.py: constants_of_the_unit_roots)"),
    ("doubled_sixth_moment_constant", R,
     "theorem moment_six (y : Fin 8 → ℝ) : moment 6 y = 1920 * (∑ k, y k ^ 2) ^ 3 := by",
     "theorem moment_six (y : Fin 8 → ℝ) : moment 6 y = 1921 * (∑ k, y k ^ 2) ^ 3 := by",
     "fail", None,
     "the sixth moment is the polynomial 1920 p2^3 (e8_exact.py: moment_six); at y = (1, 0, ..., 0) it is 1920"),
    ("eighth_moment_witness", R,
     "theorem sum_unitRoots_pow_eight_witnessA : ∑ x ∈ unitRoots, ⟪witnessA, x⟫ ^ 8 = 9984 := by",
     "theorem sum_unitRoots_pow_eight_witnessA : ∑ x ∈ unitRoots, ⟪witnessA, x⟫ ^ 8 = 7680 := by",
     "fail", None,
     "7680 is what an 8-design of 240 points of the unit sphere of R^8 would give at square norm 8; the roots "
     "give 40894464/4096 = 9984 (e8_exact.py: eighth_moment_at_the_two_witnesses)"),
    ("card", R,
     "theorem card_rootsDoubled : rootsDoubled.card = 240 := by",
     "theorem card_rootsDoubled : rootsDoubled.card = 248 := by",
     "fail", None, "there are 112 + 128 = 240 roots (e8_exact.py: count)"),
    ("definition_sign", R,
     "def sgn (b : Bool) : ℤ := if b then 1 else -1",
     "def sgn (b : Bool) : ℤ := if b then 1 else 1",
     "fail", "sgn_not",
     "with +1 for both Booleans, sgn (!true) = 1 and -sgn true = -1: sgn_not, the first statement after the "
     "definition, is false"),
    ("definition_second_family", R,
     "    sgn q.2.2.1, sgn q.2.2.2.1, sgn q.2.2.2.2, sgn q.1 * sgn q.2.2.1 * sgn q.2.2.2.1 * sgn q.2.2.2.2]",
     "    sgn q.2.2.1, sgn q.2.2.2.1, sgn q.2.2.2.2, sgn q.2.2.1 * sgn q.2.2.2.1 * sgn q.2.2.2.2]",
     "fail", "odd_vecB",
     "without the sign p in the last coordinate, the vector with the seven Booleans false is "
     "(-1, -1, -1, 1, -1, -1, -1, -1), of sum -6: it is not in the lattice, so inE8_of_mem_rootsDoubled is "
     "false, and the fourth moment of the changed set is not 576 p2^2, so moment_four is false (e8_exact.py: "
     "second_family_without_the_sign, control_second_family_without_the_sign); the first error is in odd_vecB, "
     "whose statement stays true and whose proof expects four factors"),
    ("definition_witness", R,
     "def witnessB : Space := WithLp.toLp 2 ![2, 1, 1, 1, 1, 0, 0, 0]",
     "def witnessB : Space := WithLp.toLp 2 ![2, 1, 1, 1, 1, 1, 0, 0]",
     "fail", "norm_sq_witnessB",
     "the square norm of (2, 1, 1, 1, 1, 1, 0, 0) is 9, not 8: norm_sq_witnessB is false"),
    ("definition_lattice_sum", R,
     "def InE8 (v : Fin 8 → ℤ) : Prop := ((∀ i, Even (v i)) ∨ ∀ i, Odd (v i)) ∧ (4 : ℤ) ∣ ∑ i, v i",
     "def InE8 (v : Fin 8 → ℤ) : Prop := ((∀ i, Even (v i)) ∨ ∀ i, Odd (v i)) ∧ (2 : ℤ) ∣ ∑ i, v i",
     "fail", "instance : DecidablePred InE8",
     "with 2 in place of 4, (1,1,1,1,1,1,1,-1) satisfies the condition, has sum of squares 8 and is not a root "
     "(control_parity), so mem_rootsDoubled_iff is false; and (2,0,0,0,0,0,0,0) satisfies it with sum of "
     "squares 4, so eight_le_sum_sq_of_inE8 is false; the first error is in the instance that restates the "
     "definition"),
    ("definition_normalisation", R,
     "def toSpace (v : Fin 8 → ℤ) : Space := (2 * Real.sqrt 2)⁻¹ • WithLp.toLp 2 fun k => (v k : ℝ)",
     "def toSpace (v : Fin 8 → ℤ) : Space := (2 : ℝ)⁻¹ • WithLp.toLp 2 fun k => (v k : ℝ)",
     "fail", "toSpace_injective",
     "a root v/2 has square norm 2 (norm_halfVec_sq): it is not a unit vector, so norm_of_mem_unitRoots is "
     "false; the first error is in toSpace_injective, the first proof that names the factor (its statement "
     "stays true)"),
    ("adequacy_without_lattice", R,
     "theorem mem_rootsDoubled_iff (v : Fin 8 → ℤ) : v ∈ rootsDoubled ↔ InE8 v ∧ ∑ i, v i ^ 2 = 8 := by",
     "theorem mem_rootsDoubled_iff (v : Fin 8 → ℤ) : v ∈ rootsDoubled ↔ ∑ i, v i ^ 2 = 8 := by",
     "fail", None,
     "false: (1,1,1,1,1,1,1,-1) has sum of squares 8 and is not a root (control_parity)"),
    ("minimum_nine", R,
     "theorem eight_le_sum_sq_of_inE8 {v : Fin 8 → ℤ} (hv : InE8 v) (hne : v ≠ 0) : 8 ≤ ∑ i, v i ^ 2 := by",
     "theorem eight_le_sum_sq_of_inE8 {v : Fin 8 → ℤ} (hv : InE8 v) (hne : v ≠ 0) : 9 ≤ ∑ i, v i ^ 2 := by",
     "fail", None,
     "false: a root is a non-zero vector of the lattice with sum of squares 8 (inE8_of_mem_rootsDoubled, "
     "sum_sq_of_mem_rootsDoubled)"),
    ("minimum_without_nonzero", R,
     "theorem eight_le_sum_sq_of_inE8 {v : Fin 8 → ℤ} (hv : InE8 v) (hne : v ≠ 0) : 8 ≤ ∑ i, v i ^ 2 := by",
     "theorem eight_le_sum_sq_of_inE8 {v : Fin 8 → ℤ} (hv : InE8 v) : 8 ≤ ∑ i, v i ^ 2 := by",
     "fail", None, "false for v = 0: it is in the lattice (inE8_zero) and its sum of squares is 0"),
    ("minimal_with_zero", R,
     "    v ∈ rootsDoubled ↔ InE8 v ∧ v ≠ 0 ∧ ∀ w, InE8 w → w ≠ 0 → ∑ i, v i ^ 2 ≤ ∑ i, w i ^ 2 := by",
     "    v ∈ rootsDoubled ↔ InE8 v ∧ ∀ w, InE8 w → w ≠ 0 → ∑ i, v i ^ 2 ≤ ∑ i, w i ^ 2 := by",
     "fail", None,
     "false for v = 0: it is in the lattice (inE8_zero), no vector has a smaller sum of squares, and it is not a "
     "root (a root has sum of squares 8: sum_sq_of_mem_rootsDoubled)"),
    ("gram_factor", R,
     "    (Matrix.of fun i j => ∑ k, simpleRoots i k * simpleRoots j k) = (4 : ℤ) • CartanMatrix.E 8 := by",
     "    (Matrix.of fun i j => ∑ k, simpleRoots i k * simpleRoots j k) = (2 : ℤ) • CartanMatrix.E 8 := by",
     "fail", None, "the diagonal of the Gram matrix is 8 = 4 * 2, not 2 * 2 (e8_exact.py: simple_roots)"),
    ("control_parity_even", R, PARITY, PARITY.replace("1, 1, -1] :", "1, -1, -1] :"), "fail", None,
     "(1,1,1,1,1,1,-1,-1) has an even number of minus signs: it is a root (mem_rootsDoubled_iff: all odd, sum 4, "
     "sum of squares 8)"),
    ("even_lattice_sixteen", R,
     "theorem eight_dvd_sum_sq_of_inE8 {v : Fin 8 → ℤ} (hv : InE8 v) : (8 : ℤ) ∣ ∑ i, v i ^ 2 := by",
     "theorem eight_dvd_sum_sq_of_inE8 {v : Fin 8 → ℤ} (hv : InE8 v) : (16 : ℤ) ∣ ∑ i, v i ^ 2 := by",
     "fail", None,
     "false: a root is in the lattice with sum of squares 8 (inE8_of_mem_rootsDoubled, "
     "sum_sq_of_mem_rootsDoubled)"),
    ("integral_eight", R,
     "    (4 : ℤ) ∣ ∑ i, v i * w i := by",
     "    (8 : ℤ) ∣ ∑ i, v i * w i := by",
     "fail", None,
     "false: for a given root v, 56 roots w have the sum of the products v_i w_i equal to 4 (e8_exact.py: "
     "scalar_products_with_one_root), for instance (2,2,0,0,0,0,0,0) and (2,0,2,0,0,0,0,0)"),
    ("simple_root_outside", R,
     "  ![![1, -1, -1, -1, -1, -1, -1, 1], ![2, 2, 0, 0, 0, 0, 0, 0], ![-2, 2, 0, 0, 0, 0, 0, 0],",
     "  ![![1, -1, -1, -1, -1, -1, -1, -1], ![2, 2, 0, 0, 0, 0, 0, 0], ![-2, 2, 0, 0, 0, 0, 0, 0],",
     "fail", "simpleRoots_mem",
     "(1,-1,-1,-1,-1,-1,-1,-1) has sum -6, not divisible by 4: it is not in the lattice, so simpleRoots_mem is "
     "false; the Gram matrix does not see the change (e8_exact.py: simple_roots_last_sign), so gram_simpleRoots "
     "alone would accept this vector"),
    ("simple_root_replaced", R,
     "  ![![1, -1, -1, -1, -1, -1, -1, 1], ![2, 2, 0, 0, 0, 0, 0, 0], ![-2, 2, 0, 0, 0, 0, 0, 0],",
     "  ![![2, -2, 0, 0, 0, 0, 0, 0], ![2, 2, 0, 0, 0, 0, 0, 0], ![-2, 2, 0, 0, 0, 0, 0, 0],",
     "fail", "gram_simpleRoots",
     "(2,-2,0,0,0,0,0,0) is a root, and its scalar product with the third vector (-2,2,0,0,0,0,0,0) is -8, where "
     "4 times the matrix has -4: gram_simpleRoots is false; the eight vectors then have even coordinates and do "
     "not generate the lattice"),
    ("basis_determinant", R,
     "    (Matrix.of fun i j => ∑ k, simpleRoots i k * simpleRoots j k).det = 4 ^ 8 := by",
     "    (Matrix.of fun i j => ∑ k, simpleRoots i k * simpleRoots j k).det = 4 ^ 7 := by",
     "fail", None,
     "the Gram matrix is 4 times CartanMatrix.E 8 (gram_simpleRoots), of determinant 4^8 times 1 "
     "(Mathlib: CartanMatrix.E₈_det)"),
    ("generated_by_seven", R,
     "theorem latticeE8_eq_closure_simpleRoots : latticeE8 = AddSubgroup.closure (Set.range simpleRoots) := by",
     "theorem latticeE8_eq_closure_simpleRoots :\n    latticeE8 = AddSubgroup.closure (Set.range fun i : Fin 7 => "
     "simpleRoots i.succ) := by",
     "fail", None,
     "the seven vectors left have even coordinates, so has every integer combination of them, and "
     "(1,-1,-1,-1,-1,-1,-1,1), a vector of the lattice (simpleRoots_mem, inE8_of_mem_rootsDoubled), has odd "
     "coordinates"),
    ("span_is_zero", R,
     "theorem span_unitRoots : Submodule.span ℝ (unitRoots : Set Space) = ⊤ := by",
     "theorem span_unitRoots : Submodule.span ℝ (unitRoots : Set Space) = ⊥ := by",
     "fail", None,
     "false: the set is not empty (unitRoots_nonempty) and its vectors have norm 1 (norm_of_mem_unitRoots), so "
     "the span is not zero"),
    ("definition_sign_convention", R,
     "def sgn (b : Bool) : ℤ := if b then 1 else -1",
     "def sgn (b : Bool) : ℤ := if b then -1 else 1",
     "fail", "sgn_decide_of_sq_eq_one",
     "with -1 for true the 240 vectors are the same set, and three statements on the helper become false: "
     "sgn_decide_of_sq_eq_one (at a = 1 the left side is -1), sgn_xor_mul and sgn_last_of_four_dvd (e8_exact.py: "
     "sign_convention_changed, which counts 2, 16 and 128 failing cases); the first of the three in the file is "
     "sgn_decide_of_sq_eq_one"),
    ("even_without_membership", R,
     "theorem eight_dvd_sum_sq_of_inE8 {v : Fin 8 → ℤ} (hv : InE8 v) : (8 : ℤ) ∣ ∑ i, v i ^ 2 := by",
     "theorem eight_dvd_sum_sq_of_inE8 {v : Fin 8 → ℤ} : (8 : ℤ) ∣ ∑ i, v i ^ 2 := by",
     "fail", None,
     "false for v = (1,0,0,0,0,0,0,0): the sum of the squares is 1 (e8_exact.py: a_vector_outside_the_lattice)"),
    ("integral_without_membership", R,
     "theorem four_dvd_sum_mul_of_inE8 {v w : Fin 8 → ℤ} (hv : InE8 v) (hw : InE8 w) :",
     "theorem four_dvd_sum_mul_of_inE8 {v w : Fin 8 → ℤ} (hv : InE8 v) :",
     "fail", None,
     "false for v = (1,1,1,1,1,1,1,1), which is in the lattice, and w = (1,0,0,0,0,0,0,0): the sum of the "
     "products is 1 (e8_exact.py: a_vector_outside_the_lattice)"),
    ("coefficients_without_membership", R,
     "theorem exists_coeff_of_inE8 {v : Fin 8 → ℤ} (hv : InE8 v) :",
     "theorem exists_coeff_of_inE8 {v : Fin 8 → ℤ} :",
     "fail", None,
     "false for v = (1,0,0,0,0,0,0,0): the eight vectors are in the lattice (simpleRoots_mem, "
     "inE8_of_mem_rootsDoubled), which is a subgroup (latticeE8), so every integer combination of them is in it, "
     "and this v is not (e8_exact.py: a_vector_outside_the_lattice)"),
    ("independent_with_zero_vector", R,
     "theorem linearIndependent_simpleRoots : LinearIndependent ℤ simpleRoots := by",
     "theorem linearIndependent_simpleRoots : LinearIndependent ℤ (fun i => simpleRoots i - simpleRoots 0) := by",
     "fail", None,
     "false: the vector of index 0 of the changed family is 0, and a family that contains 0 is not independent "
     "(the combination with the coefficient 1 at the index 0 and 0 elsewhere is 0). A reasoning, not a "
     "computation"),
    ("generated_by_first_kind", R,
     "    latticeE8 = AddSubgroup.closure (rootsDoubled : Set (Fin 8 → ℤ)) := by",
     "    latticeE8 = AddSubgroup.closure (Set.range vecA) := by",
     "fail", None,
     "false: the 112 vectors of the first kind have even coordinates, so has every integer combination of them, "
     "and (1,1,1,1,1,1,1,1) is in the lattice (e8_exact.py: first_kind_alone_does_not_generate)"),
]


DECL = re.compile(r"(?:(?:private|protected|noncomputable)\s+)*(?:theorem|def|lemma|abbrev|instance)\s+([^\s:({\[]+)")
UNNAMED = re.compile(r"instance\s*:\s*(.+?)\s*:=")
ERROR = re.compile(r":(\d+):(\d+): error(?:\([^)\n]*\))?: ([^\n]*)")


def declarations(lines):
    """(first line, name) of every declaration, 1-based and in order. The first line is that of the attributes
    and of the docstring when the declaration has them."""
    out = []
    for i, line in enumerate(lines):
        m = DECL.match(line)
        u = None if m else UNNAMED.match(line)
        if not m and not u:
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
        out.append((start + 1, m.group(1) if m else "instance : " + u.group(1)))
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
    src = package / NS
    wrap = shlex.split(os.environ.get("LEAN_WRAP", ""))
    env = dict(os.environ)
    if not a.plan:
        env["LEAN_PATH"] = subprocess.run(["lake", "env", "printenv", "LEAN_PATH"], cwd=package,
                                          capture_output=True, text=True, check=True).stdout.strip()
    bad, rows = 0, []
    script_sha = hashlib.sha256(pathlib.Path(__file__).read_bytes()).hexdigest()
    work = pathlib.Path(tempfile.mkdtemp(prefix="mutants_e8_"))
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
            mline = text[: text.index(old)].count("\n") + 1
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
        r = subprocess.run(wrap + ["lean", str(f)], cwd=package, env=env, capture_output=True, text=True)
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
