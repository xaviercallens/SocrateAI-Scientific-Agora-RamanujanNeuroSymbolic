/-
Axioms of every theorem and lemma of the Lean files that this package gained after autoresearch round 5
(rounds 6 to 8 and the index of the principles):
H61Full.lean, H61Coefficients.lean, ThreeTierChecks.lean, ThreeTierChecks2.lean, IntuitionChecks.lean, H88Checks.lean, Principles.lean.
175 names. Written by `dualscale/ci/round8_audit.py`; do not edit by hand.

`DualScale.lean` does not import these files, nor this one. The workflow `lean-autoresearch` builds the
modules, elaborates this file and compares what Lean prints with `ROUND8_AXIOMS.txt`.
-/
import DualScale.Elenchus.Autoresearch.H61Full
import DualScale.Elenchus.Autoresearch.H61Coefficients
import DualScale.Elenchus.Autoresearch.ThreeTierChecks
import DualScale.Elenchus.Autoresearch.ThreeTierChecks2
import DualScale.Elenchus.Autoresearch.IntuitionChecks
import DualScale.Elenchus.Autoresearch.H88Checks
import DualScale.Elenchus.Autoresearch.Principles

-- H61Full.lean: 62 names
#print axioms DualScale.Elenchus.Autoresearch.H61Full.isRoot_iff_tendsTo_zero
#print axioms DualScale.Elenchus.Autoresearch.H61Full.tendsTo_symm
#print axioms DualScale.Elenchus.Autoresearch.H61Full.isRoot_symm
#print axioms DualScale.Elenchus.Autoresearch.H61Full.tendsTo_unique
#print axioms DualScale.Elenchus.Autoresearch.H61Full.e_ge_of_lt
#print axioms DualScale.Elenchus.Autoresearch.H61Full.e_ge_of_outside
#print axioms DualScale.Elenchus.Autoresearch.H61Full.c_window_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.Gam_cauchy
#print axioms DualScale.Elenchus.Autoresearch.H61Full.G_cauchy
#print axioms DualScale.Elenchus.Autoresearch.H61Full.G_one_zero
#print axioms DualScale.Elenchus.Autoresearch.H61Full.isRoot_one_zero
#print axioms DualScale.Elenchus.Autoresearch.H61Full.zpow_sub_zpow_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.e_zero_pos
#print axioms DualScale.Elenchus.Autoresearch.H61Full.c_sub_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.c_zero_sub_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.Gam_sub_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.root_unique
#print axioms DualScale.Elenchus.Autoresearch.H61Full.map_c
#print axioms DualScale.Elenchus.Autoresearch.H61Full.map_Gam
#print axioms DualScale.Elenchus.Autoresearch.H61Full.map_G
#print axioms DualScale.Elenchus.Autoresearch.H61Full.involution_of_endo
#print axioms DualScale.Elenchus.Autoresearch.H61Full.neg_unit_add_one_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.Gam_sub_mem_span
#print axioms DualScale.Elenchus.Autoresearch.H61Full.G_sub_mem_of_sub_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.G_sub_sub_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.G_one_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.map_Iad_le
#print axioms DualScale.Elenchus.Autoresearch.H61Full.isRoot_map
#print axioms DualScale.Elenchus.Autoresearch.H61Full.map_unit_sub_one_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.coeff_coeff_of_mem_pow
#print axioms DualScale.Elenchus.Autoresearch.H61Full.eq_zero_of_forall_mem_pow
#print axioms DualScale.Elenchus.Autoresearch.H61Full.isUnit_one_add_of_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.mem_Iad_of_constantCoeff
#print axioms DualScale.Elenchus.Autoresearch.H61Full.mem_pow_of_coeff_coeff
#print axioms DualScale.Elenchus.Autoresearch.H61Full.G_sub_Gsum_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.tendsTo_Gsum
#print axioms DualScale.Elenchus.Autoresearch.H61Full.Gsum_symm
#print axioms DualScale.Elenchus.Autoresearch.H61Full.isRoot_iff_Gsum_eq_zero
#print axioms DualScale.Elenchus.Autoresearch.H61Full.Gsum_one_zero
#print axioms DualScale.Elenchus.Autoresearch.H61Full.root_unique_powerSeries
#print axioms DualScale.Elenchus.Autoresearch.H61Full.substEndo_apply
#print axioms DualScale.Elenchus.Autoresearch.H61Full.substEndo_C
#print axioms DualScale.Elenchus.Autoresearch.H61Full.substEndo_X
#print axioms DualScale.Elenchus.Autoresearch.H61Full.involution_powerSeries
#print axioms DualScale.Elenchus.Autoresearch.H61Full.qpoch_mul_qpochInv
#print axioms DualScale.Elenchus.Autoresearch.H61Full.qpochInv_zero
#print axioms DualScale.Elenchus.Autoresearch.H61Full.root_unique_Gsum
#print axioms DualScale.Elenchus.Autoresearch.H61Full.involution_Gsum
#print axioms DualScale.Elenchus.Autoresearch.H61Full.involution_rogersRamanujan
#print axioms DualScale.Elenchus.Autoresearch.H61Full.root_unique_rogersRamanujan
#print axioms DualScale.Elenchus.Autoresearch.H61Full.p_zero
#print axioms DualScale.Elenchus.Autoresearch.H61Full.toUnit_val
#print axioms DualScale.Elenchus.Autoresearch.H61Full.toUnit_one
#print axioms DualScale.Elenchus.Autoresearch.H61Full.rootSeq_spec
#print axioms DualScale.Elenchus.Autoresearch.H61Full.rootSeq_cauchy
#print axioms DualScale.Elenchus.Autoresearch.H61Full.rootLim_sub_mem
#print axioms DualScale.Elenchus.Autoresearch.H61Full.exists_root
#print axioms DualScale.Elenchus.Autoresearch.H61Full.constEndo_apply
#print axioms DualScale.Elenchus.Autoresearch.H61Full.constantCoeff_root
#print axioms DualScale.Elenchus.Autoresearch.H61Full.existsUnique_root
#print axioms DualScale.Elenchus.Autoresearch.H61Full.H61_full
#print axioms DualScale.Elenchus.Autoresearch.H61Full.H61_rogersRamanujan

-- H61Coefficients.lean: 36 names
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cleared4
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cleared6
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cleared8
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.coeff_shift
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.shift_spec
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.coeff_shift_iterate
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.decomp
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm0
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm1
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm2
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm3
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm4
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm5
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm6
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm7
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cm8
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.coeff_X_pow_C_mul
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.coeff_X_pow_mul_lt
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.rel4
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.rel6
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.rel8
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.map_lowPartAt
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.subst_decomp
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.law_involution
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.eq_zero_of_X_mul_eq_zero
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.involution_law
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.affine_branch
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cleared_of_law4
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cleared_of_law6
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.cleared_of_law8
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.coeff_two_four
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.coeff_six
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.coeff_eight
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.coeff_tower
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.two_mul_eq_zero_int
#print axioms DualScale.Elenchus.Autoresearch.H61Coefficients.rogersRamanujan_coeff_tower

-- ThreeTierChecks.lean: 18 names
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.f_sum_zero
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.f_prod
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.X_e1
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.X_e2
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.X_e3
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.cubic_XInf
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.cubic_XZero
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.cubic_XOne
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.G_zero
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.G_one
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.G_two
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.G_rec
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.four_dvd_of_even
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.sq_mod_sixteen
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.norm_sq_mod_sixteen
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.eight_of_seven_add_one
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.eight_suffice_of_seven_eventually
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks.eq_of_weights_saturated

-- ThreeTierChecks2.lean: 7 names
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks2.cusp_coefficient_pos_iff
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks2.cusp_coefficient_neg
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks2.threshold_between
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks2.even_c_value
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks2.even_c_control
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks2.seventy_nine
#print axioms DualScale.Elenchus.Autoresearch.ThreeTierChecks2.small_norms

-- IntuitionChecks.lean: 15 names
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cos_two_pi_div_five
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.sin_pi_div_five_sq
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.sin_two_pi_div_five_sq
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.sin_two_pi_div_five_nonneg
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.lee_yang_constant
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.leeYangS_mul_self
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicM_mul_self
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicM_preserves_one_two
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicMThird_mul_self
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicMThird_not_preserves_one_two
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.cubicMThird_preserves_one_eighteen
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.two_cpow_period
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.two_cpow_three_sub_sK
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.two_cpow_one_sub_sK
#print axioms DualScale.Elenchus.Autoresearch.IntuitionChecks.elementary_factors_at_sK

-- H88Checks.lean: 7 names
#print axioms DualScale.Elenchus.Autoresearch.H88Checks.cosh_fifteen
#print axioms DualScale.Elenchus.Autoresearch.H88Checks.genFun_eq
#print axioms DualScale.Elenchus.Autoresearch.H88Checks.denominator_ge_one
#print axioms DualScale.Elenchus.Autoresearch.H88Checks.g_recurrence
#print axioms DualScale.Elenchus.Autoresearch.H88Checks.g_recurrence_control
#print axioms DualScale.Elenchus.Autoresearch.H88Checks.c_values
#print axioms DualScale.Elenchus.Autoresearch.H88Checks.c_three_control

-- Principles.lean: 30 names
#print axioms DualScale.Elenchus.Autoresearch.Principles.e2_of_products
#print axioms DualScale.Elenchus.Autoresearch.Principles.newton_of_e2_zero
#print axioms DualScale.Elenchus.Autoresearch.Principles.level_two_e2_from_trace
#print axioms DualScale.Elenchus.Autoresearch.Principles.level_two_trace_zero
#print axioms DualScale.Elenchus.Autoresearch.Principles.level_two_recurrence
#print axioms DualScale.Elenchus.Autoresearch.Principles.cubic_matrix
#print axioms DualScale.Elenchus.Autoresearch.Principles.cubic_matrix_third_mutant
#print axioms DualScale.Elenchus.Autoresearch.Principles.lee_yang_involution
#print axioms DualScale.Elenchus.Autoresearch.Principles.mordell_main_term_row
#print axioms DualScale.Elenchus.Autoresearch.Principles.threshold
#print axioms DualScale.Elenchus.Autoresearch.Principles.threshold_three_mutant
#print axioms DualScale.Elenchus.Autoresearch.Principles.threshold_five_mutant
#print axioms DualScale.Elenchus.Autoresearch.Principles.saturation
#print axioms DualScale.Elenchus.Autoresearch.Principles.saturation_without_positivity_mutant
#print axioms DualScale.Elenchus.Autoresearch.Principles.law_iff_involution
#print axioms DualScale.Elenchus.Autoresearch.Principles.affine
#print axioms DualScale.Elenchus.Autoresearch.Principles.involution_linearised
#print axioms DualScale.Elenchus.Autoresearch.Principles.law_linearised
#print axioms DualScale.Elenchus.Autoresearch.Principles.anomaly_ideal
#print axioms DualScale.Elenchus.Autoresearch.Principles.inert_residues
#print axioms DualScale.Elenchus.Autoresearch.Principles.even_c_mutant
#print axioms DualScale.Elenchus.Autoresearch.Principles.descent
#print axioms DualScale.Elenchus.Autoresearch.Principles.descent_eight_mutant
#print axioms DualScale.Elenchus.Autoresearch.Principles.scar_137
#print axioms DualScale.Elenchus.Autoresearch.Principles.le_sum_of_nonneg
#print axioms DualScale.Elenchus.Autoresearch.Principles.count_ones_sixteens
#print axioms DualScale.Elenchus.Autoresearch.Principles.seventy_nine_lower
#print axioms DualScale.Elenchus.Autoresearch.Principles.seventy_nine_upper
#print axioms DualScale.Elenchus.Autoresearch.Principles.seventy_nine_exactly
#print axioms DualScale.Elenchus.Autoresearch.Principles.reduction
