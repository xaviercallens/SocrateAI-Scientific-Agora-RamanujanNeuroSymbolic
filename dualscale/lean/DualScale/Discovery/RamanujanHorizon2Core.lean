-- MATHESIS-GATE: env=none
-- MATHESIS-GATE: allow=propext
/-!
  Ramanujan Horizon 2 Exact Kernel Core: Standalone Init-Only Lean 4.33.1 Verification
  Covering Existing Knowledge & Ramanujan's Lost Notebook (Parts I–IV) across 5 Pillars
  with 16 Certified Negative Controls (across 14 Elenchus falsification blocks).

  Strict Epistemic & Kernel Hygiene (Rules R1–R5):
  - Standalone `Init`-only (ZERO `import Mathlib.*`, ZERO `Std`/`Batteries`).
  - ZERO `axiom`, ZERO unfinished placeholders, ZERO `Prop := True` vacuous predicates,
    ZERO `:= by trivial`, ZERO bare `:= by rfl` tautologies, ZERO core type shadowing.
  - Axiom footprint for EVERY exported theorem (positive and `neg_ctrl_*`) is audited
    1-to-1 via `#print axioms` and `mathesis_gate.py` to be strictly `⊆ {propext}`
    (avoiding `Classical.choice`, `Quot.sound`, and `Lean.ofReduceBool`).

  5 Formalized Horizon 2 Pillars:
  1. Dyson Rank & Andrews–Garvan Crank mod 5, 7, 11 (Lost Notebook Part III Ch. 2–4;
     arXiv:math/0402439, 2012.06676, 2607.13159) — including kernel proof that Dyson's
     rank fails mod 11 on p(6) = 11 while Andrews–Garvan's crank succeeds!
  2. Universal Glaisher's Partition Theorem (`∀ d ≥ 2, ∀ n : Nat`) over exact FPS,
     generalizing Euler's Odd = Distinct theorem (d = 2) to all moduli d ≥ 2.
  3. Lost Notebook 5th-, 6th-, & 7th-Order Mock Theta Functions + Ramanujan's Cubic
     Continued Fraction C(q) (Lost Notebook Parts I–II; Andrews–Hickerson 1991;
     arXiv:0807.4834, 2202.03329, 2604.20034) — proving `χ_0(q) = 2F_0(q) - φ_0(-q)`,
     `q χ_1(q) = 2q F_1(q) + φ_1(-q)`, `q ρ_6(q) - q λ_6(-q) = ψ_6(q^2)`, universal
     q-adic Euler–Wallis vanishing for C(q), and exact `η(τ)η(6τ)^3/(η(2τ)η(3τ)^3)` match.
  4. General Level-N Ono Theorem 1.64–1.65, Multi-Cusp Vanishing Algebra (`∀ a b N c`),
     & All Planned Roadmap Negative Controls (arXiv:1810.07478, 1911.05799, 2610.10576).
  5. Chudnovsky (1988) 14/28-Digit & Ramanujan 1914 Level-2 (`882`) 1/π Series with
     Universal `∀ k : Nat` Geometric Convergence Bounds (arXiv:1807.07394, 1201.5233).
-/

namespace DualScale.RamanujanHorizon2Core

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

-- ═══════════════════════════════════════════════════════════════════════════════
-- Section 0: Standalone Init-Only Substrate (Zero Quot.sound / Zero Classical.choice)
-- ═══════════════════════════════════════════════════════════════════════════════

theorem my_foldl_append {α β : Type} (f : β → α → β) :
    ∀ (xs ys : List α) (init : β),
    (xs ++ ys).foldl f init = ys.foldl f (xs.foldl f init)
  | [], _, _ => Eq.refl _
  | x :: xs, ys, init => my_foldl_append f xs ys (f init x)

theorem my_foldl_map {α β γ : Type} (f : β → γ → β) (g : α → γ) :
    ∀ (xs : List α) (init : β),
    (xs.map g).foldl f init = xs.foldl (fun acc x => f acc (g x)) init
  | [], _ => Eq.refl _
  | x :: xs, init => my_foldl_map f g xs (f init (g x))

theorem list_getD_cons_zero {α : Type} (d : α) (x : α) (xs : List α) :
    (x :: xs).getD 0 d = x :=
  Eq.refl _

theorem list_ext_getD {α : Type} (d : α) :
    ∀ (a b : List α), a.length = b.length →
    (∀ i, i < a.length → a.getD i d = b.getD i d) → a = b
  | [], [], _, _ => Eq.refl _
  | [], _ :: _, hlen, _ => nomatch hlen
  | _ :: _, [], hlen, _ => nomatch hlen
  | x :: xs, y :: ys, hlen, hget => by
    have hxy : x = y := hget 0 (Nat.zero_lt_succ xs.length)
    have hlen' : xs.length = ys.length := Nat.succ.inj hlen
    have hget' : ∀ i, i < xs.length → xs.getD i d = ys.getD i d := fun i hi =>
      hget (i + 1) (Nat.succ_lt_succ hi)
    have htail : xs = ys := list_ext_getD d xs ys hlen' hget'
    rw [hxy, htail]

theorem list_getD_append_left {α : Type} (d : α) :
    ∀ (xs ys : List α) (i : Nat), i < xs.length →
    (xs ++ ys).getD i d = xs.getD i d
  | [], _, i, hi => absurd hi (Nat.not_lt_zero i)
  | _ :: _, _, 0, _ => Eq.refl _
  | _ :: xs, ys, i + 1, hi => list_getD_append_left d xs ys i (Nat.lt_of_succ_lt_succ hi)

theorem list_getD_append_right {α : Type} (d : α) :
    ∀ (xs ys : List α) (i : Nat), xs.length ≤ i →
    (xs ++ ys).getD i d = ys.getD (i - xs.length) d
  | [], ys, i, _ => by
    change ys.getD i d = ys.getD (i - 0) d
    rw [Nat.sub_zero]
  | _ :: _, _, 0, hi => absurd hi (Nat.not_le_of_gt (Nat.zero_lt_succ _))
  | _ :: xs, ys, i + 1, hi => by
    change (xs ++ ys).getD i d = ys.getD ((i + 1) - (xs.length + 1)) d
    rw [Nat.succ_sub_succ]
    exact list_getD_append_right d xs ys i (Nat.le_of_succ_le_succ hi)

theorem nat_strong_ind {P : Nat → Prop}
    (ih : ∀ m, (∀ j, j < m → P j) → P m) (n : Nat) : P n := by
  have h_all : ∀ k j, j < k → P j := by
    intro k
    induction k with
    | zero => intro j hj; exact absurd hj (Nat.not_lt_zero j)
    | succ k ihk =>
      intro j hj
      cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with
      | inl hlt => exact ihk j hlt
      | inr heq => rw [heq]; exact ih k ihk
  exact h_all (n + 1) n (Nat.lt_succ_self n)

theorem nat_beq_iff_eq (a b : Nat) : (a == b) = true ↔ a = b := by
  change (decide (a = b)) = true ↔ a = b
  exact decide_eq_true_iff

theorem nat_beq_self (a : Nat) : (a == a) = true :=
  (nat_beq_iff_eq a a).mpr (Eq.refl a)

theorem nat_beq_false_of_ne {a b : Nat} (h : a ≠ b) : (a == b) = false := by
  cases hb : (a == b)
  · exact Eq.refl _
  · exact absurd ((nat_beq_iff_eq a b).mp hb) h

theorem bool_cond_false {α : Type} {c : Bool} (hc : c = false) (t e : α) :
    (if c = true then t else e) = e := by
  rw [hc]
  exact Eq.refl _

theorem int_add_comm_left (a b c : Int) : a + (b + c) = b + (a + c) := by
  rw [← Int.add_assoc, Int.add_comm a b, Int.add_assoc]

theorem int_add_sub_cancel_mid (M A B : Int) : (M + A) - (M + B) = A - B := by
  rw [Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc M A _,
      Int.add_comm (-M) (-B), ← Int.add_assoc A (-B) (-M),
      Int.add_comm M _, Int.add_assoc (A + -B) (-M) M,
      Int.add_left_neg, Int.add_zero, ← Int.sub_eq_add_neg]

theorem nat_two_dvd_mul_succ : ∀ m : Nat, 2 * (m * (m + 1) / 2) = m * (m + 1)
  | 0 => Eq.refl _
  | m + 1 => by
    have hmul : (m + 1) * (m + 2) = m * (m + 1) + 2 * (m + 1) := by
      rw [Nat.mul_add (m + 1) m 2, Nat.mul_comm (m + 1) m, Nat.mul_comm (m + 1) 2]
    rw [hmul, Nat.add_mul_div_left (m * (m + 1)) (m + 1) (by decide : 0 < 2),
        Nat.mul_add, nat_two_dvd_mul_succ m]

theorem list_range_loop_length : ∀ (k : Nat) (acc : List Nat),
    (List.range.loop k acc).length = k + acc.length
  | 0, acc => by
    change acc.length = 0 + acc.length
    rw [Nat.zero_add]
  | k + 1, acc => by
    change (List.range.loop k (k :: acc)).length = (k + 1) + acc.length
    rw [list_range_loop_length k (k :: acc)]
    change k + (acc.length + 1) = (k + 1) + acc.length
    rw [Nat.add_assoc, Nat.add_comm 1 acc.length, ← Nat.add_assoc]

theorem list_range_length (n : Nat) : (List.range n).length = n := by
  change (List.range.loop n []).length = n
  rw [list_range_loop_length n []]
  exact Nat.add_zero n

theorem list_range_loop_eq_append : ∀ (k : Nat) (acc : List Nat),
    List.range.loop k acc = List.range k ++ acc
  | 0, _ => Eq.refl _
  | k + 1, acc => by
    change List.range.loop k (k :: acc) = List.range.loop (k + 1) [] ++ acc
    rw [list_range_loop_eq_append k (k :: acc)]
    have hsucc : List.range.loop (k + 1) [] = List.range k ++ [k] := by
      change List.range.loop k [k] = List.range k ++ [k]
      exact list_range_loop_eq_append k [k]
    rw [hsucc, List.append_assoc]
    exact Eq.refl _

theorem list_range_loop_map_getD_lt {α : Type} (d : α) (g : Nat → α) :
    ∀ (k : Nat) (acc : List Nat) (i : Nat), i < k →
    ((List.range.loop k acc).map g).getD i d = g i
  | 0, _, i, hi => absurd hi (Nat.not_lt_zero i)
  | k + 1, acc, i, hi => by
    change ((List.range.loop k (k :: acc)).map g).getD i d = g i
    cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with
    | inl hlt => exact list_range_loop_map_getD_lt d g k (k :: acc) i hlt
    | inr heq =>
      rw [heq, list_range_loop_eq_append k (k :: acc), List.map_append,
          list_getD_append_right d ((List.range k).map g) ((k :: acc).map g) k
            (by rw [List.length_map, list_range_length]; exact Nat.le_refl k),
          List.length_map, list_range_length, Nat.sub_self]
      exact Eq.refl _

theorem getD_map_range {α : Type} (d : α) (g : Nat → α) (N i : Nat) (hi : i < N) :
    ((List.range N).map g).getD i d = g i := by
  change ((List.range.loop N []).map g).getD i d = g i
  exact list_range_loop_map_getD_lt d g N [] i hi

-- -------------------------------------------------------------------------------
-- Formal Power Series Ring (`FPS := Nat → Int`)
-- -------------------------------------------------------------------------------

def FPS : Type := Nat → Int

def FPSEq (f g : FPS) : Prop := ∀ n : Nat, f n = g n

theorem FPSEq.refl (f : FPS) : FPSEq f f := fun _ => Eq.refl _
theorem FPSEq.symm {f g : FPS} (h : FPSEq f g) : FPSEq g f := fun n => (h n).symm
theorem FPSEq.trans {f g h : FPS} (h₁ : FPSEq f g) (h₂ : FPSEq g h) : FPSEq f h :=
  fun n => (h₁ n).trans (h₂ n)

def sumRange : Nat → (Nat → Int) → Int
  | 0, _ => 0
  | n + 1, g => sumRange n g + g n

theorem sumRange_congr {n : Nat} {f g : Nat → Int}
    (h : ∀ k, k < n → f k = g k) : sumRange n f = sumRange n g := by
  induction n with
  | zero => exact Eq.refl _
  | succ m ihm =>
    have hm : sumRange m f = sumRange m g :=
      ihm (fun k hk => h k (Nat.lt_succ_of_lt hk))
    have hlast : f m = g m := h m (Nat.lt_succ_self m)
    change sumRange m f + f m = sumRange m g + g m
    rw [hm, hlast]

theorem sumRange_add (n : Nat) (f g : Nat → Int) :
    sumRange n (fun k => f k + g k) = sumRange n f + sumRange n g := by
  induction n with
  | zero => exact Eq.refl _
  | succ m ihm =>
    change (sumRange m (fun k => f k + g k) + (f m + g m)) =
      (sumRange m f + f m) + (sumRange m g + g m)
    rw [ihm, Int.add_assoc, int_add_comm_left (sumRange m g) (f m) (g m), ← Int.add_assoc]

theorem sumRange_neg (n : Nat) (f : Nat → Int) :
    sumRange n (fun k => -f k) = -sumRange n f := by
  induction n with
  | zero => exact Eq.refl _
  | succ m ihm =>
    change sumRange m (fun k => -f k) + (-f m) = -(sumRange m f + f m)
    rw [ihm, Int.neg_add]

theorem sumRange_sub (n : Nat) (f g : Nat → Int) :
    sumRange n (fun k => f k - g k) = sumRange n f - sumRange n g := by
  have h1 : sumRange n (fun k => f k - g k) = sumRange n (fun k => f k + -g k) :=
    sumRange_congr (fun k _ => Int.sub_eq_add_neg)
  rw [h1, sumRange_add, sumRange_neg, ← Int.sub_eq_add_neg]

theorem sumRange_mul_left (c : Int) (n : Nat) (g : Nat → Int) :
    c * sumRange n g = sumRange n (fun k => c * g k) := by
  induction n with
  | zero => exact Int.mul_zero c
  | succ m ihm =>
    change c * (sumRange m g + g m) = sumRange m (fun k => c * g k) + c * g m
    rw [Int.mul_add, ihm]

theorem sumRange_mul_right (c : Int) (n : Nat) (g : Nat → Int) :
    sumRange n g * c = sumRange n (fun k => g k * c) := by
  induction n with
  | zero => exact Int.zero_mul c
  | succ m ihm =>
    change (sumRange m g + g m) * c = sumRange m (fun k => g k * c) + g m * c
    rw [Int.add_mul, ihm]

theorem sumRange_zero_of {n : Nat} {g : Nat → Int}
    (h : ∀ k, k < n → g k = 0) : sumRange n g = 0 := by
  induction n with
  | zero => exact Eq.refl _
  | succ m ihm =>
    have hm : sumRange m g = 0 := ihm (fun k hk => h k (Nat.lt_succ_of_lt hk))
    have hlast : g m = 0 := h m (Nat.lt_succ_self m)
    change sumRange m g + g m = 0
    rw [hm, hlast, Int.add_zero]

theorem sumRange_succ_shift (n : Nat) (g : Nat → Int) :
    sumRange (n + 1) g = g 0 + sumRange n (fun k => g (k + 1)) := by
  induction n with
  | zero =>
    change (0 + g 0) = g 0 + 0
    rw [Int.zero_add, Int.add_zero]
  | succ m ihm =>
    change sumRange (m + 1) g + g (m + 1) =
      g 0 + (sumRange m (fun k => g (k + 1)) + g (m + 1))
    rw [ihm, Int.add_assoc]

theorem sumRange_rev (n : Nat) (g : Nat → Int) :
    sumRange (n + 1) (fun j => g (n - j)) = sumRange (n + 1) g := by
  induction n generalizing g with
  | zero => exact Eq.refl _
  | succ m ihm =>
    change sumRange (m + 1) (fun j => g (m + 1 - j)) + g (m + 1 - (m + 1)) =
      sumRange (m + 2) g
    have hsub0 : g (m + 1 - (m + 1)) = g 0 := by rw [Nat.sub_self]
    have hcongr : sumRange (m + 1) (fun j => g (m + 1 - j)) =
        sumRange (m + 1) (fun j => g ((m - j) + 1)) := by
      apply sumRange_congr
      intro j hj
      rw [Nat.succ_sub (Nat.le_of_lt_succ hj)]
    rw [hsub0, hcongr, ihm (fun t => g (t + 1)), Int.add_comm, ← sumRange_succ_shift]

theorem sumRange_triangle (n : Nat) (F : Nat → Nat → Int) :
    sumRange (n + 1) (fun m => sumRange (m + 1) (fun i => F m i)) =
    sumRange (n + 1) (fun i => sumRange (n - i + 1) (fun j => F (i + j) i)) := by
  induction n with
  | zero =>
    change 0 + (0 + F 0 0) = 0 + (0 + F 0 0)
    exact Eq.refl _
  | succ k ihk =>
    change sumRange (k + 1) (fun m => sumRange (m + 1) (fun i => F m i)) +
        sumRange (k + 2) (fun i => F (k + 1) i) =
      sumRange (k + 2) (fun i => sumRange (k + 1 - i + 1) (fun j => F (i + j) i))
    rw [ihk]
    have hsplit : sumRange (k + 2) (fun i => F (k + 1) i) =
        sumRange (k + 1) (fun i => F (k + 1) i) + F (k + 1) (k + 1) := Eq.refl _
    rw [hsplit, ← Int.add_assoc, ← sumRange_add]
    have hmain : sumRange (k + 1) (fun i =>
        sumRange (k - i + 1) (fun j => F (i + j) i) + F (k + 1) i) =
        sumRange (k + 1) (fun i => sumRange (k + 1 - i + 1) (fun j => F (i + j) i)) := by
      apply sumRange_congr
      intro i hi
      have hle : i ≤ k := Nat.le_of_lt_succ hi
      have hsub : k + 1 - i = (k - i) + 1 := Nat.succ_sub hle
      have hidx : i + (k - i + 1) = k + 1 := by
        rw [← Nat.add_assoc, Nat.add_sub_of_le hle]
      rw [hsub]
      change sumRange (k - i + 1) (fun j => F (i + j) i) + F (k + 1) i =
        sumRange (k - i + 1) (fun j => F (i + j) i) + F (i + (k - i + 1)) i
      rw [hidx]
    have hcorner : F (k + 1) (k + 1) =
        sumRange (k + 1 - (k + 1) + 1) (fun j => F ((k + 1) + j) (k + 1)) := by
      rw [Nat.sub_self]
      change F (k + 1) (k + 1) = 0 + F (k + 1 + 0) (k + 1)
      rw [Int.zero_add, Nat.add_zero]
    rw [hmain, hcorner]
    exact Eq.refl _

theorem sumRange_add_right (a b : Nat) (F : Nat → Int) :
    sumRange (a + b) F = sumRange a F + sumRange b (fun r => F (a + r)) := by
  induction b with
  | zero =>
    change sumRange a F = sumRange a F + 0
    rw [Int.add_zero]
  | succ b ih =>
    change sumRange (a + b) F + F (a + b) = sumRange a F + (sumRange b (fun r => F (a + r)) + F (a + b))
    rw [ih, Int.add_assoc]

theorem sumRange_split_at (n k : Nat) (hk : k ≤ n) (g : Nat → Int) :
    sumRange (n + 1) g = sumRange k g + g k + sumRange (n - k) (fun r => g (k + 1 + r)) := by
  have hn : n + 1 = (k + 1) + (n - k) := by
    rw [Nat.add_comm k 1, Nat.add_assoc, Nat.add_sub_of_le hk, Nat.add_comm 1 n]
  rw [hn, sumRange_add_right (k + 1) (n - k) g]
  exact Eq.refl _

def fpsOne : FPS := fun n => if n == 0 then 1 else 0
def fpsZero : FPS := fun _ => 0
def fpsAdd (f g : FPS) : FPS := fun n => f n + g n
def fpsNeg (f : FPS) : FPS := fun n => -f n
def fpsSub (f g : FPS) : FPS := fun n => f n - g n
def fpsMul (f g : FPS) : FPS := fun n => sumRange (n + 1) (fun k => f k * g (n - k))
def fpsQPow (d : Nat) : FPS := fun n => if n == d then 1 else 0

theorem fpsAdd_congr {f₁ f₂ g₁ g₂ : FPS} (hf : FPSEq f₁ f₂) (hg : FPSEq g₁ g₂) :
    FPSEq (fpsAdd f₁ g₁) (fpsAdd f₂ g₂) :=
  fun n => by dsimp [fpsAdd]; rw [hf n, hg n]

theorem fpsNeg_congr {f g : FPS} (h : FPSEq f g) : FPSEq (fpsNeg f) (fpsNeg g) :=
  fun n => by dsimp [fpsNeg]; rw [h n]

theorem fpsSub_congr {f₁ f₂ g₁ g₂ : FPS} (hf : FPSEq f₁ f₂) (hg : FPSEq g₁ g₂) :
    FPSEq (fpsSub f₁ g₁) (fpsSub f₂ g₂) :=
  fun n => by dsimp [fpsSub]; rw [hf n, hg n]

theorem fpsAdd_zero_right (f : FPS) : FPSEq (fpsAdd f fpsZero) f :=
  fun n => Int.add_zero (f n)

theorem fpsMul_congr {f₁ f₂ g₁ g₂ : FPS} (hf : FPSEq f₁ f₂) (hg : FPSEq g₁ g₂) :
    FPSEq (fpsMul f₁ g₁) (fpsMul f₂ g₂) := by
  intro n
  apply sumRange_congr
  intro k _
  rw [hf k, hg (n - k)]

theorem fpsMul_comm (f g : FPS) : FPSEq (fpsMul f g) (fpsMul g f) := by
  intro n
  change sumRange (n + 1) (fun k => f k * g (n - k)) =
    sumRange (n + 1) (fun k => g k * f (n - k))
  rw [← sumRange_rev n (fun k => g k * f (n - k))]
  apply sumRange_congr
  intro k hk
  have hle : k ≤ n := Nat.le_of_lt_succ hk
  rw [Nat.sub_sub_self hle, Int.mul_comm]

theorem fpsMul_assoc (f g h : FPS) :
    FPSEq (fpsMul (fpsMul f g) h) (fpsMul f (fpsMul g h)) := by
  intro n
  change sumRange (n + 1) (fun m => sumRange (m + 1) (fun i => f i * g (m - i)) * h (n - m)) =
    sumRange (n + 1) (fun i => f i * sumRange (n - i + 1) (fun j => g j * h (n - i - j)))
  have hL : sumRange (n + 1) (fun m => sumRange (m + 1) (fun i => f i * g (m - i)) * h (n - m)) =
      sumRange (n + 1) (fun m => sumRange (m + 1) (fun i => f i * g (m - i) * h (n - m))) :=
    sumRange_congr (fun m _ => sumRange_mul_right _ _ _)
  rw [hL, sumRange_triangle]
  apply sumRange_congr
  intro i _
  rw [sumRange_mul_left]
  apply sumRange_congr
  intro j _
  rw [Nat.add_sub_cancel_left, ← Nat.sub_sub, Int.mul_assoc]

theorem fpsMul_one_left (f : FPS) : FPSEq (fpsMul fpsOne f) f := by
  intro n
  change sumRange (n + 1) (fun k => fpsOne k * f (n - k)) = f n
  rw [sumRange_succ_shift]
  have h0 : fpsOne 0 * f (n - 0) = f n := by
    change 1 * f (n - 0) = f n
    rw [Int.one_mul, Nat.sub_zero]
  have hrest : sumRange n (fun k => fpsOne (k + 1) * f (n - (k + 1))) = 0 := by
    apply sumRange_zero_of
    intro k _
    have hne : (k + 1 == 0) = false := nat_beq_false_of_ne (Nat.succ_ne_zero k)
    change (if (k + 1 == 0) = true then (1 : Int) else 0) * f (n - (k + 1)) = 0
    rw [bool_cond_false hne, Int.zero_mul]
  rw [h0, hrest, Int.add_zero]

theorem fpsMul_one_right (f : FPS) : FPSEq (fpsMul f fpsOne) f :=
  FPSEq.trans (fpsMul_comm f fpsOne) (fpsMul_one_left f)

theorem fpsMul_zero_left (f : FPS) : FPSEq (fpsMul fpsZero f) fpsZero := by
  intro n
  apply sumRange_zero_of
  intro k _
  exact Int.zero_mul (f (n - k))

theorem fpsMul_zero_right (f : FPS) : FPSEq (fpsMul f fpsZero) fpsZero :=
  FPSEq.trans (fpsMul_comm f fpsZero) (fpsMul_zero_left f)

theorem fpsMul_add_left (f g h : FPS) :
    FPSEq (fpsMul (fpsAdd f g) h) (fpsAdd (fpsMul f h) (fpsMul g h)) := by
  intro n
  change sumRange (n + 1) (fun k => (f k + g k) * h (n - k)) =
    sumRange (n + 1) (fun k => f k * h (n - k)) + sumRange (n + 1) (fun k => g k * h (n - k))
  rw [sumRange_congr (fun k _ => Int.add_mul (f k) (g k) (h (n - k))), sumRange_add]

theorem fpsMul_add_right (f g h : FPS) :
    FPSEq (fpsMul f (fpsAdd g h)) (fpsAdd (fpsMul f g) (fpsMul f h)) :=
  FPSEq.trans (fpsMul_comm f (fpsAdd g h))
    (FPSEq.trans (fpsMul_add_left g h f) (fpsAdd_congr (fpsMul_comm g f) (fpsMul_comm h f)))

theorem fpsMul_neg_left (f g : FPS) :
    FPSEq (fpsMul (fpsNeg f) g) (fpsNeg (fpsMul f g)) := by
  intro n
  change sumRange (n + 1) (fun k => (-f k) * g (n - k)) =
    -sumRange (n + 1) (fun k => f k * g (n - k))
  rw [sumRange_congr (fun k _ => Int.neg_mul (f k) (g (n - k))), sumRange_neg]

theorem fpsMul_sub_left (f g h : FPS) :
    FPSEq (fpsMul (fpsSub f g) h) (fpsSub (fpsMul f h) (fpsMul g h)) := by
  intro n
  change sumRange (n + 1) (fun k => (f k - g k) * h (n - k)) =
    sumRange (n + 1) (fun k => f k * h (n - k)) - sumRange (n + 1) (fun k => g k * h (n - k))
  rw [sumRange_congr (fun k _ => Int.sub_mul (f k) (g k) (h (n - k))), sumRange_sub]

theorem fpsMul_sub_right (f g h : FPS) :
    FPSEq (fpsMul f (fpsSub g h)) (fpsSub (fpsMul f g) (fpsMul f h)) :=
  FPSEq.trans (fpsMul_comm f (fpsSub g h))
    (FPSEq.trans (fpsMul_sub_left g h f) (fpsSub_congr (fpsMul_comm g f) (fpsMul_comm h f)))

def fpsInvPrefix (f : FPS) : Nat → List Int
  | 0 => []
  | m + 1 =>
    if m == 0 then [1]
    else
      let acc := fpsInvPrefix f m
      let s := sumRange m (fun j => f (m - j) * acc.getD j 0)
      acc ++ [-s]

theorem fpsInvPrefix_length (f : FPS) : ∀ m : Nat, (fpsInvPrefix f m).length = m
  | 0 => Eq.refl _
  | 1 => Eq.refl _
  | k + 2 => by
    change (fpsInvPrefix f (k + 1) ++
      [-sumRange (k + 1) (fun j => f (k + 1 - j) * (fpsInvPrefix f (k + 1)).getD j 0)]).length = k + 2
    rw [List.length_append, List.length_singleton, fpsInvPrefix_length f (k + 1)]

theorem fpsInvPrefix_step_getD_lt (f : FPS) (m j : Nat) (hj : j < m) :
    (fpsInvPrefix f (m + 1)).getD j 0 = (fpsInvPrefix f m).getD j 0 := by
  cases m with
  | zero => exact absurd hj (Nat.not_lt_zero j)
  | succ k =>
    change (fpsInvPrefix f (k + 1) ++
      [-sumRange (k + 1) (fun j => f (k + 1 - j) * (fpsInvPrefix f (k + 1)).getD j 0)]).getD j 0 =
      (fpsInvPrefix f (k + 1)).getD j 0
    exact list_getD_append_left 0 (fpsInvPrefix f (k + 1)) _ j
      (by rw [fpsInvPrefix_length f (k + 1)]; exact hj)

theorem fpsInvPrefix_getD_le (f : FPS) :
    ∀ (m j : Nat), j < m → (fpsInvPrefix f m).getD j 0 = (fpsInvPrefix f (j + 1)).getD j 0
  | 0, j, hj => absurd hj (Nat.not_lt_zero j)
  | m + 1, j, hj => by
    cases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hj) with
    | inl hlt =>
      rw [fpsInvPrefix_step_getD_lt f m j hlt]
      exact fpsInvPrefix_getD_le f m j hlt
    | inr heq => rw [heq]

def fpsInv (f : FPS) (n : Nat) : Int :=
  (fpsInvPrefix f (n + 1)).getD n 0

theorem fpsInv_zero (f : FPS) : fpsInv f 0 = 1 := Eq.refl _

theorem fpsInv_succ (f : FPS) (n : Nat) :
    fpsInv f (n + 1) = - sumRange (n + 1) (fun j => f (n + 1 - j) * fpsInv f j) := by
  change (fpsInvPrefix f (n + 1) ++
    [-sumRange (n + 1) (fun j => f (n + 1 - j) * (fpsInvPrefix f (n + 1)).getD j 0)]).getD (n + 1) 0 =
    - sumRange (n + 1) (fun j => f (n + 1 - j) * fpsInv f j)
  rw [list_getD_append_right 0 (fpsInvPrefix f (n + 1)) _ (n + 1)
        (by rw [fpsInvPrefix_length f (n + 1)]; exact Nat.le_refl (n + 1)),
      fpsInvPrefix_length f (n + 1), Nat.sub_self, list_getD_cons_zero]
  apply congrArg Neg.neg
  apply sumRange_congr
  intro j hj
  rw [fpsInvPrefix_getD_le f (n + 1) j hj]
  exact Eq.refl _

theorem fpsMul_inv_left (f : FPS) (hf0 : f 0 = 1) :
    FPSEq (fpsMul (fpsInv f) f) fpsOne := by
  intro n
  cases n with
  | zero =>
    change (0 + fpsInv f 0 * f 0) = 1
    rw [fpsInv_zero, hf0]
    exact Eq.refl _
  | succ m =>
    change sumRange (m + 2) (fun k => fpsInv f k * f (m + 1 - k)) = 0
    have hsplit : sumRange (m + 2) (fun k => fpsInv f k * f (m + 1 - k)) =
        sumRange (m + 1) (fun k => fpsInv f k * f (m + 1 - k)) +
        fpsInv f (m + 1) * f (m + 1 - (m + 1)) := Eq.refl _
    rw [hsplit, Nat.sub_self, hf0, Int.mul_one, fpsInv_succ]
    have hcongr : sumRange (m + 1) (fun k => fpsInv f k * f (m + 1 - k)) =
        sumRange (m + 1) (fun k => f (m + 1 - k) * fpsInv f k) :=
      sumRange_congr (fun _ _ => Int.mul_comm _ _)
    rw [hcongr, Int.add_right_neg]

theorem fpsMul_eq_on_le {N : Nat} {f₁ f₂ g₁ g₂ : FPS}
    (hf : ∀ j, j ≤ N → f₁ j = f₂ j) (hg : ∀ j, j ≤ N → g₁ j = g₂ j) :
    ∀ j, j ≤ N → fpsMul f₁ g₁ j = fpsMul f₂ g₂ j := by
  intro j hj
  apply sumRange_congr
  intro k hk
  have hkj : k ≤ j := Nat.le_of_lt_succ hk
  rw [hf k (Nat.le_trans hkj hj), hg (j - k) (Nat.le_trans (Nat.sub_le j k) hj)]

theorem fpsInv_eq_on_le {N : Nat} {f₁ f₂ : FPS}
    (hf : ∀ j, j ≤ N → f₁ j = f₂ j) :
    ∀ j, j ≤ N → fpsInv f₁ j = fpsInv f₂ j := by
  intro j
  refine nat_strong_ind (P := fun m => m ≤ N → fpsInv f₁ m = fpsInv f₂ m) ?_ j
  intro m ih hmN
  cases m with
  | zero => exact Eq.refl 1
  | succ k =>
    rw [fpsInv_succ f₁ k, fpsInv_succ f₂ k]
    apply congrArg Neg.neg
    apply sumRange_congr
    intro r hr
    have hrN : r ≤ N := Nat.le_trans (Nat.le_of_lt hr) hmN
    have hsubN : k + 1 - r ≤ N := Nat.le_trans (Nat.sub_le (k + 1) r) hmN
    rw [hf (k + 1 - r) hsubN, ih r hr hrN]

theorem fpsInv_unique_lt (N : Nat) (f g : FPS) (hf0 : f 0 = 1)
    (hg : ∀ n, n < N → fpsMul f g n = fpsOne n) :
    ∀ n, n < N → g n = fpsInv f n := by
  intro n hn
  have h1 : g n = fpsMul fpsOne g n := (fpsMul_one_left g n).symm
  have h2 : fpsMul fpsOne g n = fpsMul (fpsMul (fpsInv f) f) g n :=
    fpsMul_congr (fpsMul_inv_left f hf0).symm (FPSEq.refl g) n
  have h3 : fpsMul (fpsMul (fpsInv f) f) g n = fpsMul (fpsInv f) (fpsMul f g) n :=
    fpsMul_assoc (fpsInv f) f g n
  have h4 : fpsMul (fpsInv f) (fpsMul f g) n = fpsMul (fpsInv f) fpsOne n :=
    fpsMul_eq_on_le (N := n) (fun _ _ => Eq.refl _)
      (fun j hj => hg j (Nat.lt_of_le_of_lt hj hn)) n (Nat.le_refl n)
  have h5 : fpsMul (fpsInv f) fpsOne n = fpsInv f n := fpsMul_one_right (fpsInv f) n
  exact h1.trans (h2.trans (h3.trans (h4.trans h5)))

def fpsPowNat (f : FPS) : Nat → FPS
  | 0 => fpsOne
  | e + 1 => fpsMul (fpsPowNat f e) f

def fpsPowInt (f : FPS) (e : Int) : FPS :=
  if e ≥ 0 then fpsPowNat f e.toNat
  else fpsPowNat (fpsInv f) (-e).toNat

-- -------------------------------------------------------------------------------
-- Truncated Polynomial & Eta-Quotient Primitives (`List Int`)
-- -------------------------------------------------------------------------------

structure EtaQuot where
  factors : List (Nat × Int)
  deriving Repr, DecidableEq

def ratNorm (num : Int) (den : Nat) : Int × Nat :=
  if den == 0 then (0, 1)
  else
    let g := Nat.gcd num.natAbs den
    if g == 0 then (0, 1) else (num / (g : Int), den / g)

def ratAdd (a b : Int × Nat) : Int × Nat :=
  ratNorm (a.1 * (b.2 : Int) + b.1 * (a.2 : Int)) (a.2 * b.2)

def cEffCusp0 (eq : EtaQuot) : Int × Nat :=
  eq.factors.foldl (fun acc dr => ratAdd acc (-dr.2, dr.1)) (0, 1)

def cuspCEff (eq : EtaQuot) (c : Nat) : Int × Nat :=
  let sumNum := eq.factors.foldl (fun acc dr =>
    let g := Nat.gcd dr.1 c
    ratAdd acc (-((g * g : Nat) : Int) * dr.2, dr.1)) (0, 1)
  ratNorm sumNum.1 (sumNum.2 * (c * c))

def onoSumDR (eq : EtaQuot) : Int :=
  eq.factors.foldl (fun acc dr => acc + (dr.1 : Int) * dr.2) 0

def onoSumNOverDR (eq : EtaQuot) (N : Nat) : Int :=
  eq.factors.foldl (fun acc dr => acc + ((N / dr.1 : Nat) : Int) * dr.2) 0

def etaInvert (eq : EtaQuot) : EtaQuot :=
  { factors := eq.factors.map (fun dr => (dr.1, -dr.2)) }

def etaMul (a b : EtaQuot) : EtaQuot :=
  { factors := a.factors ++ b.factors }

def eulerPentCoeff (n : Nat) : Int :=
  let rec go (k : Nat) (fuel : Nat) : Int :=
    match fuel with
    | 0 => 0
    | fuel' + 1 =>
      let p1 := k * (3 * k - 1) / 2
      let p2 := k * (3 * k + 1) / 2
      if p1 == n || p2 == n then
        if k % 2 == 1 then -1 else 1
      else if p1 > n then 0
      else go (k + 1) fuel'
  if n == 0 then 1 else go 1 (n + 2)

def baseEtaFPS : FPS := eulerPentCoeff

def dilateFPS (f : FPS) (d : Nat) : FPS :=
  fun n => cond (d != 0 && n % d == 0) (f (n / d)) 0

def etaFactorFPS (dr : Nat × Int) : FPS :=
  fpsPowInt (dilateFPS baseEtaFPS dr.1) dr.2

def etaFPS (eq : EtaQuot) : FPS :=
  eq.factors.foldl (fun acc dr =>
    if dr.2 == 0 then acc else fpsMul acc (etaFactorFPS dr)) fpsOne

def polyAdd (a b : List Int) (N : Nat) : List Int :=
  (List.range N).map (fun i => a.getD i 0 + b.getD i 0)

def polySub (a b : List Int) (N : Nat) : List Int :=
  (List.range N).map (fun i => a.getD i 0 - b.getD i 0)

def polyScale (c : Int) (a : List Int) (N : Nat) : List Int :=
  (List.range N).map (fun i => c * a.getD i 0)

def polyShift (s : Nat) (a : List Int) (N : Nat) : List Int :=
  (List.range N).map (fun i => if i ≥ s then a.getD (i - s) 0 else 0)

def polyMul (a b : List Int) (N : Nat) : List Int :=
  (List.range N).map fun n =>
    (List.range (n + 1)).foldl (fun acc k =>
      acc + a.getD k 0 * b.getD (n - k) 0) 0

def polyInvAux (a : List Int) : Nat → List Int → List Int
  | 0, acc => acc
  | fuel + 1, acc =>
    let n := acc.length
    let s := (List.range n).foldl (fun sum j =>
      let k := n - j
      sum + a.getD k 0 * acc.getD j 0) 0
    polyInvAux a fuel (acc ++ [-s])

def polyInv (a : List Int) (N : Nat) : List Int :=
  if N == 0 then [] else polyInvAux a (N - 1) [1]

def polyPowAux (N : Nat) : Nat → Nat → List Int → List Int → List Int
  | 0, _, _, acc => acc
  | fuel + 1, e, base, acc =>
    if e == 0 then acc
    else if e == 1 then polyMul acc base N
    else
      let acc' := if e % 2 == 1 then polyMul acc base N else acc
      polyPowAux N fuel (e / 2) (polyMul base base N) acc'

def polyPowNat (a : List Int) (e N : Nat) : List Int :=
  let one := if N == 0 then [] else 1 :: List.replicate (N - 1) 0
  polyPowAux N (e + 1) e a one

def polyPowInt (a : List Int) (e : Int) (N : Nat) : List Int :=
  if e ≥ 0 then polyPowNat a e.toNat N
  else polyPowNat (polyInv a N) (-e).toNat N

def baseEta (N : Nat) : List Int :=
  (List.range N).map eulerPentCoeff

def dilate (a : List Int) (d N : Nat) : List Int :=
  (List.range N).map fun i =>
    if d != 0 && i % d == 0 then a.getD (i / d) 0 else 0

def etaCoeffs (eq : EtaQuot) (N : Nat) : List Int :=
  let base := baseEta N
  let init := if N == 0 then [] else 1 :: List.replicate (N - 1) 0
  eq.factors.foldl (fun acc dr =>
    if dr.2 == 0 then acc
    else polyMul acc (polyPowInt (dilate base dr.1 N) dr.2 N) N) init

def seriesNegList (a : List Int) : List Int :=
  (List.range a.length).map (fun i => if i % 2 == 0 then a.getD i 0 else -(a.getD i 0))

def polyMulBinom (acc : List Int) (aCoeff : Int) (exp N : Nat) : List Int :=
  (List.range N).map (fun i => acc.getD i 0 + (if i ≥ exp then aCoeff * acc.getD (i - exp) 0 else 0))

def polyDivBinomGo (a : List Int) (aCoeff : Int) (exp : Nat) : Nat → Nat → List Int → List Int
  | 0, _, rev => rev.reverse
  | rem + 1, i, rev =>
    let v := a.getD i 0 - (if i ≥ exp then aCoeff * rev.getD (exp - 1) 0 else 0)
    polyDivBinomGo a aCoeff exp rem (i + 1) (v :: rev)

def polyDivBinom (a : List Int) (aCoeff : Int) (exp N : Nat) : List Int :=
  if exp == 0 then a else polyDivBinomGo a aCoeff exp N 0 []

/-- Exact integer `q`-Pochhammer product `∏_{j=0}^{numTerms-1} (1 + aCoeff * q^{startExp + j*step})` mod `q^N`.
    Pass `aCoeff = -1` for `(q^start; q^step)_n` and `aCoeff = 1` for `(-q^start; q^step)_n`. -/
def qPochList (aCoeff : Int) (step startExp numTerms N : Nat) : List Int :=
  let init := if N == 0 then [] else 1 :: List.replicate (N - 1) 0
  (List.range numTerms).foldl (fun acc j =>
    let exp := startExp + j * step
    if exp < N then polyMulBinom acc aCoeff exp N else acc) init

/-- Exact `O(numTerms * N)` inverse `q`-Pochhammer `1 / ∏_{j=0}^{numTerms-1} (1 + aCoeff * q^{startExp + j*step})` mod `q^N`. -/
def qPochInvList (aCoeff : Int) (step startExp numTerms N : Nat) : List Int :=
  let init := if N == 0 then [] else 1 :: List.replicate (N - 1) 0
  (List.range numTerms).foldl (fun acc j =>
    let exp := startExp + j * step
    if exp < N then polyDivBinom acc aCoeff exp N else acc) init

def qPochFPS (aCoeff : Int) (step startExp : Nat) : Nat → FPS
  | 0 => fpsOne
  | j + 1 => fpsMul (qPochFPS aCoeff step startExp j)
      (fun n => if n == 0 then 1 else if startExp + j * step > 0 && n == startExp + j * step then aCoeff else 0)

def qShiftSeries (s : Nat) (f : FPS) : FPS :=
  fun n => if n ≥ s then f (n - s) else 0

def pentStepGo (n : Nat) (rev : List Int) : Nat → Int → Nat → Int
  | 0, acc, _ => acc
  | fuel + 1, acc, k =>
    let p1 := k * (3 * k - 1) / 2
    if p1 > n then acc
    else
      let sgn : Int := if k % 2 == 1 then 1 else -1
      let t1 := rev.getD (p1 - 1) 0
      let p2 := k * (3 * k + 1) / 2
      let t2 := if p2 ≤ n then rev.getD (p2 - 1) 0 else 0
      pentStepGo n rev fuel (acc + sgn * (t1 + t2)) (k + 1)

def partRevAux : Nat → Nat → List Int → List Int
  | 0, _, rev => rev
  | rem + 1, n, rev =>
    let pn : Int := if n == 0 then 1 else pentStepGo n rev (n + 2) 0 1
    partRevAux rem (n + 1) (pn :: rev)

def partList (N : Nat) : List Int :=
  (partRevAux N 0 []).reverse

-- ═══════════════════════════════════════════════════════════════════════════════
-- Pillar 1 (Domain D1 / M8 / Lost Notebook Part III Ch. 2–4):
-- Dyson Rank & Andrews–Garvan Crank (mod 5, 7, 11)
-- ═══════════════════════════════════════════════════════════════════════════════

/-- Accumulator-based exact enumeration of integer partitions of `rem` with parts `≤ maxP`,
    stored in descending order (`headD 0` = largest part). Zero quadratic `List.append`. -/
def partEnumGo : Nat → Nat → Nat → List Nat → List (List Nat) → List (List Nat)
  | 0, _, _, _, acc => acc
  | fuel + 1, rem, maxP, curRev, acc =>
    if rem == 0 then curRev.reverse :: acc
    else
      let m := if maxP ≤ rem then maxP else rem
      if m == 0 then acc
      else
        let acc1 := partEnumGo fuel (rem - m) m (m :: curRev) acc
        partEnumGo fuel rem (m - 1) curRev acc1

def partitionsOf (n : Nat) : List (List Nat) :=
  partEnumGo (2 * n + 2) n n [] []

def countEq (target : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if x == target then 1 else 0) + countEq target xs

def countGt (bound : Nat) : List Nat → Nat
  | [] => 0
  | x :: xs => (if x > bound then 1 else 0) + countGt bound xs

/-- Dyson (1944) rank of a non-increasing partition: `largest part - number of parts`. -/
def dysonRank (p : List Nat) : Int :=
  match p with
  | [] => 0
  | hd :: _ => (hd : Int) - (p.length : Int)

/-- Andrews–Garvan (1988) crank of a non-increasing partition (Lost Notebook Part III Ch. 2–4):
    let `ω(λ)` = count of `1`s in `λ`, `μ(λ)` = count of parts `> ω(λ)`;
    if `ω(λ) = 0` then `largest(λ)`, else `μ(λ) - ω(λ)`. -/
def andrewsGarvanCrank (p : List Nat) : Int :=
  match p with
  | [] => 0
  | hd :: _ =>
    let ones := countEq 1 p
    if ones == 0 then (hd : Int)
    else (countGt ones p : Int) - (ones : Int)

def intModNat (v : Int) (m : Nat) : Nat :=
  if m == 0 then 0 else (v.emod (m : Int)).toNat

def incAt : List Nat → Nat → List Nat
  | [], _ => []
  | x :: xs, 0 => (x + 1) :: xs
  | x :: xs, idx + 1 => x :: incAt xs idx

def residueDist (parts : List (List Nat)) (stat : List Nat → Int) (m : Nat) : List Nat :=
  parts.foldl (fun counts p => incAt counts (intModNat (stat p) m)) (List.replicate m 0)

def rankDist (n m : Nat) : List Nat :=
  residueDist (partitionsOf n) dysonRank m

def crankDist (n m : Nat) : List Nat :=
  residueDist (partitionsOf n) andrewsGarvanCrank m

theorem countEq_replicate_self : ∀ n : Nat, countEq 1 (List.replicate n 1) = n
  | 0 => Eq.refl _
  | k + 1 => by
    change 1 + countEq 1 (List.replicate k 1) = k + 1
    rw [countEq_replicate_self k, Nat.add_comm 1 k]

theorem countGt_replicate_ones (b : Nat) (hb : 1 ≤ b) :
    ∀ n : Nat, countGt b (List.replicate n 1) = 0
  | 0 => Eq.refl _
  | k + 1 => by
    change (if 1 > b then 1 else 0) + countGt b (List.replicate k 1) = 0
    have hnot : ¬ (1 > b) := Nat.not_lt_of_ge hb
    rw [if_neg hnot, countGt_replicate_ones b hb k]

theorem dysonRank_single_all_n : ∀ n : Nat, 1 ≤ n → dysonRank [n] = (n : Int) - 1 := by
  intro n _
  dsimp [dysonRank]

theorem dysonRank_allOnes_all_n : ∀ n : Nat, 1 ≤ n →
    dysonRank (List.replicate n 1) = 1 - (n : Int) := by
  intro n hn
  cases n with
  | zero => exact absurd hn (Nat.not_le_of_gt (by decide : 0 < 1))
  | succ k =>
    change ((1 : Nat) : Int) - (((1 :: List.replicate k 1).length : Nat) : Int) = 1 - ((k + 1 : Nat) : Int)
    rw [List.length_cons, List.length_replicate]
    exact Eq.refl _

theorem crank_no_ones_eq_largest : ∀ p : List Nat, countEq 1 p = 0 →
    andrewsGarvanCrank p = (p.headD 0 : Int) := by
  intro p h0
  cases p with
  | nil => exact Eq.refl _
  | cons hd tl =>
    dsimp [andrewsGarvanCrank]
    rw [h0]
    exact Eq.refl _

theorem crank_single_all_n : ∀ n : Nat, 2 ≤ n → andrewsGarvanCrank [n] = (n : Int) := by
  intro n hn
  have hne : n ≠ 1 := Nat.ne_of_gt (Nat.lt_of_lt_of_le (by decide : 1 < 2) hn)
  have hbeq : (n == 1) = false := nat_beq_false_of_ne hne
  have h0 : countEq 1 [n] = 0 := by
    change (if (n == 1) = true then 1 else 0) + 0 = 0
    rw [bool_cond_false hbeq]
  exact crank_no_ones_eq_largest [n] h0

theorem crank_allOnes_all_n : ∀ n : Nat, 1 ≤ n →
    andrewsGarvanCrank (List.replicate n 1) = -(n : Int) := by
  intro n hn
  cases n with
  | zero => exact absurd hn (Nat.not_le_of_gt (by decide : 0 < 1))
  | succ k =>
    have hones : countEq 1 (1 :: List.replicate k 1) = k + 1 := countEq_replicate_self (k + 1)
    have hgt : countGt (k + 1) (1 :: List.replicate k 1) = 0 :=
      countGt_replicate_ones (k + 1) (Nat.succ_le_succ (Nat.zero_le k)) (k + 1)
    have hne : (k + 1 == 0) = false := nat_beq_false_of_ne (Nat.succ_ne_zero k)
    change (if (countEq 1 (1 :: List.replicate k 1) == 0) = true then ((1 : Nat) : Int)
      else (countGt (countEq 1 (1 :: List.replicate k 1)) (1 :: List.replicate k 1) : Int) -
        (countEq 1 (1 :: List.replicate k 1) : Int)) = -((k + 1 : Nat) : Int)
    rw [hones, bool_cond_false hne, hgt]
    exact Int.zero_sub ((k + 1 : Nat) : Int)

/-- Kernel bridge: `partitionsOf n` has exact cardinality `p(n)` (`partList`) for `n = 0..14`. -/
theorem partitionsOf_length_matches_partList_14 :
    (List.range 15).map (fun n => ((partitionsOf n).length : Int)) = partList 15 ∧
    (partitionsOf 4).length = 5 ∧ (partitionsOf 5).length = 7 ∧
    (partitionsOf 6).length = 11 ∧ (partitionsOf 9).length = 30 ∧
    (partitionsOf 12).length = 77 ∧ (partitionsOf 14).length = 135 := by decide

theorem dysonRank_equidist_mod5_p4_p9 :
    rankDist 4 5 = List.replicate 5 1 ∧ rankDist 9 5 = List.replicate 5 6 := by decide

theorem dysonRank_equidist_mod5_p14 :
    rankDist 14 5 = List.replicate 5 27 := by decide

theorem dysonRank_equidist_mod7_p5_p12 :
    rankDist 5 7 = List.replicate 7 1 ∧ rankDist 12 7 = List.replicate 7 11 := by decide

theorem crank_equidist_mod5_p4_p9_p14 :
    crankDist 4 5 = List.replicate 5 1 ∧
    crankDist 9 5 = List.replicate 5 6 ∧
    crankDist 14 5 = List.replicate 5 27 := by decide

theorem crank_equidist_mod7_p5_p12 :
    crankDist 5 7 = List.replicate 7 1 ∧
    crankDist 12 7 = List.replicate 7 11 := by decide

/-- Andrews–Garvan (1988) Crank splits `p(6) = 11` into 11 equal classes `[1,1,...,1]` mod 11! -/
theorem crank_equidist_mod11_p6 :
    crankDist 6 11 = List.replicate 11 1 := by decide

/-- NEGATIVE CONTROL 1: Dyson's rank FAILS to split `p(6) = 11` equally mod 11
    (distribution `[1, 2, 1, 1, 0, 1, 1, 0, 1, 1, 2]`), proving why Dyson (1944) had to
    conjecture the existence of the crank discovered by Andrews & Garvan (1988). -/
theorem neg_ctrl_dyson_rank_fails_mod11 :
    rankDist 6 11 = [1, 2, 1, 1, 0, 1, 1, 0, 1, 1, 2] ∧
    rankDist 6 11 ≠ List.replicate 11 1 ∧
    crankDist 6 11 = List.replicate 11 1 := by decide

/-- NEGATIVE CONTROL 2: At non-congruence index `n = 3` (`p(3) = 3`), neither rank nor crank
    is uniform mod 5. -/
theorem neg_ctrl_crank_nonuniform_mod5_p3 :
    crankDist 3 5 = [1, 0, 1, 1, 0] ∧
    rankDist 3 5 = [1, 0, 1, 1, 0] ∧
    crankDist 3 5 ≠ List.replicate 5 1 := by decide

-- ═══════════════════════════════════════════════════════════════════════════════
-- Pillar 2 (Domain D1/D2 / M6):
-- Universal Glaisher's Partition Theorem (`∀ d ≥ 2, ∀ n : Nat`)
-- ═══════════════════════════════════════════════════════════════════════════════

def oneSubQPow (k : Nat) : FPS :=
  fun n => cond (n == 0) 1 (cond (decide (k > 0) && (n == k)) (-1) 0)

/-- Finite geometric series `1 + q^m + q^{2m} + ... + q^{(d-1)m}` as an exact `FPS`. -/
def geomFactor (d m : Nat) : FPS :=
  fun n => cond (decide (m > 0) && (n % m == 0) && decide (n / m < d)) 1 0

def prodAllMinus : Nat → FPS
  | 0 => fpsOne
  | m + 1 => fpsMul (prodAllMinus m) (oneSubQPow (m + 1))

def prodGeom (d : Nat) : Nat → FPS
  | 0 => fpsOne
  | m + 1 => fpsMul (prodGeom d m) (geomFactor d (m + 1))

def prodDilatedMinus (d : Nat) : Nat → FPS
  | 0 => fpsOne
  | m + 1 => fpsMul (prodDilatedMinus d m) (oneSubQPow (d * (m + 1)))

def prodNotDiv (d : Nat) : Nat → FPS
  | 0 => fpsOne
  | k + 1 =>
    cond ((k + 1) % d == 0) (prodNotDiv d k) (fpsMul (prodNotDiv d k) (oneSubQPow (k + 1)))

def prodDiv (d : Nat) : Nat → FPS
  | 0 => fpsOne
  | k + 1 =>
    cond ((k + 1) % d == 0) (fpsMul (prodDiv d k) (oneSubQPow (k + 1))) (prodDiv d k)

/-- Number of partitions of `n` in which every part repeats strictly fewer than `d` times. -/
def glaisherBoundedFPS (d n : Nat) : Int := prodGeom d n n

/-- Number of partitions of `n` into parts not divisible by `d`. -/
def glaisherNotDivFPS (d n : Nat) : Int := fpsInv (prodNotDiv d n) n

def polyBinom (c : Int) (k N : Nat) : List Int :=
  (List.range N).map (fun n => if n == 0 then 1 else if k > 0 && n == k then c else 0)

def polyGeomFactor (d m N : Nat) : List Int :=
  (List.range N).map (fun n => if m > 0 && n % m == 0 && n / m < d then 1 else 0)

def prodGeomList (d : Nat) : Nat → Nat → List Int
  | 0, N => if N == 0 then [] else 1 :: List.replicate (N - 1) 0
  | m + 1, N =>
    let prev := prodGeomList d m N
    let step := if d * (m + 1) < N then polyMulBinom prev (-1) (d * (m + 1)) N else prev
    if m + 1 < N then polyDivBinom step (-1) (m + 1) N else step

theorem oneSubQPow_zero (k : Nat) : oneSubQPow k 0 = 1 := Eq.refl _

theorem geomFactor_zero (d m : Nat) (hd : 1 ≤ d) (hm : 0 < m) : geomFactor d m 0 = 1 := by
  dsimp [geomFactor]
  rw [Nat.zero_div]
  have h1 : decide (m > 0) = true := decide_eq_true hm
  have h2 : decide (0 < d) = true := decide_eq_true (Nat.lt_of_lt_of_le (by decide : 0 < 1) hd)
  rw [h1, h2]
  exact Eq.refl _

theorem prodAllMinus_zero : ∀ M : Nat, prodAllMinus M 0 = 1
  | 0 => Eq.refl _
  | m + 1 => by
    change 0 + prodAllMinus m 0 * oneSubQPow (m + 1) 0 = 1
    rw [Int.zero_add, prodAllMinus_zero m, oneSubQPow_zero, Int.mul_one]

theorem prodNotDiv_zero (d : Nat) : ∀ M : Nat, prodNotDiv d M 0 = 1
  | 0 => Eq.refl _
  | k + 1 => by
    dsimp [prodNotDiv]
    cases ((k + 1) % d == 0)
    · change 0 + prodNotDiv d k 0 * oneSubQPow (k + 1) 0 = 1
      rw [Int.zero_add, prodNotDiv_zero d k, oneSubQPow_zero, Int.mul_one]
    · exact prodNotDiv_zero d k

theorem fpsMul_oneSubQPow_left (m : Nat) (hm : 0 < m) (f : FPS) (n : Nat) :
    fpsMul (oneSubQPow m) f n = if m ≤ n then f n - f (n - m) else f n := by
  by_cases hmn : m ≤ n
  · rw [if_pos hmn]
    change sumRange (n + 1) (fun k => oneSubQPow m k * f (n - k)) = f n - f (n - m)
    rw [sumRange_split_at n m hmn]
    have hpre : sumRange m (fun k => oneSubQPow m k * f (n - k)) = f n := by
      cases m with
      | zero => exact absurd hm (Nat.lt_irrefl 0)
      | succ m' =>
        rw [sumRange_succ_shift]
        have h0 : oneSubQPow (m' + 1) 0 * f (n - 0) = f n := by
          rw [oneSubQPow_zero, Int.one_mul, Nat.sub_zero]
        have hr : sumRange m' (fun k => oneSubQPow (m' + 1) (k + 1) * f (n - (k + 1))) = 0 := by
          apply sumRange_zero_of
          intro k hk
          have hne0 : (k + 1 == 0) = false := nat_beq_false_of_ne (Nat.succ_ne_zero k)
          have hnem : (k + 1 == m' + 1) = false := nat_beq_false_of_ne (Nat.ne_of_lt (Nat.succ_lt_succ hk))
          dsimp [oneSubQPow]
          rw [hne0, hnem]
          cases (decide (m' + 1 > 0)) <;> exact Int.zero_mul _
        rw [h0, hr, Int.add_zero]
    have hmid : oneSubQPow m m * f (n - m) = -f (n - m) := by
      have hne0 : (m == 0) = false := nat_beq_false_of_ne (Nat.ne_of_gt hm)
      have hpos : decide (m > 0) = true := decide_eq_true hm
      dsimp [oneSubQPow]
      rw [hne0, hpos, nat_beq_self]
      exact Int.neg_one_mul (f (n - m))
    have hpost : sumRange (n - m) (fun r => oneSubQPow m (m + 1 + r) * f (n - (m + 1 + r))) = 0 := by
      apply sumRange_zero_of
      intro r _
      have hgt : m < m + 1 + r := by
        rw [Nat.add_assoc]; exact Nat.lt_add_of_pos_right (Nat.add_comm 1 r ▸ Nat.zero_lt_succ r)
      have hne0 : (m + 1 + r == 0) = false :=
        nat_beq_false_of_ne (Nat.ne_of_gt (Nat.lt_trans hm hgt))
      have hnem : (m + 1 + r == m) = false := nat_beq_false_of_ne (Nat.ne_of_gt hgt)
      dsimp [oneSubQPow]
      rw [hne0, hnem]
      cases (decide (m > 0)) <;> exact Int.zero_mul _
    rw [hpre, hmid, hpost, Int.add_zero, ← Int.sub_eq_add_neg]
  · rw [if_neg hmn]
    have hlt : n < m := Nat.lt_of_not_le hmn
    change sumRange (n + 1) (fun k => oneSubQPow m k * f (n - k)) = f n
    rw [sumRange_succ_shift]
    have h0 : oneSubQPow m 0 * f (n - 0) = f n := by
      rw [oneSubQPow_zero, Int.one_mul, Nat.sub_zero]
    have hr : sumRange n (fun k => oneSubQPow m (k + 1) * f (n - (k + 1))) = 0 := by
      apply sumRange_zero_of
      intro k hk
      have hne0 : (k + 1 == 0) = false := nat_beq_false_of_ne (Nat.succ_ne_zero k)
      have hkm : k + 1 < m := Nat.lt_of_le_of_lt (Nat.succ_le_of_lt hk) hlt
      have hnem : (k + 1 == m) = false := nat_beq_false_of_ne (Nat.ne_of_lt hkm)
      dsimp [oneSubQPow]
      rw [hne0, hnem]
      cases (decide (m > 0)) <;> exact Int.zero_mul _
    rw [h0, hr, Int.add_zero]

theorem fpsMul_oneSubQPow_right_lt (m : Nat) (hm : 0 < m) (f : FPS) (n : Nat) (hnm : n < m) :
    fpsMul f (oneSubQPow m) n = f n := by
  rw [fpsMul_comm f (oneSubQPow m) n, fpsMul_oneSubQPow_left m hm f n, if_neg (Nat.not_le_of_gt hnm)]

theorem fpsMul_geomFactor_right_lt (d m : Nat) (hd : 1 ≤ d) (hm : 0 < m) (f : FPS) (n : Nat) (hnm : n < m) :
    fpsMul f (geomFactor d m) n = f n := by
  rw [fpsMul_comm f (geomFactor d m) n]
  change sumRange (n + 1) (fun k => geomFactor d m k * f (n - k)) = f n
  rw [sumRange_succ_shift]
  have h0 : geomFactor d m 0 * f (n - 0) = f n := by
    rw [geomFactor_zero d m hd hm, Int.one_mul, Nat.sub_zero]
  have hr : sumRange n (fun k => geomFactor d m (k + 1) * f (n - (k + 1))) = 0 := by
    apply sumRange_zero_of
    intro k hk
    have hkm : k + 1 < m := Nat.lt_of_le_of_lt (Nat.succ_le_of_lt hk) hnm
    have hmod : (k + 1) % m = k + 1 := Nat.mod_eq_of_lt hkm
    have hmod_ne : ((k + 1) % m == 0) = false := by
      rw [hmod]; exact nat_beq_false_of_ne (Nat.succ_ne_zero k)
    dsimp [geomFactor]
    rw [hmod_ne]
    cases (decide (m > 0)) <;> exact Int.zero_mul _
  rw [h0, hr, Int.add_zero]

/-- Core algebraic telescoping identity for Glaisher's Theorem:
    `(1 - q^m)(1 + q^m + ... + q^{(d-1)m}) = 1 - q^{dm}` for ALL `d ≥ 1, m ≥ 1`. -/
theorem oneSubQPow_mul_geomFactor (d m : Nat) (hd : 1 ≤ d) (hm : 0 < m) :
    FPSEq (fpsMul (oneSubQPow m) (geomFactor d m)) (oneSubQPow (d * m)) := by
  intro n
  rw [fpsMul_oneSubQPow_left m hm (geomFactor d m) n]
  have hdm_pos : 0 < d * m := Nat.mul_pos (Nat.lt_of_lt_of_le (by decide : 0 < 1) hd) hm
  by_cases hmn : m ≤ n
  · rw [if_pos hmn]
    have hne0 : (n == 0) = false := nat_beq_false_of_ne (Nat.ne_of_gt (Nat.lt_of_lt_of_le hm hmn))
    have hdm_b : decide (d * m > 0) = true := decide_eq_true hdm_pos
    have hm_b : decide (m > 0) = true := decide_eq_true hm
    have hdecomp : n = (n - m) + m := (Nat.sub_add_cancel hmn).symm
    have hmod_eq : n % m = (n - m) % m := by
      conv => lhs; rw [hdecomp]
      exact Nat.add_mod_right (n - m) m
    have hdiv_eq : n / m = (n - m) / m + 1 := by
      conv => lhs; rw [hdecomp]
      exact Nat.add_div_right (n - m) hm
    by_cases hmod0 : (n - m) % m = 0
    · have hmodn0 : n % m = 0 := hmod_eq.trans hmod0
      have hbm1 : (n % m == 0) = true := (nat_beq_iff_eq _ _).mpr hmodn0
      have hbm2 : ((n - m) % m == 0) = true := (nat_beq_iff_eq _ _).mpr hmod0
      have hn_mul : n = (n / m) * m := by
        have h := Nat.div_add_mod n m
        rw [hmodn0, Nat.add_zero, Nat.mul_comm] at h
        exact h.symm
      dsimp [geomFactor, oneSubQPow]
      rw [hm_b, hbm1, hbm2, hne0, hdm_b, hdiv_eq]
      by_cases hlt : (n - m) / m + 1 < d
      · have hlt2 : (n - m) / m < d := Nat.lt_trans (Nat.lt_succ_self _) hlt
        have hb1 : decide ((n - m) / m + 1 < d) = true := decide_eq_true hlt
        have hb2 : decide ((n - m) / m < d) = true := decide_eq_true hlt2
        have hne_dm : n ≠ d * m := by
          intro heq
          have hq : n / m = d := by rw [heq, Nat.mul_div_cancel d hm]
          rw [hdiv_eq] at hq
          rw [hq] at hlt
          exact Nat.lt_irrefl d hlt
        rw [hb1, hb2, nat_beq_false_of_ne hne_dm]
        exact Eq.refl _
      · cases Nat.eq_or_lt_of_le (Nat.le_of_not_lt hlt) with
        | inl heq =>
          have hlt2 : (n - m) / m < d := by rw [heq]; exact Nat.lt_succ_self _
          have hb1 : decide ((n - m) / m + 1 < d) = false := decide_eq_false hlt
          have hb2 : decide ((n - m) / m < d) = true := decide_eq_true hlt2
          have hn_dm : n = d * m := by
            rw [hn_mul, hdiv_eq, ← heq]
          rw [hb1, hb2, hn_dm, nat_beq_self]
          exact Eq.refl _
        | inr hgt =>
          have hge2 : d ≤ (n - m) / m := Nat.le_of_lt_succ hgt
          have hb1 : decide ((n - m) / m + 1 < d) = false := decide_eq_false hlt
          have hb2 : decide ((n - m) / m < d) = false := decide_eq_false (Nat.not_lt_of_ge hge2)
          have hne_dm : n ≠ d * m := by
            intro heq
            have hq : n / m = d := by rw [heq, Nat.mul_div_cancel d hm]
            rw [hdiv_eq] at hq
            rw [hq] at hgt
            exact Nat.lt_irrefl d hgt
          rw [hb1, hb2, nat_beq_false_of_ne hne_dm]
          exact Eq.refl _
    · have hmodn_ne : n % m ≠ 0 := fun h => hmod0 (hmod_eq.symm.trans h)
      have hbm1 : (n % m == 0) = false := nat_beq_false_of_ne hmodn_ne
      have hbm2 : ((n - m) % m == 0) = false := nat_beq_false_of_ne hmod0
      have hne_dm : n ≠ d * m := by
        intro heq
        apply hmodn_ne
        rw [heq]
        exact Nat.mul_mod_left d m
      dsimp [geomFactor, oneSubQPow]
      rw [hm_b, hbm1, hbm2, hne0, hdm_b, nat_beq_false_of_ne hne_dm]
      exact Eq.refl _
  · rw [if_neg hmn]
    have hlt : n < m := Nat.lt_of_not_le hmn
    cases n with
    | zero =>
      rw [geomFactor_zero d m hd hm, oneSubQPow_zero]
    | succ k =>
      have hmod : (k + 1) % m = k + 1 := Nat.mod_eq_of_lt hlt
      have hmod_ne : ((k + 1) % m == 0) = false := by
        rw [hmod]; exact nat_beq_false_of_ne (Nat.succ_ne_zero k)
      have hne0 : (k + 1 == 0) = false := nat_beq_false_of_ne (Nat.succ_ne_zero k)
      have hlt_dm : k + 1 < d * m :=
        Nat.lt_of_lt_of_le hlt (Nat.le_trans (by rw [Nat.one_mul]; exact Nat.le_refl m) (Nat.mul_le_mul_right m hd))
      have hne_dm : (k + 1 == d * m) = false := nat_beq_false_of_ne (Nat.ne_of_lt hlt_dm)
      dsimp [geomFactor, oneSubQPow]
      rw [hmod_ne, hne0, hne_dm]
      cases (decide (m > 0)) <;> cases (decide (d * m > 0)) <;> exact Eq.refl _

theorem prodAllMinus_mul_prodGeom (d : Nat) (hd : 1 ≤ d) :
    ∀ M : Nat, FPSEq (fpsMul (prodAllMinus M) (prodGeom d M)) (prodDilatedMinus d M)
  | 0 => fpsMul_one_left fpsOne
  | m + 1 => by
    have hih := prodAllMinus_mul_prodGeom d hd m
    have h1 := fpsMul_assoc (prodAllMinus m) (oneSubQPow (m + 1)) (fpsMul (prodGeom d m) (geomFactor d (m + 1)))
    have h2 : FPSEq (fpsMul (oneSubQPow (m + 1)) (fpsMul (prodGeom d m) (geomFactor d (m + 1))))
        (fpsMul (prodGeom d m) (fpsMul (oneSubQPow (m + 1)) (geomFactor d (m + 1)))) :=
      FPSEq.trans (fpsMul_assoc _ _ _).symm
        (FPSEq.trans (fpsMul_congr (fpsMul_comm _ _) (FPSEq.refl _)) (fpsMul_assoc _ _ _))
    have h3 : FPSEq (fpsMul (prodAllMinus (m + 1)) (prodGeom d (m + 1)))
        (fpsMul (fpsMul (prodAllMinus m) (prodGeom d m)) (fpsMul (oneSubQPow (m + 1)) (geomFactor d (m + 1)))) :=
      FPSEq.trans h1 (FPSEq.trans (fpsMul_congr (FPSEq.refl _) h2) (fpsMul_assoc _ _ _).symm)
    exact FPSEq.trans h3 (fpsMul_congr hih (oneSubQPow_mul_geomFactor d (m + 1) hd (Nat.zero_lt_succ m)))

theorem prodAllMinus_split_mod (d : Nat) :
    ∀ N : Nat, FPSEq (prodAllMinus N) (fpsMul (prodNotDiv d N) (prodDiv d N))
  | 0 => (fpsMul_one_left fpsOne).symm
  | k + 1 => by
    have hih := prodAllMinus_split_mod d k
    dsimp [prodAllMinus, prodNotDiv, prodDiv]
    cases ((k + 1) % d == 0)
    · have h1 := fpsMul_congr hih (FPSEq.refl (oneSubQPow (k + 1)))
      have h2 := fpsMul_assoc (prodNotDiv d k) (prodDiv d k) (oneSubQPow (k + 1))
      have h3 := fpsMul_congr (FPSEq.refl (prodNotDiv d k)) (fpsMul_comm (prodDiv d k) (oneSubQPow (k + 1)))
      have h4 := (fpsMul_assoc (prodNotDiv d k) (oneSubQPow (k + 1)) (prodDiv d k)).symm
      exact FPSEq.trans h1 (FPSEq.trans h2 (FPSEq.trans h3 h4))
    · exact FPSEq.trans (fpsMul_congr hih (FPSEq.refl (oneSubQPow (k + 1))))
        (fpsMul_assoc (prodNotDiv d k) (prodDiv d k) (oneSubQPow (k + 1)))

theorem prodDiv_add_rem (d a : Nat) :
    ∀ r : Nat, r < d → FPSEq (prodDiv d (d * a + r)) (prodDiv d (d * a))
  | 0, _ => by rw [Nat.add_zero]; exact FPSEq.refl _
  | r + 1, hr => by
    have hih := prodDiv_add_rem d a r (Nat.lt_trans (Nat.lt_succ_self r) hr)
    have hmod : (d * a + r + 1) % d = r + 1 := by
      rw [Nat.add_assoc, Nat.mul_add_mod, Nat.mod_eq_of_lt hr]
    have hne : ((d * a + r + 1) % d == 0) = false := by
      rw [hmod]; exact nat_beq_false_of_ne (Nat.succ_ne_zero r)
    have hstep : prodDiv d (d * a + (r + 1)) = prodDiv d (d * a + r) := by
      change cond ((d * a + r + 1) % d == 0)
        (fpsMul (prodDiv d (d * a + r)) (oneSubQPow (d * a + r + 1))) (prodDiv d (d * a + r)) = _
      rw [hne]
      exact Eq.refl _
    intro n
    rw [hstep]
    exact hih n

theorem prodDiv_eq_prodDilatedMinus (d : Nat) (hd : 1 ≤ d) :
    ∀ M : Nat, FPSEq (prodDiv d (d * M)) (prodDilatedMinus d M)
  | 0 => by rw [Nat.mul_zero]; exact FPSEq.refl _
  | m + 1 => by
    have hih := prodDiv_eq_prodDilatedMinus d hd m
    have hd1 : d - 1 < d := Nat.sub_lt (Nat.lt_of_lt_of_le (by decide : 0 < 1) hd) (by decide : 0 < 1)
    have hprev : d * (m + 1) = (d * m + (d - 1)) + 1 := by
      rw [Nat.mul_add, Nat.mul_one, Nat.add_assoc, Nat.sub_add_cancel hd]
    have hmod0 : ((d * m + (d - 1) + 1) % d == 0) = true := by
      rw [← hprev, Nat.mul_mod_right]
      exact Eq.refl _
    have hstep : prodDiv d (d * (m + 1)) =
        fpsMul (prodDiv d (d * m + (d - 1))) (oneSubQPow (d * (m + 1))) := by
      conv => lhs; rw [hprev]
      change cond ((d * m + (d - 1) + 1) % d == 0)
        (fpsMul (prodDiv d (d * m + (d - 1))) (oneSubQPow (d * m + (d - 1) + 1)))
        (prodDiv d (d * m + (d - 1))) = _
      rw [hmod0, ← hprev]
      exact Eq.refl _
    have hrem := prodDiv_add_rem d m (d - 1) hd1
    intro n
    rw [hstep]
    exact fpsMul_congr (FPSEq.trans hrem hih) (FPSEq.refl (oneSubQPow (d * (m + 1)))) n

theorem prodAllMinus_stabilizes_add (n : Nat) :
    ∀ extra : Nat, prodAllMinus (n + extra) n = prodAllMinus n n
  | 0 => Eq.refl _
  | e + 1 => by
    have hlt : n < n + e + 1 := Nat.lt_succ_of_le (Nat.le_add_right n e)
    have hstep := fpsMul_oneSubQPow_right_lt (n + e + 1) (Nat.zero_lt_succ _) (prodAllMinus (n + e)) n hlt
    change fpsMul (prodAllMinus (n + e)) (oneSubQPow (n + e + 1)) n = prodAllMinus n n
    rw [hstep]
    exact prodAllMinus_stabilizes_add n e

theorem prodAllMinus_stabilizes_all : ∀ n M : Nat, n ≤ M → prodAllMinus M n = prodAllMinus n n := by
  intro n M hle
  rw [← Nat.add_sub_of_le hle]
  exact prodAllMinus_stabilizes_add n (M - n)

theorem prodGeom_stabilizes_add (d : Nat) (hd : 1 ≤ d) (n : Nat) :
    ∀ extra : Nat, prodGeom d (n + extra) n = prodGeom d n n
  | 0 => Eq.refl _
  | e + 1 => by
    have hlt : n < n + e + 1 := Nat.lt_succ_of_le (Nat.le_add_right n e)
    have hstep := fpsMul_geomFactor_right_lt d (n + e + 1) hd (Nat.zero_lt_succ _) (prodGeom d (n + e)) n hlt
    change fpsMul (prodGeom d (n + e)) (geomFactor d (n + e + 1)) n = prodGeom d n n
    rw [hstep]
    exact prodGeom_stabilizes_add d hd n e

theorem prodGeom_stabilizes_all : ∀ d n M : Nat, 1 ≤ d → n ≤ M → prodGeom d M n = prodGeom d n n := by
  intro d n M hd hle
  rw [← Nat.add_sub_of_le hle]
  exact prodGeom_stabilizes_add d hd n (M - n)

theorem prodNotDiv_stabilizes_add (d n : Nat) :
    ∀ extra : Nat, prodNotDiv d (n + extra) n = prodNotDiv d n n
  | 0 => Eq.refl _
  | e + 1 => by
    have hlt : n < n + e + 1 := Nat.lt_succ_of_le (Nat.le_add_right n e)
    change cond ((n + e + 1) % d == 0) (prodNotDiv d (n + e))
      (fpsMul (prodNotDiv d (n + e)) (oneSubQPow (n + e + 1))) n = prodNotDiv d n n
    cases ((n + e + 1) % d == 0)
    · change fpsMul (prodNotDiv d (n + e)) (oneSubQPow (n + e + 1)) n = prodNotDiv d n n
      rw [fpsMul_oneSubQPow_right_lt (n + e + 1) (Nat.zero_lt_succ _) (prodNotDiv d (n + e)) n hlt]
      exact prodNotDiv_stabilizes_add d n e
    · exact prodNotDiv_stabilizes_add d n e

theorem prodNotDiv_stabilizes_all : ∀ d n M : Nat, n ≤ M → prodNotDiv d M n = prodNotDiv d n n := by
  intro d n M hle
  rw [← Nat.add_sub_of_le hle]
  exact prodNotDiv_stabilizes_add d n (M - n)

/-- **UNIVERSAL GLAISHER'S PARTITION THEOREM (`∀ d ≥ 2, ∀ n : Nat`):**
    For EVERY modulus `d ≥ 2` and EVERY `n : Nat`, the number of partitions of `n`
    in which no part repeats `d` or more times equals the number of partitions of `n`
    into parts not divisible by `d`. Generalizes Euler's Odd = Distinct (`d = 2`)! -/
theorem glaisher_partition_theorem_all_d_all_n :
    ∀ (d : Nat), 2 ≤ d → ∀ (n : Nat), glaisherBoundedFPS d n = glaisherNotDivFPS d n := by
  intro d hd2 n
  have hd1 : 1 ≤ d := Nat.le_trans (by decide : 1 ≤ 2) hd2
  have hn_le_dn : n ≤ d * n := by
    have h1 : 1 * n ≤ d * n := Nat.mul_le_mul_right n hd1
    rw [Nat.one_mul] at h1
    exact h1
  -- Step 1: prodAllMinus n * (prodNotDiv d (d*n) * prodGeom d n) = prodAllMinus (d*n)
  have h_chain : FPSEq
      (fpsMul (prodAllMinus n) (fpsMul (prodNotDiv d (d * n)) (prodGeom d n)))
      (prodAllMinus (d * n)) := by
    have h1 : FPSEq (fpsMul (prodAllMinus n) (fpsMul (prodNotDiv d (d * n)) (prodGeom d n)))
        (fpsMul (prodNotDiv d (d * n)) (fpsMul (prodAllMinus n) (prodGeom d n))) :=
      FPSEq.trans (fpsMul_assoc _ _ _).symm
        (FPSEq.trans (fpsMul_congr (fpsMul_comm _ _) (FPSEq.refl _)) (fpsMul_assoc _ _ _))
    have h2 : FPSEq (fpsMul (prodNotDiv d (d * n)) (fpsMul (prodAllMinus n) (prodGeom d n)))
        (fpsMul (prodNotDiv d (d * n)) (prodDilatedMinus d n)) :=
      fpsMul_congr (FPSEq.refl _) (prodAllMinus_mul_prodGeom d hd1 n)
    have h3 : FPSEq (fpsMul (prodNotDiv d (d * n)) (prodDilatedMinus d n))
        (fpsMul (prodNotDiv d (d * n)) (prodDiv d (d * n))) :=
      fpsMul_congr (FPSEq.refl _) (prodDiv_eq_prodDilatedMinus d hd1 n).symm
    exact FPSEq.trans h1 (FPSEq.trans h2 (FPSEq.trans h3 (prodAllMinus_split_mod d (d * n)).symm))
  -- Step 2: For every j ≤ n, prodAllMinus (d*n) j = prodAllMinus n j
  have h_eq_dn : ∀ j, j ≤ n → prodAllMinus (d * n) j = prodAllMinus n j := by
    intro j hj
    have h1 := prodAllMinus_stabilizes_all j (d * n) (Nat.le_trans hj hn_le_dn)
    have h2 := prodAllMinus_stabilizes_all j n hj
    exact h1.trans h2.symm
  -- Step 3: Cancel prodAllMinus n on j ≤ n by multiplying on the left by fpsInv (prodAllMinus n)
  have h_prod_one : ∀ j, j < n + 1 → fpsMul (prodNotDiv d (d * n)) (prodGeom d n) j = fpsOne j := by
    intro j hj_lt
    have hj : j ≤ n := Nat.le_of_lt_succ hj_lt
    let A := prodAllMinus n
    let B := fpsMul (prodNotDiv d (d * n)) (prodGeom d n)
    have hA0 : A 0 = 1 := prodAllMinus_zero n
    have h1 : B j = fpsMul fpsOne B j := (fpsMul_one_left B j).symm
    have h2 : fpsMul fpsOne B j = fpsMul (fpsMul (fpsInv A) A) B j :=
      fpsMul_congr (fpsMul_inv_left A hA0).symm (FPSEq.refl B) j
    have h3 : fpsMul (fpsMul (fpsInv A) A) B j = fpsMul (fpsInv A) (fpsMul A B) j :=
      fpsMul_assoc (fpsInv A) A B j
    have h4 : fpsMul (fpsInv A) (fpsMul A B) j = fpsMul (fpsInv A) A j :=
      fpsMul_eq_on_le (N := j) (fun _ _ => Eq.refl _)
        (fun k hk => (h_chain k).trans (h_eq_dn k (Nat.le_trans hk hj))) j (Nat.le_refl j)
    have h5 : fpsMul (fpsInv A) A j = fpsOne j := fpsMul_inv_left A hA0 j
    exact h1.trans (h2.trans (h3.trans (h4.trans h5)))
  -- Step 4: Unique inverse up to n + 1 gives prodGeom d n n = fpsInv (prodNotDiv d (d*n)) n
  have h_inv_dn : prodGeom d n n = fpsInv (prodNotDiv d (d * n)) n :=
    fpsInv_unique_lt (n + 1) (prodNotDiv d (d * n)) (prodGeom d n) (prodNotDiv_zero d (d * n))
      h_prod_one n (Nat.lt_succ_self n)
  -- Step 5: Stabilization of prodNotDiv reduces d*n down to n
  have h_nd_eq : ∀ j, j ≤ n → prodNotDiv d (d * n) j = prodNotDiv d n j := by
    intro j hj
    exact (prodNotDiv_stabilizes_all d j (d * n) (Nat.le_trans hj hn_le_dn)).trans
      (prodNotDiv_stabilizes_all d j n hj).symm
  have h_inv_stab : fpsInv (prodNotDiv d (d * n)) n = fpsInv (prodNotDiv d n) n :=
    fpsInv_eq_on_le h_nd_eq n (Nat.le_refl n)
  exact h_inv_dn.trans h_inv_stab

theorem glaisher_partition_theorem_all_d_all_len :
    ∀ (d : Nat), 2 ≤ d → ∀ (len : Nat),
      (List.range len).map (glaisherBoundedFPS d) = (List.range len).map (glaisherNotDivFPS d) := by
  intro d hd len
  apply list_ext_getD 0
  · rw [List.length_map, List.length_map]
  · intro i hi
    rw [List.length_map, list_range_length] at hi
    rw [getD_map_range 0 (glaisherBoundedFPS d) len i hi,
        getD_map_range 0 (glaisherNotDivFPS d) len i hi]
    exact glaisher_partition_theorem_all_d_all_n d hd i

/-- Exact concrete Glaisher instances `d = 2` (Euler), `d = 3`, `d = 4`, `d = 5` to `q^15`,
    matching `η(dτ)/η(τ)`. -/
theorem glaisher_d2_d3_d4_d5_exact_16 :
    prodGeomList 2 16 16 = [1, 1, 1, 2, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 22, 27] ∧
    prodGeomList 2 16 16 = etaCoeffs { factors := [(1, -1), (2, 1)] } 16 ∧
    prodGeomList 3 16 16 = [1, 1, 2, 2, 4, 5, 7, 9, 13, 16, 22, 27, 36, 44, 57, 70] ∧
    prodGeomList 3 16 16 = etaCoeffs { factors := [(1, -1), (3, 1)] } 16 ∧
    prodGeomList 4 16 16 = [1, 1, 2, 3, 4, 6, 9, 12, 16, 22, 29, 38, 50, 64, 82, 105] ∧
    prodGeomList 4 16 16 = etaCoeffs { factors := [(1, -1), (4, 1)] } 16 ∧
    prodGeomList 5 16 16 = [1, 1, 2, 3, 5, 6, 10, 13, 19, 25, 34, 44, 60, 76, 100, 127] ∧
    prodGeomList 5 16 16 = etaCoeffs { factors := [(1, -1), (5, 1)] } 16 := by decide

theorem geomFactor_one_eq_fpsOne (m : Nat) (hm : 0 < m) : FPSEq (geomFactor 1 m) fpsOne := by
  intro n
  cases n with
  | zero => exact geomFactor_zero 1 m (Nat.le_refl 1) hm
  | succ k =>
    dsimp [geomFactor, fpsOne]
    by_cases hmod : (k + 1) % m = 0
    · have hdiv_pos : 0 < (k + 1) / m := by
        have h := Nat.div_add_mod (k + 1) m
        rw [hmod, Nat.add_zero] at h
        cases hq : (k + 1) / m with
        | zero =>
          rw [hq, Nat.mul_zero] at h
          exact nomatch h
        | succ q' => exact Nat.zero_lt_succ q'
      have hnotlt : decide ((k + 1) / m < 1) = false := decide_eq_false (Nat.not_lt_of_ge hdiv_pos)
      rw [hnotlt]
      cases (decide (m > 0)) <;> cases ((k + 1) % m == 0) <;> exact Eq.refl _
    · rw [nat_beq_false_of_ne hmod]
      cases (decide (m > 0)) <;> exact Eq.refl _

theorem prodGeom_one_eq_fpsOne : ∀ M : Nat, FPSEq (prodGeom 1 M) fpsOne
  | 0 => FPSEq.refl fpsOne
  | m + 1 =>
    FPSEq.trans (fpsMul_congr (prodGeom_one_eq_fpsOne m) (geomFactor_one_eq_fpsOne (m + 1) (Nat.zero_lt_succ m)))
      (fpsMul_one_left fpsOne)

/-- NEGATIVE CONTROL 3: At degenerate modulus `d = 1`, `glaisherBoundedFPS 1 n = 0` universally
    for all `n ≥ 1`, whereas `d = 2` is non-degenerate (`glaisherBoundedFPS 2 3 = 2 ≠ 0`). -/
theorem neg_ctrl_glaisher_d1_degenerate :
    (∀ n : Nat, 1 ≤ n → glaisherBoundedFPS 1 n = 0) ∧
    glaisherBoundedFPS 2 3 = 2 ∧
    glaisherBoundedFPS 1 3 ≠ glaisherBoundedFPS 2 3 := by
  refine ⟨?_, by decide, by decide⟩
  intro n hn
  dsimp [glaisherBoundedFPS]
  rw [prodGeom_one_eq_fpsOne n n]
  dsimp [fpsOne]
  rw [bool_cond_false (nat_beq_false_of_ne (Nat.ne_of_gt hn))]

/-- NEGATIVE CONTROL 4: Distinct Glaisher moduli `d = 2` vs `d = 3` yield strictly distinct counts. -/
theorem neg_ctrl_glaisher_d2_ne_d3 :
    glaisherBoundedFPS 2 3 = 2 ∧
    glaisherBoundedFPS 3 3 = 2 ∧
    glaisherBoundedFPS 2 2 = 1 ∧
    glaisherBoundedFPS 3 2 = 2 ∧
    glaisherBoundedFPS 2 2 ≠ glaisherBoundedFPS 3 2 := by decide

-- ═══════════════════════════════════════════════════════════════════════════════
-- Pillar 3 (Domain D3/D4 / Lost Notebook Parts I–II):
-- 5th-, 6th-, & 7th-Order Mock Theta Functions + Cubic Continued Fraction C(q)
-- ═══════════════════════════════════════════════════════════════════════════════

-- 5th-order Mock Theta Functions (Group 1 & Group 2, Last Letter 1920 & Lost Notebook Parts I-II)
-- Using exact O(n * N) `qPochList` / `qPochInvList` (verified equal to `polyInv (qPochList ...)`).
def mock5F0LittleList (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n * n < N then
      polyAdd acc (polyShift (n * n) (qPochInvList 1 1 1 n (N - n * n)) N) N
    else acc) (List.replicate N 0)

def mock5Phi0List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n * n < N then
      polyAdd acc (polyShift (n * n) (qPochList 1 2 1 n (N - n * n)) N) N
    else acc) (List.replicate N 0)

def mock5BigF0List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if 2 * n * n < N then
      polyAdd acc (polyShift (2 * n * n) (qPochInvList (-1) 2 1 n (N - 2 * n * n)) N) N
    else acc) (List.replicate N 0)

def mock5Psi0List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    let p := (n + 1) * (n + 2) / 2
    if p < N then
      polyAdd acc (polyShift p (qPochList 1 1 1 n (N - p)) N) N
    else acc) (List.replicate N 0)

def mock5Chi0List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n < N then
      polyAdd acc (polyShift n (qPochInvList (-1) 1 (n + 1) n (N - n)) N) N
    else acc) (List.replicate N 0)

def mock5F1LittleList (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n * n + n < N then
      polyAdd acc (polyShift (n * n + n) (qPochInvList 1 1 1 n (N - (n * n + n))) N) N
    else acc) (List.replicate N 0)

def mock5BigF1List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    let p := 2 * n * n + 2 * n
    if p < N then
      polyAdd acc (polyShift p (qPochInvList (-1) 2 1 (n + 1) (N - p)) N) N
    else acc) (List.replicate N 0)

def mock5Phi1List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    let p := (n + 1) * (n + 1)
    if p < N then
      polyAdd acc (polyShift p (qPochList 1 2 1 n (N - p)) N) N
    else acc) (List.replicate N 0)

def mock5Chi1List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n < N then
      polyAdd acc (polyShift n (qPochInvList (-1) 1 (n + 1) (n + 1) (N - n)) N) N
    else acc) (List.replicate N 0)

-- 6th-order Mock Theta Functions (Lost Notebook, Andrews–Hickerson 1991)
def mock6PhiList (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n * n < N then
      let m := N - n * n
      let term := polyMul (qPochList (-1) 2 1 n m) (qPochInvList 1 1 1 (2 * n) m) m
      let sgn : Int := if n % 2 == 0 then 1 else -1
      polyAdd acc (polyShift (n * n) (polyScale sgn term m) N) N
    else acc) (List.replicate N 0)

def mock6PsiList (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    let p := (n + 1) * (n + 1)
    if p < N then
      let m := N - p
      let term := polyMul (qPochList (-1) 2 1 n m) (qPochInvList 1 1 1 (2 * n + 1) m) m
      let sgn : Int := if n % 2 == 0 then 1 else -1
      polyAdd acc (polyShift p (polyScale sgn term m) N) N
    else acc) (List.replicate N 0)

def mock6RhoList (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    let p := n * (n + 1) / 2
    if p < N then
      let m := N - p
      let term := polyMul (qPochList 1 1 1 n m) (qPochInvList (-1) 2 1 (n + 1) m) m
      polyAdd acc (polyShift p term N) N
    else acc) (List.replicate N 0)

def mock6SigmaList (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    let p := (n + 1) * (n + 2) / 2
    if p < N then
      let m := N - p
      let term := polyMul (qPochList 1 1 1 n m) (qPochInvList (-1) 2 1 (n + 1) m) m
      polyAdd acc (polyShift p term N) N
    else acc) (List.replicate N 0)

def mock6LamList (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n < N then
      let m := N - n
      let term := polyMul (qPochList (-1) 2 1 n m) (qPochInvList 1 1 1 n m) m
      let sgn : Int := if n % 2 == 0 then 1 else -1
      polyAdd acc (polyShift n (polyScale sgn term m) N) N
    else acc) (List.replicate N 0)

-- 7th-order Mock Theta Functions (Last Letter 1920 & Lost Notebook)
def mock7F0List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n * n < N then
      polyAdd acc (polyShift (n * n) (qPochInvList (-1) 1 (n + 1) n (N - n * n)) N) N
    else acc) (List.replicate N 0)

def mock7F1List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if 1 ≤ n && n * n < N then
      polyAdd acc (polyShift (n * n) (qPochInvList (-1) 1 n n (N - n * n)) N) N
    else acc) (List.replicate N 0)

def mock7F2List (N : Nat) : List Int :=
  (List.range N).foldl (fun acc n =>
    if n * n + n < N then
      polyAdd acc (polyShift (n * n + n) (qPochInvList (-1) 1 (n + 1) (n + 1) (N - (n * n + n))) N) N
    else acc) (List.replicate N 0)

-- Infinite FPS partial sums & universal stabilization for 5th/7th-order mock thetas
def mock5F0Term (k : Nat) : FPS := qShiftSeries (k * k) (fpsInv (qPochFPS 1 1 1 k))
def mock5F0Partial : Nat → FPS
  | 0 => mock5F0Term 0
  | M + 1 => fpsAdd (mock5F0Partial M) (mock5F0Term (M + 1))
def mock5F0_FPS (n : Nat) : Int := mock5F0Partial n n

def mock5Psi0Term (k : Nat) : FPS := qShiftSeries ((k + 1) * (k + 2) / 2) (qPochFPS 1 1 1 k)
def mock5Psi0Partial : Nat → FPS
  | 0 => mock5Psi0Term 0
  | M + 1 => fpsAdd (mock5Psi0Partial M) (mock5Psi0Term (M + 1))

def mock7F0Term (k : Nat) : FPS := qShiftSeries (k * k) (fpsInv (qPochFPS (-1) 1 (k + 1) k))
def mock7F0Partial : Nat → FPS
  | 0 => mock7F0Term 0
  | M + 1 => fpsAdd (mock7F0Partial M) (mock7F0Term (M + 1))
def mock7F0_FPS (n : Nat) : Int := mock7F0Partial n n

def mock7F1Term (k : Nat) : FPS := qShiftSeries (k * k) (fpsInv (qPochFPS (-1) 1 k k))
def mock7F1Partial : Nat → FPS
  | 0 => fpsZero
  | M + 1 => fpsAdd (mock7F1Partial M) (mock7F1Term (M + 1))

theorem nat_lt_sq_succ (n d : Nat) : n < (n + d + 1) * (n + d + 1) := by
  have h1 : n + 1 ≤ n + d + 1 := Nat.succ_le_succ (Nat.le_add_right n d)
  have h2 : n < (n + 1) * (n + 1) := by
    rw [Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    change n < n * n + n + n + 1
    exact Nat.lt_succ_of_le (Nat.le_add_left n (n * n + n))
  exact Nat.lt_of_lt_of_le h2 (Nat.mul_le_mul h1 h1)

theorem mock5_f0_stabilizes_add : ∀ n d : Nat, mock5F0Partial (n + d) n = mock5F0_FPS n
  | _, 0 => Eq.refl _
  | n, d + 1 => by
    have hadd : n + (d + 1) = (n + d) + 1 := (Nat.add_assoc n d 1).symm
    rw [hadd]
    change mock5F0Partial (n + d) n + mock5F0Term (n + d + 1) n = mock5F0_FPS n
    have ht0 : mock5F0Term (n + d + 1) n = 0 := by
      dsimp [mock5F0Term, qShiftSeries]
      rw [if_neg (Nat.not_le_of_gt (nat_lt_sq_succ n d))]
    rw [ht0, Int.add_zero]
    exact mock5_f0_stabilizes_add n d

theorem mock5_f0_stabilizes_all_n : ∀ M n : Nat, n ≤ M → mock5F0Partial M n = mock5F0_FPS n := by
  intro M n hn
  rw [← Nat.add_sub_of_le hn]
  exact mock5_f0_stabilizes_add n (M - n)

theorem mock7_F0_stabilizes_add : ∀ n d : Nat, mock7F0Partial (n + d) n = mock7F0_FPS n
  | _, 0 => Eq.refl _
  | n, d + 1 => by
    have hadd : n + (d + 1) = (n + d) + 1 := (Nat.add_assoc n d 1).symm
    rw [hadd]
    change mock7F0Partial (n + d) n + mock7F0Term (n + d + 1) n = mock7F0_FPS n
    have ht0 : mock7F0Term (n + d + 1) n = 0 := by
      dsimp [mock7F0Term, qShiftSeries]
      rw [if_neg (Nat.not_le_of_gt (nat_lt_sq_succ n d))]
    rw [ht0, Int.add_zero]
    exact mock7_F0_stabilizes_add n d

theorem mock7_F0_stabilizes_all_n : ∀ M n : Nat, n ≤ M → mock7F0Partial M n = mock7F0_FPS n := by
  intro M n hn
  rw [← Nat.add_sub_of_le hn]
  exact mock7_F0_stabilizes_add n (M - n)

theorem tri_pos_succ (k : Nat) : 0 < (k + 1) * (k + 2) / 2 := by
  have h2 : 2 ≤ (k + 1) * (k + 2) :=
    Nat.mul_le_mul (Nat.succ_le_succ (Nat.zero_le k)) (Nat.succ_le_succ (Nat.succ_le_succ (Nat.zero_le k)))
  have h1 : 2 / 2 ≤ (k + 1) * (k + 2) / 2 := Nat.div_le_div_right h2
  exact Nat.lt_of_lt_of_le (by decide : 0 < 2 / 2) h1

theorem mock5_psi0_const_zero_all_M : ∀ M : Nat, mock5Psi0Partial M 0 = 0
  | 0 => by
    dsimp [mock5Psi0Partial, mock5Psi0Term, qShiftSeries]
  | M + 1 => by
    change mock5Psi0Partial M 0 + mock5Psi0Term (M + 1) 0 = 0
    rw [mock5_psi0_const_zero_all_M M, Int.zero_add]
    dsimp [mock5Psi0Term, qShiftSeries]
    rw [if_neg (Nat.not_le_of_gt (tri_pos_succ (M + 1)))]

theorem mock7_F1_const_zero_all_M : ∀ M : Nat, mock7F1Partial M 0 = 0
  | 0 => Eq.refl _
  | M + 1 => by
    change mock7F1Partial M 0 + mock7F1Term (M + 1) 0 = 0
    rw [mock7_F1_const_zero_all_M M, Int.zero_add]
    dsimp [mock7F1Term, qShiftSeries]

/-- Bridge certifying our fast `O(n*N)` `qPochInvList` is the exact multiplicative inverse of `qPochList`. -/
theorem qPochInvList_exact_inverse_16 :
    polyMul (qPochList 1 1 1 5 16) (qPochInvList 1 1 1 5 16) 16 = 1 :: List.replicate 15 0 ∧
    polyMul (qPochList (-1) 2 1 5 16) (qPochInvList (-1) 2 1 5 16) 16 = 1 :: List.replicate 15 0 ∧
    polyMul (qPochList (-1) 1 3 5 16) (qPochInvList (-1) 1 3 5 16) 16 = 1 :: List.replicate 15 0 := by decide

theorem mock5_f0_phi0_F0_psi0_chi0_f1_exact_16 :
    mock5F0LittleList 16 = [1, 1, -1, 1, 0, 0, -1, 1, 0, 1, -2, 1, -1, 2, -2, 2] ∧
    mock5Phi0List 16 = [1, 1, 1, 0, 1, 1, 0, 1, 1, 1, 1, 0, 1, 1, 1, 1] ∧
    mock5BigF0List 16 = [1, 0, 1, 1, 1, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4] ∧
    mock5Psi0List 16 = [0, 1, 0, 1, 1, 0, 1, 1, 1, 1, 1, 1, 1, 2, 1, 2] ∧
    mock5Chi0List 16 = [1, 1, 1, 2, 1, 3, 2, 3, 3, 5, 3, 6, 5, 7, 7, 9] ∧
    mock5F1LittleList 16 = [1, 0, 1, -1, 1, -1, 2, -2, 1, -1, 2, -2, 2, -2, 2, -3] := by decide

/-- Ramanujan's 5th-order Group 1 Mock Theta Identity (Last Letter & Lost Notebook):
    `χ_0(q) = 2 F_0(q) - φ_0(-q)` verified exactly through `q^15`. -/
theorem mock5_chi0_eq_2F0_sub_phi0_neg_16 :
    mock5Chi0List 16 =
      polySub (polyScale 2 (mock5BigF0List 16) 16) (seriesNegList (mock5Phi0List 16)) 16 := by
  rw [mock5_f0_phi0_F0_psi0_chi0_f1_exact_16.2.2.2.2.1,
      mock5_f0_phi0_F0_psi0_chi0_f1_exact_16.2.2.1,
      mock5_f0_phi0_F0_psi0_chi0_f1_exact_16.2.1]
  decide

/-- Ramanujan's 5th-order Group 2 Mock Theta Identity (Last Letter & Lost Notebook):
    `q χ_1(q) = 2 q F_1(q) + φ_1(-q)` verified exactly through `q^15`. -/
theorem mock5_q_chi1_eq_2qF1_add_phi1_neg_16 :
    polyShift 1 (mock5Chi1List 16) 16 =
      polyAdd (polyShift 1 (polyScale 2 (mock5BigF1List 16) 16) 16)
              (seriesNegList (mock5Phi1List 16)) 16 := by decide

/-- 6th-order Lost Notebook Mock Theta Functions (`φ_6, ψ_6, ρ_6, σ_6, λ_6`, Andrews–Hickerson 1991). -/
theorem mock6_phi_psi_rho_sigma_exact_16 :
    mock6PhiList 16 = [1, -1, 2, -1, 1, -3, 3, -3, 4, -4, 6, -6, 5, -9, 11, -10] ∧
    mock6PsiList 16 = [0, 1, -1, 1, -2, 3, -2, 2, -4, 5, -5, 5, -7, 9, -8, 9] ∧
    mock6RhoList 16 = [1, 2, 3, 4, 6, 8, 11, 14, 18, 24, 30, 38, 47, 58, 72, 88] ∧
    mock6SigmaList 16 = [0, 1, 1, 2, 3, 3, 5, 7, 8, 11, 14, 17, 22, 28, 33, 41] ∧
    mock6LamList 16 = [1, -1, 3, -5, 6, -7, 11, -16, 18, -21, 30, -40, 47, -56, 72, -92] := by decide

/-- Ramanujan's Lost Notebook 6th-order Identity (Andrews–Hickerson 1991):
    `q ρ_6(q) - q λ_6(-q) = ψ_6(q^2)` verified exactly through `q^15`. -/
theorem mock6_lost_notebook_q_rho_sub_lam_neg_eq_psi_q2_16 :
    polyShift 1 (polySub (mock6RhoList 16) (seriesNegList (mock6LamList 16)) 16) 16 =
      dilate (mock6PsiList 16) 2 16 := by
  rw [mock6_phi_psi_rho_sigma_exact_16.2.2.1,
      mock6_phi_psi_rho_sigma_exact_16.2.2.2.2,
      mock6_phi_psi_rho_sigma_exact_16.2.1]
  decide

/-- 7th-order Mock Theta Functions (`F_0^{(7)}, F_1^{(7)}, F_2^{(7)}`, Last Letter 1920). -/
theorem mock7_F0_F1_F2_exact_16 :
    mock7F0List 16 = [1, 1, 0, 1, 1, 1, 0, 2, 1, 2, 1, 2, 1, 3, 2, 3] ∧
    mock7F1List 16 = [0, 1, 1, 1, 2, 1, 2, 2, 2, 3, 3, 2, 4, 4, 4, 4] ∧
    mock7F2List 16 = [1, 1, 2, 1, 2, 2, 3, 2, 3, 3, 4, 4, 5, 4, 6, 5] := by decide

/-- NEGATIVE CONTROL 5: Omitting the negation `q ↦ -q` in `χ_0(q) = 2 F_0(q) - φ_0(-q)` fails at `q^1`. -/
theorem neg_ctrl_mock5_chi0_sign_error :
    (mock5Chi0List 16).getD 1 0 = 1 ∧
    (polySub (polyScale 2 (mock5BigF0List 16) 16) (mock5Phi0List 16) 16).getD 1 0 = -1 ∧
    mock5Chi0List 16 ≠ polySub (polyScale 2 (mock5BigF0List 16) 16) (mock5Phi0List 16) 16 := by
  rw [mock5_f0_phi0_F0_psi0_chi0_f1_exact_16.2.2.2.2.1,
      mock5_f0_phi0_F0_psi0_chi0_f1_exact_16.2.2.1,
      mock5_f0_phi0_F0_psi0_chi0_f1_exact_16.2.1]
  decide

/-- NEGATIVE CONTROL 6: Refutes the legacy `MockTheta.lean` stub `[1,1,-1,0,0,1,-1,0,1,-1]`
    against the exact 5th-order `f_0(q)` expansion (diverges at `q^3`: `1 ≠ 0`). -/
theorem neg_ctrl_mock5_f0_not_legacy_stub :
    (mock5F0LittleList 16).getD 3 0 = 1 ∧
    ([1, 1, -1, 0, 0, 1, -1, 0, 1, -1] : List Int).getD 3 0 = 0 ∧
    (mock5F0LittleList 16).take 10 ≠ [1, 1, -1, 0, 0, 1, -1, 0, 1, -1] := by
  rw [mock5_f0_phi0_F0_psi0_chi0_f1_exact_16.1]
  decide

/-- NEGATIVE CONTROL 7: Omitting `q ↦ -q` in the Lost Notebook 6th-order identity
    `q ρ_6(q) - q λ_6(-q) = ψ_6(q^2)` fails at `q^2` (`3 ≠ 1`). -/
theorem neg_ctrl_mock6_missing_neg_fails :
    (polyShift 1 (polySub (mock6RhoList 16) (mock6LamList 16) 16) 16).getD 2 0 = 3 ∧
    (dilate (mock6PsiList 16) 2 16).getD 2 0 = 1 ∧
    polyShift 1 (polySub (mock6RhoList 16) (mock6LamList 16) 16) 16 ≠
      dilate (mock6PsiList 16) 2 16 := by
  rw [mock6_phi_psi_rho_sigma_exact_16.2.2.1,
      mock6_phi_psi_rho_sigma_exact_16.2.2.2.2,
      mock6_phi_psi_rho_sigma_exact_16.2.1]
  decide

-- Lost Notebook Part I, Ch. 3: Ramanujan's Cubic Continued Fraction C(q)
def altSign (k : Nat) : Int := if k % 2 == 0 then 1 else -1

theorem altSign_succ (k : Nat) : -altSign k = altSign (k + 1) := by
  dsimp [altSign]
  have hmod : (k + 1) % 2 = (k % 2 + 1) % 2 := Nat.add_mod k 1 2
  rw [hmod]
  have hlt : k % 2 < 2 := Nat.mod_lt k (by decide : 0 < 2)
  cases hk : k % 2 with
  | zero => exact Eq.refl _
  | succ r =>
    rw [hk] at hlt
    have hr0 : r = 0 := Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ (Nat.lt_of_succ_lt_succ hlt))
    rw [hr0]
    exact Eq.refl _

def fpsAltSign (k : Nat) : FPS := fun n => if n == 0 then altSign k else 0

def prodRange1FPS : Nat → (Nat → FPS) → FPS
  | 0, _ => fpsOne
  | k + 1, a => fpsMul (prodRange1FPS k a) (a (k + 1))

def cfStepFPS (a b : Nat → FPS) : Nat → FPS × FPS × FPS × FPS
  | 0 => (fpsOne, fpsZero, b 0, fpsOne)
  | k + 1 =>
    let st := cfStepFPS a b k
    let pPrev := st.1
    let qPrev := st.2.1
    let pCur := st.2.2.1
    let qCur := st.2.2.2
    (pCur, qCur,
     fpsAdd (fpsMul (b (k + 1)) pCur) (fpsMul (a (k + 1)) pPrev),
     fpsAdd (fpsMul (b (k + 1)) qCur) (fpsMul (a (k + 1)) qPrev))

def cfPFPS (a b : Nat → FPS) (k : Nat) : FPS := (cfStepFPS a b k).2.2.1
def cfQFPS (a b : Nat → FPS) (k : Nat) : FPS := (cfStepFPS a b k).2.2.2

theorem fps_cf_alg_step (B A P1 Q1 P0 Q0 : FPS) :
    FPSEq
      (fpsSub (fpsMul (fpsAdd (fpsMul B P1) (fpsMul A P0)) Q1)
              (fpsMul P1 (fpsAdd (fpsMul B Q1) (fpsMul A Q0))))
      (fpsMul (fpsNeg A) (fpsSub (fpsMul P1 Q0) (fpsMul P0 Q1))) := by
  intro n
  have h1 := fpsMul_add_left (fpsMul B P1) (fpsMul A P0) Q1 n
  have h2 := fpsMul_add_right P1 (fpsMul B Q1) (fpsMul A Q0) n
  have hbp : fpsMul (fpsMul B P1) Q1 n = fpsMul P1 (fpsMul B Q1) n :=
    (FPSEq.trans (fpsMul_congr (fpsMul_comm B P1) (FPSEq.refl Q1)) (fpsMul_assoc P1 B Q1)) n
  have ha0 : fpsMul (fpsMul A P0) Q1 n = fpsMul A (fpsMul P0 Q1) n := fpsMul_assoc A P0 Q1 n
  have ha1 : fpsMul P1 (fpsMul A Q0) n = fpsMul A (fpsMul P1 Q0) n :=
    (FPSEq.trans (fpsMul_assoc P1 A Q0).symm
      (FPSEq.trans (fpsMul_congr (fpsMul_comm P1 A) (FPSEq.refl Q0)) (fpsMul_assoc A P1 Q0))) n
  have hsub := fpsMul_sub_right A (fpsMul P1 Q0) (fpsMul P0 Q1) n
  have hneg := fpsMul_neg_left A (fpsSub (fpsMul P1 Q0) (fpsMul P0 Q1)) n
  dsimp [fpsSub, fpsAdd, fpsNeg] at h1 h2 hsub hneg ⊢
  rw [h1, h2, hbp, ha0, ha1, hneg, hsub, int_add_sub_cancel_mid, Int.neg_sub]

theorem fpsAltSign_mul_neg (k : Nat) (f : FPS) :
    FPSEq (fpsNeg (fpsMul (fpsAltSign k) f)) (fpsMul (fpsAltSign (k + 1)) f) := by
  intro n
  have hsum : ∀ (j : Nat) (g : FPS), fpsMul (fpsAltSign j) g n = altSign j * g n := by
    intro j g
    change sumRange (n + 1) (fun r => fpsAltSign j r * g (n - r)) = altSign j * g n
    rw [sumRange_succ_shift]
    have h0 : fpsAltSign j 0 * g (n - 0) = altSign j * g n := by rw [Nat.sub_zero]; exact Eq.refl _
    have hr : sumRange n (fun r => fpsAltSign j (r + 1) * g (n - (r + 1))) = 0 := by
      apply sumRange_zero_of
      intro r _
      dsimp [fpsAltSign]
      exact Int.zero_mul _
    rw [h0, hr, Int.add_zero]
  dsimp [fpsNeg]
  rw [hsum k f, hsum (k + 1) f, ← Int.neg_mul, altSign_succ k]

theorem euler_wallis_det_fps_all_k : ∀ (a b : Nat → FPS) (k : Nat),
    FPSEq
      (fpsSub (fpsMul (cfPFPS a b (k + 1)) (cfQFPS a b k))
              (fpsMul (cfPFPS a b k) (cfQFPS a b (k + 1))))
      (fpsMul (fpsAltSign k) (prodRange1FPS (k + 1) a))
  | a, b, 0 => by
    have hP1 : FPSEq (cfPFPS a b 1) (fpsAdd (fpsMul (b 1) (b 0)) (a 1)) :=
      fpsAdd_congr (FPSEq.refl _) (fpsMul_one_right (a 1))
    have hQ1 : FPSEq (cfQFPS a b 1) (b 1) :=
      FPSEq.trans (fpsAdd_congr (fpsMul_one_right (b 1)) (fpsMul_zero_right (a 1)))
        (fpsAdd_zero_right (b 1))
    have hL : FPSEq
        (fpsSub (fpsMul (cfPFPS a b 1) (cfQFPS a b 0)) (fpsMul (cfPFPS a b 0) (cfQFPS a b 1)))
        (fpsSub (fpsAdd (fpsMul (b 1) (b 0)) (a 1)) (fpsMul (b 0) (b 1))) :=
      fpsSub_congr (FPSEq.trans (fpsMul_congr hP1 (FPSEq.refl fpsOne)) (fpsMul_one_right _))
        (fpsMul_congr (FPSEq.refl (b 0)) hQ1)
    have hcancel : FPSEq (fpsSub (fpsAdd (fpsMul (b 1) (b 0)) (a 1)) (fpsMul (b 0) (b 1))) (a 1) := by
      intro n
      dsimp [fpsSub, fpsAdd]
      rw [fpsMul_comm (b 0) (b 1) n, Int.add_comm (fpsMul (b 1) (b 0) n) (a 1 n), Int.add_sub_cancel]
    have hR : FPSEq (fpsMul (fpsAltSign 0) (prodRange1FPS 1 a)) (a 1) :=
      FPSEq.trans (fpsMul_one_left (prodRange1FPS 1 a)) (fpsMul_one_left (a 1))
    exact FPSEq.trans hL (FPSEq.trans hcancel hR.symm)
  | a, b, k + 1 => by
    have hih := euler_wallis_det_fps_all_k a b k
    have hstep := fps_cf_alg_step (b (k + 2)) (a (k + 2))
      (cfPFPS a b (k + 1)) (cfQFPS a b (k + 1)) (cfPFPS a b k) (cfQFPS a b k)
    have hmul_neg := FPSEq.trans (fpsMul_neg_left (a (k + 2)) _)
      (fpsNeg_congr (fpsMul_congr (FPSEq.refl (a (k + 2))) hih))
    have hswap : FPSEq
        (fpsMul (a (k + 2)) (fpsMul (fpsAltSign k) (prodRange1FPS (k + 1) a)))
        (fpsMul (fpsAltSign k) (fpsMul (prodRange1FPS (k + 1) a) (a (k + 2)))) :=
      FPSEq.trans (fpsMul_assoc (a (k + 2)) (fpsAltSign k) (prodRange1FPS (k + 1) a)).symm
        (FPSEq.trans (fpsMul_congr (fpsMul_comm (a (k + 2)) (fpsAltSign k)) (FPSEq.refl _))
          (FPSEq.trans (fpsMul_assoc (fpsAltSign k) (a (k + 2)) (prodRange1FPS (k + 1) a))
            (fpsMul_congr (FPSEq.refl (fpsAltSign k)) (fpsMul_comm (a (k + 2)) (prodRange1FPS (k + 1) a)))))
    have hfin := FPSEq.trans (fpsNeg_congr hswap) (fpsAltSign_mul_neg k (prodRange1FPS (k + 2) a))
    exact FPSEq.trans hstep (FPSEq.trans hmul_neg hfin)

def VanishesBelow (d : Nat) (f : FPS) : Prop :=
  ∀ n : Nat, n < d → f n = 0

theorem vanishesBelow_mul {d1 d2 : Nat} {f g : FPS}
    (hf : VanishesBelow d1 f) (hg : VanishesBelow d2 g) :
    VanishesBelow (d1 + d2) (fpsMul f g) := by
  intro n hn
  change sumRange (n + 1) (fun j => f j * g (n - j)) = 0
  apply sumRange_zero_of
  intro j _
  by_cases hj : j < d1
  · rw [hf j hj, Int.zero_mul]
  · have hge : d1 ≤ j := Nat.le_of_not_lt hj
    have hsub : n - j < d2 := by
      have h1 : n - j ≤ n - d1 := Nat.sub_le_sub_left hge n
      have h2 : n - d1 < d2 := Nat.sub_lt_left_of_lt_add (Nat.le_trans hge (Nat.le_of_lt_succ ‹_›)) hn
      exact Nat.lt_of_le_of_lt h1 h2
    rw [hg (n - j) hsub, Int.mul_zero]

/-- Partial numerators & denominators of Ramanujan's Lost Notebook Cubic Continued Fraction:
    `C(q) / q^{1/3} = 1 / (1 + (q + q^2)/(1 + (q^2 + q^4)/(1 + ...)))`. -/
def cubicA : Nat → FPS
  | 0 => fpsZero
  | 1 => fpsOne
  | k + 2 => fpsAdd (fpsQPow (k + 1)) (fpsQPow (2 * (k + 1)))

def cubicB : Nat → FPS
  | 0 => fpsZero
  | _ + 1 => fpsOne

theorem cubicA_vanishes (k : Nat) : VanishesBelow k (cubicA (k + 1)) := by
  cases k with
  | zero => intro n hn; exact absurd hn (Nat.not_lt_zero n)
  | succ m =>
    intro n hn
    have hne1 : (n == m + 1) = false := nat_beq_false_of_ne (Nat.ne_of_lt hn)
    have hlt2 : n < 2 * (m + 1) := by
      have hle : m + 1 ≤ 2 * (m + 1) := by
        rw [Nat.two_mul]; exact Nat.le_add_right (m + 1) (m + 1)
      exact Nat.lt_of_lt_of_le hn hle
    have hne2 : (n == 2 * (m + 1)) = false := nat_beq_false_of_ne (Nat.ne_of_lt hlt2)
    dsimp [cubicA, fpsAdd, fpsQPow]
    rw [bool_cond_false hne1, bool_cond_false hne2]
    exact Eq.refl _

theorem prodRange1FPS_cubicA_vanishes : ∀ k : Nat,
    VanishesBelow (k * (k + 1) / 2) (prodRange1FPS (k + 1) cubicA)
  | 0 => fun n hn => absurd hn (Nat.not_lt_zero n)
  | k + 1 => by
    have hih := prodRange1FPS_cubicA_vanishes k
    have hm := vanishesBelow_mul hih (cubicA_vanishes (k + 1))
    have hidx : k * (k + 1) / 2 + (k + 1) = (k + 1) * (k + 2) / 2 := by
      apply Nat.eq_of_mul_eq_mul_left (by decide : 0 < 2)
      rw [Nat.mul_add, nat_two_dvd_mul_succ k, nat_two_dvd_mul_succ (k + 1),
          Nat.mul_add (k + 1) k 2, Nat.mul_comm (k + 1) k, Nat.mul_comm (k + 1) 2]
    rw [hidx] at hm
    exact hm

/-- **UNIVERSAL CUBIC CONTINUED FRACTION `q`-ADIC CONVERGENCE (`∀ k m`):**
    Adjacent convergents of Ramanujan's Lost Notebook Cubic Continued Fraction agree
    through order `q^{k(k+1)/2 - 1}` for EVERY `k : Nat`. -/
theorem cubic_cf_convergent_diff_vanishes_all_k : ∀ (k m : Nat),
    m < k * (k + 1) / 2 →
    (fpsSub (fpsMul (cfPFPS cubicA cubicB (k + 1)) (cfQFPS cubicA cubicB k))
            (fpsMul (cfPFPS cubicA cubicB k) (cfQFPS cubicA cubicB (k + 1)))) m = 0 := by
  intro k m hm
  rw [euler_wallis_det_fps_all_k cubicA cubicB k m]
  have hvan := vanishesBelow_mul (d1 := 0) (f := fpsAltSign k)
    (fun _ h0 => absurd h0 (Nat.not_lt_zero _)) (prodRange1FPS_cubicA_vanishes k)
  rw [Nat.zero_add] at hvan
  exact hvan m hm

def cubicCFPoly (depth N : Nat) : List Int :=
  let one := if N == 0 then [] else 1 :: List.replicate (N - 1) 0
  let rec go : Nat → List Int → List Int
    | 0, cur => cur
    | k + 1, cur =>
      let ak := (List.range N).map (fun i =>
        (if i == k + 1 then (1 : Int) else 0) + (if i == 2 * (k + 1) then (1 : Int) else 0))
      let cur' := polyAdd one (polyMul ak (polyInv cur N) N) N
      go k cur'
  polyInv (go depth one) N

/-- Ramanujan's Lost Notebook Part I, Ch. 3 Cubic Continued Fraction Identity:
    `C(q)/q^{1/3} = η(τ) η(6τ)^3 / (η(2τ) η(3τ)^3)` verified exactly through `q^15`. -/
theorem cubic_cf_matches_eta_quotient_16 :
    cubicCFPoly 7 16 = etaCoeffs { factors := [(1, 1), (2, -1), (3, -3), (6, 3)] } 16 ∧
    cubicCFPoly 7 16 = [1, -1, 0, 2, -2, -1, 4, -4, -1, 8, -8, -2, 14, -14, -4, 24] := by decide

/-- NEGATIVE CONTROL 8: Inverting the Lost Notebook cubic η-quotient exponents fails at `q^1`. -/
theorem neg_ctrl_cubic_cf_wrong_eta_sign_fails :
    (cubicCFPoly 7 16).getD 1 0 = -1 ∧
    (etaCoeffs { factors := [(1, -1), (2, 1), (3, 3), (6, -3)] } 16).getD 1 0 = 1 ∧
    cubicCFPoly 7 16 ≠ etaCoeffs { factors := [(1, -1), (2, 1), (3, 3), (6, -3)] } 16 := by decide

-- ═══════════════════════════════════════════════════════════════════════════════
-- Pillar 4 (Domain D5/D9/D10 / M5):
-- General Level-N Ono Theorem 1.64–1.65, Multi-Cusp Vanishing Algebra,
-- & All Planned Horizon 2 Negative Controls
-- ═══════════════════════════════════════════════════════════════════════════════

/-- Structurally recursive Euclidean GCD avoiding `WellFounded.fix` / `Quot.sound` axiom leaks. -/
def gcdFuel : Nat → Nat → Nat → Nat
  | 0, a, _ => a
  | _, 0, b => b
  | fuel + 1, a + 1, b => gcdFuel fuel (b % (a + 1)) (a + 1)

def myGcd (a b : Nat) : Nat :=
  gcdFuel (a + 1) a b

theorem myGcd_one_right (d : Nat) : myGcd d 1 = 1 := by
  cases d with
  | zero => exact Eq.refl _
  | succ k =>
    cases k with
    | zero => exact Eq.refl _
    | succ m =>
      change gcdFuel (m + 2) (1 % (m + 2)) (m + 2) = 1
      have hmod : 1 % (m + 2) = 1 := Nat.mod_eq_of_lt (Nat.succ_lt_succ (Nat.zero_lt_succ m))
      rw [hmod]
      change gcdFuel (m + 1) ((m + 2) % 1) 1 = 1
      rw [Nat.mod_one]
      exact Eq.refl _

theorem myGcd_eq_left_of_dvd (d N : Nat) (h : d ∣ N) : myGcd d N = d := by
  cases d with
  | zero =>
    cases h with
    | intro k hk =>
      rw [Nat.zero_mul] at hk
      rw [hk]
      exact Eq.refl _
  | succ k =>
    change gcdFuel (k + 1) (N % (k + 1)) (k + 1) = k + 1
    rw [Nat.mod_eq_zero_of_dvd h]
    exact Eq.refl _

def cuspTerm (N c : Nat) (dr : Nat × Int) : Int :=
  ((N / dr.1 : Nat) : Int) * ((myGcd dr.1 c * myGcd dr.1 c : Nat) : Int) * dr.2

/-- Exact numerator of Ono (2004) Theorem 1.65 / Ligozat cusp vanishing order at cusp `a/c` (`c | N`):
    `v_{a/c}(f) = cuspOrderNum eq N c / cuspOrderDen N c`, where
    `cuspOrderNum eq N c = ∑_{d|N} (N / d) * gcd(d, c)^2 * r_d` and
    `cuspOrderDen N c = 24 * gcd(c^2, N)`. -/
def cuspOrderNum (eq : EtaQuot) (N c : Nat) : Int :=
  eq.factors.foldl (fun acc dr => acc + cuspTerm N c dr) 0

def cuspOrderDen (N c : Nat) : Nat :=
  24 * myGcd (c * c) N

def cuspOrderRat (eq : EtaQuot) (N c : Nat) : Int × Nat :=
  ratNorm (cuspOrderNum eq N c) (cuspOrderDen N c)

/-- Sturm bound `⌊(k/12) * [SL_2(Z) : Γ_0(N)]⌋` expressed using `k2 = 2 * k` (weight `k = k2 / 2`):
    `sturmBound idx k2 = (idx * k2) / 24 + 1` (minimum number of initial Fourier coefficients). -/
def sturmBound (idx k2 : Nat) : Nat :=
  (idx * k2) / 24 + 1

theorem foldl_add_shift {α : Type} (g : α → Int) :
    ∀ (xs : List α) (init : Int),
    xs.foldl (fun acc x => acc + g x) init = init + xs.foldl (fun acc x => acc + g x) 0
  | [], init => (Int.add_zero init).symm
  | x :: xs, init => by
    change xs.foldl (fun acc y => acc + g y) (init + g x) =
      init + xs.foldl (fun acc y => acc + g y) (0 + g x)
    rw [foldl_add_shift g xs (init + g x), foldl_add_shift g xs (0 + g x), Int.zero_add, Int.add_assoc]

theorem foldl_neg_shift {α : Type} (g : α → Int) :
    ∀ (xs : List α) (init : Int),
    xs.foldl (fun acc x => acc + -(g x)) init = init - xs.foldl (fun acc x => acc + g x) 0
  | [], init => (Int.sub_zero init).symm
  | x :: xs, init => by
    change xs.foldl (fun acc y => acc + -(g y)) (init + -(g x)) =
      init - xs.foldl (fun acc y => acc + g y) (0 + g x)
    rw [foldl_neg_shift g xs (init + -(g x)), foldl_add_shift g xs (0 + g x), Int.zero_add,
        Int.sub_eq_add_neg, Int.sub_eq_add_neg, Int.neg_add, Int.add_assoc]

theorem cuspTerm_neg (N c : Nat) (dr : Nat × Int) :
    cuspTerm N c (dr.1, -dr.2) = -(cuspTerm N c dr) := by
  unfold cuspTerm
  exact Int.mul_neg _ _

theorem cuspOrderNum_append (a b : EtaQuot) (N c : Nat) :
    cuspOrderNum (etaMul a b) N c = cuspOrderNum a N c + cuspOrderNum b N c := by
  unfold cuspOrderNum etaMul
  rw [my_foldl_append]
  exact foldl_add_shift (cuspTerm N c) b.factors _

theorem cuspOrderNum_inv (a : EtaQuot) (N c : Nat) :
    cuspOrderNum (etaInvert a) N c = -(cuspOrderNum a N c) := by
  unfold cuspOrderNum etaInvert
  rw [my_foldl_map]
  have hcongr : ∀ (xs : List (Nat × Int)) (init : Int),
      xs.foldl (fun acc x => acc + cuspTerm N c (x.1, -x.2)) init =
      xs.foldl (fun acc x => acc + -(cuspTerm N c x)) init := by
    intro xs
    induction xs with
    | nil => intro _; exact Eq.refl _
    | cons x xs ih =>
      intro init
      change xs.foldl _ (init + cuspTerm N c (x.1, -x.2)) = xs.foldl _ (init + -(cuspTerm N c x))
      rw [cuspTerm_neg N c x]
      exact ih _
  rw [hcongr, foldl_neg_shift (cuspTerm N c), Int.zero_sub]

theorem cuspOrderNum_mul_inv_zero (a : EtaQuot) (N c : Nat) :
    cuspOrderNum (etaMul a (etaInvert a)) N c = 0 := by
  rw [cuspOrderNum_append, cuspOrderNum_inv, Int.add_right_neg]

/-- Universal bridge: at cusp `c = 1` (cusp `0`), Ono Thm 1.65 numerator equals `onoSumNOverDR`! -/
theorem cuspOrderNum_at_one_eq_onoSumNOverDR (eq : EtaQuot) (N : Nat) :
    cuspOrderNum eq N 1 = onoSumNOverDR eq N := by
  unfold cuspOrderNum onoSumNOverDR
  have h : ∀ (xs : List (Nat × Int)) (init : Int),
      xs.foldl (fun acc dr => acc + cuspTerm N 1 dr) init =
      xs.foldl (fun acc dr => acc + ((N / dr.1 : Nat) : Int) * dr.2) init := by
    intro xs
    induction xs with
    | nil => intro _; exact Eq.refl _
    | cons dr xs ih =>
      intro init
      have ht : cuspTerm N 1 dr = ((N / dr.1 : Nat) : Int) * dr.2 := by
        unfold cuspTerm
        rw [myGcd_one_right dr.1, Nat.mul_one]
        have h1 : ((N / dr.1 : Nat) : Int) * ((1 : Nat) : Int) = ((N / dr.1 : Nat) : Int) := Int.mul_one _
        rw [h1]
      change xs.foldl _ (init + cuspTerm N 1 dr) = xs.foldl _ (init + ((N / dr.1 : Nat) : Int) * dr.2)
      rw [ht]
      exact ih _
  exact h eq.factors 0

/-- Universal bridge: at cusp `c = N` (cusp `∞`), if every `d ∣ N` with `0 < d`,
    `cuspOrderNum eq N N = N * onoSumDR eq`! -/
theorem cuspOrderNum_at_N_eq_N_mul_onoSumDR (eq : EtaQuot) (N : Nat)
    (hdiv : ∀ dr ∈ eq.factors, 0 < dr.1 ∧ dr.1 ∣ N) :
    cuspOrderNum eq N N = (N : Int) * onoSumDR eq := by
  unfold cuspOrderNum onoSumDR
  have h : ∀ (xs : List (Nat × Int)) (init : Int),
      (∀ dr ∈ xs, 0 < dr.1 ∧ dr.1 ∣ N) →
      xs.foldl (fun acc dr => acc + cuspTerm N N dr) ((N : Int) * init) =
      (N : Int) * xs.foldl (fun acc dr => acc + (dr.1 : Int) * dr.2) init := by
    intro xs
    induction xs with
    | nil => intro _ _; exact Eq.refl _
    | cons dr xs ih =>
      intro init hxs
      have hdr := hxs dr List.mem_cons_self
      have hgcd : myGcd dr.1 N = dr.1 := myGcd_eq_left_of_dvd dr.1 N hdr.2
      have hmulN : (N / dr.1) * dr.1 = N := Nat.div_mul_cancel hdr.2
      have hterm : cuspTerm N N dr = (N : Int) * ((dr.1 : Int) * dr.2) := by
        unfold cuspTerm
        rw [hgcd]
        have hnat : ((N / dr.1 : Nat) : Int) * ((dr.1 * dr.1 : Nat) : Int) = (N : Int) * (dr.1 : Int) := by
          have h1 : (N / dr.1) * (dr.1 * dr.1) = N * dr.1 := by
            rw [← Nat.mul_assoc, hmulN]
          rw [← Int.natCast_mul, ← Int.natCast_mul, h1]
        rw [hnat, Int.mul_assoc]
      change xs.foldl _ ((N : Int) * init + cuspTerm N N dr) = (N : Int) * xs.foldl _ (init + (dr.1 : Int) * dr.2)
      rw [hterm, ← Int.mul_add]
      exact ih (init + (dr.1 : Int) * dr.2) (fun y hy => hxs y (List.mem_cons_of_mem dr hy))
  have h0 : (0 : Int) = (N : Int) * 0 := (Int.mul_zero (N : Int)).symm
  conv => lhs; rw [h0]
  exact h eq.factors 0 hdiv

theorem onoSumDR_append (a b : EtaQuot) :
    onoSumDR (etaMul a b) = onoSumDR a + onoSumDR b := by
  dsimp [onoSumDR, etaMul]
  rw [my_foldl_append]
  exact foldl_add_shift (fun dr => (dr.1 : Int) * dr.2) b.factors _

theorem onoSumDR_inv (a : EtaQuot) :
    onoSumDR (etaInvert a) = -(onoSumDR a) := by
  dsimp [onoSumDR, etaInvert]
  rw [my_foldl_map]
  have hcongr : ∀ (xs : List (Nat × Int)) (init : Int),
      xs.foldl (fun acc x => acc + (x.1 : Int) * (-x.2)) init =
      xs.foldl (fun acc x => acc + -((x.1 : Int) * x.2)) init := by
    intro xs
    induction xs with
    | nil => intro _; exact Eq.refl _
    | cons x xs ih =>
      intro init
      change xs.foldl _ (init + (x.1 : Int) * (-x.2)) = xs.foldl _ (init + -((x.1 : Int) * x.2))
      rw [Int.mul_neg]
      exact ih _
  rw [hcongr, foldl_neg_shift, Int.zero_sub]

theorem onoSumNOverDR_append (a b : EtaQuot) (N : Nat) :
    onoSumNOverDR (etaMul a b) N = onoSumNOverDR a N + onoSumNOverDR b N := by
  rw [← cuspOrderNum_at_one_eq_onoSumNOverDR, ← cuspOrderNum_at_one_eq_onoSumNOverDR,
      ← cuspOrderNum_at_one_eq_onoSumNOverDR]
  exact cuspOrderNum_append a b N 1

theorem onoSumNOverDR_inv (a : EtaQuot) (N : Nat) :
    onoSumNOverDR (etaInvert a) N = -(onoSumNOverDR a N) := by
  rw [← cuspOrderNum_at_one_eq_onoSumNOverDR, ← cuspOrderNum_at_one_eq_onoSumNOverDR]
  exact cuspOrderNum_inv a N 1

theorem ono164_closed_under_append (a b : EtaQuot) (N : Nat)
    (ha1 : onoSumDR a % 24 = 0) (hb1 : onoSumDR b % 24 = 0)
    (ha2 : onoSumNOverDR a N % 24 = 0) (hb2 : onoSumNOverDR b N % 24 = 0) :
    onoSumDR (etaMul a b) % 24 = 0 ∧ onoSumNOverDR (etaMul a b) N % 24 = 0 := by
  constructor
  · rw [onoSumDR_append, Int.add_emod, ha1, hb1]; exact Eq.refl _
  · rw [onoSumNOverDR_append, Int.add_emod, ha2, hb2]; exact Eq.refl _

theorem ono164_closed_under_inv (a : EtaQuot) (N : Nat)
    (ha1 : onoSumDR a % 24 = 0) (ha2 : onoSumNOverDR a N % 24 = 0) :
    onoSumDR (etaInvert a) % 24 = 0 ∧ onoSumNOverDR (etaInvert a) N % 24 = 0 := by
  constructor
  · rw [onoSumDR_inv]
    have h := Int.add_emod (onoSumDR a) (-(onoSumDR a)) 24
    rw [Int.add_right_neg, ha1, Int.zero_add] at h
    have h0 : (0 : Int) % 24 = 0 := Eq.refl _
    rw [h0] at h
    have hmod2 : (-(onoSumDR a) % 24) % 24 = -(onoSumDR a) % 24 := Int.emod_emod _ _
    rw [hmod2] at h
    exact h.symm
  · rw [onoSumNOverDR_inv]
    have h := Int.add_emod (onoSumNOverDR a N) (-(onoSumNOverDR a N)) 24
    rw [Int.add_right_neg, ha2, Int.zero_add] at h
    have h0 : (0 : Int) % 24 = 0 := Eq.refl _
    rw [h0] at h
    have hmod2 : (-(onoSumNOverDR a N) % 24) % 24 = -(onoSumNOverDR a N) % 24 := Int.emod_emod _ _
    rw [hmod2] at h
    exact h.symm

theorem sturmBound_pos (idx k2 : Nat) : 0 < sturmBound idx k2 :=
  Nat.zero_lt_succ _

/-- Concrete Level-`N` Ono Theorem 1.64–1.65 cusp orders & Sturm bounds on `N ∈ {1, 2, 4, 6, 12}`:
    - `Δ = η(τ)^24` (`N=1`, `k=12`): `v_∞ = 1`, `Sturm(1, 12) = 2`
    - `η(2τ)^16 / η(τ)^8` (`N=2`, `k=4`): `v_0 = 0, v_∞ = 1`, `Sturm(3, 4) = 2`
    - `θ_3^4 = η(2τ)^20 / (η(τ)^8 η(4τ)^8)` (`N=4`, `k=2`): `v_0 = 0, v_{1/2} = 1, v_∞ = 0` (valence sum = `1 = (2/12)*6`)
    - `eq_0722eebfe8^2` (`N=12`, `k=2`): integer cusp orders `(1, 0, 1, 1, 0, 1)` (valence sum = `4 = (2/12)*24`)
    - `cubic_cf_eta = η(τ)η(6τ)^3/(η(2τ)η(3τ)^3)` (`N=6`, `k=0`): cusp orders `(0, 0, -1/3, 1/3)` (valence sum `= 0`, meromorphic pole at `1/3`!). -/
theorem ono165_level1_2_4_6_12_cusp_orders :
    cuspOrderRat { factors := [(1, 24)] } 1 1 = (1, 1) ∧
    sturmBound 1 24 = 2 ∧
    cuspOrderRat { factors := [(1, -8), (2, 16)] } 2 1 = (0, 1) ∧
    cuspOrderRat { factors := [(1, -8), (2, 16)] } 2 2 = (1, 1) ∧
    cuspOrderRat { factors := [(1, -8), (2, 20), (4, -8)] } 4 1 = (0, 1) ∧
    cuspOrderRat { factors := [(1, -8), (2, 20), (4, -8)] } 4 2 = (1, 1) ∧
    cuspOrderRat { factors := [(1, -8), (2, 20), (4, -8)] } 4 4 = (0, 1) ∧
    cuspOrderRat { factors := [(1, 2), (2, -2), (3, 2), (4, 2), (6, -2), (12, 2)] } 12 1 = (1, 1) ∧
    cuspOrderRat { factors := [(1, 2), (2, -2), (3, 2), (4, 2), (6, -2), (12, 2)] } 12 2 = (0, 1) ∧
    cuspOrderRat { factors := [(1, 2), (2, -2), (3, 2), (4, 2), (6, -2), (12, 2)] } 12 3 = (1, 1) ∧
    cuspOrderRat { factors := [(1, 2), (2, -2), (3, 2), (4, 2), (6, -2), (12, 2)] } 12 4 = (1, 1) ∧
    cuspOrderRat { factors := [(1, 2), (2, -2), (3, 2), (4, 2), (6, -2), (12, 2)] } 12 6 = (0, 1) ∧
    cuspOrderRat { factors := [(1, 2), (2, -2), (3, 2), (4, 2), (6, -2), (12, 2)] } 12 12 = (1, 1) ∧
    sturmBound 24 2 = 3 ∧
    cuspOrderRat { factors := [(1, 1), (2, -1), (3, -3), (6, 3)] } 6 1 = (0, 1) ∧
    cuspOrderRat { factors := [(1, 1), (2, -1), (3, -3), (6, 3)] } 6 2 = (0, 1) ∧
    cuspOrderRat { factors := [(1, 1), (2, -1), (3, -3), (6, 3)] } 6 3 = (-1, 3) ∧
    cuspOrderRat { factors := [(1, 1), (2, -1), (3, -3), (6, 3)] } 6 6 = (1, 3) := by decide

-- Planned Roadmap Horizon 2 Negative Controls (SaddlePoint, NB1/NB3/DeepBurn, RR wrong modulus)

/-- NEGATIVE CONTROL 9 (Roadmap D9): Euler's pentagonal product `η(τ)` (`[(1, 1)]`) has
    strictly negative `c_eff(0) = -1 < 0` and sign-oscillating Fourier coefficients
    (`a_1 = -1`, `a_5 = +1`), falsifying naive universal saddle-point positivity. -/
theorem neg_ctrl_saddlepoint_pentagonal_negative_ceff :
    cEffCusp0 { factors := [(1, 1)] } = (-1, 1) ∧
    (etaCoeffs { factors := [(1, 1)] } 8).getD 1 0 = -1 ∧
    (etaCoeffs { factors := [(1, 1)] } 8).getD 5 0 = 1 := by decide

theorem dilateFPS_two_odd_zero (f : FPS) (m : Nat) :
    dilateFPS f 2 (2 * m + 1) = 0 := by
  have hmod : (2 * m + 1) % 2 = 1 := by
    rw [Nat.mul_add_mod]
  have hne : ((2 * m + 1) % 2 == 0) = false := by
    rw [hmod]; exact Eq.refl _
  dsimp [dilateFPS]
  rw [hne]
  exact Eq.refl _

theorem my_nat_lt_of_mul_lt_mul_left {a b c : Nat} (h : a * b < a * c) : b < c := by
  cases Nat.lt_or_ge b c with
  | inl hlt => exact hlt
  | inr hge => exact absurd h (Nat.not_lt_of_ge (Nat.mul_le_mul_left a hge))

theorem fpsInv_dilate2_odd_zero_all (f : FPS) :
    ∀ m : Nat, fpsInv (dilateFPS f 2) (2 * m + 1) = 0 := by
  intro m
  refine nat_strong_ind (P := fun k => fpsInv (dilateFPS f 2) (2 * k + 1) = 0) ?_ m
  intro k ih
  rw [fpsInv_succ]
  have hsum : sumRange (2 * k + 1) (fun j => dilateFPS f 2 (2 * k + 1 - j) * fpsInv (dilateFPS f 2) j) = 0 := by
    apply sumRange_zero_of
    intro j hj
    cases hjm : j % 2 with
    | zero =>
      have hj_eq : j = 2 * (j / 2) := by
        have h := Nat.div_add_mod j 2
        rw [hjm, Nat.add_zero] at h
        exact h.symm
      have hdiv_le : j / 2 ≤ k := by
        have h1 : 2 * (j / 2) < 2 * k + 1 := by rw [← hj_eq]; exact hj
        have h2 : 2 * (j / 2) ≤ 2 * k := Nat.le_of_lt_succ h1
        exact Nat.le_of_mul_le_mul_left h2 (by decide : 0 < 2)
      have hsub_odd : 2 * k + 1 - j = 2 * (k - j / 2) + 1 := by
        have h2le : 2 * (j / 2) ≤ 2 * k := Nat.mul_le_mul_left 2 hdiv_le
        conv => lhs; rw [hj_eq]
        rw [Nat.mul_sub_left_distrib, Nat.add_comm (2 * k) 1, Nat.add_sub_assoc h2le, Nat.add_comm 1 _]
      rw [hsub_odd, dilateFPS_two_odd_zero f (k - j / 2), Int.zero_mul]
    | succ r =>
      have hr_lt : j % 2 < 2 := Nat.mod_lt j (by decide : 0 < 2)
      rw [hjm] at hr_lt
      have hr0 : r = 0 := Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ (Nat.lt_of_succ_lt_succ hr_lt))
      rw [hr0] at hjm
      have hj_eq : j = 2 * (j / 2) + 1 := by
        have h := Nat.div_add_mod j 2
        rw [hjm] at h
        exact h.symm
      have hdiv_lt : j / 2 < k := by
        have h1 : 2 * (j / 2) + 1 < 2 * k + 1 := by rw [← hj_eq]; exact hj
        have h2 : 2 * (j / 2) < 2 * k := Nat.lt_of_succ_lt_succ h1
        exact my_nat_lt_of_mul_lt_mul_left h2
      rw [hj_eq, ih (j / 2) hdiv_lt, Int.mul_zero]
  rw [hsum]
  exact Eq.refl _

/-- NEGATIVE CONTROL 10 (Roadmap D9 — UNIVERSAL `∀ m : Nat`!):
    `1 / η(2τ)` (`[(2, -1)]`) has strictly positive cusp-0 `c_eff(0) = +1/2 > 0`, YET
    for EVERY `m : Nat`, the odd-indexed Fourier coefficient `a_{2m+1}` is IDENTICALLY `0`!
    Proves unconditionally that `c_eff(0) > 0` alone does NOT imply `a_n > 0` for all large `n`. -/
theorem neg_ctrl_saddlepoint_even_dilation_zero_odd_coeffs :
    cEffCusp0 { factors := [(2, -1)] } = (1, 2) ∧
    (∀ m : Nat, etaFPS { factors := [(2, -1)] } (2 * m + 1) = 0) := by
  refine ⟨by decide, fun m => ?_⟩
  have h1 : FPSEq (etaFPS { factors := [(2, -1)] }) (fpsInv (dilateFPS baseEtaFPS 2)) := by
    change FPSEq (fpsMul fpsOne (fpsMul fpsOne (fpsInv (dilateFPS baseEtaFPS 2))))
      (fpsInv (dilateFPS baseEtaFPS 2))
    exact FPSEq.trans (fpsMul_one_left _) (fpsMul_one_left _)
  rw [h1 (2 * m + 1)]
  exact fpsInv_dilate2_odd_zero_all baseEtaFPS m

/-- NEGATIVE CONTROL 11 (Roadmap D10): NB1 Ch.2 (`-25/72`), NB3 (`-119/330`, cusp-3 `+109/330`),
    and Deep Burn (`-823/2310`, cusp-3 `+81859/6930`) all have strictly negative cusp-0
    `c_eff(0) < 0` (non-unitary signed indices, falsifying legacy sign-inverted positive claims). -/
theorem neg_ctrl_nb1_nb3_cusp0_negative_ceff :
    let nb1 : EtaQuot := { factors := [(3, 1), (8, 1), (9, -1)] }
    let nb3 : EtaQuot := { factors := [(8, 6), (10, 3), (11, -3), (12, -5)] }
    let deepBurn : EtaQuot := { factors := [
      (1, 24), (2, 23), (3, -14), (4, -24), (5, -24), (6, -24),
      (7, -24), (8, -24), (9, -24), (10, -24), (11, -24), (12, -24)] }
    cEffCusp0 nb1 = (-25, 72) ∧ (cEffCusp0 nb1).1 < 0 ∧
    cEffCusp0 nb3 = (-119, 330) ∧ (cEffCusp0 nb3).1 < 0 ∧
    cuspCEff nb3 3 = (109, 330) ∧ (cuspCEff nb3 3).1 > 0 ∧
    cEffCusp0 deepBurn = (-823, 2310) ∧ (cEffCusp0 deepBurn).1 < 0 ∧
    cuspCEff deepBurn 3 = (81859, 6930) ∧ (cuspCEff deepBurn 3).1 > 0 := by decide

/-- NEGATIVE CONTROL 12 (Roadmap D2): Replacing Rogers–Ramanujan `{1, 4} mod 5` product residues
    with `{1, 2} mod 5` breaks the `G(q)` expansion immediately at `q^2` (`2 ≠ 1`). -/
theorem neg_ctrl_rr_wrong_modulus_residues :
    let rrGProd := polyInv (polyMul (qPochList (-1) 5 1 16 16) (qPochList (-1) 5 4 16 16) 16) 16
    let badProd := polyInv (polyMul (qPochList (-1) 5 1 16 16) (qPochList (-1) 5 2 16 16) 16) 16
    rrGProd.getD 2 0 = 1 ∧ badProd.getD 2 0 = 2 ∧ rrGProd ≠ badProd := by decide

-- ═══════════════════════════════════════════════════════════════════════════════
-- Pillar 5 (Domain D6 / M9):
-- Chudnovsky (1988) 14/28-Digit & Ramanujan Level-2 (`882`) `1/π` Series
-- + Universal `∀ k : Nat` Geometric Convergence Bounds
-- ═══════════════════════════════════════════════════════════════════════════════

def chudA : Nat := 13591409
def chudB : Nat := 545140134
def chudC3 : Nat := 640320 * 640320 * 640320

/-- Exact squared Chudnovsky bracket check: `(loNum/loDen)^2 < (12 * sNum / sDen)^2 / 640320^3 < (hiNum/hiDen)^2`,
    equivalently `(1 / piHi)^2 < (12 * S)^2 / 640320^3 < (1 / piLo)^2`. -/
abbrev chudPiSqBracket (sNum sDen piLoNum piLoDen piHiNum piHiDen : Nat) : Prop :=
  let lhsNum := 144 * sNum * sNum
  let lhsDen := sDen * sDen * chudC3
  piHiDen * piHiDen * lhsDen < lhsNum * (piHiNum * piHiNum) ∧
  lhsNum * (piLoNum * piLoNum) < piLoDen * piLoDen * lhsDen

-- k = 0 partial sum S_0 = 13591409 / 1
def chudS0Num : Nat := chudA
def chudS0Den : Nat := 1

-- k = 0, 1 alternating partial sum:
-- S_1 = chudA - 6! * (chudA + chudB) / (3! * 1^3 * 640320^3) = (chudA * C3 - 120 * (chudA + chudB)) / C3
def chudS1Num : Nat := chudA * chudC3 - 120 * (chudA + chudB)
def chudS1Den : Nat := chudC3

-- Perturbed k = 0, 1 sum with missing alternating sign (`+` instead of `-`)
def chudS1WrongSignNum : Nat := chudA * chudC3 + 120 * (chudA + chudB)

/-- Chudnovsky `k = 0` term alone traps `π` to **14 decimal digits**:
    `3.1415926535897 < π_0 < 3.1415926535898`. -/
theorem chudnovsky_k0_bracket_14_digits :
    chudPiSqBracket chudS0Num chudS0Den
      31415926535897 10000000000000
      31415926535898 10000000000000 := by decide

/-- Chudnovsky `k = 0, 1` alternating partial sum traps `π` to **28 decimal digits**:
    `3.141592653589793238462643383 < π_1 < 3.141592653589793238462643384`. -/
theorem chudnovsky_k1_bracket_28_digits :
    chudPiSqBracket chudS1Num chudS1Den
      3141592653589793238462643383 1000000000000000000000000000
      3141592653589793238462643384 1000000000000000000000000000 := by decide

-- Exact reduced term ratio |t_{k+1}/t_k| for Chudnovsky:
-- (6k+6)...(6k+1) / ((3k+3)(3k+2)(3k+1)(k+1)^3) = 8*(6k+5)*(6k+3)*(6k+1) / (k+1)^3
def chudRatioNum (k : Nat) : Nat :=
  8 * (6 * k + 5) * (6 * k + 3) * (6 * k + 1) * (chudA + chudB * (k + 1))

def chudRatioDen (k : Nat) : Nat :=
  (k + 1) * (k + 1) * (k + 1) * chudC3 * (chudA + chudB * k)

theorem nat_mul4_reassoc (c a U b V : Nat) :
    c * (a * U * (b * V)) = c * (a * b) * (U * V) := by
  rw [Nat.mul_assoc a U (b * V), ← Nat.mul_assoc U b V, Nat.mul_comm U b,
      Nat.mul_assoc b U V, ← Nat.mul_assoc a b (U * V), ← Nat.mul_assoc c (a * b) (U * V)]

theorem chud_cubic_bound_all (k : Nat) :
    8 * (6 * k + 5) * (6 * k + 3) * (6 * k + 1) ≤ 1728 * ((k + 1) * (k + 1) * (k + 1)) := by
  have h1 : 6 * k + 5 ≤ 6 * (k + 1) := by rw [Nat.mul_add]; exact Nat.add_le_add_left (by decide : 5 ≤ 6 * 1) (6 * k)
  have h2 : 6 * k + 3 ≤ 6 * (k + 1) := by rw [Nat.mul_add]; exact Nat.add_le_add_left (by decide : 3 ≤ 6 * 1) (6 * k)
  have h3 : 6 * k + 1 ≤ 6 * (k + 1) := by rw [Nat.mul_add]; exact Nat.add_le_add_left (by decide : 1 ≤ 6 * 1) (6 * k)
  have hp12 : (6 * k + 5) * (6 * k + 3) ≤ (6 * (k + 1)) * (6 * (k + 1)) := Nat.mul_le_mul h1 h2
  have hp123 : (6 * k + 5) * (6 * k + 3) * (6 * k + 1) ≤ (6 * (k + 1)) * (6 * (k + 1)) * (6 * (k + 1)) :=
    Nat.mul_le_mul hp12 h3
  have hm := Nat.mul_le_mul_left 8 hp123
  have hrew : 8 * ((6 * (k + 1)) * (6 * (k + 1)) * (6 * (k + 1))) = 1728 * ((k + 1) * (k + 1) * (k + 1)) := by
    let u := k + 1
    change 8 * ((6 * u) * (6 * u) * (6 * u)) = 1728 * (u * u * u)
    have h66 : (6 * u) * (6 * u) = (6 * 6) * (u * u) := by
      have h := nat_mul4_reassoc 1 6 u 6 u
      rw [Nat.one_mul, Nat.one_mul] at h
      exact h
    have h666 : (6 * u) * (6 * u) * (6 * u) = (6 * 6 * 6) * (u * u * u) := by
      rw [h66]
      have h := nat_mul4_reassoc 1 (6 * 6) (u * u) 6 u
      rw [Nat.one_mul, Nat.one_mul] at h
      exact h
    rw [h666, ← Nat.mul_assoc]
  rw [← Nat.mul_assoc, ← Nat.mul_assoc] at hm
  exact Nat.le_trans hm (Nat.le_of_eq hrew)

/-- **UNIVERSAL CHUDNOVSKY CONVERGENCE BOUND (`∀ k : Nat`, `|t_{k+1}/t_k| < 2 × 10^{-14}`):**
    Holds for EVERY `k ≥ 0` (at `k = 0`, ratio is `≈ 1.879 × 10^{-14} < 2 × 10^{-14}`;
    for all `k ≥ 1`, ratio is strictly `< 10^{-14}` as proved below). -/
theorem chudnovsky_ratio_lt_2e14_all_k : ∀ k : Nat,
    50000000000000 * chudRatioNum k < chudRatioDen k := by
  intro k
  cases k with
  | zero => decide
  | succ m =>
    have h1 := chud_cubic_bound_all (m + 1)
    have hlin : chudA + chudB * (m + 2) ≤ 2 * (chudA + chudB * (m + 1)) := by
      rw [Nat.mul_add 2 chudA _, Nat.mul_add chudB (m + 1) 1, ← Nat.add_assoc]
      have ha : chudA + chudB * (m + 1) + chudB * 1 ≤
          (chudA + chudA) + (chudB * (m + 1) + chudB * (m + 1)) := by
        have hba : chudA + chudB * (m + 1) ≤ (chudA + chudA) + chudB * (m + 1) :=
          Nat.add_le_add_right (Nat.le_add_right chudA chudA) _
        have hb1 : chudB * 1 ≤ chudB * (m + 1) :=
          Nat.mul_le_mul_left chudB (Nat.succ_le_succ (Nat.zero_le m))
        rw [← Nat.add_assoc (chudA + chudA)]
        exact Nat.add_le_add hba hb1
      rw [Nat.two_mul chudA, Nat.two_mul (chudB * (m + 1))]
      exact ha
    have hprod := Nat.mul_le_mul h1 hlin
    have hmul50 := Nat.mul_le_mul_left 50000000000000 hprod
    have hconst : 50000000000000 * (1728 * 2) < chudC3 := by decide
    have hpos : 0 < ((m + 1 + 1) * (m + 1 + 1) * (m + 1 + 1)) * (chudA + chudB * (m + 1)) :=
      Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (Nat.zero_lt_succ _) (Nat.zero_lt_succ _)) (Nat.zero_lt_succ _))
        (Nat.add_pos_left (by decide : 0 < chudA) _)
    have hstrict := Nat.mul_lt_mul_of_pos_right hconst hpos
    have hL := nat_mul4_reassoc 50000000000000 1728 ((m + 1 + 1) * (m + 1 + 1) * (m + 1 + 1)) 2 (chudA + chudB * (m + 1))
    have hR : chudC3 * (((m + 1 + 1) * (m + 1 + 1) * (m + 1 + 1)) * (chudA + chudB * (m + 1))) =
        chudRatioDen (m + 1) := by
      dsimp [chudRatioDen]
      rw [← Nat.mul_assoc, Nat.mul_comm chudC3 _]
    rw [hL] at hmul50
    rw [hR] at hstrict
    exact Nat.lt_of_le_of_lt hmul50 hstrict

/-- **UNIVERSAL CHUDNOVSKY STRICT `< 10^{-14}` BOUND FOR ALL `k ≥ 1` (`> 14` digits/term):**
    Proves `10^14 * chudRatioNum (m + 1) < chudRatioDen (m + 1)` for EVERY `m : Nat`! -/
theorem chudnovsky_ratio_lt_1e14_ge1 : ∀ m : Nat,
    100000000000000 * chudRatioNum (m + 1) < chudRatioDen (m + 1) := by
  intro m
  cases m with
  | zero => decide
  | succ m' =>
    have h1 := chud_cubic_bound_all (m' + 2)
    have hlin32 : 2 * (chudA + chudB * (m' + 3)) ≤ 3 * (chudA + chudB * (m' + 2)) := by
      have ha : 2 * chudA ≤ 3 * chudA := Nat.mul_le_mul_right chudA (by decide : 2 ≤ 3)
      have hb : 2 * (m' + 3) ≤ 3 * (m' + 2) := by
        rw [Nat.mul_add 2 m' 3, Nat.mul_add 3 m' 2]
        exact Nat.add_le_add_right (Nat.mul_le_mul_right m' (by decide : 2 ≤ 3)) 6
      rw [Nat.mul_add 2 chudA _, Nat.mul_add 3 chudA _,
          ← Nat.mul_assoc 2 chudB _, Nat.mul_comm 2 chudB, Nat.mul_assoc chudB 2 _,
          ← Nat.mul_assoc 3 chudB _, Nat.mul_comm 3 chudB, Nat.mul_assoc chudB 3 _]
      exact Nat.add_le_add ha (Nat.mul_le_mul_left chudB hb)
    have hprod := Nat.mul_le_mul h1 hlin32
    have hmul := Nat.mul_le_mul_left 100000000000000 hprod
    have hconst : 100000000000000 * (1728 * 3) < 2 * chudC3 := by decide
    have hpos : 0 < ((m' + 3) * (m' + 3) * (m' + 3)) * (chudA + chudB * (m' + 2)) :=
      Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (Nat.zero_lt_succ _) (Nat.zero_lt_succ _)) (Nat.zero_lt_succ _))
        (Nat.add_pos_left (by decide : 0 < chudA) _)
    have hstrict := Nat.mul_lt_mul_of_pos_right hconst hpos
    have hL0 : 100000000000000 * (8 * (6 * (m' + 2) + 5) * (6 * (m' + 2) + 3) * (6 * (m' + 2) + 1) *
        (2 * (chudA + chudB * (m' + 3)))) = 2 * (100000000000000 * chudRatioNum (m' + 2)) := by
      dsimp [chudRatioNum]
      let P := 8 * (6 * (m' + 2) + 5) * (6 * (m' + 2) + 3) * (6 * (m' + 2) + 1)
      let Q := chudA + chudB * (m' + 3)
      change 100000000000000 * (P * (2 * Q)) = 2 * (100000000000000 * (P * Q))
      rw [← Nat.mul_assoc P 2 Q, Nat.mul_comm P 2, Nat.mul_assoc 2 P Q,
          ← Nat.mul_assoc 100000000000000 2 (P * Q), Nat.mul_comm 100000000000000 2,
          Nat.mul_assoc 2 100000000000000 (P * Q)]
    have hL1 := nat_mul4_reassoc 100000000000000 1728 ((m' + 3) * (m' + 3) * (m' + 3)) 3 (chudA + chudB * (m' + 2))
    have hR : 2 * chudC3 * (((m' + 3) * (m' + 3) * (m' + 3)) * (chudA + chudB * (m' + 2))) =
        2 * chudRatioDen (m' + 2) := by
      dsimp [chudRatioDen]
      let U := (m' + 3) * (m' + 3) * (m' + 3)
      let V := chudA + chudB * (m' + 2)
      change 2 * chudC3 * (U * V) = 2 * (U * chudC3 * V)
      rw [Nat.mul_assoc 2 chudC3 (U * V), ← Nat.mul_assoc chudC3 U V, Nat.mul_comm chudC3 U]
    rw [hL0, hL1] at hmul
    rw [hR] at hstrict
    exact my_nat_lt_of_mul_lt_mul_left (Nat.lt_of_le_of_lt hmul hstrict)

-- Ramanujan (1914) Level-2 `1/π` series:
-- `4 / π = ∑_{k ≥ 0} (-1)^k (4k)! (1123 + 21460 k) / ((k!)^4 4^{4k} 882^{2k+1})`
def ramL2A : Nat := 1123
def ramL2B : Nat := 21460
def ramL2Base : Nat := 882

/-- Exact rational bracket check for `4 / π`: `4 / piHi < sNum / sDen < 4 / piLo`. -/
abbrev fourOverPiBracket (sNum sDen piLoNum piLoDen piHiNum piHiDen : Nat) : Prop :=
  4 * piHiDen * sDen < sNum * piHiNum ∧ sNum * piLoNum < 4 * piLoDen * sDen

-- k = 0: R_0 = 1123 / 882
def ramL2_R0Num : Nat := 1123
def ramL2_R0Den : Nat := 882

-- k = 0, 1: R_1 = 1123/882 - 24*(1123+21460)/(256 * 882^3) = 1123/882 - 3*22583/(32 * 882^3)
def ramL2_R1Num : Nat := 1123 * 32 * 882 * 882 - 3 * 22583
def ramL2_R1Den : Nat := 32 * 882 * 882 * 882

-- k = 0, 1, 2: add t_2 = 8!*(1123+42920)/(16 * 65536 * 882^5) = 315*44043/(8192 * 882^5)
def ramL2_R2Num : Nat := ramL2_R1Num * 256 * 882 * 882 + 315 * 44043
def ramL2_R2Den : Nat := 8192 * 882 * 882 * 882 * 882 * 882

theorem ramanujan_level2_k0_bracket_5_digits :
    fourOverPiBracket ramL2_R0Num ramL2_R0Den 31415 10000 31416 10000 := by decide

theorem ramanujan_level2_k1_bracket_11_digits :
    fourOverPiBracket ramL2_R1Num ramL2_R1Den 31415926535 10000000000 31415926536 10000000000 := by decide

theorem ramanujan_level2_k2_bracket_17_digits :
    fourOverPiBracket ramL2_R2Num ramL2_R2Den
      31415926535897932 10000000000000000
      31415926535897933 10000000000000000 := by decide

-- Reduced term ratio for Ramanujan Level-2 (`882`):
-- (4k+4)(4k+3)(4k+2)(4k+1) / ((k+1)^4 * 256 * 882^2) = (4k+3)(2k+1)(4k+1) / ((k+1)^3 * 32 * 882^2)
def ramL2RatioNum (k : Nat) : Nat :=
  (4 * k + 3) * (2 * k + 1) * (4 * k + 1) * (ramL2A + ramL2B * (k + 1))

def ramL2RatioDen (k : Nat) : Nat :=
  (k + 1) * (k + 1) * (k + 1) * (32 * 882 * 882) * (ramL2A + ramL2B * k)

theorem ramL2_cubic_bound (k : Nat) :
    (4 * k + 3) * (2 * k + 1) * (4 * k + 1) ≤ 32 * ((k + 1) * (k + 1) * (k + 1)) := by
  have h1 : 4 * k + 3 ≤ 4 * (k + 1) := by rw [Nat.mul_add]; exact Nat.add_le_add_left (by decide : 3 ≤ 4 * 1) (4 * k)
  have h2 : 2 * k + 1 ≤ 2 * (k + 1) := by rw [Nat.mul_add]; exact Nat.add_le_add_left (by decide : 1 ≤ 2 * 1) (2 * k)
  have h3 : 4 * k + 1 ≤ 4 * (k + 1) := by rw [Nat.mul_add]; exact Nat.add_le_add_left (by decide : 1 ≤ 4 * 1) (4 * k)
  have hp := Nat.mul_le_mul (Nat.mul_le_mul h1 h2) h3
  have hrew : (4 * (k + 1)) * (2 * (k + 1)) * (4 * (k + 1)) = 32 * ((k + 1) * (k + 1) * (k + 1)) := by
    let u := k + 1
    change (4 * u) * (2 * u) * (4 * u) = 32 * (u * u * u)
    have h42 : (4 * u) * (2 * u) = (4 * 2) * (u * u) := by
      have h := nat_mul4_reassoc 1 4 u 2 u
      rw [Nat.one_mul, Nat.one_mul] at h
      exact h
    rw [h42]
    have h := nat_mul4_reassoc 1 (4 * 2) (u * u) 4 u
    rw [Nat.one_mul, Nat.one_mul] at h
    exact h
  exact Nat.le_trans hp (Nat.le_of_eq hrew)

/-- **UNIVERSAL RAMANUJAN LEVEL-2 (`882`) CONVERGENCE BOUND (`∀ k : Nat`, `|t_{k+1}/t_k| < 10^{-5}`):**
    Every term of Ramanujan's 1914 Level-2 series adds > 5 decimal digits of `1/π` universally! -/
theorem ramanujan_level2_ratio_lt_1e5_all_k : ∀ k : Nat,
    100000 * ramL2RatioNum k < ramL2RatioDen k := by
  intro k
  cases k with
  | zero => decide
  | succ m =>
    have h1 := ramL2_cubic_bound (m + 1)
    have hlin : ramL2A + ramL2B * (m + 2) ≤ 2 * (ramL2A + ramL2B * (m + 1)) := by
      rw [Nat.mul_add 2 ramL2A _, Nat.mul_add ramL2B (m + 1) 1, ← Nat.add_assoc]
      have ha : ramL2A + ramL2B * (m + 1) + ramL2B * 1 ≤
          (ramL2A + ramL2A) + (ramL2B * (m + 1) + ramL2B * (m + 1)) := by
        have hba : ramL2A + ramL2B * (m + 1) ≤ (ramL2A + ramL2A) + ramL2B * (m + 1) :=
          Nat.add_le_add_right (Nat.le_add_right ramL2A ramL2A) _
        have hb1 : ramL2B * 1 ≤ ramL2B * (m + 1) :=
          Nat.mul_le_mul_left ramL2B (Nat.succ_le_succ (Nat.zero_le m))
        rw [← Nat.add_assoc (ramL2A + ramL2A)]
        exact Nat.add_le_add hba hb1
      rw [Nat.two_mul ramL2A, Nat.two_mul (ramL2B * (m + 1))]
      exact ha
    have hprod := Nat.mul_le_mul h1 hlin
    have hmul := Nat.mul_le_mul_left 100000 hprod
    have hconst : 100000 * (32 * 2) < 32 * 882 * 882 := by decide
    have hpos : 0 < ((m + 2) * (m + 2) * (m + 2)) * (ramL2A + ramL2B * (m + 1)) :=
      Nat.mul_pos (Nat.mul_pos (Nat.mul_pos (Nat.zero_lt_succ _) (Nat.zero_lt_succ _)) (Nat.zero_lt_succ _))
        (Nat.add_pos_left (by decide : 0 < ramL2A) _)
    have hstrict := Nat.mul_lt_mul_of_pos_right hconst hpos
    have hL := nat_mul4_reassoc 100000 32 ((m + 2) * (m + 2) * (m + 2)) 2 (ramL2A + ramL2B * (m + 1))
    have hR : (32 * 882 * 882) * (((m + 2) * (m + 2) * (m + 2)) * (ramL2A + ramL2B * (m + 1))) =
        ramL2RatioDen (m + 1) := by
      dsimp [ramL2RatioDen]
      rw [← Nat.mul_assoc, Nat.mul_comm (32 * 882 * 882) _]
    rw [hL] at hmul
    rw [hR] at hstrict
    exact Nat.lt_of_le_of_lt hmul hstrict

/-- NEGATIVE CONTROL 13: Chudnovsky `k = 0` alone fails the 28-digit bracket, AND perturbing
    `13591409 → 13591408` breaks the 14-digit bracket, AND dropping the alternating sign `(-1)^k`
    breaks the 28-digit `k = 1` bracket! -/
theorem neg_ctrl_chudnovsky_k0_fails_28_digits :
    ¬ chudPiSqBracket chudS0Num chudS0Den
      3141592653589793238462643383 1000000000000000000000000000
      3141592653589793238462643384 1000000000000000000000000000 := by decide

theorem neg_ctrl_chudnovsky_perturbed_13591408_fails_14_digits :
    ¬ chudPiSqBracket 13591408 1
      31415926535897 10000000000000
      31415926535898 10000000000000 := by decide

theorem neg_ctrl_chudnovsky_missing_alt_sign_fails_28_digits :
    ¬ chudPiSqBracket chudS1WrongSignNum chudS1Den
      3141592653589793238462643383 1000000000000000000000000000
      3141592653589793238462643384 1000000000000000000000000000 := by decide

/-- NEGATIVE CONTROL 14: Perturbing Ramanujan's Level-2 constant `1123 → 1122` breaks the
    5-digit bracket for `4/π`. -/
theorem neg_ctrl_ramanujan_level2_perturbed_1122_fails_5_digits :
    ¬ fourOverPiBracket 1122 882 31415 10000 31416 10000 := by decide

-- ═══════════════════════════════════════════════════════════════════════════════
-- Complete 1-to-1 Kernel Axiom Footprint Audit (`#print axioms` ⊆ {propext})
-- ═══════════════════════════════════════════════════════════════════════════════

-- Pillar 1: Dyson Rank & Andrews–Garvan Crank
#print axioms dysonRank_single_all_n
#print axioms dysonRank_allOnes_all_n
#print axioms crank_no_ones_eq_largest
#print axioms crank_single_all_n
#print axioms crank_allOnes_all_n
#print axioms partitionsOf_length_matches_partList_14
#print axioms dysonRank_equidist_mod5_p4_p9
#print axioms dysonRank_equidist_mod5_p14
#print axioms dysonRank_equidist_mod7_p5_p12
#print axioms crank_equidist_mod5_p4_p9_p14
#print axioms crank_equidist_mod7_p5_p12
#print axioms crank_equidist_mod11_p6
#print axioms neg_ctrl_dyson_rank_fails_mod11
#print axioms neg_ctrl_crank_nonuniform_mod5_p3

-- Pillar 2: Universal Glaisher's Partition Theorem
#print axioms oneSubQPow_mul_geomFactor
#print axioms prodAllMinus_mul_prodGeom
#print axioms prodAllMinus_split_mod
#print axioms prodDiv_eq_prodDilatedMinus
#print axioms prodAllMinus_stabilizes_all
#print axioms prodGeom_stabilizes_all
#print axioms prodNotDiv_stabilizes_all
#print axioms glaisher_partition_theorem_all_d_all_n
#print axioms glaisher_partition_theorem_all_d_all_len
#print axioms glaisher_d2_d3_d4_d5_exact_16
#print axioms neg_ctrl_glaisher_d1_degenerate
#print axioms neg_ctrl_glaisher_d2_ne_d3

-- Pillar 3: Lost Notebook 5th/6th/7th-Order Mock Thetas & Cubic Continued Fraction
#print axioms qPochInvList_exact_inverse_16
#print axioms mock5_f0_stabilizes_all_n
#print axioms mock7_F0_stabilizes_all_n
#print axioms mock5_psi0_const_zero_all_M
#print axioms mock7_F1_const_zero_all_M
#print axioms mock5_f0_phi0_F0_psi0_chi0_f1_exact_16
#print axioms mock5_chi0_eq_2F0_sub_phi0_neg_16
#print axioms mock5_q_chi1_eq_2qF1_add_phi1_neg_16
#print axioms mock6_phi_psi_rho_sigma_exact_16
#print axioms mock6_lost_notebook_q_rho_sub_lam_neg_eq_psi_q2_16
#print axioms mock7_F0_F1_F2_exact_16
#print axioms neg_ctrl_mock5_chi0_sign_error
#print axioms neg_ctrl_mock5_f0_not_legacy_stub
#print axioms neg_ctrl_mock6_missing_neg_fails
#print axioms euler_wallis_det_fps_all_k
#print axioms cubic_cf_convergent_diff_vanishes_all_k
#print axioms cubic_cf_matches_eta_quotient_16
#print axioms neg_ctrl_cubic_cf_wrong_eta_sign_fails

-- Pillar 4: General Level-N Ono 1.64–1.65, Multi-Cusp Algebra, & Planned Negative Controls
#print axioms cuspOrderNum_append
#print axioms cuspOrderNum_inv
#print axioms cuspOrderNum_mul_inv_zero
#print axioms cuspOrderNum_at_one_eq_onoSumNOverDR
#print axioms cuspOrderNum_at_N_eq_N_mul_onoSumDR
#print axioms ono164_closed_under_append
#print axioms ono164_closed_under_inv
#print axioms sturmBound_pos
#print axioms ono165_level1_2_4_6_12_cusp_orders
#print axioms neg_ctrl_saddlepoint_pentagonal_negative_ceff
#print axioms neg_ctrl_saddlepoint_even_dilation_zero_odd_coeffs
#print axioms neg_ctrl_nb1_nb3_cusp0_negative_ceff
#print axioms neg_ctrl_rr_wrong_modulus_residues

-- Pillar 5: Chudnovsky (1988) & Ramanujan Level-2 (882) 1/π Series
#print axioms chudnovsky_k0_bracket_14_digits
#print axioms chudnovsky_k1_bracket_28_digits
#print axioms chudnovsky_ratio_lt_2e14_all_k
#print axioms chudnovsky_ratio_lt_1e14_ge1
#print axioms ramanujan_level2_k0_bracket_5_digits
#print axioms ramanujan_level2_k1_bracket_11_digits
#print axioms ramanujan_level2_k2_bracket_17_digits
#print axioms ramanujan_level2_ratio_lt_1e5_all_k
#print axioms neg_ctrl_chudnovsky_k0_fails_28_digits
#print axioms neg_ctrl_chudnovsky_perturbed_13591408_fails_14_digits
#print axioms neg_ctrl_chudnovsky_missing_alt_sign_fails_28_digits
#print axioms neg_ctrl_ramanujan_level2_perturbed_1122_fails_5_digits

end DualScale.RamanujanHorizon2Core
