/-
Axioms of every theorem and lemma of the six Lean files written for the open items O2, O5, O6 and O10 of
the principles (docs/elenchus/autoresearch/programme/PRINCIPLES.md):
SymmetricInvolution.lean, CatalanInvolution.lean, OddDetermination.lean, OddDeterminationChecks.lean, OddDescent.lean, A2Design.lean, GenocchiCoefficient.lean, PrinciplesOpenItems.lean.
196 names. Written by `dualscale/ci/open_items_audit.py`; do not edit by hand.

`DualScale.lean` does not import these files, nor this one. The workflow `lean-autoresearch` builds the
modules, elaborates this file and compares what Lean prints with `OPEN_ITEMS_AXIOMS.txt`.
-/
import DualScale.Elenchus.Autoresearch.SymmetricInvolution
import DualScale.Elenchus.Autoresearch.CatalanInvolution
import DualScale.Elenchus.Autoresearch.OddDetermination
import DualScale.Elenchus.Autoresearch.OddDeterminationChecks
import DualScale.Elenchus.Autoresearch.OddDescent
import DualScale.Elenchus.Autoresearch.A2Design
import DualScale.Elenchus.Autoresearch.GenocchiCoefficient
import DualScale.Elenchus.Autoresearch.PrinciplesOpenItems

-- SymmetricInvolution.lean: 32 names
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.substHom_apply
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.substHom_X
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.substHom_C
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.eq_zero_of_X_mul_eq_zero
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.eq_of_forall_X_pow_dvd_sub
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.subst_sub_subst_dvd
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.exists_limit
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.fixed_unique
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.fixed_exists
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.SymEq.symm
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.contracts_sym
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.SymEq.unique
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.SymEq.constantCoeff_eq_zero
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.SymEq.subst_self
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.SymEq.involution
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.exists_unique_symEq
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.law_of_involution
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.involution_of_law
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.law_iff_involution
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.unitOf_val
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.unitOf_inv
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.contracts_fix
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.exists_isFix
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.IsFix.unique
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.IsFix.mul_eq_one
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.IsFix.constantCoeff
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.IsFix.symEq
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.IsFix.involution
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.IsFix.law
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.family
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.family_unique
#print axioms DualScale.Elenchus.Autoresearch.SymmetricInvolution.family_const

-- CatalanInvolution.lean: 19 names
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.coeff_cat
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.cat_eq_map
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.cat_eq
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.hasSubst_X3
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.cat3_eq
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.coeff_cat3
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.isFix_cat3
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.catalan_relation
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.catalan_involution
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.Dcat_mul_cat3
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.catalan_law
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.catUnit_val
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.catUnit_law
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.coeff_Dcat
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.constantCoeff_Dcat
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.catalan_coeffs
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.catalan_tower
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.d6_mutant
#print axioms DualScale.Elenchus.Autoresearch.CatalanInvolution.d6_mutant_direct

-- OddDetermination.lean: 28 names
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.coeff_mul_of_X_pow_dvd
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.X_pow_succ_dvd
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.constantCoeff_subst_of_zero
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.subst_X_pow_mul_lead
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.inv_step
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.X_pow_dvd_inv_sub_of_odd
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.X_pow_dvd_sub_of_odd
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.eq_of_odd_coeffs
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.even_coeff_determined
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.perturb
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.param_injective
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.isFix_Wfam
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.Aseq_succ
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.coeff_Dfam_Aseq
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.exists_odd_coeffs
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.exists_law_with_odd_coeffs
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.map_law
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.coeff_mem_subring
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.Duniv_spec
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.even_coeff_eq_map
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.even_coeff_eq_aeval
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.even_coeff_eq_eval₂
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.two_mul_eq_zero_mvPolynomial
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.sub_map_mem_span
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.coeff_affine
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.exists_affine
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.E_mem_span
#print axioms DualScale.Elenchus.Autoresearch.OddDetermination.even_coeff_mem_span

-- OddDeterminationChecks.lean: 20 names
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.two_mul_eq_zero_series
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.E_low
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.map_eq_self
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.E_unique
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.E_truncate
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.map_mem_supported
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.E_mem_supported
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.E_coeff_pure_power
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.O2
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.mod_four_sq
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.mod_four_law
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.one_law
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.two_torsion_counterexample
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.coeff_two_mod_four
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.E_zero
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.E_zero_not_mem_span
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.E_two_not_mem_span_two
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.truncation_not_law
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.affine_of_odd_coeffs_zero
#print axioms DualScale.Elenchus.Autoresearch.OddDeterminationChecks.rogersRamanujan_even_coeffs

-- OddDescent.lean: 16 names
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.even_coords
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.IsValue.four_of_even
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.IsValue.four_mul
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.sq_mod_eight_of_odd
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.odd_count
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.all_even
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.terms_divisible
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.quarter
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.sum_sq_map_four
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.descent_odd_c
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.descent_odd_c_pow
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.small_values_two
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.count_small
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.not_four_31
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.four_496
#print axioms DualScale.Elenchus.Autoresearch.OddDescent.even_c_mutant

-- A2Design.lean: 30 names
#print axioms DualScale.Elenchus.Autoresearch.A2Design.dot3_root
#print axioms DualScale.Elenchus.Autoresearch.A2Design.plane_odd
#print axioms DualScale.Elenchus.Autoresearch.A2Design.plane_two
#print axioms DualScale.Elenchus.Autoresearch.A2Design.plane_four
#print axioms DualScale.Elenchus.Autoresearch.A2Design.dot_rootAt
#print axioms DualScale.Elenchus.Autoresearch.A2Design.moment_eq
#print axioms DualScale.Elenchus.Autoresearch.A2Design.moment_one
#print axioms DualScale.Elenchus.Autoresearch.A2Design.moment_three
#print axioms DualScale.Elenchus.Autoresearch.A2Design.moment_two
#print axioms DualScale.Elenchus.Autoresearch.A2Design.moment_four
#print axioms DualScale.Elenchus.Autoresearch.A2Design.moment_four_rank_one
#print axioms DualScale.Elenchus.Autoresearch.A2Design.w0_sum
#print axioms DualScale.Elenchus.Autoresearch.A2Design.w0_norm
#print axioms DualScale.Elenchus.Autoresearch.A2Design.inSpan_blockVec
#print axioms DualScale.Elenchus.Autoresearch.A2Design.sum_blockVec
#print axioms DualScale.Elenchus.Autoresearch.A2Design.dot_blockVec
#print axioms DualScale.Elenchus.Autoresearch.A2Design.sum_sq_blockVec
#print axioms DualScale.Elenchus.Autoresearch.A2Design.not_four_design
#print axioms DualScale.Elenchus.Autoresearch.A2Design.w1_sum
#print axioms DualScale.Elenchus.Autoresearch.A2Design.w1_norm
#print axioms DualScale.Elenchus.Autoresearch.A2Design.w2_sum
#print axioms DualScale.Elenchus.Autoresearch.A2Design.w2_norm
#print axioms DualScale.Elenchus.Autoresearch.A2Design.inSpan_twoBlocks
#print axioms DualScale.Elenchus.Autoresearch.A2Design.sum_twoBlocks
#print axioms DualScale.Elenchus.Autoresearch.A2Design.dot_twoBlocks
#print axioms DualScale.Elenchus.Autoresearch.A2Design.sum_sq_twoBlocks
#print axioms DualScale.Elenchus.Autoresearch.A2Design.moment_four_not_radial
#print axioms DualScale.Elenchus.Autoresearch.A2Design.moment_four_not_radial_real
#print axioms DualScale.Elenchus.Autoresearch.A2Design.not_four_design_real
#print axioms DualScale.Elenchus.Autoresearch.A2Design.not_four_design_int

-- GenocchiCoefficient.lean: 41 names
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchiSeries_eq
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchiSeries_mul
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_rec
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_odd
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_zero
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_one
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_values
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_star
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.W0_mul
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.coeff_W0_pow
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.hasSubst_phi0
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.coeff_T
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.coeff_T_mon
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.coeff_delta_add_two
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.term_eq
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.delta_star
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.eps_mul
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.eps_sq
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.π_ι
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.π_eps
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.snd_eps_mul
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.two_torsion
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.series_eps_mul
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.W0_mul_map
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.Ceps_sq
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.Dd_mul_Wd
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.map_pi_Wd
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.law_Dd
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.constantCoeff_Dd
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.coeff_Dd
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.evalA_X
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.coeff_evalA
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.E_coeff_linear
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_coeff
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_unique
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.fst_eps_mul
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.E_coeff_x0_pow
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.E_coeff_x0_pow_two_mul
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_coeff_two_check
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.genocchi_coeff_mutant
#print axioms DualScale.Elenchus.Autoresearch.GenocchiCoefficient.bernoulli_mutant

-- PrinciplesOpenItems.lean: 10 names
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O2
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O2_two_needed
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O2_odd_free
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O3
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O3_generating_function
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O5
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6_moment_four
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O10
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O10_d6_mutant
