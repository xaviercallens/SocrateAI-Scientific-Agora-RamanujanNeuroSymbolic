/-
The positivity clause of constantterm/gln, with its real definitions (`Motive.Fixed`, `Motive.IsPositive`,
`HeightedPlaceSystem`), taken from the whole `Challenge.lean` and not from an extract.

`neg_square_not_short`: let `W` be any heighted place system for which the 2-adic cyclotomic motive is positive (the
theorem `shtukas_definition` asserts that one exists). Then an `x ∈ ℤ₂` whose square is a negative integer, for
instance `√-7`, is not short: the field `vec` of `Motive.Fixed` fails for it at every spot above a prime other than 2
and 3.
-/
import Full.PositivityFamily

open Filter Topology

noncomputable section

namespace GlnAudit.Motive

open ShtukaTheory

/-- With a negative `q`, nothing is `Fixed`: this is the clause itself. -/
theorem not_fixed_of_neg (W : HeightedPlaceSystem) (hW : cyclotomicMotive.IsPositive W) (I : Index) (v : Spot)
    (x : I → cyclotomicMotive.O) {q : ℤ} (hq : q < 0) : ¬ cyclotomicMotive.Fixed W v x (fun _ => q) := by
  intro h
  obtain ⟨_, hi⟩ := (hW I v x _ h).exists
  exact absurd hi (not_le.2 hq)

/-- **An element whose square is a negative integer is not short**, in the sense of the field `vec`. -/
theorem neg_square_not_short (W : HeightedPlaceSystem) (hW : cyclotomicMotive.IsPositive W) (I : Index) (v : Spot)
    (hp : v.p.Prime) (hv : v.p ∉ cyclotomicMotive.V.S) {s : ℤ_[2]} {q : ℤ} (hq : q < 0) (hs : s * s = (q : ℤ_[2])) :
    ¬ ∀ᶠ ω in I.nearly fun _ => W.anchored cyclotomicMotive.V.G v,
      (W.fibre I ω 0).Vec (Shtuka.Z W (fun _ => cyclotomicMotive.V) 1)
        (fun i => cyclotomicMotive.V.conj (W.mover v (ω i)) s) 0 := by
  intro hvec
  have hf := fixedExceptVec_of_sq I v hp hv hs
  exact not_fixed_of_neg W hW I v _ hq ⟨hf.prime, hf.notMem, hf.degOne, hf.commute, hvec, hf.negligible, hf.norm⟩

end GlnAudit.Motive
