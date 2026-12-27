/-
Axioms of every theorem and lemma of the two Lean files written for the open item O6b of the principles
(docs/elenchus/autoresearch/programme/PRINCIPLES.md):
SphericalDesign.lean, A2SphericalDesign.lean.
105 names. Written by `dualscale/ci/spherical_design_audit.py`; do not edit by hand.

`DualScale.lean` does not import these files, nor this one. What Lean prints for this file is compared
with `SPHERICAL_DESIGN_AXIOMS.txt` by `dualscale/lean-niemeier/check_axioms.py`.
-/
import DualScale.Elenchus.Autoresearch.SphericalDesign
import DualScale.Elenchus.Autoresearch.A2SphericalDesign

-- SphericalDesign.lean: 63 names
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_nil
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_cons
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_append
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_replicate
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_nil_eq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_one_eq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_two_eq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_three_eq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.continuous_prodForm
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_neg
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_four_mem_span
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_mem_polyFun
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.polyFun_mono
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.one_mem_polyFun
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.inner_pow_mem_polyFun
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.mul_mem_polyFun
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prod_mem_polyFun
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.continuous_of_mem_polyFun
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.exists_mvPolynomial_prodForm
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.mem_polyFun_iff_mvPolynomial
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.nontrivial_of_unit
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sum_eq_zero_of_symmetric
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.card_eq_of_second_moment
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sum_inner_mul_inner_of_second_moment
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sum_inner_triple_of_third_moment
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMeasure_eq_addHaar
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.coe_sphereEquiv
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMeasure_measurePreserving
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_eq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_comp
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_congr
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.integrable_sphere
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_add
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_sub
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_const_mul
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_neg
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_zero
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_one
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_sum
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_odd
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_radial
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_inner_sq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_inner_mul_inner
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_inner_pow_unit
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_inner_sq_mul_inner_sq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_inner_pow_four
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.mean_eq_of_mem_span
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_iff
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_iff_mvPolynomial
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_euclideanSpace_iff
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.IsSphericalDesign.mono
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_zero
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.IsSphericalDesign.sum_pow_eq_of_norm_eq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.IsSphericalDesign.sum_pow_odd
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.IsSphericalDesign.sum_inner_sq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.IsSphericalDesign.sum_inner_pow_four
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.not_isSphericalDesign_one_singleton
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_three_of_moments
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_three_iff
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_three_iff_of_symmetric
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_five_of_symmetric
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_five_iff_of_symmetric
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.IsSphericalDesign.five_of_four_of_symmetric

-- A2SphericalDesign.lean: 42 names
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.coords_ofCoords
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.ofCoords_injective
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.inner_eq_dot
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.mem_rootSpace
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.root_sum
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.root_norm
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.root_injective
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.inSpan_rootAt
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.rootAt_same
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.dot_rootAt_self
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.rootAt_injective
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.coe_unitRoot
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.sqrt_two_pos
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.inner_unitRoot
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.norm_unitRoot
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.unitRoot_injective
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.card_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.norm_of_mem_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.unitRoots_nonempty
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.sum_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.root_opp
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.ofCoords_neg
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.unitRoot_opp
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.neg_mem_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.sum_unitRoots_pow
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.norm_sq_eq_dot
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.sum_unitRoots_sq
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.finrank_rootSpace
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.span_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.isSphericalDesign_three_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.moment_eq_of_isSphericalDesign
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.not_isSphericalDesign_four_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.unitRoots_three_not_four
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.isSphericalDesign_unitRoots_iff
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.sum_unitRoots_pow_four_one
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.isSphericalDesign_five_hexagon
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.isSphericalDesign_four_unitRoots_iff
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.isSphericalDesign_three_unitRoots_iff
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.moment_six_not_radial
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.not_isSphericalDesign_six_hexagon
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.isSphericalDesign_hexagon_iff
#print axioms DualScale.Elenchus.Autoresearch.A2SphericalDesign.isSphericalDesign_unitRoots_classification
