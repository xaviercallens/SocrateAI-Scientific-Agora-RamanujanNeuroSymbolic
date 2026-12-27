/-
Two zeros of the Dirichlet series of the Niemeier lattice `A₁²⁴` in the half-plane of absolute
convergence, by kernel-checked ball-arithmetic certificates: FrustratedOptimality's zero
certificate for the Leech series, extended to `Z_Λ(s) + 24 h L(Δ, s)`.
-/
import Niemeier.RealZeros
import FrustratedOptimality.LeechZeroGen

/-!
# Two certified zeros of `Z_N` for `N = A₁²⁴`, `Re s > 12`

For a Niemeier lattice `N` with Coxeter number `h`, `Z_N(s) = Z_Λ(s) + 24 h L(Δ, s)` for
`Re s > 12` (`niemeier_LSeries_eq_leech_add`, `Niemeier/Zeros.lean`). FrustratedOptimality
(`LeechZeroGen.lean`) certifies zeros of `Z_Λ` by ball arithmetic at 100 bits: Euler–Maclaurin
for the two zeta values, the series of `τ` cut after `Nt` terms with an explicit tail, a slope
between two points, a bound on the second derivative from a sup bound and Cauchy's estimate,
and a Newton–Kantorovich argument. The ball of `L(Δ, s)` is computed there as an intermediate
step. This file adds `24 h` times that ball to the ball of `Z_Λ` and redoes the analytic part
for the sum.

## What is proved

* `zH h s = Z_Λ(s) + 24 h L(Δ, s)`; `niemeier_LSeries_eq_zH`: it is `Z_N(s)` for `Re s > 12`.
* `norm_zH_le`: `‖zH h w‖ ≤ 259 (1 + D) + 30 h` for `Re w ≥ 12 + 1/D`; the Cauchy bounds
  `norm_deriv_zH_le`, `norm_deriv2_zH_le` follow.
* `mem_zBallH`: the ball `zBallH` contains `zH h (w + 11)`.
* `zero_of_certH`: if the Boolean `certOKH h C` is true, the closed disk of centre `(A + B i)/D`
  and radius `1/Rd` lies in `Re s > 12` and `zH h` has exactly one zero in it; that zero lies in
  the open disk.
* `niemeier_zero_of_cert`: existence and uniqueness of the zero in the closed disk, for the
  Dirichlet series of a Niemeier lattice with roots, with `h` its Coxeter number. Valid for all
  23 lattices; a certificate is supplied for one. That the disk lies in `Re s > 12` is the
  separate statement `cert_disk_re` (Mathlib's `LSeries` is 0 where the series does not
  converge, so this matters for the reading of "zero").
* `certA1_ok`: the certificate for `h = 2`, centre `12.366224027679 + 14.008192766625 i`,
  radius `10⁻⁶`. `certA1High_ok`: the certificate for `h = 2`, centre
  `12.100399082433666 + 168.991008299453984 i`, radius `10⁻⁷`. Both by `decide +kernel`.
* `a1_zero`, `a1_zero_high`: **the Dirichlet series of `A₁²⁴` has exactly one zero in each of
  these two disks** ("exactly one" is about points: the multiplicity is not in the statement).
  `a1_disk_re`, `a1_high_disk_re`: both disks lie in `Re s > 12`. `a1_zero_box`: a zero with `12.366222 < Re s < 12.366226`,
  `14.008191 < Im s < 14.008194`. `a1_zero_high_box`: a zero with
  `12.1003989 < Re s < 12.1003993`, `168.9910081 < Im s < 168.9910085`. The second one is the
  candidate that a floating-point search had reported near `12.1004 + 168.991 i`.
* `a1_zero_not_shared`: at a zero of the series of `A₁²⁴` in `Re s > 12`, the Leech series does
  not vanish, nor does the series of any Niemeier lattice with a Coxeter number other than 2.

## What is NOT proved

* No zero in `Re s > 12` for the 22 other lattices with roots. For `h ≥ 4` the continued series
  has a real zero in `(9, 12)` (`Niemeier/RealZeros.lean`). For `A₂¹²` (`h = 3`) no zero of any
  kind is proved; a floating-point search of another project found no candidate in `Re s > 12`
  up to height 1500 for `h ≥ 3`, which is not a proof of absence.
* The number of zeros of the series of `A₁²⁴` in any region larger than the two disks, or that
  the first zero is the one of smallest height. (The coefficients are real, so the complex
  conjugates of the two zeros are zeros as well; this is not stated in Lean.)
* No zero with `Re s ≤ 12` off the real axis: the certificate uses a sup bound that is valid in
  the half-plane of absolute convergence only.
* The centres come from a floating-point Newton iteration; that computation is not evidence
  and is not used: the certificates are checked by the kernel on exact integers.

No custom axiom, no unfinished proof, no `native_decide`.
-/

open Complex Finset Metric Set ArithmeticFunction LSeries
open scoped ArithmeticFunction.sigma

namespace DualScale.Niemeier.ComplexZero

open FrustratedOptimality.Leech FrustratedOptimality.Encl FrustratedOptimality.EM
open FrustratedOptimality.Zero1 FrustratedOptimality.ZeroGen FrustratedOptimality.ZeroExist
open TauCeti TauCeti.IntegralLattice

/-- `Z_Λ(s) + 24 h L(Δ, s)`: the Dirichlet series of a Niemeier lattice of Coxeter number `h`. -/
noncomputable def zH (cox : ℕ) (s : ℂ) : ℂ :=
  LSeries leechCoeff s + 24 * (cox : ℂ) * LSeries tau s

theorem niemeier_LSeries_eq_zH (r : RootfulNiemeierType) {s : ℂ} (hs : 12 < s.re) :
    LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s =
      zH r.coxeterNumber s := by
  rw [zH, niemeier_LSeries_eq_leech_add r hs, ← LSeries_leechCoeff_eq_representationNumber]

/-! ## Analyticity, sup bound, Cauchy estimates -/

theorem analytic_zH (cox : ℕ) : AnalyticOnNhd ℂ (zH cox) {z : ℂ | 12 < z.re} := by
  have ht : AnalyticOnNhd ℂ (LSeries tau) {z : ℂ | 12 < z.re} := by
    refine (LSeries_analyticOnNhd tau).mono fun z hz => ?_
    have h12 : (12 : ℝ) < z.re := hz
    have h7 : (7 : ℝ) < z.re := by linarith
    exact lt_of_le_of_lt abscissa_tau_le (by exact_mod_cast h7)
  exact analytic_leech.add (analyticOnNhd_const.mul ht)

theorem norm_zH_le (cox : ℕ) {D : ℕ} (hD : 0 < D) {w : ℂ} (hw : 12 + 1 / (D : ℝ) ≤ w.re) :
    ‖zH cox w‖ ≤ 259 * (1 + D) + 30 * cox := by
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hδ : (0 : ℝ) < 1 / (D : ℝ) := by positivity
  have h1 := norm_leech_le_gen hD hw
  have h2 := norm_LSeries_tau_sub_one_le (s := w) (by linarith)
  have h3 : ‖LSeries tau w‖ ≤ 31 / 25 := by
    have h4 := norm_add_le (LSeries tau w - 1) 1
    rw [sub_add_cancel, norm_one] at h4
    linarith
  have hc : (0 : ℝ) ≤ 24 * (cox : ℝ) := by positivity
  have h5 := mul_le_mul_of_nonneg_left h3 hc
  calc ‖zH cox w‖ ≤ ‖LSeries leechCoeff w‖ + ‖24 * (cox : ℂ) * LSeries tau w‖ :=
        norm_add_le _ _
    _ = ‖LSeries leechCoeff w‖ + 24 * (cox : ℝ) * ‖LSeries tau w‖ := by
        rw [norm_mul, norm_mul, Complex.norm_ofNat, Complex.norm_natCast]
    _ ≤ 259 * (1 + D) + 30 * cox := by linarith

theorem norm_deriv_zH_le (cox : ℕ) {D : ℕ} (hD : 0 < D) {u : ℂ}
    (hu : 12 + 2 / (D : ℝ) ≤ u.re) :
    ‖deriv (zH cox) u‖ ≤ (259 * (1 + D) + 30 * cox) * D := by
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hR : (0 : ℝ) < 1 / (D : ℝ) := by positivity
  have e2 : 2 / (D : ℝ) = 1 / D + 1 / D := by ring
  have h := norm_deriv_le_of_forall_mem_sphere_norm_le (c := u) (R := 1 / (D : ℝ))
    (C := 259 * (1 + D) + 30 * cox) (f := zH cox) hR
    (diffContOnCl_of_re (analytic_zH cox) hR (by linarith))
    (fun v hv => norm_zH_le cox hD (by
      have := re_ge_of_dist (mem_sphere.mp hv).le
      linarith))
  refine h.trans_eq ?_
  field_simp

theorem norm_deriv2_zH_le (cox : ℕ) {D : ℕ} (hD : 0 < D) {z : ℂ}
    (hz : 12 + 3 / (D : ℝ) ≤ z.re) :
    ‖deriv (deriv (zH cox)) z‖ ≤ (259 * (1 + D) + 30 * cox) * D * D := by
  have hD' : (0 : ℝ) < D := by exact_mod_cast hD
  have hR : (0 : ℝ) < 1 / (D : ℝ) := by positivity
  have e3 : 3 / (D : ℝ) = 2 / D + 1 / D := by ring
  have h := norm_deriv_le_of_forall_mem_sphere_norm_le (c := z) (R := 1 / (D : ℝ))
    (C := (259 * (1 + D) + 30 * cox) * D) (f := deriv (zH cox)) hR
    (diffContOnCl_of_re (analytic_zH cox).deriv hR (by
      have : (0 : ℝ) < 2 / (D : ℝ) := by positivity
      linarith))
    (fun v hv => norm_deriv_zH_le cox hD (by
      have := re_ge_of_dist (mem_sphere.mp hv).le
      linarith))
  refine h.trans_eq ?_
  field_simp

/-! ## The balls -/

/-- Ball for `L(Δ, s)` at `s = w + 11`, `g n` enclosing `n^(-w)`. -/
def tBallN (p Nt : ℕ) (g : ℕ → Ball) : Ball :=
  widen p (sumB (fun n => mul p (ofInt p (tauZ' n)) (divNat (g n) (n ^ 11))) Nt) 6 (25 * Nt ^ 5)

theorem mem_tBallN {p N Nt : ℕ} (hNt : 1 ≤ Nt) (hNt100 : Nt ≤ 100) (hNtN : Nt ≤ N) {w : ℂ}
    (hre : 1 < w.re) {g : ℕ → Ball}
    (hg : ∀ n, 1 ≤ n → n ≤ N → Mem p (g n) ((n : ℂ) ^ (-w))) :
    Mem p (tBallN p Nt g) (LSeries tau (w + 11)) := by
  set s : ℂ := w + 11 with hs
  have hsre : s.re = w.re + 11 := by simp [hs]
  have hgs : ∀ n, 1 ≤ n → n ≤ N → Mem p (divNat (g n) (n ^ 11)) ((n : ℂ) ^ (-s)) := by
    intro n h1 h2
    have h := (hg n h1 h2).divNat (m := n ^ 11) (pow_pos (by omega) _)
    have hn0 : (n : ℂ) ≠ 0 := by exact_mod_cast (by omega : n ≠ 0)
    have e : (n : ℂ) ^ (-s) = (n : ℂ) ^ (-w) / ((n ^ 11 : ℕ) : ℂ) := by
      rw [hs, neg_add, ← sub_eq_add_neg, Complex.cpow_sub _ _ hn0,
        show (11 : ℂ) = ((11 : ℕ) : ℂ) by norm_num, Complex.cpow_natCast, Nat.cast_pow]
    rw [e]
    exact h
  have hT := mem_sumB (p := p) (g := fun n => mul p (ofInt p (tauZ' n)) (divNat (g n) (n ^ 11)))
    (z := fun n => (tauZ' n : ℂ) * (n : ℂ) ^ (-s)) Nt
    (fun n h1 h2 => (mem_ofInt p (tauZ' n)).mul (hgs n h1 (by omega)))
  have eT := norm_tau_tail_gen hNt (s := s) (by rw [hsre]; linarith)
  rw [sum_term_tau_gen hNt100] at eT
  unfold tBallN
  exact mem_widen (z := LSeries tau s) hT (num := 6) (den := 25 * Nt ^ 5)
    (by positivity) (by push_cast; exact eT)

/-- Ball for `zH cox` at `s = w + 11`, `w = (a + b i)/d`, `g n` enclosing `n^(-w)`. -/
def zBallH (p N Nt Ms Mw cox : ℕ) (a b : ℤ) (d : ℕ) (g : ℕ → Ball) : Ball :=
  add (zBallN p N Nt Ms Mw a b d g) (mul p (ofInt p (24 * (cox : ℤ))) (tBallN p Nt g))

theorem mem_zBallH {p N Nt Ms Mw : ℕ} (cox : ℕ) (hN : 0 < N) (hNt : 1 ≤ Nt)
    (hNt100 : Nt ≤ 100) (hNtN : Nt ≤ N) (a b : ℤ) {d : ℕ} (hd : 0 < d) {w : ℂ}
    (hw : w = ((a : ℂ) + (b : ℂ) * I) / (d : ℂ)) (hre : 1 < w.re)
    (hq : 0 < (a - (d : ℤ)) * (a - d) + b * b)
    (hq' : 0 < (a + 11 * d - (d : ℤ)) * (a + 11 * d - d) + b * b)
    (hMw : a.natAbs + b.natAbs ≤ Mw * d) (hMs : (a + 11 * d).natAbs + b.natAbs ≤ Ms * d)
    {g : ℕ → Ball} (hg : ∀ n, 1 ≤ n → n ≤ N → Mem p (g n) ((n : ℂ) ^ (-w))) :
    Mem p (zBallH p N Nt Ms Mw cox a b d g) (zH cox (w + 11)) := by
  have h1 := mem_zBallN (p := p) hN hNt hNt100 hNtN a b hd hw hre hq hq' hMw hMs hg
  have h2 := (mem_ofInt p (24 * (cox : ℤ))).mul (mem_tBallN hNt hNt100 hNtN hre hg)
  have e : zH cox (w + 11) =
      LSeries leechCoeff (w + 11) + ((24 * (cox : ℤ) : ℤ) : ℂ) * LSeries tau (w + 11) := by
    unfold zH
    push_cast
    ring
  unfold zBallH
  rw [e]
  exact h1.add h2

/-! ## The certificate -/

/-- The bound on the second derivative of `zH cox`: `(259 (1 + Dd) + 30 cox) Dd²`. -/
def MH (cox : ℕ) (C : ZeroCert) : ℕ := (259 * (1 + C.Dd) + 30 * cox) * C.Dd * C.Dd

/-- The certificate for `zH cox`: the side conditions of `ZeroCert.shape`, the final inequality
with the bound `MH`, the two power tables, the two values and the value and slope tests. -/
def certOKH (cox : ℕ) (C : ZeroCert) : Bool :=
  C.shape &&
  decide ((1 : ℚ) / C.Ed < ((C.αn : ℚ) / C.αd
      - ((MH cox C : ℚ) / C.Rd + ((MH cox C : ℚ) / C.Hd + (C.ηn : ℚ) / C.ηd))) / C.Rd) &&
  powsGo 100 30 (C.A - 11 * C.D) C.B C.D (stepsAll.take C.N) [] fun l0 =>
  powsGo 100 30 (C.A - 11 * C.D + C.q) C.B C.D (stepsAll.take C.N) [] fun l1 =>
  force (zBallH 100 C.N C.Nt C.Ms C.Mw cox (C.A - 11 * C.D) C.B C.D
    fun n => l0.getD (n - 1) ⟨0, 0, 0⟩) fun B0 =>
  force (zBallH 100 C.N C.Nt C.Ms C.Mw cox (C.A - 11 * C.D + C.q) C.B C.D
    fun n => l1.getD (n - 1) ⟨0, 0, 0⟩) fun B1 =>
  valOKG C.Ed B0 && slopeOKG C (slopeBallG C.Hd B0 B1)

/-- **Zero certificate for `zH cox`.** If `certOKH cox C` holds, the closed disk of centre
`(A + B i)/D` and radius `1/Rd` lies in the half-plane `Re s > 12`, and `zH cox` has exactly one
zero in it; that zero lies in the open disk. -/
theorem zero_of_certH (cox : ℕ) (C : ZeroCert) (hC : certOKH cox C = true) :
    (∀ y ∈ closedBall (((C.A : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ)) (1 / (C.Rd : ℝ)), 12 < y.re) ∧
    ∃ z : ℂ, ‖z - ((C.A : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ)‖ < 1 / (C.Rd : ℝ) ∧
      zH cox z = 0 ∧
      ∀ y ∈ closedBall (((C.A : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ)) (1 / (C.Rd : ℝ)),
        zH cox y = 0 → y = z := by
  unfold certOKH at hC
  simp only [Bool.and_eq_true] at hC
  obtain ⟨⟨hsh, hfinH⟩, hrest⟩ := hC
  have hfin := of_decide_eq_true hfinH
  unfold ZeroCert.shape at hsh
  obtain ⟨hD, hq, hqH, hRd, hDd, hEd, hηd, hαd, hNt1, hNt100, hNtN, hNsteps, hdisk, hstep,
    hq0, hq1, hq0', hq1', hMw0, hMw1, hMs0, hMs1, -⟩ := of_decide_eq_true hsh
  set a0 : ℤ := C.A - 11 * C.D with ha0
  set a1 : ℤ := C.A - 11 * C.D + C.q with ha1
  set w0 : ℂ := ((a0 : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ) with hw0
  set w1 : ℂ := ((a1 : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ) with hw1
  set c : ℂ := ((C.A : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ) with hc
  have hDR : (0 : ℝ) < C.D := by exact_mod_cast hD
  have hDC : (C.D : ℂ) ≠ 0 := by exact_mod_cast hD.ne'
  have hDdR : (0 : ℝ) < C.Dd := by exact_mod_cast hDd
  have hRdR : (0 : ℝ) < C.Rd := by exact_mod_cast hRd
  have hEdR : (0 : ℝ) < C.Ed := by exact_mod_cast hEd
  have hHd : 0 < C.Hd := by
    rcases Nat.eq_zero_or_pos C.Hd with h | h
    · rw [h, mul_zero] at hqH; omega
    · exact h
  have hHdR : (0 : ℝ) < C.Hd := by exact_mod_cast hHd
  -- real forms of the rational conditions
  have hdiskR : 3 / (C.Dd : ℝ) ≤ ((C.A : ℝ) - 12 * C.D) / C.D - 1 / C.Rd := by
    have h := (Rat.cast_le (K := ℝ)).mpr hdisk
    push_cast at h
    exact h
  have hstepR : 3 / (C.Dd : ℝ) ≤ ((C.A : ℝ) - 12 * C.D) / C.D - 1 / C.Hd := by
    have h := (Rat.cast_le (K := ℝ)).mpr hstep
    push_cast at h
    exact h
  have hfinR : (1 : ℝ) / C.Ed < ((C.αn : ℝ) / C.αd
      - ((MH cox C : ℝ) / C.Rd + ((MH cox C : ℝ) / C.Hd + (C.ηn : ℝ) / C.ηd))) / C.Rd := by
    have h := (Rat.cast_lt (K := ℝ)).mpr hfin
    push_cast at h
    exact h
  have hcre : c.re = (C.A : ℝ) / C.D := re_of_parts _ _ _
  have hcre' : ((C.A : ℝ) - 12 * C.D) / C.D = c.re - 12 := by
    rw [hcre]; field_simp
  rw [hcre'] at hdiskR hstepR
  -- the two points
  have hcw0 : w0 + 11 = c := by
    rw [hw0, hc, ha0]; push_cast; field_simp; ring
  have hhq : (((1 / (C.Hd : ℝ)) : ℝ) : ℂ) = (C.q : ℂ) / (C.D : ℂ) := by
    have hqHR : (C.q : ℝ) * C.Hd = C.D := by exact_mod_cast hqH
    have : (1 / (C.Hd : ℝ)) = (C.q : ℝ) / C.D := by rw [← hqHR]; field_simp
    rw [this]; push_cast; ring
  have hcw1 : w1 + 11 = c + ((1 / (C.Hd : ℝ) : ℝ) : ℂ) := by
    rw [hhq, hw1, hc, ha1]; push_cast; field_simp; ring
  have hw0re : 1 < w0.re := by
    have : w0.re = c.re - 11 := by rw [← hcw0]; simp
    have : (0 : ℝ) < 3 / (C.Dd : ℝ) := by positivity
    have : (0 : ℝ) < 1 / (C.Rd : ℝ) := by positivity
    linarith
  have hw1re : 1 < w1.re := by
    have : w1.re = c.re - 11 + 1 / C.Hd := by
      have e1 : w1 = c + ((1 / (C.Hd : ℝ) : ℝ) : ℂ) - 11 := by rw [← hcw1]; ring
      rw [e1]; simp; ring
    have : (0 : ℝ) < 1 / (C.Hd : ℝ) := by positivity
    have : (0 : ℝ) < 3 / (C.Dd : ℝ) := by positivity
    have : (0 : ℝ) < 1 / (C.Rd : ℝ) := by positivity
    linarith
  have hg0 : ∀ t : ℂ, Good 100 t [] := fun t i hi => by simp at hi
  obtain ⟨l0, g0, len0, k0⟩ := powsGo_spec (p := 100) (Ne := 30) (by norm_num) a0 C.B
    hD (t := w0) hw0 _ [] _ (hg0 w0) hrest
  obtain ⟨l1, g1, len1, k1⟩ := powsGo_spec (p := 100) (Ne := 30) (by norm_num) a1 C.B
    hD (t := w1) hw1 _ [] _ (hg0 w1) k0
  simp only [force_eq, Bool.and_eq_true] at k1
  have hlen : (stepsAll.take C.N).length = C.N := by
    rw [List.length_take]; omega
  rw [List.length_nil, Nat.zero_add, hlen] at len0 len1
  have get : ∀ (l : List Ball) (t : ℂ), Good 100 t l → l.length = C.N →
      ∀ n, 1 ≤ n → n ≤ C.N → Mem 100 (l.getD (n - 1) ⟨0, 0, 0⟩) ((n : ℂ) ^ (-t)) := by
    intro l t hg hl n h1 h2
    have := hg (n - 1) (by omega)
    rwa [Nat.sub_add_cancel h1] at this
  have hN : 0 < C.N := by omega
  have z0 := mem_zBallH (p := 100) cox hN hNt1 hNt100 hNtN a0 C.B hD hw0 hw0re hq0 hq0' hMw0
    hMs0 (get l0 w0 g0 len0)
  have z1 := mem_zBallH (p := 100) cox hN hNt1 hNt100 hNtN a1 C.B hD hw1 hw1re hq1 hq1' hMw1
    hMs1 (get l1 w1 g1 len1)
  rw [hcw0] at z0
  rw [hcw1] at z1
  set h : ℝ := 1 / (C.Hd : ℝ) with hh
  have hh0 : 0 < h := by rw [hh]; positivity
  set r : ℝ := 1 / (C.Rd : ℝ) with hr
  have hr0 : 0 < r := by rw [hr]; positivity
  set M : ℝ := (MH cox C : ℝ) with hM
  have hMeq : M = (259 * (1 + (C.Dd : ℝ)) + 30 * cox) * C.Dd * C.Dd := by
    rw [hM]; unfold MH; push_cast; ring
  have hM0 : 0 ≤ M := by rw [hMeq]; positivity
  have hreg : ∀ z : ℂ, ∀ R : ℝ, R ≤ max r h → dist z c ≤ R → 12 + 3 / (C.Dd : ℝ) ≤ z.re := by
    intro z R hR hz
    have := re_ge_of_dist hz
    rcases le_total r h with hrh | hrh
    · rw [max_eq_right hrh] at hR; linarith
    · rw [max_eq_left hrh] at hR; linarith
  have h2bd : ∀ z : ℂ, 12 + 3 / (C.Dd : ℝ) ≤ z.re → ‖deriv (deriv (zH cox)) z‖ ≤ M :=
    fun z hz => by rw [hMeq]; exact norm_deriv2_zH_le cox hDd hz
  have h12 : ∀ z : ℂ, 12 + 3 / (C.Dd : ℝ) ≤ z.re → 12 < z.re := fun z hz => by
    have : (0 : ℝ) < 3 / (C.Dd : ℝ) := by positivity
    linarith
  -- value and slope
  have hval := norm_value_leG hEd z0 k1.1
  have hDsl : Mem 100 (slopeBallG C.Hd (zBallH 100 C.N C.Nt C.Ms C.Mw cox a0 C.B C.D
        fun n => l0.getD (n - 1) ⟨0, 0, 0⟩) (zBallH 100 C.N C.Nt C.Ms C.Mw cox a1 C.B C.D
        fun n => l1.getD (n - 1) ⟨0, 0, 0⟩))
      ((zH cox (c + h) + -zH cox c) * ((C.Hd : ℤ) : ℂ)) :=
    (z1.add (mem_neg z0)).mul (mem_ofInt 100 C.Hd)
  obtain ⟨a, ha, hα⟩ := slope_dataG C hηd hαd hDsl k1.2
  have han : AnalyticOnNhd ℂ (zH cox) (closedBall c h) := fun z hz =>
    analytic_zH cox z (h12 z (hreg z h (le_max_right r h) (mem_closedBall.mp hz)))
  have h2 : ∀ z ∈ closedBall c h, ‖deriv (deriv (zH cox)) z‖ ≤ M :=
    fun z hz => h2bd z (hreg z h (le_max_right r h) (mem_closedBall.mp hz))
  have hs := norm_slope_sub_le hh0 hM0 han h2
  have hhC : (h : ℂ) ≠ 0 := by exact_mod_cast hh0.ne'
  have hinv : ((C.Hd : ℤ) : ℂ) = (h : ℂ)⁻¹ := by
    rw [hh]; push_cast; rw [one_div, inv_inv]
  have hslope : ‖deriv (zH cox) c -
      (zH cox (c + h) + -zH cox c) * ((C.Hd : ℤ) : ℂ)‖ ≤ M * h := by
    have e : deriv (zH cox) c - (zH cox (c + h) + -zH cox c) * ((C.Hd : ℤ) : ℂ)
        = -((zH cox (c + h) - zH cox c - deriv (zH cox) c * h) / h) := by
      rw [hinv]
      field_simp
      ring
    rw [e, _root_.norm_neg, norm_div, Complex.norm_real, Real.norm_of_nonneg hh0.le,
      div_le_iff₀ hh0]
    exact hs
  set η : ℝ := M * h + (C.ηn : ℝ) / C.ηd with hη
  have hηa : ‖deriv (zH cox) c - a‖ ≤ η :=
    (norm_sub_le_norm_sub_add_norm_sub _ _ a).trans (add_le_add hslope ha)
  set K : ℝ := M * r + η with hK
  have hanb : AnalyticOnNhd ℂ (zH cox) (ball c r) := fun y hy =>
    analytic_zH cox y (h12 y (hreg y r (le_max_left r h) (mem_ball.mp hy).le))
  have hKb : ∀ z ∈ ball c r, ‖deriv (zH cox) z - a‖ ≤ K := by
    intro z hz
    have h1 : ‖deriv (zH cox) z - deriv (zH cox) c‖ ≤ M * ‖z - c‖ :=
      (convex_ball c r).norm_image_sub_le_of_norm_deriv_le (𝕜 := ℂ)
        (fun y hy => (hanb.deriv y hy).differentiableAt)
        (fun y hy => h2bd y (hreg y r (le_max_left r h) (mem_ball.mp hy).le))
        (mem_ball_self hr0) hz
    have h3 : ‖z - c‖ ≤ r := by rw [← dist_eq_norm]; exact (mem_ball.mp hz).le
    calc ‖deriv (zH cox) z - a‖
        = ‖(deriv (zH cox) z - deriv (zH cox) c) + (deriv (zH cox) c - a)‖ := by ring_nf
      _ ≤ ‖deriv (zH cox) z - deriv (zH cox) c‖ + ‖deriv (zH cox) c - a‖ := norm_add_le _ _
      _ ≤ M * r + η := add_le_add (h1.trans (mul_le_mul_of_nonneg_left h3 hM0)) hηa
  have hfin' : 1 / (C.Ed : ℝ) < ((C.αn : ℝ) / C.αd - K) * r := by
    have e : ((C.αn : ℝ) / C.αd - K) * r = ((C.αn : ℝ) / C.αd
        - ((MH cox C : ℝ) / C.Rd + ((MH cox C : ℝ) / C.Hd + (C.ηn : ℝ) / C.ηd))) / C.Rd := by
      simp only [hK, hη, hr, hh, hM]
      ring
    rw [e]
    exact hfinR
  have hε0 : (0 : ℝ) < 1 / (C.Ed : ℝ) := by positivity
  have hKα : K < (C.αn : ℝ) / C.αd := by
    by_contra hcon
    have := mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (not_lt.mp hcon)) hr0.le
    linarith
  have hKa : K < ‖a‖ := lt_of_lt_of_le hKα hα
  have hε : 1 / (C.Ed : ℝ) < (‖a‖ - K) * r :=
    lt_of_lt_of_le hfin' (mul_le_mul_of_nonneg_right (by linarith) hr0.le)
  have h12c : 12 < c.re - r := by
    have : (0 : ℝ) < 3 / (C.Dd : ℝ) := by positivity
    rw [hr]
    linarith
  obtain ⟨z, -, h0, hd, hu⟩ := exists_unique_zero_of_deriv_approx
    (diffContOnCl_of_re (analytic_zH cox) hr0 h12c) hr0 hval hKb hKa hε.le
  have hgap : 0 < ‖a‖ - K := sub_pos.mpr hKa
  have hlt : ‖z - c‖ < r :=
    calc ‖z - c‖ ≤ 1 / (C.Ed : ℝ) / (‖a‖ - K) := hd
      _ < r := by
        rw [div_lt_iff₀ hgap]
        linarith
  exact ⟨fun y hy => lt_of_lt_of_le h12c (re_ge_of_dist (mem_closedBall.mp hy)), z, hlt, h0, hu⟩

/-! ## Niemeier lattices -/

/-- **Zero certificate for a Niemeier lattice with roots.** If `certOKH h C` holds for the
Coxeter number `h` of the lattice, its Dirichlet series has exactly one zero in the closed disk
of centre `(A + B i)/D` and radius `1/Rd`, and the zero lies in the open disk. That the whole
disk lies in the half-plane of absolute convergence is `cert_disk_re`. -/
theorem niemeier_zero_of_cert (r : RootfulNiemeierType) (C : ZeroCert)
    (hC : certOKH r.coxeterNumber C = true) :
    ∃ z : ℂ, ‖z - ((C.A : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ)‖ < 1 / (C.Rd : ℝ) ∧
      12 < z.re ∧
      LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) z = 0 ∧
      ∀ y ∈ closedBall (((C.A : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ)) (1 / (C.Rd : ℝ)),
        LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) y = 0 → y = z := by
  obtain ⟨hre, z, hz, h0, hu⟩ := zero_of_certH r.coxeterNumber C hC
  have hz12 : 12 < z.re := hre z (mem_closedBall.mpr (by rw [dist_eq_norm]; exact hz.le))
  refine ⟨z, hz, hz12, ?_, fun y hy hy0 => hu y hy ?_⟩
  · rw [niemeier_LSeries_eq_zH r hz12]
    exact h0
  · rw [niemeier_LSeries_eq_zH r (hre y hy)] at hy0
    exact hy0

/-- **The disk of a certificate lies in the half-plane of absolute convergence.** -/
theorem cert_disk_re (cox : ℕ) (C : ZeroCert) (hC : certOKH cox C = true) :
    ∀ y ∈ closedBall (((C.A : ℂ) + (C.B : ℂ) * I) / (C.D : ℂ)) (1 / (C.Rd : ℝ)), 12 < y.re :=
  (zero_of_certH cox C hC).1

/-! ## The lattice `A₁²⁴`: two zeros -/

/-- First zero. Centre `12.366224027679 + 14.008192766625 i`, radius `10⁻⁶`, step `1/78125`,
sup bound on `Re s ≥ 12 + 1/9`, value bound `1/200000`, slope modulus at least `73/2`, slope
radius at most `1/2`, Euler–Maclaurin cut 40, `τ` cut 30. -/
def certA1 : ZeroCert :=
  { A := 12366224027679, B := 14008192766625, D := 1000000000000, q := 12800000, Hd := 78125,
    Rd := 1000000, Dd := 9, Ed := 200000,
    ηn := 1, ηd := 2, αn := 73, αd := 2,
    N := 40, Nt := 30, Ms := 27, Mw := 16 }

theorem certA1_ok : certOKH 2 certA1 = true := by decide +kernel

/-- Second zero. Centre `12.100399082433666 + 168.991008299453984 i`, radius `10⁻⁷`, step
`1/31250000`, sup bound on `Re s ≥ 12 + 1/30`, value bound `10⁻⁷`, slope modulus at least 45,
slope radius at most 1, Euler–Maclaurin cut 300, `τ` cut 100. -/
def certA1High : ZeroCert :=
  { A := 12100399082433666, B := 168991008299453984, D := 1000000000000000, q := 32000000,
    Hd := 31250000, Rd := 10000000, Dd := 30, Ed := 10000000,
    ηn := 1, ηd := 1, αn := 45, αd := 1,
    N := 300, Nt := 100, Ms := 182, Mw := 171 }

theorem certA1High_ok : certOKH 2 certA1High = true := by decide +kernel

/-- **The Dirichlet series of the Niemeier lattice `A₁²⁴` has exactly one zero in the closed
disk of centre `12.366224027679 + 14.008192766625 i` and radius `10⁻⁶`.** It lies in the open
disk, in the half-plane of absolute convergence. -/
theorem a1_zero : ∃ z : ℂ,
    ‖z - ((12366224027679 : ℤ) + ((14008192766625 : ℤ) : ℂ) * I) / ((1000000000000 : ℕ) : ℂ)‖
        < 1 / ((1000000 : ℕ) : ℝ) ∧
      12 < z.re ∧
      LSeries (fun n : ℕ =>
        (RootfulNiemeierType.a1TwentyFourth.lattice.representationNumber (2 * n) : ℂ)) z = 0 ∧
      ∀ y ∈ closedBall (((12366224027679 : ℤ) + ((14008192766625 : ℤ) : ℂ) * I) /
          ((1000000000000 : ℕ) : ℂ)) (1 / ((1000000 : ℕ) : ℝ)),
        LSeries (fun n : ℕ =>
          (RootfulNiemeierType.a1TwentyFourth.lattice.representationNumber (2 * n) : ℂ)) y = 0 →
          y = z :=
  niemeier_zero_of_cert RootfulNiemeierType.a1TwentyFourth certA1 certA1_ok

/-- The first disk lies in `Re s > 12`. -/
theorem a1_disk_re :
    ∀ y ∈ closedBall (((12366224027679 : ℤ) + ((14008192766625 : ℤ) : ℂ) * I) /
        ((1000000000000 : ℕ) : ℂ)) (1 / ((1000000 : ℕ) : ℝ)), 12 < y.re :=
  cert_disk_re _ certA1 certA1_ok

/-- **The Dirichlet series of `A₁²⁴` has exactly one zero in the closed disk of centre
`12.100399082433666 + 168.991008299453984 i` and radius `10⁻⁷`.** This is the candidate that a
floating-point search had reported near `12.1004 + 168.991 i`. -/
theorem a1_zero_high : ∃ z : ℂ,
    ‖z - ((12100399082433666 : ℤ) + ((168991008299453984 : ℤ) : ℂ) * I) /
        ((1000000000000000 : ℕ) : ℂ)‖ < 1 / ((10000000 : ℕ) : ℝ) ∧
      12 < z.re ∧
      LSeries (fun n : ℕ =>
        (RootfulNiemeierType.a1TwentyFourth.lattice.representationNumber (2 * n) : ℂ)) z = 0 ∧
      ∀ y ∈ closedBall (((12100399082433666 : ℤ) + ((168991008299453984 : ℤ) : ℂ) * I) /
          ((1000000000000000 : ℕ) : ℂ)) (1 / ((10000000 : ℕ) : ℝ)),
        LSeries (fun n : ℕ =>
          (RootfulNiemeierType.a1TwentyFourth.lattice.representationNumber (2 * n) : ℂ)) y = 0 →
          y = z :=
  niemeier_zero_of_cert RootfulNiemeierType.a1TwentyFourth certA1High certA1High_ok

/-- The second disk lies in `Re s > 12`. -/
theorem a1_high_disk_re :
    ∀ y ∈ closedBall (((12100399082433666 : ℤ) + ((168991008299453984 : ℤ) : ℂ) * I) /
        ((1000000000000000 : ℕ) : ℂ)) (1 / ((10000000 : ℕ) : ℝ)), 12 < y.re :=
  cert_disk_re _ certA1High certA1High_ok

/-- From a disk to a box. -/
lemma box_of_disk {z : ℂ} {u v : ℤ} {d : ℕ} {ρ : ℝ}
    (h : ‖z - ((u : ℂ) + (v : ℂ) * I) / (d : ℂ)‖ < ρ) :
    (u : ℝ) / d - ρ < z.re ∧ z.re < (u : ℝ) / d + ρ ∧
      (v : ℝ) / d - ρ < z.im ∧ z.im < (v : ℝ) / d + ρ := by
  have hre := (Complex.abs_re_le_norm (z - ((u : ℂ) + (v : ℂ) * I) / (d : ℂ))).trans_lt h
  have him := (Complex.abs_im_le_norm (z - ((u : ℂ) + (v : ℂ) * I) / (d : ℂ))).trans_lt h
  rw [Complex.sub_re, re_of_parts, abs_lt] at hre
  rw [Complex.sub_im, im_of_parts, abs_lt] at him
  exact ⟨by linarith [hre.1], by linarith [hre.2], by linarith [him.1], by linarith [him.2]⟩

/-- **A zero of the Dirichlet series of `A₁²⁴` in a box, height 14.** -/
theorem a1_zero_box : ∃ s : ℂ, 12.366222 < s.re ∧ s.re < 12.366226 ∧
    14.008191 < s.im ∧ s.im < 14.008194 ∧
    LSeries (fun n : ℕ =>
      (RootfulNiemeierType.a1TwentyFourth.lattice.representationNumber (2 * n) : ℂ)) s = 0 := by
  obtain ⟨z, hz, -, h0, -⟩ := a1_zero
  obtain ⟨h1, h2, h3, h4⟩ := box_of_disk hz
  norm_num at h1 h2 h3 h4
  refine ⟨z, ?_, ?_, ?_, ?_, h0⟩ <;> norm_num <;> linarith

/-- **A zero of the Dirichlet series of `A₁²⁴` in a box, height 169.** -/
theorem a1_zero_high_box : ∃ s : ℂ, 12.1003989 < s.re ∧ s.re < 12.1003993 ∧
    168.9910081 < s.im ∧ s.im < 168.9910085 ∧
    LSeries (fun n : ℕ =>
      (RootfulNiemeierType.a1TwentyFourth.lattice.representationNumber (2 * n) : ℂ)) s = 0 := by
  obtain ⟨z, hz, -, h0, -⟩ := a1_zero_high
  obtain ⟨h1, h2, h3, h4⟩ := box_of_disk hz
  norm_num at h1 h2 h3 h4
  refine ⟨z, ?_, ?_, ?_, ?_, h0⟩ <;> norm_num <;> linarith

/-- At a zero of the series of `A₁²⁴` in `Re s > 12`, the Leech series does not vanish, nor does
the series of a Niemeier lattice whose Coxeter number is not 2. -/
theorem a1_zero_not_shared {s : ℂ} (h12 : 12 < s.re)
    (h0 : LSeries (fun n : ℕ =>
      (RootfulNiemeierType.a1TwentyFourth.lattice.representationNumber (2 * n) : ℂ)) s = 0) :
    LSeries (fun n : ℕ => (leechLattice.representationNumber (2 * n) : ℂ)) s ≠ 0 ∧
    ∀ r : RootfulNiemeierType, r.coxeterNumber ≠ 2 →
      LSeries (fun n : ℕ => (r.lattice.representationNumber (2 * n) : ℂ)) s ≠ 0 :=
  ⟨fun hL => niemeier_ne_zero_of_leech_zero RootfulNiemeierType.a1TwentyFourth h12 hL h0,
    fun r hr hr0 => niemeier_no_common_zero r RootfulNiemeierType.a1TwentyFourth
      (fun e => hr e) h12 ⟨hr0, h0⟩⟩

end DualScale.Niemeier.ComplexZero

open DualScale.Niemeier.ComplexZero in
#print axioms norm_zH_le
open DualScale.Niemeier.ComplexZero in
#print axioms mem_zBallH
open DualScale.Niemeier.ComplexZero in
#print axioms zero_of_certH
open DualScale.Niemeier.ComplexZero in
#print axioms niemeier_zero_of_cert
open DualScale.Niemeier.ComplexZero in
#print axioms cert_disk_re
open DualScale.Niemeier.ComplexZero in
#print axioms certA1_ok
open DualScale.Niemeier.ComplexZero in
#print axioms certA1High_ok
open DualScale.Niemeier.ComplexZero in
#print axioms a1_zero
open DualScale.Niemeier.ComplexZero in
#print axioms a1_zero_high
open DualScale.Niemeier.ComplexZero in
#print axioms a1_disk_re
open DualScale.Niemeier.ComplexZero in
#print axioms a1_high_disk_re
open DualScale.Niemeier.ComplexZero in
#print axioms a1_zero_box
open DualScale.Niemeier.ComplexZero in
#print axioms a1_zero_high_box
open DualScale.Niemeier.ComplexZero in
#print axioms a1_zero_not_shared
