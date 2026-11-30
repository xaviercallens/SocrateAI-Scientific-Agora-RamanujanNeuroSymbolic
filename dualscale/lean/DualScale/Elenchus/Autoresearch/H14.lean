import Mathlib.Tactic
import Mathlib.RingTheory.PowerSeries.Basic
import Mathlib.NumberTheory.ArithmeticFunction.Misc

/-!
# H14 (a): the K3 elliptic genus coefficients c(D) are divisible by 5 when 5 divides D

Plan: docs/elenchus/autoresearch/SELECTION_FINAL.md section 3, hypotheses/H14.md, deep/H14.md.

## Objects (all formal power series in `q`, no complex analysis)

* `theta f = q d/dq f`, coefficientwise `n * f_n` (`theta`).
* `heatOp l f = 4 * theta f - l^2 * f`. For a Jacobi-type array `c : ℤ → ℤ` (coefficient of
  `q^n y^l` is `c (4 n - l^2)`), the `l`-th slice is `slice c l = ∑ c(4n - l^2) q^n`, and
  `heatOp l` multiplies the coefficient of `q^n` by `D = 4 n - l^2`.
* `E2 = 1 - 24 ∑ σ(n) q^n`, `E4 = 1 + 240 ∑ σ₃(n) q^n` (σ_k(n) = sum of k-th powers of the
  divisors of n, `sigmaSeries`).

## What is proved (no `sorry`, no axiom, no `native_decide`)

`H14a_conditional`: let `c d : ℤ → ℤ` (`c` = coefficients of Z_K3 = 2 φ_{0,1}, `d` those of
φ_{-2,1}; but ANY pair satisfying the two hypotheses works). Assume
* `hheat` (heat identity, Eichler–Zagier type): for every `l : ℤ`,
  `6 * heatOp l (slice c l) = -(E2 * slice c l) - 5 * (E4 * slice d l)` in `ℤ⟦q⟧`;
* `hram` (Ramanujan's derivative identity): `12 * theta E2 = E2^2 - E4` in `ℤ⟦q⟧`.
Then for all `n : ℕ`, `l : ℤ`: `5 ∣ 4 n - l^2  →  5 ∣ c (4 n - l^2)`.
`H14a_conditional_pos` restates it as: for every integer `D > 0` with `D % 4 = 0 or 3` and `5 ∣ D`,
`5 ∣ c D`.

The proof is the hand proof of deep/H14.md section 3, formalised in full: reduce mod 5
(`6 = 1`, `5 E4 Y = 0`), write `L^k X = g_k(E2) X`, use `theta E2 = 3 (E2^2 - 1)` (mod 5,
`E4 = 1`), get `g_4 = 1`, hence `(D^4 - 1) c(D) = 0 (mod 5)`, hence `5 ∣ D → 5 ∣ c(D)`.
The mod-5 algebra (`L^4 X = X`) is `heat_pow_four`, proved abstractly for any `x, t` in
`(ZMod 5)⟦q⟧` with `L x = -t x` and `theta t = 3 (t^2 - 1)`.

## What is NOT proved

* The heat identity `hheat` and Ramanujan's identity `hram` are hypotheses (R1: explicit
  parameters, no axiom). They are classical (Eichler–Zagier / Dewar–Richter; Ramanujan 1916) but
  NOT proved here, and neither is the fact that the actual K3 coefficients satisfy them; `hheat`
  was checked on a finite range only: `heat_identity_finite_check` verifies the coefficients
  `n < 20`, `l ∈ {0,1}` on exact K3 data (Python-generated literals `cList`, `dList`, `D ≤ 80`),
  which shows `hheat` is satisfiable, nothing more.
* `claimA_of_identities` derives `ClaimA c` (all D > 0) from the two identities plus the support
  condition `c D = 0` for `D ≡ 1, 2 (mod 4)` (true for Jacobi coefficients, an extra hypothesis).
* `hheat` only mentions `d` through `5 * (E4 * slice d l)`; it is used (the term vanishes mod 5)
  but `d` plays no other role.
* Claims (b), (c), (d) of H14 (3-adic and 2-adic laws) are only stated as `Prop`s
  (`ClaimB`, `ClaimC`, `ClaimD`); they are OPEN (finite evidence only, D < 12000).
* Nothing here is a novelty claim: (a) is an instance of the Dewar–Richter criterion
  `L^{p-1} φ = φ (mod p)`.
-/

namespace DualScale.Elenchus.Autoresearch.H14

open PowerSeries

noncomputable section

/-- `θ = q d/dq` on formal power series. -/
def theta {R : Type*} [CommRing R] (f : PowerSeries R) : PowerSeries R :=
  PowerSeries.mk fun n => (n : R) * coeff n f

/-- Heat operator on the `l`-th slice: multiplies the coefficient of `q^n` by `4n - l^2`. -/
def heatOp {R : Type*} [CommRing R] (l : ℤ) (f : PowerSeries R) : PowerSeries R :=
  4 * theta f - C (((l ^ 2 : ℤ)) : R) * f

/-- The `l`-th slice `∑_n c(4n - l^2) q^n` of an array indexed by the discriminant. -/
def slice (c : ℤ → ℤ) (l : ℤ) : PowerSeries ℤ :=
  PowerSeries.mk fun n => c (4 * (n : ℤ) - l ^ 2)

/-- `∑_{n ≥ 1} σ_k(n) q^n`. -/
def sigmaSeries (k : ℕ) : PowerSeries ℤ :=
  PowerSeries.mk fun n => if n = 0 then 0 else ∑ e ∈ n.divisors, (e : ℤ) ^ k

/-- `E2 = 1 - 24 ∑ σ(n) q^n`. -/
def E2 : PowerSeries ℤ := 1 - C 24 * sigmaSeries 1

/-- `E4 = 1 + 240 ∑ σ₃(n) q^n`. -/
def E4 : PowerSeries ℤ := 1 + C 240 * sigmaSeries 3

section theta
variable {R : Type*} [CommRing R]

theorem theta_add (f g : PowerSeries R) : theta (f + g) = theta f + theta g := by
  ext n; simp [theta, mul_add]

theorem theta_sub (f g : PowerSeries R) : theta (f - g) = theta f - theta g := by
  ext n; simp [theta, mul_sub]

theorem theta_neg (f : PowerSeries R) : theta (-f) = -theta f := by
  ext n; simp [theta]

theorem theta_mul (f g : PowerSeries R) :
    theta (f * g) = theta f * g + f * theta g := by
  ext n
  simp only [theta, coeff_mk, coeff_mul, map_add]
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl ?_
  rintro ⟨i, j⟩ hij
  have : i + j = n := by simpa using hij
  subst this
  push_cast
  ring

theorem theta_C (a : R) : theta (C a : PowerSeries R) = 0 := by
  ext n
  by_cases hn : n = 0 <;> simp [theta, coeff_C, hn]

theorem theta_one : theta (1 : PowerSeries R) = 0 := by
  simpa using theta_C (1 : R)

theorem theta_natCast (k : ℕ) : theta ((k : PowerSeries R)) = 0 := by
  induction k with
  | zero => simpa using theta_C (0 : R)
  | succ k ih => rw [Nat.cast_succ, theta_add, ih, theta_one, add_zero]

theorem theta_ofNat (k : ℕ) [k.AtLeastTwo] : theta ((OfNat.ofNat k : PowerSeries R)) = 0 := by
  exact theta_natCast k

theorem coeff_theta (f : PowerSeries R) (n : ℕ) : coeff n (theta f) = (n : R) * coeff n f := by
  simp [theta]

theorem theta_sq (t : PowerSeries R) : theta (t ^ 2) = 2 * t * theta t := by
  rw [sq, theta_mul]; ring

theorem theta_cube (t : PowerSeries R) : theta (t ^ 3) = 3 * t ^ 2 * theta t := by
  rw [pow_succ, theta_mul, theta_sq]; ring

theorem coeff_heatOp (l : ℤ) (f : PowerSeries R) (n : ℕ) :
    coeff n (heatOp l f) = (4 * (n : R) - ((l ^ 2 : ℤ) : R)) * coeff n f := by
  have h4 : coeff n (4 * theta f) = 4 * coeff n (theta f) := by
    have : (4 : PowerSeries R) = C 4 := (map_ofNat C 4).symm
    rw [this, coeff_C_mul]
  simp only [heatOp, map_sub, h4, coeff_C_mul, coeff_theta]
  ring

theorem theta_map {S : Type*} [CommRing S] (φ : R →+* S) (f : PowerSeries R) :
    theta (map φ f) = map φ (theta f) := by
  ext n; simp [theta]

end theta

section algebra
variable {R : Type*} [CommRing R]

/-- Abstract mod-5 algebra: if `L x = -t x` and `θ t = 3 (t² - 1)` in characteristic 5, then
`L⁴ x = x`, where `L f = 4 θ f - c f`. -/
theorem heat_pow_four (h5 : (5 : R) = 0) (c : R) (t x : PowerSeries R)
    (ht : theta t = 3 * (t ^ 2 - 1))
    (hx : 4 * theta x - C c * x = -(t * x)) :
    let M : PowerSeries R → PowerSeries R := fun f => 4 * theta f - C c * f
    M (M (M (M x))) = x := by
  intro M
  have h5' : (5 : PowerSeries R) = 0 := by
    have : (5 : PowerSeries R) = C 5 := (map_ofNat C 5).symm
    rw [this, h5, map_zero]
  have step : ∀ g : PowerSeries R, M (g * x) = (4 * theta g - t * g) * x := by
    intro g
    simp only [M]
    rw [theta_mul]
    linear_combination g * hx
  have e1 : M x = (-t) * x := by
    show 4 * theta x - C c * x = _
    rw [hx]; ring
  have e2 : M (M x) = (2 - t ^ 2) * x := by
    rw [e1, step, theta_neg, ht]
    linear_combination ((-2 * t ^ 2 + 2) * x) * h5'
  have e3 : M (M (M x)) = (2 * t ^ 3 + 2 * t) * x := by
    rw [e2, step, theta_sub, theta_ofNat, theta_sq, ht]
    linear_combination ((-5 * t ^ 3 + 4 * t) * x) * h5'
  have e4 : M (M (M (M x))) = x := by
    rw [e3, step, theta_add, theta_mul, theta_mul, theta_ofNat, theta_cube, ht]
    linear_combination ((14 * t ^ 4 - 10 * t ^ 2 - 5) * x) * h5'
  exact e4

end algebra

section K3

/-- Mod-5 reduction: `E4 = 1` in `(ZMod 5)⟦q⟧`. -/
theorem map_E4 : map (Int.castRingHom (ZMod 5)) E4 = 1 := by
  have h : ((240 : ℤ) : ZMod 5) = 0 := by decide
  have h' : (Int.castRingHom (ZMod 5)) 240 = 0 := by simpa using h
  simp only [E4, map_add, map_mul, map_one, PowerSeries.map_C, h', map_zero, zero_mul, add_zero]

/-- Mod-5 reduction of Ramanujan's identity: `θ E2 = 3 (E2² - 1)` in `(ZMod 5)⟦q⟧`. -/
theorem theta_E2_mod5 (hram : 12 * theta E2 = E2 ^ 2 - E4) :
    theta (map (Int.castRingHom (ZMod 5)) E2) =
      3 * ((map (Int.castRingHom (ZMod 5)) E2) ^ 2 - 1) := by
  have h := congrArg (map (Int.castRingHom (ZMod 5))) hram
  rw [map_mul, map_sub, map_pow, map_E4, ← theta_map] at h
  have h12 : (map (Int.castRingHom (ZMod 5))) (12 : PowerSeries ℤ) = 12 := map_ofNat _ 12
  have h5 : (5 : PowerSeries (ZMod 5)) = 0 := by
    have : (5 : PowerSeries (ZMod 5)) = C 5 := (map_ofNat C 5).symm
    rw [this]; have : (5 : ZMod 5) = 0 := by decide
    rw [this, map_zero]
  set T := theta (map (Int.castRingHom (ZMod 5)) E2)
  set t := map (Int.castRingHom (ZMod 5)) E2
  rw [h12] at h
  -- 2 T = t^2 - 1, multiply by 3: 6 T = T
  linear_combination (3 : PowerSeries (ZMod 5)) * h + (-7 * T) * h5

theorem map_heatOp (l : ℤ) (f : PowerSeries ℤ) :
    map (Int.castRingHom (ZMod 5)) (heatOp l f) = heatOp l (map (Int.castRingHom (ZMod 5)) f) := by
  have h4 : map (Int.castRingHom (ZMod 5)) (4 : PowerSeries ℤ) = 4 := map_ofNat _ 4
  simp only [heatOp, map_sub, map_mul, h4, ← theta_map, PowerSeries.map_C]
  simp

/-- **H14 (a), conditional.** See the module docstring for the exact meaning of the hypotheses. -/
theorem H14a_conditional (c d : ℤ → ℤ)
    (hheat : ∀ l : ℤ, 6 * heatOp l (slice c l) = -(E2 * slice c l) - 5 * (E4 * slice d l))
    (hram : 12 * theta E2 = E2 ^ 2 - E4)
    (n : ℕ) (l : ℤ) (h5 : (5 : ℤ) ∣ 4 * (n : ℤ) - l ^ 2) :
    (5 : ℤ) ∣ c (4 * (n : ℤ) - l ^ 2) := by
  have h5' : (5 : PowerSeries (ZMod 5)) = 0 := by
    have : (5 : PowerSeries (ZMod 5)) = C 5 := (map_ofNat C 5).symm
    rw [this]; have : (5 : ZMod 5) = 0 := by decide
    rw [this, map_zero]
  have h6 : (6 : PowerSeries (ZMod 5)) = 1 := by
    linear_combination h5'
  set φ := (Int.castRingHom (ZMod 5)) with hφ
  have hl := congrArg (map φ) (hheat l)
  rw [map_mul, map_sub, map_neg, map_mul, map_mul, map_mul, map_heatOp,
    map_E4, map_ofNat, map_ofNat] at hl
  have hx : 4 * theta (map φ (slice c l)) - C (((l ^ 2 : ℤ)) : ZMod 5) * map φ (slice c l)
      = -(map φ E2 * map φ (slice c l)) := by
    have : heatOp l (map φ (slice c l)) =
        4 * theta (map φ (slice c l)) - C (((l ^ 2 : ℤ)) : ZMod 5) * map φ (slice c l) := rfl
    rw [← this]
    linear_combination hl + (-(heatOp l (map φ (slice c l))) - map φ (slice d l)) * h5'
  have key := heat_pow_four (R := ZMod 5) (by decide) (((l ^ 2 : ℤ)) : ZMod 5) (map φ E2)
    (map φ (slice c l)) (theta_E2_mod5 hram) hx
  have hcoef : ∀ f : PowerSeries (ZMod 5), coeff n (heatOp l f) =
      (((4 * (n : ℤ) - l ^ 2 : ℤ)) : ZMod 5) * coeff n f := by
    intro f; rw [coeff_heatOp]; push_cast; rfl
  have hz : (((4 * (n : ℤ) - l ^ 2 : ℤ)) : ZMod 5) = 0 := by
    rw [ZMod.intCast_zmod_eq_zero_iff_dvd]; exact_mod_cast h5
  have key' : coeff n (heatOp l (heatOp l (heatOp l (heatOp l (map φ (slice c l)))))) =
      coeff n (map φ (slice c l)) := by
    have := congrArg (coeff n) key
    exact this
  rw [hcoef, hcoef, hcoef, hcoef, hz] at key'
  have : coeff n (map φ (slice c l)) = 0 := by
    rw [← key']; ring
  rw [coeff_map, slice, coeff_mk] at this
  have h' : (((c (4 * (n : ℤ) - l ^ 2)) : ℤ) : ZMod 5) = 0 := by simpa [hφ] using this
  exact (ZMod.intCast_zmod_eq_zero_iff_dvd _ 5).mp h'

/-- Version indexed by the discriminant `D`. -/
theorem H14a_conditional_pos (c d : ℤ → ℤ)
    (hheat : ∀ l : ℤ, 6 * heatOp l (slice c l) = -(E2 * slice c l) - 5 * (E4 * slice d l))
    (hram : 12 * theta E2 = E2 ^ 2 - E4)
    (D : ℤ) (hD : 0 < D) (h4 : D % 4 = 0 ∨ D % 4 = 3) (h5 : (5 : ℤ) ∣ D) : (5 : ℤ) ∣ c D := by
  rcases h4 with h4 | h4
  · obtain ⟨n, hn⟩ : ∃ n : ℕ, (n : ℤ) = D / 4 := ⟨(D / 4).toNat, by omega⟩
    have := H14a_conditional c d hheat hram n 0 (by have : 4 * (n : ℤ) = D := by omega
                                                    simpa [this] using h5)
    have e : 4 * (n : ℤ) - 0 ^ 2 = D := by omega
    rwa [e] at this
  · obtain ⟨n, hn⟩ : ∃ n : ℕ, (n : ℤ) = (D + 1) / 4 := ⟨((D + 1) / 4).toNat, by omega⟩
    have e : 4 * (n : ℤ) - 1 ^ 2 = D := by omega
    have := H14a_conditional c d hheat hram n 1 (by rw [e]; exact h5)
    rwa [e] at this


/-! ### Open claims (b), (c), (d): statements only, NOT proved -/

/-- Claim (a) as a `Prop` on an array `c`. -/
def ClaimA (c : ℤ → ℤ) : Prop := ∀ D : ℤ, 0 < D → 5 ∣ D → 5 ∣ c D

/-- Claim (b): `D ≡ 1 (mod 3) → 3 ∣ c D`. OPEN (checked for D < 12000 only). -/
def ClaimB (c : ℤ → ℤ) : Prop := ∀ D : ℤ, 0 < D → D % 3 = 1 → 3 ∣ c D

/-- Claim (c): for `3 ∣ D`, `3 ∣ c D` iff `D` is not of the form `3 m²`. OPEN. -/
def ClaimC (c : ℤ → ℤ) : Prop :=
  ∀ D : ℤ, 0 < D → 3 ∣ D → (3 ∣ c D ↔ ¬ ∃ m : ℤ, D = 3 * m ^ 2)

/-- Claim (d): `D ≡ 0, 3, 4 (mod 8) → 8 ∣ c D`. OPEN. -/
def ClaimD (c : ℤ → ℤ) : Prop :=
  ∀ D : ℤ, 0 < D → (D % 8 = 0 ∨ D % 8 = 3 ∨ D % 8 = 4) → 8 ∣ c D

/-- `H14a_conditional_pos` says: the heat and Ramanujan identities imply `ClaimA c`. -/
theorem claimA_of_identities (c d : ℤ → ℤ)
    (hheat : ∀ l : ℤ, 6 * heatOp l (slice c l) = -(E2 * slice c l) - 5 * (E4 * slice d l))
    (hram : 12 * theta E2 = E2 ^ 2 - E4)
    (hsupp : ∀ D : ℤ, 0 < D → D % 4 = 1 ∨ D % 4 = 2 → c D = 0) : ClaimA c := by
  intro D hD h5
  by_cases h4 : D % 4 = 0 ∨ D % 4 = 3
  · exact H14a_conditional_pos c d hheat hram D hD h4 h5
  · have : D % 4 = 1 ∨ D % 4 = 2 := by omega
    rw [hsupp D hD this]; exact dvd_zero _

/-! ### Finite sanity check: the hypothesis `hheat` holds on the true K3 data (low order)

`cZ`, `dZ` are the exact integer coefficients of `Z = 2 φ_{0,1}` and `2 φ_{-2,1}` for
`-1 ≤ D ≤ 80`, produced in Python (`/` product formula for φ_{-2,1}, then
`φ_{0,1} = -5 E2 φ_{-2,1} - 6 L φ_{-2,1}`, and the first heat identity was then checked as an
independent exact identity up to q^40); they are literals here, with `0` outside the range.
This is evidence that `hheat` is satisfiable (not vacuous), nothing more: it is a check of
the coefficients `n < 20`, `l ∈ {0, 1}` only. -/

def cList : List ℤ := [2, 20, 0, 0, -128, 216, 0, 0, -1026, 1616, 0, 0, -5504, 8032, 0, 0, -23550, 33048, 0, 0, -86400, 117280, 0, 0, -283652, 376608, 0, 0, -854528, 1112832, 0, 0, -2402298, 3082192, 0, 0, -6378240, 8077560, 0, 0, -16135176, 20213280, 0, 0, -39153024, 48579872, 0, 0, -91617270, 112732000, 0, 0, -207612672, 253555488, 0, 0, -457194510, 554658112, 0, 0, -981229696, 1183223040, 0, 0, -2057384940, 2467340568, 0, 0, -4223097216, 5039175744, 0, 0, -8501335066, 10097415792, 0, 0, -16809361280, 19880131104, 0, 0, -32689375200, 38508444960]

def dList : List ℤ := [2, -4, 0, 0, 16, -24, 0, 0, 78, -112, 0, 0, 304, -416, 0, 0, 1026, -1368, 0, 0, 3120, -4064, 0, 0, 8764, -11232, 0, 0, 23104, -29184, 0, 0, 57798, -72176, 0, 0, 138336, -171000, 0, 0, 318744, -390624, 0, 0, 710448, -863968, 0, 0, 1537770, -1857440, 0, 0, 3242592, -3892704, 0, 0, 6678402, -7973312, 0, 0, 13464464, -15994368, 0, 0, 26622900, -31480152, 0, 0, 51709488, -60884928, 0, 0, 98796086, -115872336, 0, 0, 185906032, -217246944, 0, 0, 344903520, -401686752]

def cZ (D : ℤ) : ℤ := if D < -1 then 0 else cList.getD (D + 1).toNat 0

def dZ (D : ℤ) : ℤ := if D < -1 then 0 else dList.getD (D + 1).toNat 0

theorem cZ_values : cZ (-1) = 2 ∧ cZ 0 = 20 ∧ cZ 3 = -128 ∧ cZ 4 = 216 ∧ cZ 7 = -1026 := by
  decide +kernel

/-- Explicit coefficient of `E2`. -/
def e2c (m : ℕ) : ℤ := if m = 0 then 1 else -24 * ∑ e ∈ m.divisors, (e : ℤ)

/-- Explicit coefficient of `E4`. -/
def e4c (m : ℕ) : ℤ := if m = 0 then 1 else 240 * ∑ e ∈ m.divisors, (e : ℤ) ^ 3

theorem coeff_E2 (m : ℕ) : coeff m E2 = e2c m := by
  simp only [E2, e2c, map_sub, coeff_one, coeff_C_mul, sigmaSeries, coeff_mk]
  by_cases h : m = 0 <;> simp [h]

theorem coeff_E4 (m : ℕ) : coeff m E4 = e4c m := by
  simp only [E4, e4c, map_add, coeff_one, coeff_C_mul, sigmaSeries, coeff_mk]
  by_cases h : m = 0 <;> simp [h]

theorem coeff_mul_slice (g : PowerSeries ℤ) (a : ℤ → ℤ) (l : ℤ) (n : ℕ) :
    coeff n (g * slice a l) =
      ∑ m ∈ Finset.range (n + 1), coeff m g * a (4 * ((n - m : ℕ) : ℤ) - l ^ 2) := by
  rw [coeff_mul, Finset.Nat.sum_antidiagonal_eq_sum_range_succ_mk]
  simp [slice]

theorem coeff_ofNat_mul (k : ℕ) [k.AtLeastTwo] (f : PowerSeries ℤ) (n : ℕ) :
    coeff n ((OfNat.ofNat k : PowerSeries ℤ) * f) = (OfNat.ofNat k : ℤ) * coeff n f := by
  rw [← map_ofNat C k]; exact coeff_C_mul _ _ _

/-- Coefficientwise check of `hheat` for `n < 20`, `l ∈ {0,1}`, on the true data. -/
theorem heat_identity_finite_check :
    ∀ n : ℕ, n < 20 → ∀ l ∈ ({0, 1} : Finset ℤ),
      coeff n (6 * heatOp l (slice cZ l)) =
        coeff n (-(E2 * slice cZ l) - 5 * (E4 * slice dZ l)) := by
  intro n hn l hl
  rw [map_sub, map_neg, coeff_mul_slice, coeff_ofNat_mul 6, coeff_ofNat_mul 5, coeff_mul_slice,
    coeff_heatOp]
  simp only [coeff_E2, coeff_E4, slice, coeff_mk, Int.cast_id]
  revert n
  have : ∀ n : ℕ, n < 20 → ∀ l ∈ ({0, 1} : Finset ℤ),
      6 * ((4 * (n : ℤ) - ((l ^ 2 : ℤ))) * cZ (4 * (n : ℤ) - l ^ 2)) =
        -(∑ m ∈ Finset.range (n + 1), e2c m * cZ (4 * ((n - m : ℕ) : ℤ) - l ^ 2)) -
          5 * ∑ m ∈ Finset.range (n + 1), e4c m * dZ (4 * ((n - m : ℕ) : ℤ) - l ^ 2) := by
    decide +kernel
  intro n hn
  have := this n hn l hl
  simpa using this

end K3

end

end DualScale.Elenchus.Autoresearch.H14
