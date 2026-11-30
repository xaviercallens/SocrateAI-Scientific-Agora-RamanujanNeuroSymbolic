import Mathlib

/-!
# H04: quintuple-product structure of theta quotients, trivial zeros (autoresearch round 2)

Source: docs/elenchus/autoresearch/hypotheses/H04.md and deep/H04.md, selection in
SELECTION_FINAL.md section 1. Written by an AI agent, no human review. Nothing here is claimed
new: the quintuple product identity (Watson 1929) and the vanishing-coefficient literature around
it (Andrews-Bressoud 1986, Alladi-Gordon 1993) are classical. The value is a kernel-checked
statement, not novelty.

## Setting

For a prime `m >= 5` and `1 <= b`, `2b + 1 <= m` (WLOG: the pair `(q^b, q^(m-b); q^m)` is symmetric
under `b -> m - b`), put `a = 2b` (the other representative `a = m - 2b` gives the same product).
With `qpoch m r = prod_{k >= 0} (1 - q^(m k + r))` (defined coefficientwise as the stabilised finite
product, `prodFin`) and `thetaQ m a = (q^a, q^(m-a); q^m)_inf`, the series of the hypothesis is
`f = thetaQ m a / thetaQ m b`, i.e. a `f : Z[[q]]` with `f * thetaQ m b = thetaQ m a`
(`exists_quotient` shows it exists; any such `f` is used below).

The classical identity (a consequence of the quintuple product identity, deep/H04.md section 2) is,
for `a = 2b`,
`(q^m;q^m)_inf * thetaQ m a = L * thetaQ m b`,
`L = sum_{n in Z} (-1)^n ( q^(m n(3n+1)/2 + 3 n b + b) + q^(m n(3n+1)/2 - 3 n b) )`.
It was checked in exact Python integers to q^399 for 7 pairs, but it is NOT proved here. It is carried
as the explicit hypothesis `hQ` of the theorems below (rule R1: no axiom), and every theorem that
has it uses it. `(q^m;q^m)_inf` is `Pm m = expand m (qpoch 1 1)`, i.e. `(q;q)_inf` with `q -> q^m`.

## What is proved (unconditional, for all `m`, `b` in range)

* `two_Tn`, `sq_le_eA`, `sq_le_eB`: the exponents `eA n = m T(n) + 3nb + b`, `eB n = m T(n) - 3nb`,
  `T(n) = n(3n+1)/2`, satisfy `n^2 <= eA n` and `n^2 <= eB n`. Hence an exponent `e` is hit only by
  `|n| <= sqrt e`, so `Lc m b e` (the coefficient of `q^e` in `L`, a finite sum over
  `-sqrt e .. sqrt e`) is the full coefficient, not a truncation (the range is justified by these
  two theorems; it is not an extra assumption).
* `eA_inj`: `eA` is injective (needs `m` prime and `m` not dividing `6b`); `eA_ne_eB`: `eA n` never
  equals `eB n'` (needs `m` not dividing `2b`). So the two families never collide, and `Lc_eA`:
  `Lc m b (eA n) = (-1)^n`: such a coefficient of `L` is `+-1`, never cancelled.
* `exists_class`: for every residue `r` mod `m` there are `n`, `e` with `eA n = e`, `e = r (mod m)`
  (`3b` is invertible mod the prime `m`). So every residue class mod `m` carries an exponent of `L`.
* `E1 m b r`: the least `e = r (mod m)` with `Lc m b e != 0`; it exists (`E1_mem`).
* `trivial_zeros_finite`: `{n | n < E1 m b (n % m)}` is finite (`m > 0`).

## What is proved, conditional on `hf` and `hQ` (explicit hypotheses, both used)

* `coeff_formula`: for all `n`,
  `coeff n f = sum_{(i,j), i + j = n} Lc i * (if m | j then p(j/m) else 0)`,
  with `p j = coeff j (1/(q;q)_inf)` (`partNum`, the partition numbers). This is
  `c(n) = sum eps_E p((n - E)/m)` of the plan.
* `trivial_zeros`: `coeff n f = 0` whenever `n < E1 m b (n % m)`.
* `first_nonzero`: `coeff (E1 m b r) f = Lc m b (E1 m b r) = +-1 != 0`: the zero run of the class
  `r` ends exactly at `E1 m b r`.
* `H04_conditional`: the formula, the finiteness of the trivial zero set, the vanishing on it, and
  the non-vanishing at each `E1 m b r`, in one theorem.

## What is NOT proved

* The quintuple-product identity `hQ` (Mathlib has no q-product identity of this type).
* That `f` has only finitely many zeros at all. The plan's full statement is open and appears only as
  the Prop `AllZerosFinite` (a `def`, no claim). The obstacle in deep/H04.md is that the sign partial
  sums of a class are periodic and change sign, so one needs circle-method asymptotics.
* The closed form `Z(m) = (m^3 + 2m + 3)/6` for the largest zero, except the finite certificates below.
* The link between `partNum` and the list `pT` used in the finite certificates (`pT` is computed by
  successive division by `1 - x^k`; `p_values` checks p(0..10) only). The certificates below are
  statements about the Lean computation `cList` of the formula of `coeff_formula` with `pT` in place
  of `partNum`, in a window of `n`. They are evidence, not a statement about all `n`.

## Finite certificates (`decide +kernel`)

`zeros_5`, `zeros_7`, `zeros_11`, `zeros_13`: for `(m, b) = (5,2), (7,3), (11,5), (13,6)` (so
`a = 2b = m - 1`, `f = (q, q^(m-1); q^m)/(q^b, q^(m-b); q^m)` up to the symmetry) and all `n < N`,
the list of `n < N` with `cList = 0` (`zeroList`) is an explicit list; `last_5` ... `last_13`: the last listed zero is
`(m^3 + 2m + 3)/6`. Windows N = 60, 100, 300, 450 lie far beyond the last zero, which is a finite
check only. Axioms: only `propext`, `Classical.choice`, `Quot.sound` (checked with `#print axioms`
in a scratch copy).
-/

open PowerSeries

namespace DualScale.Elenchus.Autoresearch.H04

def Tn (n : ℤ) : ℤ := n * (3 * n + 1) / 2

theorem two_Tn (n : ℤ) : 2 * Tn n = n * (3 * n + 1) := by
  unfold Tn
  rcases Int.even_or_odd' n with ⟨k, hk | hk⟩ <;> subst hk
  · have : (2 * k) * (3 * (2 * k) + 1) = 2 * (k * (6 * k + 1)) := by ring
    rw [this, Int.mul_ediv_cancel_left _ (by norm_num)]
  · have : (2 * k + 1) * (3 * (2 * k + 1) + 1) = 2 * ((2 * k + 1) * (3 * k + 2)) := by ring
    rw [this, Int.mul_ediv_cancel_left _ (by norm_num)]

def eA (m b : ℕ) (n : ℤ) : ℤ := m * Tn n + 3 * n * b + b
def eB (m b : ℕ) (n : ℤ) : ℤ := m * Tn n - 3 * n * b

theorem sq_le_eA (m b : ℕ) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m) (n : ℤ) :
    n ^ 2 ≤ eA m b n := by
  have h2 := two_Tn n
  unfold eA
  obtain ⟨t, ht⟩ : ∃ t, t = Tn n := ⟨_, rfl⟩
  rw [← ht] at h2 ⊢
  have hm' : (5:ℤ) ≤ m := by exact_mod_cast hm
  have hb' : (1:ℤ) ≤ b := by exact_mod_cast hb
  have hbm' : 2 * (b:ℤ) + 1 ≤ m := by exact_mod_cast hbm
  rcases lt_trichotomy n 0 with hn | hn | hn
  · by_cases hk : n = -1
    · subst hk
      have : t = 1 := by nlinarith
      rw [this]; nlinarith
    · have hn2 : n ≤ -2 := by omega
      have h3 : 0 ≤ 3 * n ^ 2 - 4 * (-n) := by nlinarith
      nlinarith [mul_nonneg (by linarith : (0:ℤ) ≤ m - 5) h3,
        mul_nonneg (by linarith : (0:ℤ) ≤ -n) (by linarith : (0:ℤ) ≤ m - 1 - 2 * b)]
  · subst hn; have : t = 0 := by linarith
    rw [this]; simp
  · have h3 : 0 ≤ 3 * n ^ 2 := by positivity
    nlinarith [mul_nonneg (by linarith : (0:ℤ) ≤ m - 5) h3, mul_nonneg (by linarith : (0:ℤ) ≤ n) (by linarith : (0:ℤ) ≤ b)]

theorem sq_le_eB (m b : ℕ) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m) (n : ℤ) :
    n ^ 2 ≤ eB m b n := by
  have h2 := two_Tn n
  unfold eB
  obtain ⟨t, ht⟩ : ∃ t, t = Tn n := ⟨_, rfl⟩
  rw [← ht] at h2 ⊢
  have hm' : (5:ℤ) ≤ m := by exact_mod_cast hm
  have hb' : (1:ℤ) ≤ b := by exact_mod_cast hb
  have hbm' : 2 * (b:ℤ) + 1 ≤ m := by exact_mod_cast hbm
  rcases lt_trichotomy n 0 with hn | hn | hn
  · have h3 : n ^ 2 ≤ t := by nlinarith
    nlinarith [mul_nonneg (by linarith : (0:ℤ) ≤ m - 1) (by nlinarith : (0:ℤ) ≤ t),
      mul_nonneg (by linarith : (0:ℤ) ≤ b) (by linarith : (0:ℤ) ≤ -n)]
  · subst hn; have : t = 0 := by linarith
    rw [this]; simp
  · have h3 : 0 ≤ 3 * n ^ 2 - 2 * n := by nlinarith
    nlinarith [mul_nonneg (by linarith : (0:ℤ) ≤ m - 5) h3, mul_nonneg (by linarith : (0:ℤ) ≤ n) (by linarith : (0:ℤ) ≤ m - 1 - 2 * b)]

theorem not_dvd_mul (m b c : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : b < m)
    (hc : c = 2 ∨ c = 6) : ¬ ((m : ℤ) ∣ (c : ℤ) * b) := by
  intro h
  have h' : m ∣ c * b := by exact_mod_cast h
  rcases (Nat.Prime.dvd_mul hp).1 h' with h1 | h1
  · have := Nat.le_of_dvd (by omega) h1
    rcases hc with rfl | rfl
    · omega
    · have : m = 5 ∨ m = 6 := by omega
      rcases this with rfl | rfl
      · omega
      · exact absurd hp (by norm_num)
  · have := Nat.le_of_dvd hb h1
    omega

theorem eA_inj (m b : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m)
    (n n' : ℤ) (h : eA m b n = eA m b n') : n = n' := by
  by_contra hne
  have h1 := two_Tn n
  have h2 := two_Tn n'
  unfold eA at h
  have key : (n - n') * (3 * m * (n + n') + m + 6 * b) = 0 := by nlinarith
  rcases mul_eq_zero.1 key with h3 | h3
  · exact hne (by linarith)
  · apply not_dvd_mul m b 6 hp hm hb (by omega) (Or.inr rfl)
    exact ⟨-(3 * (n + n') + 1), by push_cast; linarith⟩

theorem eA_ne_eB (m b : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m)
    (n n' : ℤ) : eA m b n ≠ eB m b n' := by
  intro h
  have h1 := two_Tn n
  have h2 := two_Tn n'
  unfold eA eB at h
  have key : (3 * (n + n') + 1) * (m * (n - n') + 2 * b) = 0 := by nlinarith
  rcases mul_eq_zero.1 key with h3 | h3
  · omega
  · apply not_dvd_mul m b 2 hp hm hb (by omega) (Or.inl rfl)
    exact ⟨-(n - n'), by push_cast; linarith⟩

def sgn (n : ℤ) : ℤ := if n % 2 = 0 then 1 else -1

noncomputable def Lc (m b e : ℕ) : ℤ :=
  ∑ n ∈ Finset.Icc (-(Nat.sqrt e : ℤ)) (Nat.sqrt e), sgn n * ((if eA m b n = e then 1 else 0) + (if eB m b n = e then 1 else 0))

theorem Lc_eA (m b : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m)
    (n0 : ℤ) (e : ℕ) (he : eA m b n0 = e) : Lc m b e = sgn n0 := by
  unfold Lc
  have hmem : n0 ∈ Finset.Icc (-(Nat.sqrt e : ℤ)) (Nat.sqrt e) := by
    have h1 := sq_le_eA m b hm hb hbm n0
    rw [he] at h1
    have h2 : n0.natAbs * n0.natAbs ≤ e := by
      have : ((n0.natAbs * n0.natAbs : ℕ) : ℤ) ≤ (e : ℤ) := by
        push_cast; rw [abs_mul_abs_self, ← sq]; exact h1
      exact_mod_cast this
    have h3 := Nat.le_sqrt.2 h2
    exact Finset.mem_Icc.2 ⟨by omega, by omega⟩
  rw [Finset.sum_eq_single_of_mem n0 hmem]
  · have : ¬ eB m b n0 = e := fun h => eA_ne_eB m b hp hm hb hbm n0 n0 (he.trans h.symm)
    simp [he, this]
  · intro n _ hn
    have h1 : ¬ eA m b n = e := fun h => hn (eA_inj m b hp hm hb hbm n n0 (h.trans he.symm))
    have h2 : ¬ eB m b n = e := fun h => eA_ne_eB m b hp hm hb hbm n0 n (he.trans h.symm)
    simp [h1, h2]

theorem sgn_ne_zero (n : ℤ) : sgn n ≠ 0 := by
  unfold sgn; split_ifs <;> norm_num

/-- every residue class mod `m` contains an exponent `e` of the first family. -/
theorem exists_class (m b : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m)
    (r : ℕ) : ∃ n : ℤ, ∃ e : ℕ, eA m b n = e ∧ e % m = r % m := by
  have : Fact m.Prime := ⟨hp⟩
  have hb0 : ((b : ℕ) : ZMod m) ≠ 0 := by
    rw [Ne, ZMod.natCast_eq_zero_iff]; intro h; have := Nat.le_of_dvd hb h; omega
  have h30 : (3 : ZMod m) ≠ 0 := by
    have : ((3 : ℕ) : ZMod m) ≠ 0 := by
      rw [Ne, ZMod.natCast_eq_zero_iff]; intro h; have := Nat.le_of_dvd (by norm_num) h; omega
    exact_mod_cast this
  let x : ZMod m := ((r : ZMod m) - b) / (3 * b)
  let n : ℤ := ((x.val : ℕ) : ℤ)
  have hn : ((n : ℤ) : ZMod m) = x := by simp [n]
  have hA := sq_le_eA m b hm hb hbm n
  have hnn : 0 ≤ eA m b n := le_trans (sq_nonneg _) hA
  refine ⟨n, (eA m b n).toNat, Int.toNat_of_nonneg hnn, ?_⟩
  have hcast : (((eA m b n).toNat : ℕ) : ZMod m) = (r : ZMod m) := by
    have : (((eA m b n).toNat : ℕ) : ℤ) = eA m b n := Int.toNat_of_nonneg hnn
    have h2 : ((((eA m b n).toNat : ℕ) : ℤ) : ZMod m) = ((eA m b n : ℤ) : ZMod m) := by rw [this]
    push_cast at h2
    rw [h2]
    unfold eA
    push_cast
    rw [hn]
    simp only [ZMod.natCast_self, zero_mul, zero_add]
    have : (3 : ZMod m) * b ≠ 0 := mul_ne_zero h30 hb0
    simp only [x]
    field_simp
    ring
  exact (ZMod.natCast_eq_natCast_iff' _ _ _).1 (by rw [hcast])

noncomputable def prodFin (m r N : ℕ) : ℤ⟦X⟧ := ∏ k ∈ Finset.range N, (1 - X ^ (m * k + r))
noncomputable def qpoch (m r : ℕ) : ℤ⟦X⟧ := PowerSeries.mk fun n => coeff n (prodFin m r (n + 1))

theorem qpoch_const (m r : ℕ) (hr : 1 ≤ r) : constantCoeff (qpoch m r) = 1 := by
  rw [← coeff_zero_eq_constantCoeff_apply]
  simp [qpoch, prodFin, coeff_zero_eq_constantCoeff_apply]
  omega

noncomputable def eulerSeries : ℤ⟦X⟧ := qpoch 1 1
noncomputable def partNum (j : ℕ) : ℤ := coeff j (invOfUnit eulerSeries 1)
noncomputable def Pm (m : ℕ) (hm : m ≠ 0) : ℤ⟦X⟧ := expand m hm eulerSeries
noncomputable def Lser (m b : ℕ) : ℤ⟦X⟧ := PowerSeries.mk (Lc m b)
noncomputable def thetaQ (m a : ℕ) : ℤ⟦X⟧ := qpoch m a * qpoch m (m - a)

theorem euler_const : constantCoeff eulerSeries = 1 := qpoch_const 1 1 le_rfl

theorem euler_mul_inv : eulerSeries * invOfUnit eulerSeries 1 = 1 :=
  mul_invOfUnit _ _ (by simpa using euler_const)

theorem partNum_zero : partNum 0 = 1 := by
  have h := congrArg constantCoeff euler_mul_inv
  simp only [map_mul, euler_const, one_mul, map_one] at h
  simpa [partNum, coeff_zero_eq_constantCoeff_apply] using h

theorem thetaQ_const (m a : ℕ) (ha : 1 ≤ a) (ham : a < m) : constantCoeff (thetaQ m a) = 1 := by
  simp [thetaQ, qpoch_const m a ha, qpoch_const m (m - a) (by omega)]


theorem thetaQ_ne_zero (m a : ℕ) (ha : 1 ≤ a) (ham : a < m) : thetaQ m a ≠ 0 := by
  intro h
  have := thetaQ_const m a ha ham
  rw [h] at this
  simp at this

theorem coeff_formula (m b a : ℕ) (hm0 : m ≠ 0) (hb : 1 ≤ b) (hbm : b < m)
    (f : ℤ⟦X⟧) (hf : f * thetaQ m b = thetaQ m a)
    (hQ : Pm m hm0 * thetaQ m a = Lser m b * thetaQ m b) (n : ℕ) :
    coeff n f = ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
      Lc m b p.1 * (if m ∣ p.2 then partNum (p.2 / m) else 0) := by
  have hfP : f * Pm m hm0 = Lser m b := by
    apply mul_right_cancel₀ (thetaQ_ne_zero m b hb hbm)
    calc f * Pm m hm0 * thetaQ m b = Pm m hm0 * (f * thetaQ m b) := by ring
      _ = Lser m b * thetaQ m b := by rw [hf]; exact hQ
  have hinv : Pm m hm0 * expand m hm0 (invOfUnit eulerSeries 1) = 1 := by
    unfold Pm
    rw [← map_mul, euler_mul_inv, map_one]
  have hfL : f = Lser m b * expand m hm0 (invOfUnit eulerSeries 1) := by
    rw [← hfP]
    calc f = f * (Pm m hm0 * expand m hm0 (invOfUnit eulerSeries 1)) := by rw [hinv, mul_one]
      _ = _ := by ring
  rw [hfL, coeff_mul]
  refine Finset.sum_congr rfl fun p _ => ?_
  rw [Lser, coeff_mk, coeff_expand]
  rfl

noncomputable def E1 (m b r : ℕ) : ℕ := sInf {e : ℕ | e % m = r % m ∧ Lc m b e ≠ 0}

theorem E1_mem (m b : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m) (r : ℕ) :
    E1 m b r % m = r % m ∧ Lc m b (E1 m b r) ≠ 0 := by
  have hne : {e : ℕ | e % m = r % m ∧ Lc m b e ≠ 0}.Nonempty := by
    obtain ⟨n, e, he, hr⟩ := exists_class m b hp hm hb hbm r
    exact ⟨e, hr, by rw [Lc_eA m b hp hm hb hbm n e he]; exact sgn_ne_zero n⟩
  exact Nat.sInf_mem hne

theorem E1_min (m b : ℕ) (e r : ℕ) (hr : e % m = r % m) (he : e < E1 m b r) : Lc m b e = 0 := by
  by_contra h
  exact absurd (Nat.sInf_le (show e ∈ {e : ℕ | e % m = r % m ∧ Lc m b e ≠ 0} from ⟨hr, h⟩)) (not_le.2 he)

theorem trivial_zeros (m b a : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m)
    (f : ℤ⟦X⟧) (hf : f * thetaQ m b = thetaQ m a)
    (hQ : Pm m hp.ne_zero * thetaQ m a = Lser m b * thetaQ m b) (n : ℕ)
    (hn : n < E1 m b (n % m)) : coeff n f = 0 := by
  rw [coeff_formula m b a hp.ne_zero hb (by omega) f hf hQ]
  refine Finset.sum_eq_zero fun p hp' => ?_
  have hs := Finset.HasAntidiagonal.mem_antidiagonal.1 hp'
  by_cases hd : m ∣ p.2
  · obtain ⟨k, hk⟩ := hd
    have h1 : p.1 % m = n % m := by
      rw [← hs, hk, Nat.add_mul_mod_self_left]
    have h2 : p.1 < E1 m b (n % m) := by omega
    rw [E1_min m b p.1 (n % m) (by rw [h1, Nat.mod_mod]) h2]; simp
  · simp [hd]

theorem first_nonzero (m b a : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m)
    (f : ℤ⟦X⟧) (hf : f * thetaQ m b = thetaQ m a)
    (hQ : Pm m hp.ne_zero * thetaQ m a = Lser m b * thetaQ m b) (r : ℕ) :
    coeff (E1 m b r) f = Lc m b (E1 m b r) ∧ Lc m b (E1 m b r) ≠ 0 := by
  obtain ⟨hc, hne⟩ := E1_mem m b hp hm hb hbm r
  refine ⟨?_, hne⟩
  rw [coeff_formula m b a hp.ne_zero hb (by omega) f hf hQ]
  rw [Finset.sum_eq_single (E1 m b r, 0)]
  · simp [partNum_zero]
  · intro p hp' hne'
    have hs := Finset.HasAntidiagonal.mem_antidiagonal.1 hp'
    by_cases hd : m ∣ p.2
    · obtain ⟨k, hk⟩ := hd
      have hk0 : k ≠ 0 := by
        rintro rfl
        apply hne'
        have : p.2 = 0 := by simpa using hk
        ext <;> simp <;> omega
      have h1 : p.1 % m = E1 m b r % m := by
        rw [← hs, hk, Nat.add_mul_mod_self_left]
      have h3 : 0 < p.2 := by rw [hk]; have := hp.pos; positivity
      have h2 : p.1 < E1 m b r := by omega
      rw [E1_min m b p.1 r (by rw [h1, hc]) h2]; simp
    · simp [hd]
  · intro h; exact absurd (Finset.HasAntidiagonal.mem_antidiagonal.2 (by simp)) h

theorem trivial_zeros_finite (m b : ℕ) (hm : 0 < m) :
    Set.Finite {n : ℕ | n < E1 m b (n % m)} := by
  refine (Set.finite_Iio (∑ r ∈ Finset.range m, E1 m b r)).subset ?_
  intro n hn
  have h1 : E1 m b (n % m) ≤ ∑ r ∈ Finset.range m, E1 m b r :=
    Finset.single_le_sum (f := fun r => E1 m b r) (fun _ _ => Nat.zero_le _)
      (Finset.mem_range.2 (Nat.mod_lt _ hm))
  exact lt_of_lt_of_le hn h1


theorem exists_quotient (m a b : ℕ) (hb : 1 ≤ b) (hbm : b < m) :
    ∃ f : ℤ⟦X⟧, f * thetaQ m b = thetaQ m a := by
  refine ⟨thetaQ m a * invOfUnit (thetaQ m b) 1, ?_⟩
  have h : thetaQ m b * invOfUnit (thetaQ m b) 1 = 1 :=
    mul_invOfUnit _ _ (by simpa using thetaQ_const m b hb hbm)
  calc thetaQ m a * invOfUnit (thetaQ m b) 1 * thetaQ m b
      = thetaQ m a * (thetaQ m b * invOfUnit (thetaQ m b) 1) := by ring
    _ = thetaQ m a := by rw [h, mul_one]

/-- The four conditional statements together. -/
theorem H04_conditional (m b a : ℕ) (hp : m.Prime) (hm : 5 ≤ m) (hb : 1 ≤ b) (hbm : 2 * b + 1 ≤ m)
    (f : ℤ⟦X⟧) (hf : f * thetaQ m b = thetaQ m a)
    (hQ : Pm m hp.ne_zero * thetaQ m a = Lser m b * thetaQ m b) :
    (∀ n, coeff n f = ∑ p ∈ Finset.HasAntidiagonal.antidiagonal n,
        Lc m b p.1 * (if m ∣ p.2 then partNum (p.2 / m) else 0)) ∧
    Set.Finite {n : ℕ | n < E1 m b (n % m)} ∧
    (∀ n, n < E1 m b (n % m) → coeff n f = 0) ∧
    (∀ r, coeff (E1 m b r) f ≠ 0) := by
  refine ⟨coeff_formula m b a hp.ne_zero hb (by omega) f hf hQ,
    trivial_zeros_finite m b hp.pos, trivial_zeros m b a hp hm hb hbm f hf hQ, fun r => ?_⟩
  obtain ⟨h1, h2⟩ := first_nonzero m b a hp hm hb hbm f hf hQ r
  rw [h1]; exact h2

/-- The open statement of the plan, as a Prop only (no claim): `f` has finitely many zeros. -/
def AllZerosFinite (f : ℤ⟦X⟧) : Prop := Set.Finite {n : ℕ | coeff n f = 0}

/-! ### Finite certificates -/

/-- p(0..N-1) by successive division by `1 - x^k` (not linked to `partNum` in this file). -/
def divStep (k : ℕ) (a : List ℤ) : List ℤ :=
  a.foldl (fun (acc : List ℤ) x => acc ++ [x + (if k ≤ acc.length then acc.getD (acc.length - k) 0 else 0)]) []
def pT (N : ℕ) : List ℤ :=
  (List.range N).foldl (fun a k => divStep (k + 1) a) (1 :: List.replicate (N - 1) 0)

noncomputable def lcTable (m b N : ℕ) : List ℤ := (List.range N).map (Lc m b)

/-- The formula of `coeff_formula` with `p` (a list of partition numbers) for `partNum`, reindexed
by `j = m k`, and `tbl` the table of `Lc`; here `p := pT (N / m + 1)`, `tbl := lcTable m b N`. -/
def cList (m : ℕ) (p tbl : List ℤ) (n : ℕ) : ℤ :=
  ((List.range (n / m + 1)).map fun k => p.getD k 0 * tbl.getD (n - m * k) 0).sum

/-- The list of `n < N` with `cList = 0`. -/
def zeroList (m : ℕ) (p tbl : List ℤ) (N : ℕ) : List ℕ :=
  (List.range N).filter fun n => cList m p tbl n = 0

theorem p_values : pT 11 = [1,1,2,3,5,7,11,15,22,30,42] := by decide +kernel

theorem zeros_5 : zeroList 5 (pT 13) (lcTable 5 2 60) 60 = [3, 8, 13, 23] := by decide +kernel
theorem zeros_7 : zeroList 7 (pT 15) (lcTable 7 3 100) 100 = [2, 4, 6, 9, 11, 13, 18, 25, 32, 39, 46, 60] := by decide +kernel
theorem zeros_11 : zeroList 11 (pT 28) (lcTable 11 5 300) 300 = [2, 3, 4, 6, 8, 9, 10, 13, 14, 15, 17, 19, 20, 21, 24, 25, 28, 31, 32, 35, 36, 39, 43, 46, 50, 54, 57, 61, 65, 68, 72, 76, 79, 83, 87, 90, 94, 98, 101, 105, 109, 116, 127, 138, 149, 160, 171, 182, 193, 204, 226] := by decide +kernel
theorem zeros_13 : zeroList 13 (pT 35) (lcTable 13 6 450) 450 = [2, 3, 4, 5, 7, 9, 10, 11, 12, 15, 16, 17, 18, 20, 22, 23, 24, 25, 28, 29, 30, 33, 36, 37, 38, 41, 42, 43, 46, 49, 51, 54, 56, 59, 62, 64, 67, 69, 72, 75, 77, 80, 82, 85, 88, 90, 93, 95, 98, 103, 106, 111, 116, 119, 124, 129, 132, 137, 142, 145, 150, 155, 158, 163, 168, 171, 176, 181, 184, 189, 194, 197, 202, 207, 215, 228, 241, 254, 267, 280, 293, 306, 319, 332, 345, 371] := by decide +kernel

theorem last_5 : ([3, 8, 13, 23] : List ℕ).getLast? = some ((5 ^ 3 + 2 * 5 + 3) / 6) := by decide +kernel
theorem last_7 : ([2, 4, 6, 9, 11, 13, 18, 25, 32, 39, 46, 60] : List ℕ).getLast? = some ((7 ^ 3 + 2 * 7 + 3) / 6) := by decide +kernel
theorem last_11 : ([2, 3, 4, 6, 8, 9, 10, 13, 14, 15, 17, 19, 20, 21, 24, 25, 28, 31, 32, 35, 36, 39, 43, 46, 50, 54, 57, 61, 65, 68, 72, 76, 79, 83, 87, 90, 94, 98, 101, 105, 109, 116, 127, 138, 149, 160, 171, 182, 193, 204, 226] : List ℕ).getLast? = some ((11 ^ 3 + 2 * 11 + 3) / 6) := by decide +kernel
theorem last_13 : ([2, 3, 4, 5, 7, 9, 10, 11, 12, 15, 16, 17, 18, 20, 22, 23, 24, 25, 28, 29, 30, 33, 36, 37, 38, 41, 42, 43, 46, 49, 51, 54, 56, 59, 62, 64, 67, 69, 72, 75, 77, 80, 82, 85, 88, 90, 93, 95, 98, 103, 106, 111, 116, 119, 124, 129, 132, 137, 142, 145, 150, 155, 158, 163, 168, 171, 176, 181, 184, 189, 194, 197, 202, 207, 215, 228, 241, 254, 267, 280, 293, 306, 319, 332, 345, 371] : List ℕ).getLast? = some ((13 ^ 3 + 2 * 13 + 3) / 6) := by decide +kernel

end DualScale.Elenchus.Autoresearch.H04
