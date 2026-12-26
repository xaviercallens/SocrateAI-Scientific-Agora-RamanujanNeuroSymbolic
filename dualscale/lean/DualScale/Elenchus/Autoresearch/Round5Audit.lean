/-
Axioms of every theorem and lemma of H61.lean, H65.lean, H76.lean (autoresearch round 5):
68 names. Written by `dualscale/ci/round5_audit.py`; do not edit by hand.

`DualScale.lean` does not import these files, nor this one. The workflow `lean-autoresearch` builds the
three modules, elaborates this file and compares what Lean prints with `ROUND5_AXIOMS.txt`.
-/
import DualScale.Elenchus.Autoresearch.H61
import DualScale.Elenchus.Autoresearch.H65
import DualScale.Elenchus.Autoresearch.H76

-- H61.lean: 8 names
#print axioms DualScale.Elenchus.Autoresearch.H61.e_symm
#print axioms DualScale.Elenchus.Autoresearch.H61.two_mul_choose_two
#print axioms DualScale.Elenchus.Autoresearch.H61.e_nonneg
#print axioms DualScale.Elenchus.Autoresearch.H61.c_symm
#print axioms DualScale.Elenchus.Autoresearch.H61.Gam_symm
#print axioms DualScale.Elenchus.Autoresearch.H61.G_symm
#print axioms DualScale.Elenchus.Autoresearch.H61.c_zero_neg_one
#print axioms DualScale.Elenchus.Autoresearch.H61.c_symm_ne_of_shift

-- H65.lean: 28 names
#print axioms DualScale.Elenchus.Autoresearch.H65.w_pow_eight
#print axioms DualScale.Elenchus.Autoresearch.H65.v_pow_eight
#print axioms DualScale.Elenchus.Autoresearch.H65.z_pow_eight
#print axioms DualScale.Elenchus.Autoresearch.H65.trace_identity
#print axioms DualScale.Elenchus.Autoresearch.H65.den_mul
#print axioms DualScale.Elenchus.Autoresearch.H65.s_ne_zero
#print axioms DualScale.Elenchus.Autoresearch.H65.sq_add_one_ne_zero
#print axioms DualScale.Elenchus.Autoresearch.H65.den_ne_zero
#print axioms DualScale.Elenchus.Autoresearch.H65.alpha_add_conj
#print axioms DualScale.Elenchus.Autoresearch.H65.alpha_identity
#print axioms DualScale.Elenchus.Autoresearch.H65.d_one_pow_eight
#print axioms DualScale.Elenchus.Autoresearch.H65.d_two_pow_eight
#print axioms DualScale.Elenchus.Autoresearch.H65.zt_pow_eight
#print axioms DualScale.Elenchus.Autoresearch.H65.g_pow_five
#print axioms DualScale.Elenchus.Autoresearch.H65.trace_identity_t
#print axioms DualScale.Elenchus.Autoresearch.H65.den_mul_t
#print axioms DualScale.Elenchus.Autoresearch.H65.sq_div_add_one_ne_zero
#print axioms DualScale.Elenchus.Autoresearch.H65.den_t_ne_zero
#print axioms DualScale.Elenchus.Autoresearch.H65.coeff_eq
#print axioms DualScale.Elenchus.Autoresearch.H65.beta_add_conj
#print axioms DualScale.Elenchus.Autoresearch.H65.beta_identity
#print axioms DualScale.Elenchus.Autoresearch.H65.cbrt_two_cube
#print axioms DualScale.Elenchus.Autoresearch.H65.cbrt_ten_cube
#print axioms DualScale.Elenchus.Autoresearch.H65.sqrt_five_sq
#print axioms DualScale.Elenchus.Autoresearch.H65.alpha_identity_real
#print axioms DualScale.Elenchus.Autoresearch.H65.beta_identity_real
#print axioms DualScale.Elenchus.Autoresearch.H65.mul_one_sub_lt
#print axioms DualScale.Elenchus.Autoresearch.H65.ink_reading_ne

-- H76.lean: 32 names
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_zero
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_one
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_three
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_four
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_seven
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_nine
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_thirteen
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_forty_three
#print axioms DualScale.Elenchus.Autoresearch.H76.isLoeschian_iff_nat
#print axioms DualScale.Elenchus.Autoresearch.H76.IsLoeschian.mod_three_ne_two
#print axioms DualScale.Elenchus.Autoresearch.H76.IsLoeschian.mod_four_ne_two
#print axioms DualScale.Elenchus.Autoresearch.H76.IsLoeschian.four_of_even
#print axioms DualScale.Elenchus.Autoresearch.H76.IsLoeschian.four_mul
#print axioms DualScale.Elenchus.Autoresearch.H76.sq_mod_eight_of_odd
#print axioms DualScale.Elenchus.Autoresearch.H76.IsSumOfLoeschSq.mono
#print axioms DualScale.Elenchus.Autoresearch.H76.sum_sq_mod_eight
#print axioms DualScale.Elenchus.Autoresearch.H76.all_even_of_mod_eight
#print axioms DualScale.Elenchus.Autoresearch.H76.quarter_list
#print axioms DualScale.Elenchus.Autoresearch.H76.IsSumOfLoeschSq.mul_sixteen
#print axioms DualScale.Elenchus.Autoresearch.H76.sixteen_mul_iff
#print axioms DualScale.Elenchus.Autoresearch.H76.pow_sixteen_mul_iff
#print axioms DualScale.Elenchus.Autoresearch.H76.not_seven_of_mod_sixteen
#print axioms DualScale.Elenchus.Autoresearch.H76.counts_of_small
#print axioms DualScale.Elenchus.Autoresearch.H76.not_eight_137
#print axioms DualScale.Elenchus.Autoresearch.H76.nine_137
#print axioms DualScale.Elenchus.Autoresearch.H76.not_seven_121
#print axioms DualScale.Elenchus.Autoresearch.H76.eight_121
#print axioms DualScale.Elenchus.Autoresearch.H76.eight_2192
#print axioms DualScale.Elenchus.Autoresearch.H76.family_mod_sixteen
#print axioms DualScale.Elenchus.Autoresearch.H76.family_121
#print axioms DualScale.Elenchus.Autoresearch.H76.family_137
#print axioms DualScale.Elenchus.Autoresearch.H76.two_mul_sq_eq_fourth_powers
