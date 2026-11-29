import Mathlib

/-!
# Hardy and Ramanujan: two small theorems in homage

* The taxicab number. Hardy remarked that his taxi's number, 1729, seemed dull.
  Ramanujan replied that it is the smallest number expressible as a sum of two
  positive cubes in two different ways. Both halves of that reply are proved.
* The Hardy-Weinberg law (Hardy, 1908): under random mating, allele and
  genotype frequencies are stationary after one generation. Hardy, who prized
  "useless" mathematics, considered this remark trivial; it founded population
  genetics.

Mathlib only, no hypotheses beyond those stated, no axioms, no `sorry`.
-/

namespace DualScale.Elenchus.HardyRamanujan

/-- 1729 = 1^3 + 12^3 = 9^3 + 10^3. -/
theorem taxicab_1729 : (1729 : ℕ) = 1 ^ 3 + 12 ^ 3 ∧ (1729 : ℕ) = 9 ^ 3 + 10 ^ 3 := by
  constructor <;> norm_num

set_option maxRecDepth 1000000 in
/-- Finite check: below 12, sums of two positive cubes a ≤ b are pairwise distinct. -/
lemma taxicab_small : ∀ a b c d : Fin 12,
    0 < a.val → a.val ≤ b.val → 0 < c.val → c.val ≤ d.val →
    a.val ^ 3 + b.val ^ 3 = c.val ^ 3 + d.val ^ 3 → a = c ∧ b = d := by
  decide

/-- No number below 1729 is a sum of two positive cubes in two different ways. -/
theorem taxicab_minimal (a b c d : ℕ) (ha : 0 < a) (hab : a ≤ b) (hc : 0 < c) (hcd : c ≤ d)
    (h : a ^ 3 + b ^ 3 = c ^ 3 + d ^ 3) (hlt : a ^ 3 + b ^ 3 < 1729) : a = c ∧ b = d := by
  have hb : b < 12 := by
    by_contra hb
    have : 12 ^ 3 ≤ b ^ 3 := Nat.pow_le_pow_left (by omega) 3
    have : 1 ≤ a ^ 3 := Nat.one_le_pow _ _ ha
    omega
  have hd : d < 12 := by
    by_contra hd
    have : 12 ^ 3 ≤ d ^ 3 := Nat.pow_le_pow_left (by omega) 3
    have : 1 ≤ c ^ 3 := Nat.one_le_pow _ _ hc
    omega
  have := taxicab_small ⟨a, by omega⟩ ⟨b, hb⟩ ⟨c, by omega⟩ ⟨d, hd⟩ ha hab hc hcd h
  simpa [Fin.ext_iff] using this

/-- Hardy-Weinberg law. With allele frequencies p + q = 1 and genotype frequencies
    p^2, 2pq, q^2, the next-generation allele frequency p' = p^2 + (2pq)/2 equals p,
    so the genotype frequencies p'^2, 2p'(1 - p'), (1 - p')^2 are unchanged.
    The hypothesis p + q = 1 is used. (Random mating, no selection, mutation or
    drift are modelling assumptions, not formalized.) -/
theorem hardy_weinberg (p q : ℝ) (h : p + q = 1) :
    let p' := p ^ 2 + (2 * p * q) / 2
    p' = p ∧ p' ^ 2 = p ^ 2 ∧ 2 * p' * (1 - p') = 2 * p * q ∧ (1 - p') ^ 2 = q ^ 2 := by
  intro p'
  have hq : q = 1 - p := by linarith
  subst hq
  have hp' : p' = p := by simp only [p']; ring
  rw [hp']
  exact ⟨rfl, rfl, rfl, rfl⟩

end DualScale.Elenchus.HardyRamanujan
