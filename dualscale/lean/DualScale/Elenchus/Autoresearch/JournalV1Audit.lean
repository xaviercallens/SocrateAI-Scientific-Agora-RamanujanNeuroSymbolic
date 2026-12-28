/-
Axioms of every theorem and lemma of the two Lean files added for version 1 of the research journal
(open item O3, and the index of the open items O2, O3, O5, O6, O6b, O10):
GenocchiCoefficient.lean, PrinciplesOpenItems.lean.
56 names. Written by `dualscale/ci/journal_v1_audit.py`; do not edit by hand.

`DualScale.lean` does not import these files, nor this one. The workflow `lean-autoresearch` builds the
modules, elaborates this file and compares what Lean prints with `JOURNAL_V1_AXIOMS.txt`.
-/
import DualScale.Elenchus.Autoresearch.GenocchiCoefficient
import DualScale.Elenchus.Autoresearch.PrinciplesOpenItems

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

-- PrinciplesOpenItems.lean: 15 names
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O2
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O2_two_needed
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O2_odd_free
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O3
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O3_generating_function
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O5
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6_moment_four
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6b
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6b_four_iff
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6b_classification
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6b_E8
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle4_O6b_E8_iff
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O10
#print axioms DualScale.Elenchus.Autoresearch.PrinciplesOpenItems.principle3_O10_d6_mutant
