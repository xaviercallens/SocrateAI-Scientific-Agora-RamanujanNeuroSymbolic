/-
One place for the axiom check: every theorem that the other files print, by full name.
-/
import Niemeier.Bridge
import Niemeier.Rootful
import Niemeier.Frustrated
import Niemeier.Ramanujan
import Niemeier.Shells
import Niemeier.Hecke
import Niemeier.Zeros
import Niemeier.Complete

/-!
# Axiom audit of the package

`build_local.py Niemeier.Audit` (or `lake build Niemeier.Audit`) prints one line per name.
`AXIOMS.txt` is that output. Expected on every line: `propext`, `Classical.choice`,
`Quot.sound`, and nothing else.
-/

/-! ## `Niemeier/Bridge.lean` (10 names) -/

#print axioms DualScale.Niemeier.representationNumber_two_mul
#print axioms DualScale.Niemeier.representationNumber_sub_dvd
#print axioms DualScale.Niemeier.int_representationNumber
#print axioms DualScale.Niemeier.int_sub_dvd
#print axioms DualScale.Niemeier.int_mod_five
#print axioms DualScale.Niemeier.int_mod_seven
#print axioms DualScale.Niemeier.isNiemeierTheta
#print axioms DualScale.Niemeier.leech_isNiemeierTheta
#print axioms DualScale.Niemeier.leech_dvd
#print axioms DualScale.Niemeier.leech_four

/-! ## `Niemeier/Rootful.lean` (9 names) -/

#print axioms DualScale.Niemeier.niemeier_isNiemeierTheta
#print axioms DualScale.Niemeier.niemeier_four
#print axioms DualScale.Niemeier.niemeier_sub_dvd
#print axioms DualScale.Niemeier.niemeier_mod_five
#print axioms DualScale.Niemeier.niemeier_mod_seven
#print axioms DualScale.Niemeier.e8Cubed_four
#print axioms DualScale.Niemeier.niemeier_eq_leech_add
#print axioms DualScale.Niemeier.niemeier_representationNumber
#print axioms DualScale.Niemeier.niemeier_four_lt_leech

/-! ## `Niemeier/Frustrated.lean` (8 names) -/

#print axioms DualScale.Niemeier.niemeier_coeff
#print axioms DualScale.Niemeier.niemeier_LSeries
#print axioms DualScale.Niemeier.niemeier_pos
#print axioms DualScale.Niemeier.frustrated_tau
#print axioms DualScale.Niemeier.abs_tau_le
#print axioms DualScale.Niemeier.leechCoeff_eq_coeff
#print axioms DualScale.Niemeier.int_representationNumber_pos
#print axioms DualScale.Niemeier.leech_pos

/-! ## `Niemeier/Ramanujan.lean` (12 names) -/

#print axioms DualScale.Niemeier.Ramanujan.ramanujan_E2
#print axioms DualScale.Niemeier.Ramanujan.ramanujan_E4
#print axioms DualScale.Niemeier.Ramanujan.ramanujan_E6
#print axioms DualScale.Niemeier.Ramanujan.tauSeries_eq
#print axioms DualScale.Niemeier.Ramanujan.tauSeries_five_terms
#print axioms DualScale.Niemeier.Ramanujan.tau_mod36
#print axioms DualScale.Niemeier.Ramanujan.tau_mod9_full
#print axioms DualScale.Niemeier.Ramanujan.tau_mod4_full
#print axioms DualScale.Niemeier.Ramanujan.tau_mod3_full
#print axioms DualScale.Niemeier.Ramanujan.neg_ctrl_72
#print axioms DualScale.Niemeier.Ramanujan.sigma_one_convolution
#print axioms DualScale.Niemeier.Ramanujan.sigma_one_three_convolution

/-! ## `Niemeier/Shells.lean` (15 names) -/

#print axioms DualScale.Niemeier.tau_three
#print axioms DualScale.Niemeier.leech_six
#print axioms DualScale.Niemeier.leech_dvd_iff
#print axioms DualScale.Niemeier.niemeier_dvd_iff
#print axioms DualScale.Niemeier.niemeier_dvd24
#print axioms DualScale.Niemeier.niemeier_parity
#print axioms DualScale.Niemeier.int_mod_thirtysix
#print axioms DualScale.Niemeier.niemeier_sub_leech_mod
#print axioms DualScale.Niemeier.thetaZ_eq_iff
#print axioms DualScale.Niemeier.e8Cubed_d16e8
#print axioms DualScale.Niemeier.card_coxeterNumber
#print axioms DualScale.Niemeier.neg_ctrl_card_coxeterNumber
#print axioms DualScale.Niemeier.niemeier_isometry_iff
#print axioms DualScale.Niemeier.niemeier_card
#print axioms DualScale.Niemeier.niemeier_row

/-! ## `Niemeier/Hecke.lean` (6 names) -/

#print axioms DualScale.Niemeier.tau_mul_coprime
#print axioms DualScale.Niemeier.tau_prime_pow
#print axioms DualScale.Niemeier.tau_prime_sq
#print axioms DualScale.Niemeier.tau_four
#print axioms DualScale.Niemeier.niemeier_mul
#print axioms DualScale.Niemeier.leech_mul

/-! ## `Niemeier/Zeros.lean` (7 names) -/

#print axioms DualScale.Niemeier.norm_LSeries_tau_sub_one_le
#print axioms DualScale.Niemeier.LSeries_tau_ne_zero
#print axioms DualScale.Niemeier.niemeier_LSeries_eq_leech_add
#print axioms DualScale.Niemeier.niemeier_zero_iff
#print axioms DualScale.Niemeier.niemeier_no_common_zero
#print axioms DualScale.Niemeier.niemeier_ne_zero_of_leech_zero
#print axioms DualScale.Niemeier.leech_zero_not_shared

/-! ## `Niemeier/Complete.lean` (8 names) -/

#print axioms DualScale.Niemeier.not_atMost_twentyThree
#print axioms DualScale.Niemeier.complete_of_atMost
#print axioms DualScale.Niemeier.thetaZ_congr
#print axioms DualScale.Niemeier.thetaZ_of_atMost
#print axioms DualScale.Niemeier.leech_of_no_roots
#print axioms DualScale.Niemeier.roots_le_of_atMost
#print axioms DualScale.Niemeier.represents_of_atMost
#print axioms DualScale.Niemeier.roots_d24
