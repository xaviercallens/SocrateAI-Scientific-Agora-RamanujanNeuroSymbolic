import Mathlib.Combinatorics.Enumerative.Partition.Basic

/-!
# Lost notebook, manuscript pages 87, 88, 89: the table of p(n) modulo 2, 3, 5, 7, 11

Source: Ramanujan's lost notebook, manuscript pages 87, 88 and 89. Transcriptions, ledgers and
exact Python checks: docs/elenchus/lost_notebook/pages/p087.md, p088.md, p089.md, the files
ledger/p087.json, p088.json, p089.json and checks/p087.py, p088.py, p089.py.
Entries covered: p087-01 to p087-08, p088-01 to p088-05, p089-01.

The three pages carry one table: row n, columns p(n) mod 2, 3, 5, 7, 11, where p(n) is the
number of partitions of n (rows 1..50 on page 87, 51..150 on page 88, 151..200 on page 89),
with four more columns (mod 13, 17, 19, 23) for rows 5..17 of page 87 and tallies of the
residues on page 87.

## Design

p(n) is computed by the coin-change recurrence on lists of naturals: c_k(n) = number of
partitions of n into parts of size at most k satisfies c_0 = [1,0,0,...] and
c_{k+1}(n) = c_k(n) + c_{k+1}(n-k-1) (second term absent for n < k+1). `partRow N k` is the list
[c_k(0), ..., c_k(N)], each row is obtained from the previous one in linear time with a
two-list queue (`stepGo`), and the kernel evaluates the whole table up to N = 250 by
`decide +kernel` (`partRow_250`). The link with the mathematical object is a theorem:
`partRow_getD` says entry n of row k is `restrictedCount k n`, the cardinality of a Mathlib
finset of `Nat.Partition n` (partitions with all parts at most k), and `partitionCount_eq_card`
says that `partitionCount n` is `Fintype.card (Nat.Partition n)`. The recurrence is proved
(`restrictedCount_succ`, from Mathlib's `Nat.Partition.partitionWithPartEquiv`), not assumed.

## What is proved (no `sorry`, no axiom beyond propext, Classical.choice, Quot.sound)

* `partitionCount_eq_card`, `partRow_getD`, `restrictedCount_succ`: the link above, for all n.
* `partRow_250`: the kernel computes p(0), ..., p(250) (literal list `partTable250`, produced
  in Python by the same recurrence; the theorem checks that the literal equals the Lean
  computation, and the Lean computation is proved to be the true count).
* `page87_cells` (209 cells, n in 1..46), `page88_cells` (231 cells, n in 51..100),
  `page89_cells` (27 cells, n in 151..160): every cell of the table that the ledger records as
  read from the image equals p(n) mod m. `page87_extra_cells`: the 39 legible cells of the
  columns mod 13, 17, 19, 23 (n in 6..17). `lostNotebook_partition_residues_card`: the same
  506 cells stated with `Fintype.card (Nat.Partition n)`.
* `page87_tally_1_50`, `page87_tally_51_100`: the 12 and 8 legible tallies of page 87 (number
  of n in 1..50, resp. 51..100, with p(n) = r mod m) are the exact counts.
* `partitionCount_34_mod_5`, `partitionCount_43_mod_11`, `partitionCount_83_mod_11`,
  `partitionCount_141_mod_7`: the computed residue at four cells that are NOT in the lists
  (one empty on the page, three whose ink the readers could not settle). See below.
* `ramanujan_mod5_upto250`, `ramanujan_mod7_upto250`, `ramanujan_mod11_upto250`: the finite
  instances of Ramanujan's congruences p(5n+4) = 0 mod 5, p(7n+5) = 0 mod 7,
  p(11n+6) = 0 mod 11 for all n with 5n+4, 7n+5, 11n+6 at most 250 (as statements about
  `Fintype.card (Nat.Partition _)`).

## What is not proved, and what these theorems do not say

* These are finite statements about the cells listed and about arguments up to 250. A finite
  agreement is evidence, not a proof of the congruences for all n.
* They say nothing about the cells the ledger marks as unread: 26 cells of page 87 (rows
  1..47), 19 cells of the left table of page 88, the whole right table of page 88 (n = 101..150,
  entry p088-06, NOT_CHECKED: no independent reading), and all of page 89 except 27 cells of
  rows 151..160.
* No legible cell disagrees with the computation, so no slip of Ramanujan's is established
  here. Three cells look different from the computed value to at least one reader and were
  left out of the ledger checks as unread; they are left out here too: page 87, n = 43, mod 11
  (ink like '10', value 0); page 88, n = 83, mod 11 (ink like '9', value 0); page 88,
  n = 141, mod 7 (ink like '6', value 5). The theorems `partitionCount_43_mod_11` etc. give
  the true residues only; whether the manuscript has a slip at those cells is undecided.
* The cell lists are typed from the transcriptions (checks/p08x.py, `ROWS`, `EXTRA`,
  `TALLY_*`); that they match the manuscript is a matter of reading, not of Lean.
* The congruences for all n are not proved in this file (see PartitionMod5.lean for mod 5).
-/

namespace DualScale.Elenchus.LostNotebook

/-! ## The partition function, computably, and the link with Mathlib -/

/-- `restrictedCount k n`: the number of partitions of n all of whose parts are at most k
    (a Mathlib finset of `Nat.Partition n`; this is the mathematical object, not computable
    in practice). -/
def restrictedCount (k n : ℕ) : ℕ := (Nat.Partition.restricted n (· ≤ k)).card

/-- The empty partition is the only partition of 0. -/
lemma restrictedCount_zero_right (k : ℕ) : restrictedCount k 0 = 1 := by
  have h : Nat.Partition.restricted 0 (· ≤ k) = Finset.univ := by
    ext p
    simp [Nat.Partition.restricted, Nat.Partition.partition_zero_parts]
  rw [restrictedCount, h, Finset.card_univ, Fintype.card_unique]

/-- A positive integer has no partition with all parts at most 0. -/
lemma restrictedCount_zero_left (n : ℕ) (hn : 0 < n) : restrictedCount 0 n = 0 := by
  rw [restrictedCount, Finset.card_eq_zero, Nat.Partition.restricted, Finset.filter_eq_empty_iff]
  intro p _ hp
  have hne : p.parts ≠ 0 := by
    intro h0
    have := p.parts_sum
    rw [h0] at this
    simp at this
    omega
  obtain ⟨i, hi⟩ := Multiset.exists_mem_of_ne_zero hne
  have := p.parts_pos hi
  have := hp i hi
  omega

/-- The classical recurrence: a partition of n with parts at most k+1 either has no part k+1
    (parts at most k), or has one, and removing it leaves a partition of n-(k+1) with parts at
    most k+1. -/
lemma restrictedCount_succ (k n : ℕ) :
    restrictedCount (k + 1) n
      = restrictedCount k n + if k + 1 ≤ n then restrictedCount (k + 1) (n - (k + 1)) else 0 := by
  have hsplit := Finset.card_filter_add_card_filter_not (s := Nat.Partition.restricted n (· ≤ k + 1))
    (fun p : n.Partition => k + 1 ∉ p.parts)
  have hA : (Nat.Partition.restricted n (· ≤ k + 1)).filter (fun p => k + 1 ∉ p.parts)
      = Nat.Partition.restricted n (· ≤ k) := by
    ext p
    simp only [Nat.Partition.restricted, Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · rintro ⟨h, hn⟩ i hi
      have := h i hi
      have : i ≠ k + 1 := fun e => hn (e ▸ hi)
      omega
    · intro h
      refine ⟨fun i hi => Nat.le_succ_of_le (h i hi), fun hm => ?_⟩
      have := h _ hm
      omega
  have hB : ((Nat.Partition.restricted n (· ≤ k + 1)).filter (fun p => ¬ k + 1 ∉ p.parts)).card
      = if k + 1 ≤ n then restrictedCount (k + 1) (n - (k + 1)) else 0 := by
    split_ifs with hkn
    · have hk1 : 1 ≤ k + 1 := by omega
      refine Finset.card_bij'
        (fun p hp => Nat.Partition.partitionWithPartEquiv hk1 hkn
          ⟨p, not_not.mp (Finset.mem_filter.mp hp).2⟩)
        (fun q _ => ((Nat.Partition.partitionWithPartEquiv hk1 hkn).symm q).1)
        ?_ ?_ ?_ ?_
      · intro p hp
        simp only [Nat.Partition.restricted, Finset.mem_filter, Finset.mem_univ, true_and] at hp ⊢
        intro i hi
        rw [Nat.Partition.partitionWithPartEquiv_apply_parts] at hi
        exact hp.1 i (Multiset.mem_of_mem_erase hi)
      · intro q hq
        simp only [Nat.Partition.restricted, Finset.mem_filter, Finset.mem_univ, true_and,
          not_not] at hq ⊢
        refine ⟨?_, ((Nat.Partition.partitionWithPartEquiv hk1 hkn).symm q).2⟩
        intro i hi
        rw [Nat.Partition.partitionWithPartEquiv_symm_apply_parts, Multiset.mem_cons] at hi
        rcases hi with rfl | hi
        · exact le_rfl
        · exact hq i hi
      · intro p hp
        simp
      · intro q hq
        simp
    · rw [Finset.card_eq_zero, Finset.filter_eq_empty_iff]
      intro p _ hp
      have := Nat.Partition.le_of_mem_parts (not_not.mp hp)
      omega
  rw [hA, hB] at hsplit
  exact hsplit.symm

/-- A partition of n has all its parts at most n, so the restriction is void for n ≤ k. -/
lemma restrictedCount_of_le (k n : ℕ) (h : n ≤ k) :
    restrictedCount k n = Fintype.card (Nat.Partition n) := by
  have hU : Nat.Partition.restricted n (· ≤ k) = Finset.univ := by
    ext p
    simp only [Nat.Partition.restricted, Finset.mem_filter, Finset.mem_univ, true_and, iff_true]
    intro i hi
    exact (Nat.Partition.le_of_mem_parts hi).trans h
  rw [restrictedCount, hU, Finset.card_univ]

/-- Proof helper: the list `[h m, h (m+1), ..., h (m+len-1)]`. -/
def tabulate (h : ℕ → ℕ) : ℕ → ℕ → List ℕ
  | _, 0 => []
  | m, len + 1 => h m :: tabulate h (m + 1) len

lemma tabulate_getD (h : ℕ → ℕ) (m len i : ℕ) (hi : i < len) :
    (tabulate h m len).getD i 0 = h (m + i) := by
  induction len generalizing m i with
  | zero => omega
  | succ len ih =>
    cases i with
    | zero => rfl
    | succ i =>
      have : (tabulate h m (len + 1)).getD (i + 1) 0 = (tabulate h (m + 1) len).getD i 0 := rfl
      rw [this, ih (m + 1) i (by omega)]
      congr 1
      omega


lemma tabulate_snoc (h : ℕ → ℕ) (len m : ℕ) :
    tabulate h m (len + 1) = tabulate h m len ++ [h (m + len)] := by
  induction len generalizing m with
  | zero => rfl
  | succ len ih =>
    show h m :: tabulate h (m + 1) (len + 1) = (h m :: tabulate h (m + 1) len) ++ _
    rw [ih (m + 1), List.cons_append, show m + 1 + len = m + (len + 1) by omega]

lemma tabulate_const (h : ℕ → ℕ) (c : ℕ) (len m : ℕ) (hh : ∀ i < len, h (m + i) = c) :
    tabulate h m len = List.replicate len c := by
  induction len generalizing m with
  | zero => rfl
  | succ len ih =>
    show h m :: tabulate h (m + 1) len = _
    rw [List.replicate_succ, ih (m + 1) (fun i hi => by
      have := hh (i + 1) (by omega)
      rw [show m + (i + 1) = m + 1 + i by omega] at this
      exact this)]
    have := hh 0 (by omega)
    simp only [Nat.add_zero] at this
    rw [this]

/-! ## The computation: one row of the table in linear time

The row for "parts at most k+1" is computed from the row for "parts at most k" by
g(n) = f(n) + g(n-(k+1)) (g(n-(k+1)) = 0 when n < k+1). To read g(n-(k+1)) in constant time
the last k+1 values of g are kept in a queue made of two lists (`front`, `back`), the queue
being `front ++ back.reverse`; `popQ` removes its first element. -/

/-- Pop the first element of the queue `front ++ back.reverse` (the queue is never empty
    where it is used; the `[]` case is a harmless default). -/
def popQ : List ℕ → List ℕ → ℕ × List ℕ × List ℕ
  | x :: fr, bk => (x, fr, bk)
  | [], bk =>
    match bk.reverse with
    | x :: fr => (x, fr, [])
    | [] => (0, [], [])

lemma popQ_spec (fr bk : List ℕ) (x : ℕ) (fr' bk' : List ℕ) (y : ℕ) (r : List ℕ)
    (hne : fr ++ bk.reverse = y :: r) (h : popQ fr bk = (x, fr', bk')) :
    x = y ∧ fr' ++ bk'.reverse = r := by
  cases fr with
  | cons z fr0 =>
    simp only [popQ, Prod.mk.injEq] at h
    obtain ⟨rfl, rfl, rfl⟩ := h
    simp only [List.cons_append, List.cons.injEq] at hne
    exact ⟨hne.1, hne.2⟩
  | nil =>
    rcases hb : bk.reverse with _ | ⟨x0, fr1⟩
    · rw [hb] at hne; simp at hne
    · simp only [popQ, hb, Prod.mk.injEq] at h
      obtain ⟨rfl, rfl, rfl⟩ := h
      rw [hb] at hne
      simp only [List.nil_append, List.cons.injEq] at hne
      simp [hne.1, hne.2]

/-- The row update. `stepGo row front back out`: consume the input row; for each entry a,
    the new value is v = a + (oldest queue entry); v is appended to the queue and to `out`
    (kept reversed). -/
def stepGo : List ℕ → List ℕ → List ℕ → List ℕ → List ℕ
  | [], _, _, out => out.reverse
  | a :: as, fr, bk, out =>
    match popQ fr bk with
    | (x, fr', bk') => stepGo as fr' ((a + x) :: bk') ((a + x) :: out)

/-- From the row of "parts at most k" to the row of "parts at most k+1". -/
def partStep (k : ℕ) (row : List ℕ) : List ℕ := stepGo row (List.replicate (k + 1) 0) [] []

lemma stepGo_spec (k : ℕ) (f g : ℕ → ℕ)
    (hg : ∀ m, g m = f m + if k + 1 ≤ m then g (m - (k + 1)) else 0) (len : ℕ) :
    ∀ (m : ℕ) (fr bk out : List ℕ),
      fr ++ bk.reverse
        = tabulate (fun j => if k + 1 ≤ j then g (j - (k + 1)) else 0) m (k + 1) →
      out.reverse = tabulate g 0 m →
      stepGo (tabulate f m len) fr bk out = tabulate g 0 (m + len) := by
  induction len with
  | zero => intro m fr bk out _ ho; simpa [tabulate, stepGo] using ho
  | succ len ih =>
    intro m fr bk out hw ho
    set H : ℕ → ℕ := fun j => if k + 1 ≤ j then g (j - (k + 1)) else 0 with hH
    have hw' : fr ++ bk.reverse = H m :: tabulate H (m + 1) k := by rw [hw]; rfl
    rcases hp : popQ fr bk with ⟨x, fr', bk'⟩
    obtain ⟨hx, hr⟩ := popQ_spec fr bk x fr' bk' (H m) _ hw' hp
    have hgm : f m + x = g m := by
      rw [hg m, hx]
    show stepGo (f m :: tabulate f (m + 1) len) fr bk out = _
    simp only [stepGo, hp, hgm]
    have e : m + 1 + len = m + (len + 1) := by omega
    rw [← e]
    apply ih
    · rw [List.reverse_cons, ← List.append_assoc, hr, tabulate_snoc]
      congr 2
      simp only [hH]
      have : k + 1 ≤ m + 1 + k := by omega
      simp only [this, ↓reduceIte]
      congr 1
      omega
    · rw [List.reverse_cons, ho, tabulate_snoc]
      simp

lemma partStep_tabulate (k : ℕ) (f g : ℕ → ℕ)
    (hg : ∀ m, g m = f m + if k + 1 ≤ m then g (m - (k + 1)) else 0) (len : ℕ) :
    partStep k (tabulate f 0 len) = tabulate g 0 len := by
  have h := stepGo_spec k f g hg len 0 (List.replicate (k + 1) 0) [] []
    (by
      rw [tabulate_const _ 0 (k + 1) 0 (fun i hi => by simp; omega)]
      simp)
    (by simp [tabulate])
  unfold partStep
  simpa using h

/-- `partRow N k` is meant to be the list `[c_k(0), ..., c_k(N)]`, c_k(n) the number of
    partitions of n with all parts at most k (proved: `partRow_getD`). Computable: row 0 is
    `[1, 0, ..., 0]`, and each further row is obtained by `partStep`. -/
def partRow (N : ℕ) : ℕ → List ℕ
  | 0 => 1 :: List.replicate N 0
  | k + 1 => partStep k (partRow N k)

lemma partRow_eq_tabulate (N k : ℕ) : partRow N k = tabulate (restrictedCount k) 0 (N + 1) := by
  induction k with
  | zero =>
    have hz : ∀ len m, tabulate (restrictedCount 0) (m + 1) len = List.replicate len 0 := by
      intro len
      induction len with
      | zero => intro m; rfl
      | succ len ih =>
        intro m
        show restrictedCount 0 (m + 1) :: tabulate (restrictedCount 0) (m + 1 + 1) len = _
        rw [restrictedCount_zero_left _ (by omega), ih, List.replicate_succ]
    show 1 :: List.replicate N 0
      = restrictedCount 0 0 :: tabulate (restrictedCount 0) (0 + 1) N
    rw [restrictedCount_zero_right, hz]
  | succ k ih =>
    show partStep k (partRow N k) = _
    rw [ih]
    exact partStep_tabulate k _ _ (restrictedCount_succ k) (N + 1)

/-- The entries of the computed table are the restricted partition counts. -/
lemma partRow_getD (N k n : ℕ) (h : n ≤ N) : (partRow N k).getD n 0 = restrictedCount k n := by
  rw [partRow_eq_tabulate, tabulate_getD _ _ _ _ (by omega), Nat.zero_add]

/-- The partition function p(n), computably: entry n of the row "parts at most n" of the
    table. That this is the number of partitions of n is `partitionCount_eq_card`. -/
def partitionCount (n : ℕ) : ℕ := (partRow n n).getD n 0

/-- `partitionCount n` is the number of partitions of n in Mathlib's sense. -/
theorem partitionCount_eq_card (n : ℕ) : partitionCount n = Fintype.card (Nat.Partition n) := by
  rw [partitionCount, partRow_getD n n n le_rfl, restrictedCount_of_le n n le_rfl]

/-- p(n) can be read off any larger table. -/
lemma partitionCount_eq_getD (N n : ℕ) (h : n ≤ N) :
    partitionCount n = (partRow N N).getD n 0 := by
  rw [partitionCount_eq_card, partRow_getD N N n h, restrictedCount_of_le N n h]


/-! ## The table p(0), ..., p(250) -/

/-- The values p(0), p(1), ..., p(250), as a literal list (computed in Python by the same
    recurrence; `partRow_250` proves that this literal is the table computed by `partRow`). -/
def partTable250 : List ℕ :=
  [1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77, 101, 135, 176, 231, 297, 385, 490, 627, 792, 1002,
   1255, 1575, 1958, 2436, 3010, 3718, 4565, 5604, 6842, 8349, 10143, 12310, 14883, 17977,
   21637, 26015, 31185, 37338, 44583, 53174, 63261, 75175, 89134, 105558, 124754, 147273,
   173525, 204226, 239943, 281589, 329931, 386155, 451276, 526823, 614154, 715220, 831820,
   966467, 1121505, 1300156, 1505499, 1741630, 2012558, 2323520, 2679689, 3087735, 3554345,
   4087968, 4697205, 5392783, 6185689, 7089500, 8118264, 9289091, 10619863, 12132164, 13848650,
   15796476, 18004327, 20506255, 23338469, 26543660, 30167357, 34262962, 38887673, 44108109,
   49995925, 56634173, 64112359, 72533807, 82010177, 92669720, 104651419, 118114304, 133230930,
   150198136, 169229875, 190569292, 214481126, 241265379, 271248950, 304801365, 342325709,
   384276336, 431149389, 483502844, 541946240, 607163746, 679903203, 761002156, 851376628,
   952050665, 1064144451, 1188908248, 1327710076, 1482074143, 1653668665, 1844349560,
   2056148051, 2291320912, 2552338241, 2841940500, 3163127352, 3519222692, 3913864295,
   4351078600, 4835271870, 5371315400, 5964539504, 6620830889, 7346629512, 8149040695,
   9035836076, 10015581680, 11097645016, 12292341831, 13610949895, 15065878135, 16670689208,
   18440293320, 20390982757, 22540654445, 24908858009, 27517052599, 30388671978, 33549419497,
   37027355200, 40853235313, 45060624582, 49686288421, 54770336324, 60356673280, 66493182097,
   73232243759, 80630964769, 88751778802, 97662728555, 107438159466, 118159068427, 129913904637,
   142798995930, 156919475295, 172389800255, 189334822579, 207890420102, 228204732751,
   250438925115, 274768617130, 301384802048, 330495499613, 362326859895, 397125074750,
   435157697830, 476715857290, 522115831195, 571701605655, 625846753120, 684957390936,
   749474411781, 819876908323, 896684817527, 980462880430, 1071823774337, 1171432692373,
   1280011042268, 1398341745571, 1527273599625, 1667727404093, 1820701100652, 1987276856363,
   2168627105469, 2366022741845, 2580840212973, 2814570987591, 3068829878530, 3345365983698,
   3646072432125, 3972999029388, 4328363658647, 4714566886083, 5134205287973, 5590088317495,
   6085253859260, 6622987708040, 7206841706490, 7840656226137, 8528581302375, 9275102575355,
   10085065885767, 10963707205259, 11916681236278, 12950095925895, 14070545699287,
   15285151248481, 16601598107914, 18028182516671, 19573856161145, 21248279009367,
   23061871173849, 25025873760111, 27152408925615, 29454549941750, 31946390696157,
   34643126322519, 37561133582570, 40718063627362, 44132934884255, 47826239745920,
   51820051838712, 56138148670947, 60806135438329, 65851585970275, 71304185514919,
   77195892663512, 83561103925871, 90436839668817, 97862933703585, 105882246722733,
   114540884553038, 123888443077259, 133978259344888, 144867692496445, 156618412527946,
   169296722391554, 182973889854026, 197726516681672, 213636919820625, 230793554364681]

set_option maxRecDepth 1000000 in
/-- Kernel evaluation: the computed table up to 250 is the literal list `partTable250`. -/
theorem partRow_250 : partRow 250 250 = partTable250 := by decide +kernel

/-- For n <= 250, p(n) is entry n of the literal table. -/
lemma partitionCount_eq_table (n : ℕ) (h : n ≤ 250) :
    partitionCount n = partTable250.getD n 0 := by
  rw [partitionCount_eq_getD 250 n h, partRow_250]

/-! ## The cells read on the manuscript

A cell is a triple (n, m, r): in row n, the column of the modulus m carries the residue r.
Only cells recorded as read in checks/p087.py, p088.py, p089.py are listed. -/

/-- Page 87, entries p087-01..05: the 209 legible cells of rows 1..46, columns 2, 3, 5, 7, 11
    (row 47 and 26 other cells are not readable; the cell n = 43, m = 11 is left out). -/
def page87Cells : List (ℕ × ℕ × ℕ) :=
  [   (1, 2, 1), (1, 3, 1), (2, 2, 0), (2, 3, 2), (2, 7, 2), (2, 11, 2), (3, 5, 3), (3, 7, 3),
   (3, 11, 3), (4, 7, 5), (4, 11, 5), (5, 2, 1), (5, 3, 1), (5, 5, 2), (5, 7, 0), (5, 11, 7),
   (6, 2, 1), (6, 3, 2), (6, 5, 1), (6, 7, 4), (6, 11, 0), (7, 2, 1), (7, 3, 0), (7, 5, 0),
   (7, 11, 4), (8, 2, 0), (8, 3, 1), (8, 5, 2), (8, 7, 1), (8, 11, 0), (9, 2, 0), (9, 3, 0),
   (9, 5, 0), (9, 7, 2), (9, 11, 8), (10, 2, 0), (10, 3, 0), (10, 5, 2), (10, 7, 0), (10, 11, 9),
   (11, 2, 0), (11, 3, 2), (11, 5, 1), (11, 7, 0), (11, 11, 1), (12, 2, 1), (12, 3, 2),
   (12, 5, 2), (12, 7, 0), (12, 11, 0), (13, 2, 1), (13, 3, 2), (13, 5, 1), (13, 7, 3),
   (13, 11, 2), (14, 2, 1), (14, 3, 0), (14, 5, 0), (14, 7, 2), (14, 11, 3), (15, 2, 0),
   (15, 3, 2), (15, 5, 1), (15, 7, 1), (15, 11, 0), (16, 2, 1), (16, 3, 0), (16, 5, 1),
   (16, 7, 0), (16, 11, 0), (17, 2, 1), (17, 3, 0), (17, 5, 2), (17, 7, 3), (17, 11, 0),
   (18, 2, 1), (18, 3, 1), (18, 5, 0), (18, 7, 0), (18, 11, 0), (19, 2, 0), (19, 3, 1),
   (19, 5, 0), (19, 7, 0), (19, 11, 6), (20, 2, 1), (20, 3, 0), (20, 5, 2), (20, 7, 4),
   (20, 11, 0), (21, 2, 0), (21, 3, 0), (21, 5, 2), (21, 7, 1), (21, 11, 0), (22, 2, 0),
   (22, 3, 0), (22, 5, 2), (22, 7, 1), (22, 11, 1), (23, 2, 1), (23, 3, 1), (23, 5, 0),
   (23, 7, 2), (23, 11, 1), (24, 2, 1), (24, 3, 0), (24, 5, 0), (24, 7, 0), (24, 11, 2),
   (25, 2, 0), (25, 3, 2), (25, 5, 3), (25, 7, 5), (25, 11, 0), (26, 2, 0), (26, 3, 0),
   (26, 5, 1), (26, 7, 0), (26, 11, 5), (27, 2, 0), (27, 3, 1), (27, 5, 0), (27, 7, 0),
   (27, 11, 7), (28, 2, 0), (28, 3, 1), (28, 5, 3), (28, 7, 1), (28, 11, 0), (29, 2, 1),
   (29, 3, 2), (29, 5, 0), (29, 7, 1), (29, 11, 0), (30, 2, 0), (30, 3, 0), (30, 5, 4),
   (30, 7, 4), (30, 11, 5), (31, 2, 0), (31, 3, 2), (31, 5, 2), (31, 11, 0), (32, 2, 1),
   (32, 3, 0), (32, 5, 4), (32, 7, 5), (32, 11, 0), (33, 2, 1), (33, 3, 0), (33, 5, 3),
   (33, 7, 0), (33, 11, 1), (34, 2, 0), (34, 3, 1), (34, 7, 4), (34, 11, 1), (35, 2, 1),
   (35, 3, 0), (35, 5, 3), (35, 7, 1), (35, 11, 0), (36, 2, 1), (36, 3, 1), (36, 5, 2),
   (36, 7, 1), (36, 11, 3), (37, 2, 1), (37, 3, 1), (37, 5, 2), (37, 7, 0), (37, 11, 0),
   (38, 2, 1), (38, 3, 2), (38, 5, 0), (38, 7, 3), (38, 11, 0), (39, 2, 1), (39, 3, 0),
   (39, 5, 0), (39, 7, 0), (39, 11, 0), (40, 2, 0), (40, 3, 0), (40, 5, 3), (40, 7, 0),
   (40, 11, 4), (41, 2, 1), (41, 3, 0), (41, 5, 3), (41, 7, 0), (41, 11, 0), (42, 2, 0),
   (42, 3, 2), (42, 5, 4), (42, 7, 2), (42, 11, 0), (43, 2, 1), (43, 3, 0), (43, 7, 2),
   (44, 2, 1), (44, 3, 1), (44, 5, 0), (44, 11, 1), (45, 3, 1), (45, 11, 1), (46, 3, 0),
   (46, 5, 3)]

/-- Page 87, entry p087-06: the 39 legible cells of the four extra columns (moduli 13, 17, 19,
    23) of rows 6..17. -/
def page87ExtraCells : List (ℕ × ℕ × ℕ) :=
  [   (6, 13, 11), (6, 17, 11), (6, 19, 11), (7, 13, 2), (8, 13, 9), (8, 19, 3), (9, 13, 4),
   (9, 17, 13), (9, 19, 11), (9, 23, 7), (10, 13, 3), (10, 17, 8), (10, 19, 4), (10, 23, 19),
   (11, 13, 4), (11, 17, 5), (11, 19, 18), (11, 23, 10), (12, 13, 12), (12, 19, 1), (12, 23, 8),
   (13, 13, 10), (13, 17, 16), (13, 19, 6), (13, 23, 9), (14, 13, 5), (14, 19, 2), (14, 23, 20),
   (15, 13, 7), (15, 17, 6), (15, 19, 5), (15, 23, 15), (16, 13, 10), (16, 19, 3), (16, 23, 1),
   (17, 13, 11), (17, 17, 8), (17, 19, 12), (17, 23, 21)]

/-- Page 88, entries p088-01..05: the 231 legible cells of the left table, rows 51..100,
    columns 2, 3, 5, 7, 11 (the cell n = 83, m = 11 is left out; the right table, rows
    101..150, has no independent reading and is not listed). -/
def page88Cells : List (ℕ × ℕ × ℕ) :=
  [   (51, 2, 1), (51, 3, 0), (51, 5, 3), (51, 7, 4), (51, 11, 0), (52, 2, 1), (52, 3, 0),
   (52, 5, 4), (52, 7, 0), (52, 11, 0), (53, 2, 1), (53, 3, 0), (53, 5, 1), (53, 7, 0),
   (53, 11, 8), (54, 2, 1), (54, 3, 1), (54, 5, 0), (54, 7, 0), (54, 11, 0), (55, 2, 0),
   (55, 3, 1), (55, 5, 1), (55, 7, 0), (55, 11, 1), (56, 2, 1), (56, 3, 2), (56, 5, 3),
   (56, 7, 3), (56, 11, 0), (57, 2, 0), (57, 3, 0), (57, 5, 4), (57, 7, 2), (57, 11, 2),
   (58, 2, 0), (58, 3, 2), (58, 5, 0), (58, 7, 2), (58, 11, 0), (59, 2, 0), (59, 3, 1),
   (59, 5, 0), (59, 7, 3), (59, 11, 0), (60, 2, 1), (60, 3, 2), (60, 5, 2), (60, 7, 5),
   (60, 11, 7), (61, 2, 1), (61, 3, 0), (61, 5, 0), (61, 7, 0), (61, 11, 0), (62, 2, 0),
   (62, 3, 1), (62, 5, 1), (62, 7, 4), (62, 11, 0), (63, 2, 1), (63, 3, 0), (63, 5, 4),
   (63, 7, 2), (63, 11, 6), (64, 2, 0), (64, 3, 1), (64, 5, 0), (64, 7, 2), (65, 2, 0),
   (65, 3, 2), (65, 5, 3), (65, 7, 2), (65, 11, 9), (66, 2, 0), (66, 3, 2), (66, 7, 3),
   (67, 2, 1), (67, 3, 2), (67, 5, 4), (67, 7, 5), (68, 2, 1), (68, 3, 0), (68, 5, 0), (68, 7, 0),
   (68, 11, 2), (69, 3, 2), (69, 5, 0), (69, 7, 4), (69, 11, 3), (70, 2, 0), (70, 3, 0),
   (70, 5, 3), (70, 7, 3), (70, 11, 5), (71, 2, 1), (71, 3, 0), (71, 5, 0), (71, 7, 2),
   (71, 11, 7), (72, 3, 1), (72, 5, 3), (72, 7, 4), (72, 11, 0), (73, 2, 1), (73, 3, 1),
   (73, 5, 4), (73, 7, 6), (73, 11, 4), (74, 2, 0), (74, 3, 2), (74, 5, 0), (74, 11, 0),
   (75, 2, 0), (75, 3, 0), (75, 5, 4), (75, 7, 0), (75, 11, 0), (76, 2, 1), (76, 3, 2),
   (76, 5, 1), (76, 7, 0), (77, 2, 1), (77, 3, 1), (77, 5, 3), (78, 2, 0), (78, 3, 2), (78, 5, 4),
   (78, 7, 2), (78, 11, 0), (79, 3, 2), (79, 5, 0), (79, 7, 4), (79, 11, 2), (80, 2, 0),
   (80, 3, 0), (80, 5, 1), (80, 7, 3), (80, 11, 3), (81, 2, 1), (81, 3, 1), (81, 5, 2),
   (81, 7, 5), (81, 11, 0), (82, 2, 1), (82, 5, 0), (82, 7, 0), (82, 11, 0), (83, 2, 1),
   (83, 3, 2), (83, 5, 4), (83, 7, 0), (84, 2, 0), (84, 3, 2), (84, 5, 0), (84, 7, 3),
   (84, 11, 0), (85, 2, 1), (85, 3, 2), (85, 5, 2), (85, 7, 3), (85, 11, 0), (86, 2, 0),
   (86, 3, 1), (86, 5, 2), (86, 7, 6), (86, 11, 8), (87, 2, 1), (87, 3, 2), (87, 5, 3),
   (87, 7, 6), (87, 11, 0), (88, 2, 1), (88, 3, 0), (88, 5, 4), (88, 7, 3), (89, 2, 1),
   (89, 3, 1), (89, 5, 0), (89, 7, 0), (89, 11, 1), (90, 2, 1), (90, 3, 2), (90, 5, 3),
   (90, 7, 1), (90, 11, 2), (91, 2, 1), (91, 3, 1), (91, 5, 4), (91, 7, 3), (91, 11, 3),
   (92, 2, 1), (92, 3, 2), (92, 5, 2), (92, 7, 3), (92, 11, 5), (93, 2, 1), (93, 3, 2),
   (93, 5, 2), (93, 7, 4), (93, 11, 7), (94, 2, 0), (94, 3, 2), (94, 5, 0), (94, 7, 3),
   (94, 11, 0), (95, 3, 1), (95, 5, 4), (95, 7, 5), (95, 11, 4), (96, 2, 0), (96, 3, 2),
   (96, 5, 4), (96, 7, 0), (97, 2, 0), (97, 3, 0), (97, 5, 0), (97, 7, 0), (97, 11, 8),
   (98, 2, 0), (98, 3, 1), (98, 5, 1), (98, 7, 4), (99, 2, 1), (99, 3, 1), (99, 5, 0), (99, 7, 3),
   (100, 2, 0), (100, 3, 1), (100, 5, 2), (100, 7, 4)]

/-- Page 89, entry p089-01: the 27 cells of rows 151..160 read from the image before the
    residues were computed (rows 161..200 are not readable cell by cell). -/
def page89Cells : List (ℕ × ℕ × ℕ) :=
  [   (151, 11, 6), (152, 11, 0), (153, 11, 0), (154, 2, 0), (154, 3, 1), (154, 5, 0), (154, 11, 2),
   (155, 2, 1), (155, 3, 1), (155, 7, 6), (155, 11, 1), (156, 2, 1), (156, 3, 2), (156, 7, 3),
   (156, 11, 4), (157, 11, 3), (158, 2, 0), (158, 3, 1), (158, 5, 2), (158, 7, 1), (158, 11, 5),
   (159, 11, 7), (160, 2, 0), (160, 3, 0), (160, 5, 1), (160, 7, 1), (160, 11, 0)]

/-- Page 87, entry p087-07: legible tallies (m, r, count) for n in 1..50. -/
def page87Tally1To50 : List (ℕ × ℕ × ℕ) :=
  [   (3, 0, 22), (3, 1, 14), (3, 2, 14), (5, 0, 15), (5, 1, 9), (5, 2, 12), (5, 3, 9), (5, 4, 5),
   (7, 0, 17), (7, 1, 11), (7, 2, 8), (7, 3, 6)]

/-- Page 87, entry p087-08: legible tallies (m, r, count) for n in 51..100. -/
def page87Tally51To100 : List (ℕ × ℕ × ℕ) :=
  [   (2, 0, 21), (2, 1, 29), (3, 2, 20), (5, 0, 17), (5, 1, 6), (5, 2, 7), (5, 3, 8), (5, 4, 12)]

/-- Page 87 (finite statement): each of the 209 legible cells (n, m, r) of the table,
    n in 1..46, m in {2, 3, 5, 7, 11}, satisfies p(n) mod m = r. -/
theorem page87_cells : ∀ c ∈ page87Cells, partitionCount c.1 % c.2.1 = c.2.2 := by
  have key : ∀ c ∈ page87Cells, c.1 ≤ 250 ∧ partTable250.getD c.1 0 % c.2.1 = c.2.2 := by
    decide +kernel
  intro c hc
  obtain ⟨h1, h2⟩ := key c hc
  rw [partitionCount_eq_table _ h1]
  exact h2

/-- Page 87, extra columns (finite statement): each of the 39 legible cells (n, m, r),
    n in 6..17, m in {13, 17, 19, 23}, satisfies p(n) mod m = r. -/
theorem page87_extra_cells : ∀ c ∈ page87ExtraCells, partitionCount c.1 % c.2.1 = c.2.2 := by
  have key : ∀ c ∈ page87ExtraCells, c.1 ≤ 250 ∧ partTable250.getD c.1 0 % c.2.1 = c.2.2 := by
    decide +kernel
  intro c hc
  obtain ⟨h1, h2⟩ := key c hc
  rw [partitionCount_eq_table _ h1]
  exact h2

/-- Page 88, left table (finite statement): each of the 231 legible cells (n, m, r),
    n in 51..100, m in {2, 3, 5, 7, 11}, satisfies p(n) mod m = r. -/
theorem page88_cells : ∀ c ∈ page88Cells, partitionCount c.1 % c.2.1 = c.2.2 := by
  have key : ∀ c ∈ page88Cells, c.1 ≤ 250 ∧ partTable250.getD c.1 0 % c.2.1 = c.2.2 := by
    decide +kernel
  intro c hc
  obtain ⟨h1, h2⟩ := key c hc
  rw [partitionCount_eq_table _ h1]
  exact h2

/-- Page 89 (finite statement): each of the 27 cells (n, m, r) read in rows 151..160,
    m in {2, 3, 5, 7, 11}, satisfies p(n) mod m = r. -/
theorem page89_cells : ∀ c ∈ page89Cells, partitionCount c.1 % c.2.1 = c.2.2 := by
  have key : ∀ c ∈ page89Cells, c.1 ≤ 250 ∧ partTable250.getD c.1 0 % c.2.1 = c.2.2 := by
    decide +kernel
  intro c hc
  obtain ⟨h1, h2⟩ := key c hc
  rw [partitionCount_eq_table _ h1]
  exact h2

/-- The same 506 cells, stated with Mathlib's partition count: for every listed cell
    (n, m, r) of pages 87, 88, 89, the number of partitions of n is congruent to r mod m. -/
theorem lostNotebook_partition_residues_card :
    ∀ c ∈ page87Cells ++ page87ExtraCells ++ page88Cells ++ page89Cells,
      Fintype.card (Nat.Partition c.1) % c.2.1 = c.2.2 := by
  intro c hc
  rw [← partitionCount_eq_card]
  simp only [List.mem_append] at hc
  rcases hc with ((hc | hc) | hc) | hc
  · exact page87_cells c hc
  · exact page87_extra_cells c hc
  · exact page88_cells c hc
  · exact page89_cells c hc

/-- Page 87, first tally column (finite statement): for each legible tally (m, r, count),
    the number of n in 1..50 with p(n) mod m = r is `count`. -/
theorem page87_tally_1_50 : ∀ t ∈ page87Tally1To50,
    ((Finset.Icc 1 50).filter (fun n => partitionCount n % t.1 = t.2.1)).card = t.2.2 := by
  have key : ∀ t ∈ page87Tally1To50,
      ((Finset.Icc 1 50).filter (fun n => partTable250.getD n 0 % t.1 = t.2.1)).card = t.2.2 := by
    decide +kernel
  intro t ht
  have hcongr : (Finset.Icc 1 50).filter (fun n => partitionCount n % t.1 = t.2.1)
      = (Finset.Icc 1 50).filter (fun n => partTable250.getD n 0 % t.1 = t.2.1) :=
    Finset.filter_congr (fun n hn => by
      rw [partitionCount_eq_table n (by have := Finset.mem_Icc.mp hn; omega)])
  rw [hcongr]
  exact key t ht

/-- Page 87, second tally column (finite statement): for each legible tally (m, r, count),
    the number of n in 51..100 with p(n) mod m = r is `count`. -/
theorem page87_tally_51_100 : ∀ t ∈ page87Tally51To100,
    ((Finset.Icc 51 100).filter (fun n => partitionCount n % t.1 = t.2.1)).card = t.2.2 := by
  have key : ∀ t ∈ page87Tally51To100,
      ((Finset.Icc 51 100).filter (fun n => partTable250.getD n 0 % t.1 = t.2.1)).card
        = t.2.2 := by
    decide +kernel
  intro t ht
  have hcongr : (Finset.Icc 51 100).filter (fun n => partitionCount n % t.1 = t.2.1)
      = (Finset.Icc 51 100).filter (fun n => partTable250.getD n 0 % t.1 = t.2.1) :=
    Finset.filter_congr (fun n hn => by
      rw [partitionCount_eq_table n (by have := Finset.mem_Icc.mp hn; omega)])
  rw [hcongr]
  exact key t ht

/-! ## Cells left out of the lists: the computed residues

These four statements give the true residue at cells that are not in the lists above. They
do not assert anything about what the manuscript shows there. -/

/-- p(34) mod 5 = 0. On page 87 this cell is empty (ledger p087-03). -/
theorem partitionCount_34_mod_5 : partitionCount 34 % 5 = 0 := by
  rw [partitionCount_eq_table 34 (by omega)]; decide +kernel

/-- p(43) mod 11 = 0. On page 87 the ink at this cell looks like '10' to the first reader and
    like a dash and '0' to the second (ledger p087-05); undecided, not a proven slip. -/
theorem partitionCount_43_mod_11 : partitionCount 43 % 11 = 0 := by
  rw [partitionCount_eq_table 43 (by omega)]; decide +kernel

/-- p(83) mod 11 = 0. On page 88 the ink at this cell resembles '9' under show-through
    (ledger p088-05); undecided, not a proven slip. -/
theorem partitionCount_83_mod_11 : partitionCount 83 % 11 = 0 := by
  rw [partitionCount_eq_table 83 (by omega)]; decide +kernel

/-- p(141) mod 7 = 5. On page 88 (right table, no independent reading) the ink at this cell
    looks more like '6' (ledger p088-06); undecided, not a proven slip. -/
theorem partitionCount_141_mod_7 : partitionCount 141 % 7 = 5 := by
  rw [partitionCount_eq_table 141 (by omega)]; decide +kernel


/-! ## Ramanujan's congruences, finite instances

These are kernel checks over a finite range, not proofs of the congruences. -/

/-- p(5n+4) = 0 mod 5 for every n with 5n+4 at most 250. -/
theorem ramanujan_mod5_upto250 (n : ℕ) (h : 5 * n + 4 ≤ 250) :
    5 ∣ Fintype.card (Nat.Partition (5 * n + 4)) := by
  have key : ∀ i ∈ List.range 50, partTable250.getD (5 * i + 4) 0 % 5 = 0 := by decide +kernel
  rw [← partitionCount_eq_card, partitionCount_eq_table _ h]
  exact Nat.dvd_of_mod_eq_zero (key n (List.mem_range.mpr (by omega)))

/-- p(7n+5) = 0 mod 7 for every n with 7n+5 at most 250. -/
theorem ramanujan_mod7_upto250 (n : ℕ) (h : 7 * n + 5 ≤ 250) :
    7 ∣ Fintype.card (Nat.Partition (7 * n + 5)) := by
  have key : ∀ i ∈ List.range 36, partTable250.getD (7 * i + 5) 0 % 7 = 0 := by decide +kernel
  rw [← partitionCount_eq_card, partitionCount_eq_table _ h]
  exact Nat.dvd_of_mod_eq_zero (key n (List.mem_range.mpr (by omega)))

/-- p(11n+6) = 0 mod 11 for every n with 11n+6 at most 250. -/
theorem ramanujan_mod11_upto250 (n : ℕ) (h : 11 * n + 6 ≤ 250) :
    11 ∣ Fintype.card (Nat.Partition (11 * n + 6)) := by
  have key : ∀ i ∈ List.range 23, partTable250.getD (11 * i + 6) 0 % 11 = 0 := by decide +kernel
  rw [← partitionCount_eq_card, partitionCount_eq_table _ h]
  exact Nat.dvd_of_mod_eq_zero (key n (List.mem_range.mpr (by omega)))

end DualScale.Elenchus.LostNotebook

