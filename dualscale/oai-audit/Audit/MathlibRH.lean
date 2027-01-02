/-
The statement of `grandRiemannHypothesis` of openai/math, for `F = ℚ`, implies Mathlib's `RiemannHypothesis`.

This is a test of the statement, not a proof of the Riemann hypothesis: the statement is taken as a hypothesis, and
nothing here says whether it is proved. It shows that the definitions of the statement file, in rank one over `ℚ`, speak
of the usual zeta function and are strong enough to give the usual conjecture.

* `q_eq`: the `q` of a finite place of `ℚ` is the prime number below it;
* `eq_zeta_of_one_lt_re`: the Euler product of the statement, with all parameters 1, is `riemannZeta` for `Re s > 1`;
* `eventuallyEq_zeta`: its meromorphic continuation agrees with `riemannZeta` near every `s ≠ 1`;
* `re_pos_of_zero`: a nontrivial zero has positive real part (functional equation), since the statement only speaks of
  `Re s > 0`;
* `riemannHypothesis_of_statement`: the implication.
-/
import Audit.RankOne

open Filter Topology NumberField IsDedekindDomain
open OAI.NumberTheory.Langlands OAI.NumberTheory.Langlands.Challenges

noncomputable section

namespace OaiAudit

/-- The `q` of a finite place of `ℚ` is the prime number below it. -/
theorem q_eq (v : FinPlace ℚ) : v.q = (Rat.HeightOneSpectrum.primesEquiv v : ℕ) := by
  change Nat.card (𝓞 ℚ ⧸ v.asIdeal) = Rat.HeightOneSpectrum.natGenerator v
  have e := Ideal.quotientEquiv v.asIdeal (Ideal.span {(Rat.HeightOneSpectrum.natGenerator v : ℤ)})
    (Rat.IsIntegralClosure.intEquiv (𝓞 ℚ)) (Rat.HeightOneSpectrum.span_natGenerator v)
  rw [Nat.card_congr (e.trans (Int.quotientSpanNatEquivZMod _)).toEquiv, Nat.card_zmod]

/-- For `Re s > 1`, the Euler product over the finite places of `ℚ`, with all parameters 1, is `riemannZeta`. -/
theorem eq_zeta_of_one_lt_re {s l : ℂ} (hs : 1 < s.re)
    (h : HasProd (fun v : {v : FinPlace ℚ // v ∉ (∅ : Finset (FinPlace ℚ))} =>
      (((({1} : Multiset ℂ)).map fun a => 1 - a * (v.val.q : ℂ) ^ (-s)).prod)⁻¹) l) : l = riemannZeta s := by
  let e : {v : FinPlace ℚ // v ∉ (∅ : Finset (FinPlace ℚ))} ≃ Nat.Primes :=
    (Equiv.subtypeUnivEquiv fun v => Finset.notMem_empty v).trans Rat.HeightOneSpectrum.primesEquiv
  refine h.unique ?_
  have hz := e.hasProd_iff.2 (riemannZeta_eulerProduct_hasProd hs)
  convert hz using 2 with v
  have hq : (v.val.q : ℂ) = ((e v : ℕ) : ℂ) := congrArg Nat.cast (q_eq v.val)
  simp [hq]

/-- A meromorphic function equal to `riemannZeta` for `Re s > 1` agrees with it near every `s ≠ 1`. -/
theorem eventuallyEq_zeta {L : ℂ → ℂ} (hL : ∀ s, MeromorphicAt L s)
    (h : ∀ s : ℂ, 1 < s.re → L s = riemannZeta s) {s : ℂ} (hs : s ≠ 1) : L =ᶠ[𝓝[≠] s] riemannZeta := by
  have hz : ∀ z : ℂ, z ≠ 1 → AnalyticAt ℂ riemannZeta z := fun z hz =>
    differentiableOn_riemannZeta.analyticAt (isOpen_compl_singleton.mem_nhds hz)
  have hm : MeromorphicOn (L - riemannZeta) {1}ᶜ := fun z hz' => (hL z).sub (hz z hz').meromorphicAt
  have hc : IsConnected ({1}ᶜ : Set ℂ) :=
    isConnected_compl_singleton_of_one_lt_rank (by rw [Complex.rank_real_complex]; exact Cardinal.one_lt_two) 1
  have h2 : meromorphicOrderAt (L - riemannZeta) 2 = ⊤ := by
    rw [meromorphicOrderAt_eq_top_iff]
    have ho : IsOpen {z : ℂ | 1 < z.re} := isOpen_lt continuous_const Complex.continuous_re
    filter_upwards [nhdsWithin_le_nhds (ho.mem_nhds (show (1 : ℝ) < (2 : ℂ).re by norm_num))] with z hz'
    simp [h z hz']
  have htop : meromorphicOrderAt (L - riemannZeta) s = ⊤ := by
    by_contra hne
    exact (hm.exists_meromorphicOrderAt_ne_top_iff_forall hc).1 ⟨⟨s, hs⟩, hne⟩ ⟨2, by norm_num⟩ h2
  filter_upwards [meromorphicOrderAt_eq_top_iff.1 htop] with z hz'
  exact sub_eq_zero.1 hz'

/-- A nontrivial zero of `riemannZeta` has positive real part. -/
theorem re_pos_of_zero {s : ℂ} (hs : riemannZeta s = 0) (ht : ¬∃ n : ℕ, s = -2 * (n + 1)) : 0 < s.re := by
  by_contra! hre
  have h0 : s ≠ 0 := by
    rintro rfl
    norm_num [riemannZeta_zero] at hs
  have hw : 1 ≤ (1 - s).re := by simpa using hre
  have hn : ∀ n : ℕ, 1 - s ≠ -n := by
    intro n hn
    have h1 := congrArg Complex.re hn
    have h2 : (0 : ℝ) ≤ n := n.cast_nonneg
    simp only [Complex.neg_re, Complex.natCast_re] at h1
    linarith
  have hf := riemannZeta_one_sub hn (by simpa using h0)
  rw [sub_sub_cancel, hs] at hf
  have hpi : (2 * (Real.pi : ℂ)) ≠ 0 := by simp [Real.pi_ne_zero]
  have hcos : Complex.cos (Real.pi * (1 - s) / 2) = 0 := by
    have hG := Complex.Gamma_ne_zero_of_re_pos (by linarith : 0 < (1 - s).re)
    have hZ := riemannZeta_ne_zero_of_one_le_re hw
    have hP : (2 * (Real.pi : ℂ)) ^ (-(1 - s)) ≠ 0 := by simp [Complex.cpow_eq_zero_iff, hpi]
    simpa [hG, hZ, hP] using hf.symm
  obtain ⟨k, hk⟩ := Complex.cos_eq_zero_iff.1 hcos
  have hpi' : (Real.pi : ℂ) ≠ 0 := by simp [Real.pi_ne_zero]
  have hsk : s = -2 * (k : ℂ) := by
    have h1 : (Real.pi : ℂ) * (1 - s) = Real.pi * (2 * k + 1) := by linear_combination 2 * hk
    linear_combination -(mul_left_cancel₀ hpi' h1)
  have hkre : s.re = -2 * (k : ℝ) := by
    rw [hsk]
    simp
  have hk0 : 0 ≤ k := by
    have : (0 : ℝ) ≤ k := by linarith
    exact_mod_cast this
  have hk1 : k ≠ 0 := by
    rintro rfl
    exact h0 (by simpa using hsk)
  obtain ⟨n, rfl⟩ : ∃ n : ℕ, k = n + 1 := ⟨(k - 1).toNat, by omega⟩
  exact ht ⟨n, by rw [hsk]; push_cast; ring⟩

/-- `IncompleteRH` over `ℚ`, with no omitted place and all parameters 1, implies Mathlib's `RiemannHypothesis`. -/
theorem riemannHypothesis_of_incompleteRH
    (h : IncompleteRH (F := ℚ) ∅ (fun _ => {1})) : RiemannHypothesis := by
  obtain ⟨L, k, hprod, hmer, hzero, -⟩ := h
  have hE : ∀ s : ℂ, 1 < s.re → L s = riemannZeta s := fun s hs => eq_zeta_of_one_lt_re hs (hprod s hs).2.2
  have hL : ∀ s, MeromorphicAt L s := by
    intro s
    obtain ⟨g, hg, -, he⟩ := hmer s
    have hm : MeromorphicAt (fun z => (z - s) ^ k s * g z) s := by
      have := hg.meromorphicAt
      fun_prop
    exact hm.congr (EventuallyEq.symm (he.filter_mono nhdsWithin_le_nhds))
  intro s hs ht h1
  refine hzero s (re_pos_of_zero hs ht) ?_
  obtain ⟨g, hg, hg0, he⟩ := hmer s
  have hord : meromorphicOrderAt L s = k s :=
    (meromorphicOrderAt_eq_int_iff (hL s)).2 ⟨g, hg, hg0, he.filter_mono nhdsWithin_le_nhds⟩
  have hlim : Tendsto L (𝓝[≠] s) (𝓝 0) := by
    have hz : Tendsto riemannZeta (𝓝[≠] s) (𝓝 0) := by
      rw [← hs]
      exact (differentiableAt_riemannZeta h1).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
    exact hz.congr' (eventuallyEq_zeta hL hE h1).symm
  have hpos := (tendsto_zero_iff_meromorphicOrderAt_pos (hL s)).1 hlim
  rw [hord] at hpos
  exact_mod_cast hpos

/-- **The statement of `grandRiemannHypothesis` for `ℚ` implies Mathlib's `RiemannHypothesis`.** -/
theorem riemannHypothesis_of_statement (h : type_of% (grandRiemannHypothesis ℚ)) : RiemannHypothesis :=
  riemannHypothesis_of_incompleteRH (incompleteRH_one h ∅)

end OaiAudit
