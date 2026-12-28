/-
Axioms of every theorem and lemma of the two files written for the thread from the tau function to the
designs of the Niemeier lattices (docs/elenchus/autoresearch/thread_tau_designs/README.md):
Niemeier/RootDesign.lean, Niemeier/RootDesignSpherical.lean.
59 names. Written by `dualscale/ci/root_design_audit.py`; do not edit by hand.

`Niemeier/Audit.lean` does not import these files, nor this one. What Lean prints for this file is compared
with `ROOT_DESIGN_AXIOMS.txt` by `check_axioms.py`.
-/
import Niemeier.RootDesign
import Niemeier.RootDesignSpherical

-- RootDesign.lean: 36 names
#print axioms DualScale.Niemeier.RootDesign.rootReflection_rootReflection
#print axioms DualScale.Niemeier.RootDesign.form_rootReflection
#print axioms DualScale.Niemeier.RootDesign.sum_rootReflection
#print axioms DualScale.Niemeier.RootDesign.rootForm_apply
#print axioms DualScale.Niemeier.RootDesign.rootForm_symm
#print axioms DualScale.Niemeier.RootDesign.rootForm_rootReflection
#print axioms DualScale.Niemeier.RootDesign.rootForm_of_orth
#print axioms DualScale.Niemeier.RootDesign.rootForm_of_neg_one
#print axioms DualScale.Niemeier.RootDesign.card_mul_rootForm
#print axioms DualScale.Niemeier.RootDesign.diagramConnected_A
#print axioms DualScale.Niemeier.RootDesign.diagramConnected_D
#print axioms DualScale.Niemeier.RootDesign.diagramConnected_E
#print axioms DualScale.Niemeier.RootDesign.mem_rootSet
#print axioms DualScale.Niemeier.RootDesign.rootSet_finite
#print axioms DualScale.Niemeier.RootDesign.ncard_rootSet
#print axioms DualScale.Niemeier.RootDesign.rootSum_eq_sum
#print axioms DualScale.Niemeier.RootDesign.rootReflection_mem_rootSet
#print axioms DualScale.Niemeier.RootDesign.card_mul_rootSum
#print axioms DualScale.Niemeier.RootDesign.diagramConnected_cartanMatrix
#print axioms DualScale.Niemeier.RootDesign.rank_mul_rootSum_rootLattice
#print axioms DualScale.Niemeier.RootDesign.rootSet_pi
#print axioms DualScale.Niemeier.RootDesign.rootSum_pi
#print axioms DualScale.Niemeier.RootDesign.rootSum_zero
#print axioms DualScale.Niemeier.RootDesign.isPosDef_component
#print axioms DualScale.Niemeier.RootDesign.rootSum_component
#print axioms DualScale.Niemeier.RootDesign.rootSum_sumRootLattice
#print axioms DualScale.Niemeier.RootDesign.rootSum_sumRootLattice_of_coxeter
#print axioms DualScale.Niemeier.RootDesign.two_mul_numRoots_of_rootSum
#print axioms DualScale.Niemeier.RootDesign.exists_numRoots_eq
#print axioms DualScale.Niemeier.RootDesign.rootSum_sumRootLattice_iff
#print axioms DualScale.Niemeier.RootDesign.rootSum_sumRootLattice_iff_row
#print axioms DualScale.Niemeier.RootDesign.rootSum_rootLattice
#print axioms DualScale.Niemeier.RootDesign.rootSet_lattice
#print axioms DualScale.Niemeier.RootDesign.rootSum_lattice
#print axioms DualScale.Niemeier.RootDesign.twelve_mul_rootSum_lattice
#print axioms DualScale.Niemeier.RootDesign.tau_mul_rootSum_lattice

-- RootDesignSpherical.lean: 23 names
#print axioms DualScale.Niemeier.RootDesign.int_sq_le_pow_four
#print axioms DualScale.Niemeier.RootDesign.mem_unitRoots
#print axioms DualScale.Niemeier.RootDesign.inner_realisation
#print axioms DualScale.Niemeier.RootDesign.norm_sq_of_root
#print axioms DualScale.Niemeier.RootDesign.sqrt_two_inv_sq
#print axioms DualScale.Niemeier.RootDesign.norm_of_mem_unitRoots
#print axioms DualScale.Niemeier.RootDesign.neg_mem_unitRoots
#print axioms DualScale.Niemeier.RootDesign.injective_of_isPosDef
#print axioms DualScale.Niemeier.RootDesign.injective_unit
#print axioms DualScale.Niemeier.RootDesign.card_unitRoots
#print axioms DualScale.Niemeier.RootDesign.sum_inner_mul_inner_roots
#print axioms DualScale.Niemeier.RootDesign.sum_unitRoots_inner_sq
#print axioms DualScale.Niemeier.RootDesign.isSphericalDesign_three_unitRoots
#print axioms DualScale.Niemeier.RootDesign.not_isSphericalDesign_four_unitRoots
#print axioms DualScale.Niemeier.RootDesign.not_isSphericalDesign_four_unitRoots_of_finrank
#print axioms DualScale.Niemeier.RootDesign.niemeier_roots_nonempty
#print axioms DualScale.Niemeier.RootDesign.niemeier_isSphericalDesign_three
#print axioms DualScale.Niemeier.RootDesign.niemeier_not_isSphericalDesign_four
#print axioms DualScale.Niemeier.RootDesign.niemeier_strength_le_three
#print axioms DualScale.Niemeier.RootDesign.niemeier_isSphericalDesign_iff
#print axioms DualScale.Niemeier.RootDesign.tau_to_root_design
#print axioms DualScale.Niemeier.RootDesign.niemeier_exists_realisation
#print axioms DualScale.Niemeier.RootDesign.niemeier_exists_design
