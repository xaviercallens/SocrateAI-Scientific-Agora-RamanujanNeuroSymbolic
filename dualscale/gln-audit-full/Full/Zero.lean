/-
`x = 0` is short, for every heighted place system.

`Full/Fixed.lean` shows that, if the 2-adic cyclotomic motive is positive for `W`, no `x` with `x * x` a negative
integer is short. This file shows the other side: the field `vec` of `Motive.Fixed` holds for `x = 0`, with no
hypothesis on `W`. So `Motive.Fixed` is inhabited (with `q = 0`), and the shortness condition is not empty.

* `finite_res`: `Res R R n` is finite, for every `Adic R` (injective into `ℤ/L^n`);
* `move_eq_self`: moving a flag along an equivalence that fixes every point gives the same flag (from `map_refl`);
* `mor_of_zero`: every pair of flags is related by the zero morphism;
* `zero_is_short`: the field `vec` holds for `x = 0`;
* `fixed_zero`: `Motive.Fixed W v 0 0` holds at every spot above a prime other than 2 and 3.

Not shown: that any nonzero `x` is short. For `x = 1`, the field `vec` compares the flag `β` with the shtuka
`Z = (V.shtuka W 1)`, built from the Harder–Narasimhan map `W.hn` of `W`; nothing in the axioms of
`HeightedPlaceSystem` read so far decides it.

Proofs use only the fields of `System` and `Flag.map`; they avoid the library's `sorry` lemmas `Flag.ext` and
`push_id`. The statements themselves go through `Flag.map`, whose well-formedness proof is a `sorry` of
`Challenge.lean`, so `#print axioms` shows `sorryAx` here as for the other files of this directory.
-/
import Full.Fixed

open Filter Topology

noncomputable section

namespace GlnAudit.Motive

open ShtukaTheory

/-- `mults R R n` is the kernel of the reduction `R → ℤ/L^n`. -/
theorem mults_eq_ker (R : Type) [CommRing R] [Adic R] (n : ℕ) :
    mults R R n = RingHom.ker (Adic.toZMod (R := R) n) := by
  ext x
  rw [RingHom.mem_ker, Adic.toZMod_eq_zero, mults, LinearMap.mem_range]
  constructor
  · rintro ⟨y, rfl⟩
    exact Dvd.intro y (by simp)
  · rintro ⟨y, rfl⟩
    exact ⟨y, by simp⟩

/-- `Res R R n` is finite. -/
theorem finite_res (R : Type) [CommRing R] [Adic R] (n : ℕ) : Finite (Res R R n) := by
  have : NeZero (Adic.L R ^ n) := ⟨pow_ne_zero _ (by have := Adic.one_lt (R := R); omega)⟩
  show Finite (R ⧸ mults R R n)
  rw [mults_eq_ker]
  exact Finite.of_injective _ (RingHom.kerLift_injective _)

/-- Moving a flag along an equivalence that fixes every point gives the same flag. -/
theorem move_eq_self (S : System) {Ω : Type} [Finite Ω] [Nonempty Ω] (e : Ω ≃ Ω) (he : ∀ x, e x = x)
    (y : S.Flag Ω) : S.move e y = y := by
  have h1 : e = Equiv.refl Ω := Equiv.ext he
  subst h1
  unfold Spaces.move FiniteCoverTheory.Flags.flagImage₂
  split_ifs with h
  · apply DFunLike.coe_injective
    funext t
    show h.choose (y t) = y t
    rw [h.choose_spec]
    exact S.map_refl _
  · exact (h ⟨GaussianFoundations.Flag.Map.id, funext fun X => (S.map_refl X).symm⟩).elim

/-- Any two flags are related by the zero morphism, on finite groups. -/
theorem mor_of_zero {I : Index} {S : I → System} (φ : Fibre I S) {X X' : I → Type}
    [∀ i, AddCommGroup (X i)] [∀ i, AddCommGroup (X' i)] (Y : ∀ i, (S i).Flag (X i))
    (Y' : ∀ i, (S i).Flag (X' i)) (f : ∀ i, X i →+ X' i) (hX : ∀ i, Finite (X i)) (hX' : ∀ i, Finite (X' i))
    (hf : ∀ i x, f i x = 0) : φ.Mor Y Y' f := by
  unfold Fibre.Mor Fibre.Same
  intro ε hε
  refine Eventually.of_forall fun c => Eventually.of_forall fun i => ?_
  have := hX i
  have := hX' i
  have : Nonempty (X i × X' i) := ⟨0⟩
  have h := move_eq_self (S i) (shear (f i)) (fun x => by simp [hf]) ((S i).oplus (Y i) (Y' i))
  simp only [h]
  -- `Fibre.Same` measures with the scoped instance `FiniteCoverTheory.Flags.meanSquare`, not `Flag.instMetricSpace`.
  have h0 := @dist_self _ FiniteCoverTheory.Flags.meanSquare.toPseudoMetricSpace
    ((φ.red c i).flag ((S i).oplus (Y i) (Y' i)))
  exact le_of_eq_of_le h0 (mul_nonneg hε.le (Real.sqrt_nonneg _))

/-- **`x = 0` is short**, for every heighted place system, index and spot. -/
theorem zero_is_short (W : HeightedPlaceSystem) (I : Index) (v : Spot) :
    ∀ᶠ ω in I.nearly fun _ => W.anchored cyclotomicMotive.V.G v,
      (W.fibre I ω 0).Vec (Shtuka.Z W (fun _ => cyclotomicMotive.V) 1)
        (fun i => cyclotomicMotive.V.conj (W.mover v (ω i)) (0 : ℤ_[2])) 0 := by
  refine Eventually.of_forall fun ω => ?_
  unfold Fibre.Vec Fibre.Bdd
  intro n t t' _ _ _ _
  refine mor_of_zero _ _ _ _ (fun i => ?_) (fun i => ?_) (fun i x => ?_)
  · exact finite_res ℤ_[2] (n i)
  · exact finite_res ℤ_[2] (n i)
  · obtain ⟨y, rfl⟩ := Submodule.Quotient.mk_surjective _ x
    change Submodule.Quotient.mk
      (LinearMap.toSpanSingleton ℤ_[2] cyclotomicMotive.O (cyclotomicMotive.V.conj (W.mover v (ω i)) 0) y) = 0
    simp

/-- **`Motive.Fixed` is inhabited**: `x = 0`, `q = 0`, at every spot above a prime other than 2 and 3. -/
theorem fixed_zero (W : HeightedPlaceSystem) (I : Index) (v : Spot) (hp : v.p.Prime)
    (hv : v.p ∉ cyclotomicMotive.V.S) :
    cyclotomicMotive.Fixed W v (fun _ : I => (0 : ℤ_[2])) (fun _ => 0) := by
  have hf := fixedExceptVec_of_sq I v hp hv (s := 0) (q := 0) (by simp)
  exact ⟨hf.prime, hf.notMem, hf.degOne, hf.commute, zero_is_short W I v, hf.negligible, hf.norm⟩

end GlnAudit.Motive
