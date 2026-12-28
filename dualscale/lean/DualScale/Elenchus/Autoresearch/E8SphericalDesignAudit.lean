/-
Axioms of every theorem and lemma of the two Lean files written for the statement on E8 that the open item
O6b had left aside (docs/elenchus/autoresearch/open_item_o6b_e8/README.md):
SphericalDesignSeven.lean, E8SphericalDesign.lean.
125 names. Written by `dualscale/ci/e8_spherical_design_audit.py`; do not edit by hand.

`DualScale.lean` does not import these files, nor this one. What Lean prints for this file is compared
with `E8_SPHERICAL_DESIGN_AXIOMS.txt` by `dualscale/lean-niemeier/check_axioms.py`.
-/
import DualScale.Elenchus.Autoresearch.SphericalDesignSeven
import DualScale.Elenchus.Autoresearch.E8SphericalDesign

-- SphericalDesignSeven.lean: 9 names
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.inner_sq_mul_inner_sq_mul_inner_sq_mem_span
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.prodForm_six_mem_span
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_sum_const_mul
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_inner_pow_four_mul_inner_sq
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.sphereMean_inner_pow_six
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.IsSphericalDesign.sum_inner_pow_six
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_seven_of_symmetric
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.isSphericalDesign_seven_iff_of_symmetric
#print axioms DualScale.Elenchus.Autoresearch.SphericalDesign.IsSphericalDesign.seven_of_six_of_symmetric

-- E8SphericalDesign.lean: 116 names
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sgn_not
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sgn_sq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sgn_injective
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.odd_sgn
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.two_mul_sgn_ne_zero
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.vecA_apply_fst
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.vecA_apply_snd
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.vecA_apply_of_ne
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.even_single
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.even_vecA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.odd_vecB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.vecA_injective
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.vecB_injective
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.doubled_injective
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.card_pairs
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.card_rootsDoubled
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sqrt_two_pos
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.scale_ne_zero
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.toSpace_injective
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.card_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.inner_toSpace
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_sq_vecA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_sq_vecB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.scale_sq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.scale_pow_four
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.scale_pow_six
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.toSpace_apply
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.norm_sq_eq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.norm_toSpace_sq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.norm_toSpace_of_sum_sq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_sq_of_mem_rootsDoubled
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.norm_of_mem_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.unitRoots_nonempty
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.toSpace_neg
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.neg_vecA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.neg_vecB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.neg_mem_rootsDoubled
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.neg_mem_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.moment_eq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_unitRoots_pow
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.dot_vecA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_indexA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.momentA_eq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.momentA_two
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.momentA_four
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.momentA_six
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.dot_vecB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.halfSum_zero
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.halfSum_one
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.halfSum_two
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.halfSum_three
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.halfSum_four
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.halfSum_five
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.halfSum_six
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_sum_add_pow
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.momentB_eq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.momentB_two
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.momentB_four
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.momentB_six
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.moment_two
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.moment_four
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.moment_six
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_unitRoots_sq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_unitRoots_pow_four
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_unitRoots_pow_six
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.finrank_space
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.isSphericalDesign_seven_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.scale_pow_eight
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.norm_sq_witnessA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.norm_sq_witnessB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.norm_witnessA_eq_norm_witnessB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.moment_eight_witnessA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.moment_eight_witnessB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_unitRoots_pow_eight_witnessA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_unitRoots_pow_eight_witnessB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.not_isSphericalDesign_eight_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.unitRoots_seven_not_eight
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.isSphericalDesign_unitRoots_iff
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.span_unitRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.halfVec_apply
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.norm_halfVec_sq
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.toSpace_eq_smul_halfVec
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_vecA
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.four_dvd_two_mul_sgn
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sum_vecB
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.four_dvd_sum_signs
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.inE8_of_mem_rootsDoubled
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sgn_decide_of_sq_eq_one
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.one_le_sq_of_odd
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sq_eq_one_of_odd
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sgn_xor_mul
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.sgn_last_of_four_dvd
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.funext_fin_eight
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.mem_rootsDoubled_of_odd
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.mem_rootsDoubled_of_support
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.mem_rootsDoubled_of_even
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.mem_rootsDoubled_iff
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.inE8_zero
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.InE8.neg
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.InE8.add
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.mem_latticeE8
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.even_sq_sub_self
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.eight_le_sum_sq_of_inE8
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.mem_rootsDoubled_iff_minimal
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.mem_unitRoots_iff
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.control_parity
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.control_norm
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.eight_dvd_sum_sq_of_inE8
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.four_dvd_sum_mul_of_inE8
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.simpleRoots_mem
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.gram_simpleRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.det_gram_simpleRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.exists_coeff_of_inE8
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.latticeE8_eq_closure_simpleRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.linearIndependent_simpleRoots
#print axioms DualScale.Elenchus.Autoresearch.E8SphericalDesign.latticeE8_eq_closure_rootsDoubled
