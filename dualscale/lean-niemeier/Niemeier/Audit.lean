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
import Niemeier.Congruences
import Niemeier.RealZeros
import Niemeier.ComplexZero
import Niemeier.RootSystems
import Niemeier.RealZeroIntervals
import Niemeier.LevelTwoTrace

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

/-! ## `Niemeier/Congruences.lean` (19 names) -/

#print axioms DualScale.Niemeier.Congruences.e10Identity
#print axioms DualScale.Niemeier.Congruences.tauSeries_eq_sigma_seven
#print axioms DualScale.Niemeier.Congruences.tau_mod540
#print axioms DualScale.Niemeier.Congruences.tau_mod27
#print axioms DualScale.Niemeier.Congruences.neg_ctrl_1080
#print axioms DualScale.Niemeier.Congruences.neg_ctrl_81
#print axioms DualScale.Niemeier.Congruences.tauSeries_sub_theta_sigma_nine
#print axioms DualScale.Niemeier.Congruences.tau_mod175
#print axioms DualScale.Niemeier.Congruences.tau_mod25
#print axioms DualScale.Niemeier.Congruences.tau_mod1050
#print axioms DualScale.Niemeier.Congruences.neg_ctrl_2100
#print axioms DualScale.Niemeier.Congruences.theta_four_red7_x
#print axioms DualScale.Niemeier.Congruences.tau_mod49
#print axioms DualScale.Niemeier.Congruences.neg_ctrl_49
#print axioms DualScale.Niemeier.Congruences.neg_ctrl_343
#print axioms DualScale.Niemeier.Congruences.theta_red5_w
#print axioms DualScale.Niemeier.Congruences.tau_mod125
#print axioms DualScale.Niemeier.Congruences.neg_ctrl_625
#print axioms DualScale.Niemeier.Congruences.neg_ctrl_125_five

/-! ## `Niemeier/RealZeros.lean` (11 names) -/

#print axioms DualScale.Niemeier.analyticOnNhd_zExt
#print axioms DualScale.Niemeier.isPreconnected_domain
#print axioms DualScale.Niemeier.norm_LSeries_tau_sub_one_le_of_nine
#print axioms DualScale.Niemeier.LSeries_tau_ne_zero_of_nine
#print axioms DualScale.Niemeier.zExt_nine_pos
#print axioms DualScale.Niemeier.zExt_nine_neg
#print axioms DualScale.Niemeier.eventually_zExt_re_neg
#print axioms DualScale.Niemeier.zExt_real_zero
#print axioms DualScale.Niemeier.niemeier_real_zero
#print axioms DualScale.Niemeier.niemeier_any_continuation_real_zero
#print axioms DualScale.Niemeier.card_coxeter_ge_four

/-! ## `Niemeier/ComplexZero.lean` (14 names) -/

#print axioms DualScale.Niemeier.ComplexZero.norm_zH_le
#print axioms DualScale.Niemeier.ComplexZero.mem_zBallH
#print axioms DualScale.Niemeier.ComplexZero.zero_of_certH
#print axioms DualScale.Niemeier.ComplexZero.niemeier_zero_of_cert
#print axioms DualScale.Niemeier.ComplexZero.cert_disk_re
#print axioms DualScale.Niemeier.ComplexZero.certA1_ok
#print axioms DualScale.Niemeier.ComplexZero.certA1High_ok
#print axioms DualScale.Niemeier.ComplexZero.a1_zero
#print axioms DualScale.Niemeier.ComplexZero.a1_zero_high
#print axioms DualScale.Niemeier.ComplexZero.a1_disk_re
#print axioms DualScale.Niemeier.ComplexZero.a1_high_disk_re
#print axioms DualScale.Niemeier.ComplexZero.a1_zero_box
#print axioms DualScale.Niemeier.ComplexZero.a1_zero_high_box
#print axioms DualScale.Niemeier.ComplexZero.a1_zero_not_shared

/-! ## `Niemeier/RootSystems.lean` (10 names) -/

#print axioms DualScale.Niemeier.RootSystems.shape
#print axioms DualScale.Niemeier.RootSystems.arith
#print axioms DualScale.Niemeier.RootSystems.tbl_row
#print axioms DualScale.Niemeier.RootSystems.row_components
#print axioms DualScale.Niemeier.RootSystems.types_classification
#print axioms DualScale.Niemeier.RootSystems.components_classification
#print axioms DualScale.Niemeier.RootSystems.components_iff
#print axioms DualScale.Niemeier.RootSystems.existsUnique_row
#print axioms DualScale.Niemeier.RootSystems.ncard_root_systems
#print axioms DualScale.Niemeier.RootSystems.not_row_a23_a1

/-! ## `Niemeier/RealZeroIntervals.lean` (21 names) -/

#print axioms DualScale.Niemeier.riemannZeta_neg_one_eq
#print axioms DualScale.Niemeier.riemannZeta_neg_three_eq
#print axioms DualScale.Niemeier.riemannZeta_nat_re_bounds
#print axioms DualScale.Niemeier.norm_LSeries_tau_sub_two_terms_le
#print axioms DualScale.Niemeier.LSeries_tau_eleven_re
#print axioms DualScale.Niemeier.LSeries_tau_eight_re
#print axioms DualScale.Niemeier.zExt_ten_re
#print axioms DualScale.Niemeier.zExt_eleven_re
#print axioms DualScale.Niemeier.zExt_eight_re
#print axioms DualScale.Niemeier.zExt_ten_neg_iff
#print axioms DualScale.Niemeier.zExt_eleven_neg_iff
#print axioms DualScale.Niemeier.zExt_neg_of_le_three
#print axioms DualScale.Niemeier.zExt_zero_between
#print axioms DualScale.Niemeier.zExt_four_real_zero
#print axioms DualScale.Niemeier.zExt_five_real_zero
#print axioms DualScale.Niemeier.zExt_ge_six_real_zero
#print axioms DualScale.Niemeier.niemeier_real_zero_interval
#print axioms DualScale.Niemeier.niemeier_any_continuation_real_zero_interval
#print axioms DualScale.Niemeier.card_coxeter_eq_four
#print axioms DualScale.Niemeier.card_coxeter_eq_five
#print axioms DualScale.Niemeier.card_coxeter_ge_six

/-! ## `Niemeier/LevelTwoTrace.lean` (19 names) -/

#print axioms DualScale.Niemeier.LevelTwo.coeff_phi
#print axioms DualScale.Niemeier.LevelTwo.theta_V
#print axioms DualScale.Niemeier.LevelTwo.ode_A
#print axioms DualScale.Niemeier.LevelTwo.ode_B
#print axioms DualScale.Niemeier.LevelTwo.ode_C
#print axioms DualScale.Niemeier.LevelTwo.ode_unique
#print axioms DualScale.Niemeier.LevelTwo.relations
#print axioms DualScale.Niemeier.LevelTwo.level_two_relations
#print axioms DualScale.Niemeier.LevelTwo.vieta_cubic
#print axioms DualScale.Niemeier.LevelTwo.roots_vieta
#print axioms DualScale.Niemeier.LevelTwo.trace_identity
#print axioms DualScale.Niemeier.LevelTwo.trace_coeff
#print axioms DualScale.Niemeier.LevelTwo.h62_i
#print axioms DualScale.Niemeier.LevelTwo.h62_ii
#print axioms DualScale.Niemeier.LevelTwo.G_three
#print axioms DualScale.Niemeier.LevelTwo.G_four
#print axioms DualScale.Niemeier.LevelTwo.G_five
#print axioms DualScale.Niemeier.LevelTwo.G_six
#print axioms DualScale.Niemeier.LevelTwo.neg_ctrl_i
