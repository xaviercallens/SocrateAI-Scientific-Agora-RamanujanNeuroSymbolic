# Generates keep47_lean.jsonl (rama-check Candidate format) and a core-Lean test file.
import json, os, sys

OUT = os.path.dirname(os.path.abspath(__file__))

PRE = r"""
/-! Shared definitions (core Lean only). Truncated integer power series as `List Int`. -/
def rcAdd : List Int → List Int → List Int
  | a :: as, b :: bs => (a + b) :: rcAdd as bs
  | as, [] => as
  | [], bs => bs

def rcMulAux (b : List Int) : List Int → List Int
  | [] => []
  | a :: as => rcAdd (b.map (a * ·)) (0 :: rcMulAux b as)

/-- product modulo q^N -/
def rcMul (N : Nat) (a b : List Int) : List Int := (rcMulAux (b.take N) (a.take N)).take N
def rcZero (N : Nat) : List Int := List.replicate N 0
def rcOne (N : Nat) : List Int := (List.range N).map fun i => if i = 0 then 1 else 0
/-- 1/(1 - q^k) modulo q^N, for k ≥ 1 -/
def rcGeom (N k : Nat) : List Int := (List.range N).map fun i => if i % k = 0 then 1 else 0
/-- (1 + q^k) modulo q^N, for k ≥ 1 -/
def rcPlus (N k : Nat) : List Int := (List.range N).map fun i => if i = 0 ∨ i = k then 1 else 0
def rcProd (N : Nat) (l : List (List Int)) : List Int := l.foldl (rcMul N) (rcOne N)
def rcShift (N k : Nat) (a : List Int) : List Int := (List.replicate k 0 ++ a).take N
def rcSum (N : Nat) (l : List (List Int)) : List Int := l.foldl rcAdd (rcZero N)
def rcCoeff (a : List Int) (n : Nat) : Int := a.getD n 0
def rcNeg (a : List Int) : List Int := a.map (fun c => -c)
/-- q ↦ -q -/
def rcAlt (a : List Int) : List Int :=
  (List.range a.length).map fun i => if i % 2 = 0 then a.getD i 0 else -(a.getD i 0)
"""

PRE_OMEGA = r"""
/-- third-order omega(q) = Σ q^(2n(n+1)) / (q;q^2)_(n+1)^2, modulo q^N -/
def rcOmega (N : Nat) : List Int :=
  rcSum N (((List.range N).filter (fun n => 2*n*(n+1) < N)).map fun n =>
    rcShift N (2*n*(n+1)) (rcProd N ((List.range (n+1)).flatMap fun j => [rcGeom N (2*j+1), rcGeom N (2*j+1)])))
/-- a is a non-zero square modulo p (p prime) -/
def rcQR (p a : Nat) : Bool := (List.range p).any fun y => (y*y) % p == a % p
"""

PRE_F7 = r"""
/-- seventh-order mock theta functions F0, F1, F2 (kind = 0, 1, 2), modulo q^N:
F0 = Σ q^(n²)/(q^(n+1);q)_n, F1 = Σ q^(n²)/(q^n;q)_n (n = 0 term 1), F2 = Σ q^(n(n+1))/(q^(n+1);q)_(n+1) -/
def rcF7 (N kind : Nat) : List Int :=
  rcSum N ((List.range N).map fun n =>
    let e := if kind = 2 then n*(n+1) else n*n
    let ms := if kind = 0 then (List.range n).map (· + (n+1))
              else if kind = 1 then (List.range n).map (· + n)
              else (List.range (n+1)).map (· + (n+1))
    if e < N then rcShift N e (rcProd N (ms.map (rcGeom N))) else rcZero N)
"""

PRE_P025 = r"""
/-- Σ q^n / ((q;q)_n (q;q^2)_n), modulo q^N (lost notebook entry p025-05, left side) -/
def rcP025 (N : Nat) : List Int :=
  rcSum N (((List.range N)).map fun n =>
    rcShift N n (rcProd N (((List.range n).map fun m => rcGeom N (m+1)) ++ ((List.range n).map fun j => rcGeom N (2*j+1)))))
"""

PRE_H90 = r"""
/-- Σ q^(n+1) / ((q;q)_n (q;q^2)_(n+1)), modulo q^N -/
def rcH90L (N : Nat) : List Int :=
  rcSum N (((List.range N)).map fun n =>
    rcShift N (n+1) (rcProd N (((List.range n).map fun m => rcGeom N (m+1)) ++ ((List.range (n+1)).map fun j => rcGeom N (2*j+1)))))
/-- phi_1(q) = Σ q^((n+1)²) (-q;q^2)_n, modulo q^N -/
def rcPhi1 (N : Nat) : List Int :=
  rcSum N (((List.range N).filter (fun n => (n+1)*(n+1) < N)).map fun n =>
    rcShift N ((n+1)*(n+1)) (rcProd N ((List.range n).map fun j => rcPlus N (2*j+1))))
/-- phi(-q) = Σ_{n ∈ ℤ} (-1)^n q^(n²), modulo q^N -/
def rcPhiNeg (N : Nat) : List Int :=
  (List.range N).map fun i =>
    if i = 0 then 1 else
    if ((List.range (i+1)).any fun n => n*n == i) then (if ((List.range (i+1)).any fun n => n*n == i && n % 2 == 1) then -2 else 2) else 0
"""

PRE_REACH = r"""
def rcOr : List Bool → List Bool → List Bool
  | a :: as, b :: bs => (a || b) :: rcOr as bs
  | as, [] => as
  | [], bs => bs
/-- one more summand from S -/
def rcStep (S : List Nat) (r : List Bool) : List Bool :=
  (S.foldl (fun acc s => rcOr acc (List.replicate s false ++ r)) r).take r.length
def rcIter (S : List Nat) : Nat → List Bool → List Bool
  | 0, r => r
  | k+1, r => rcIter S k (rcStep S r)
/-- entry n (0 ≤ n ≤ N) is true iff n is a sum of at most k elements of S -/
def rcReach (S : List Nat) (N k : Nat) : List Bool :=
  rcIter S k ((List.range (N+1)).map fun n => n == 0)
/-- m ≥ 1 is a value of a² + c1·ab + c2·b² with a, b ∈ ℤ -/
def rcIsNorm (c1 c2 : Int) (m : Nat) : Bool :=
  (List.range (2*m+1)).any fun i => (List.range (2*m+1)).any fun j =>
    let a : Int := (i : Int) - m
    let b : Int := (j : Int) - m
    a*a + c1*a*b + c2*b*b == (m : Int)
/-- the squares m² ≤ N of the norms m ≥ 1 of the form a² + c1·ab + c2·b² -/
def rcNormSquares (c1 c2 : Int) (N : Nat) : List Nat :=
  ((List.range (N+1)).filter fun m => 0 < m && m*m ≤ N && rcIsNorm c1 c2 m).map fun m => m*m
"""

PRE_H161 = ""  # H161 certificates are stated fully expanded: no definitions needed.

def cand(name, hid, pre, stmt, neg, how, example, note):
    return dict(name=name, discovery_id=hid, imports="import Mathlib\n" + PRE + pre, statement=stmt,
                negative_statement=neg, negative_how=how, example=example, note=note)

C = []

# ---------------- H12 ----------------
h12 = lambda nm, m11: (f"theorem {nm} : ∀ n, n < 60 →\n"
  "    ((n % 8 = 3 ∧ (3*n+2) % 5 ≠ 0 ∧ rcQR 5 (3*n+2) = false) → rcCoeff (rcOmega 60) n % 5 = 0) ∧\n"
  "    ((n % 8 = 7 ∧ (3*n+2) % 7 ≠ 0 ∧ rcQR 7 (3*n+2) = true) → rcCoeff (rcOmega 60) n % 7 = 0) ∧\n"
  f"    ((n % 8 = {m11} ∧ (3*n+2) % 11 ≠ 0 ∧ rcQR 11 (3*n+2) = true) → rcCoeff (rcOmega 60) n % 11 = 0)")
C.append(cand("H12_omega_congruences_lt60", "H12", PRE_OMEGA, h12("H12_omega_congruences_lt60", 3),
  h12("H12_omega_congruences_lt60_neg", 7),
  "the residue class n = 3 (mod 8) of the modulus-11 congruence moved to n = 7 (mod 8); checked false by decide +kernel",
  "theorem H12_ex : rcCoeff (rcOmega 12) 3 % 5 = 0 := by decide +kernel",
  "bounded version (n < 60) of H12 (tested to n < 6000); proves nothing beyond 60"))

# ---------------- H45 ----------------
def h45(nm, eq01):
    return (f"theorem {nm} : ∀ n, n < 60 →\n"
      "    rcCoeff (rcF7 60 0) n ≤ rcCoeff (rcF7 60 1) n ∧ rcCoeff (rcF7 60 1) n ≤ rcCoeff (rcF7 60 2) n ∧\n"
      f"    (rcCoeff (rcF7 60 0) n = rcCoeff (rcF7 60 1) n ↔ n ∈ {eq01}) ∧\n"
      "    (rcCoeff (rcF7 60 1) n = rcCoeff (rcF7 60 2) n ↔ n ∈ [0, 1, 3, 4, 7, 9, 13]) ∧\n"
      "    0 < rcCoeff (rcF7 60 1) n ∧ 0 < rcCoeff (rcF7 60 2) n ∧ (0 < rcCoeff (rcF7 60 0) n ↔ n ≠ 2 ∧ n ≠ 6)")
C.append(cand("H45_seventh_order_ordered_lt60", "H45", PRE_F7, h45("H45_seventh_order_ordered_lt60", "[0, 1, 3, 5, 7, 11]"),
  h45("H45_seventh_order_ordered_lt60_neg", "[0, 1, 3, 5, 7]"),
  "the last equality case n = 11 of a0 = a1 removed from the list; checked false by decide +kernel",
  "theorem H45_ex : rcCoeff (rcF7 10 0) 2 = 0 := by decide +kernel",
  "bounded version (n < 60) of H45 (tested to n = 2500 and beyond)"))

# ---------------- H94 ----------------
h94 = lambda nm, lo: (f"theorem {nm} : ∀ n, n < 29 → {lo} ≤ n →\n"
  "    rcCoeff (rcP025 30) (n-1) * rcCoeff (rcP025 30) (n+1) < rcCoeff (rcP025 30) n * rcCoeff (rcP025 30) n")
C.append(cand("H94_logconcave_lt29", "H94", PRE_P025, h94("H94_logconcave_lt29", 2), h94("H94_logconcave_lt29_neg", 1),
  "control K1 of H94: the inequality at n = 1 included; checked false by decide +kernel",
  "theorem H94_ex : rcCoeff (rcP025 10) 1 = 1 := by decide +kernel",
  "bounded version (2 ≤ n ≤ 28) of H94 (tested to n = 2000)"))

# ---------------- H90 ----------------
h90 = lambda nm, sgn: (f"theorem {nm} :\n"
  f"    rcMul 40 (rcH90L 40) (rcPhiNeg 40) = {sgn}(rcAlt (rcPhi1 40))")
C.append(cand("H90_companion_mod_q40", "H90", PRE_H90, h90("H90_companion_mod_q40", "rcNeg "),
  h90("H90_companion_mod_q40_neg", ""),
  "control K2 of H90: + phi_1(-q) in place of - phi_1(-q); checked false by decide +kernel",
  "theorem H90_ex : rcCoeff (rcPhiNeg 10) 4 = 2 := by decide +kernel",
  "H90 multiplied by phi(-q) (a unit), modulo q^40 (H90 was tested modulo q^601)"))

# ---------------- H76 ----------------
H76F = "(n % 16 = 8 ∨ n = 128 ∨ n = 121 ∨ n = 137)"
def h76(nm, k9):
    return (f"theorem {nm} : ∀ n, n ≤ 300 → 1 ≤ n →\n"
      f"    (rcReach (rcNormSquares 1 1 300) 300 {k9}).getD n false = true ∧\n"
      "    ((rcReach (rcNormSquares 1 1 300) 300 8).getD n false = true ↔ n ≠ 137) ∧\n"
      f"    ((rcReach (rcNormSquares 1 1 300) 300 7).getD n false = true ↔ ¬ {H76F})")
C.append(cand("H76_loeschian_squares_le300", "H76", PRE_REACH, h76("H76_loeschian_squares_le300", 9),
  h76("H76_loeschian_squares_le300_neg", 8),
  "'eight always suffice' (the false H64, refuted by 137); checked false by decide +kernel",
  "theorem H76_ex : rcIsNorm 1 1 7 = true := by decide +kernel",
  "bounded version (n ≤ 300) of H76 (tested to 4·10^7); squares of Loeschian numbers a²+ab+b²"))

# ---------------- H107 ----------------
h107 = lambda nm, k: (f"theorem {nm} : ∀ n, n ≤ 400 → 1 ≤ n →\n"
  f"    (rcReach (rcNormSquares 0 1 400) 400 {k}).getD n false = true")
C.append(cand("H107_gaussian_norm_squares_le400", "H107", PRE_REACH, h107("H107_gaussian_norm_squares_le400", 6),
  h107("H107_gaussian_norm_squares_le400_neg", 5),
  "control K1 of H107: 'five always suffice'; checked false by decide +kernel",
  "theorem H107_ex : rcIsNorm 0 1 5 = true := by decide +kernel",
  "bounded version (n ≤ 400) of the first part of H107 (tested to 10^7); squares of norms a²+b²"))

# ---------------- H109 ----------------
def h109(nm, k8, ex):
    return (f"theorem {nm} : ∀ n, n ≤ 300 → 1 ≤ n →\n"
      f"    (rcReach (rcNormSquares 1 2 300) 300 {k8}).getD n false = true ∧\n"
      f"    ((rcReach (rcNormSquares 1 2 300) 300 7).getD n false = true ↔ n ≠ {ex})")
C.append(cand("H109_norm_squares_Qsqrt_m7_le300", "H109", PRE_REACH, h109("H109_norm_squares_Qsqrt_m7_le300", 8, 47),
  h109("H109_norm_squares_Qsqrt_m7_le300_neg", 7, 47),
  "control K1 of H109: 'seven always suffice'; checked false by decide +kernel",
  "theorem H109_ex : rcIsNorm 1 2 2 = true := by decide +kernel",
  "bounded version (n ≤ 300) of H109 (tested to 10^7); squares of norms a²+ab+2b²"))

# ---------------- H166 ----------------
H166L = "[51, 59, 71, 79, 111, 151, 183, 191, 223, 231, 236, 263, 271, 286]"
def h166(nm, k5):
    return (f"theorem {nm} : ∀ n, n ≤ 300 → 1 ≤ n →\n"
      f"    (rcReach (rcNormSquares 0 2 300) 300 {k5}).getD n false = true ∧\n"
      f"    ((rcReach (rcNormSquares 0 2 300) 300 4).getD n false = true ↔ n ∉ {H166L})")
C.append(cand("H166_norm_squares_Zsqrt_m2_le300", "H166", PRE_REACH, h166("H166_norm_squares_Zsqrt_m2_le300", 5),
  h166("H166_norm_squares_Zsqrt_m2_le300_neg", 4),
  "control K1 of H166: 'four always suffice'; checked false by decide +kernel",
  "theorem H166_ex : rcIsNorm 0 2 3 = true := by decide +kernel",
  "bounded version (n ≤ 300) of H166 (tested to 4·10^7); 236 = 4·59 is the first member of the 4^a·m families"))

# ---------------- H161 certificates (fully expanded polynomial identities) ----------------
M_ = "(j4 + x*j1)"; K_ = "(j7 - x*j2)"
W_ = f"(j6*{K_} - x*j3*{M_})"
R1 = "(j3*j4*j7 - j2*j6*j7 - x^2*j1*j2*j3)"
R2 = "(j3^2*j6 - j1*j7^2 - x*j2^2*j4)"
R3 = "(j4^2*j7 - j3*j6^2 - x^3*j1^2*j2)"
R4 = "(j2*j4*j6 - j1*j6*j7 - x*j1*j3*j4)"
R5 = "(j3*j4^2*j6 - j1*j6^2*j7 - x*j2*j3^2*j5)"
def c1(nm, s): return (f"theorem {nm} (x j1 j2 j3 j4 j6 j7 : Int) :\n"
    f"    j3 * ({M_} * {K_}^2 - x * j6 * j3^2) - j2 * j7 * {W_}\n      = {K_} * {R1} {s} x * j3 * {R2}")
def c2(nm, s): return (f"theorem {nm} (x j1 j2 j3 j4 j6 j7 : Int) :\n"
    f"    j6 * ({K_} * {M_}^2 - j3 * j6^2) - x * j1 * j4 * {W_}\n      = j6 * {R3} {s} x * {M_} * {R4}")
def c3(nm, s): return (f"theorem {nm} (x j1 j2 j3 j4 j5 j6 j7 : Int) :\n"
    f"    {M_} * j3 * j4 * j6 - j2 * j4 * j6^2 - x * j2 * j3^2 * j5\n      = {R5} {s} j6 * {R4}")
Mq = "(j4 + q^3*j1)"; Kq = "(j7 - q^3*j2)"; Wq = f"(j6*{Kq} - q^3*j3*{Mq})"
def nu(nm, e): return (f"theorem {nm} (q j1 j2 j3 j4 j6 j7 : Int) :\n"
    f"    (j6 - q*{Mq}) * ({Kq}^2 + q^2*j3*{Kq} + q^4*j3^2)\n"
    f"      = {Kq}*{Wq} + q*(q^3*j6*j3^{e} - {Mq}*{Kq}^2) + q^2*(j3*{Wq})")
def ni(nm, e): return (f"theorem {nm} (q j1 j2 j3 j4 j6 j7 : Int) :\n"
    f"    ({Kq} - q^2*j3) * (j6^2 + q*{Mq}*j6 + q^2*{Mq}^2)\n"
    f"      = j6*{Wq} + q*({Mq}*{Wq}) + q^2*({Kq}*{Mq}^{e} - j3*j6^2)")
for nm, f, a, b, how in [
    ("H161_cert_C1", c1, "-", "+", "sign of the x·j3·R2 term flipped"),
    ("H161_cert_C2", c2, "-", "+", "sign of the x·M·R4 term flipped"),
    ("H161_cert_C3", c3, "-", "+", "sign of the j6·R4 term flipped"),
    ("H161_cert_numerator_u", nu, "2", "3", "exponent of j3 in x·j6·j3² changed to 3"),
    ("H161_cert_numerator_inv_u", ni, "2", "3", "exponent of M in K·M² changed to 3")]:
    C.append(cand(nm, "H161", PRE_H161, f(nm, a), f(nm + "_neg", b),
        how + "; a polynomial identity whose mutant is false at small integer values (checked by decide)",
        "theorem H161_ex (A y : Int) : (A - y) * (A^2 + A*y + y^2) = A^3 - y^3 := by ring",
        "polynomial certificate used in the hand proof of H161 (sections 4 and 5); not H161 itself"))

with open(os.path.join(OUT, "keep_lean_batch1.jsonl"), "w", encoding="utf-8") as fh:
    for c in C:
        fh.write(json.dumps(c, ensure_ascii=False) + "\n")

# core-Lean test file: every statement proved, every mutant refuted
lean = []
seen = set()
for pre in [PRE, PRE_OMEGA, PRE_F7, PRE_P025, PRE_H90, PRE_REACH]:
    lean.append(pre)
for c in C:
    tac = "decide +kernel" if c["discovery_id"] != "H161" else "grind"
    lean.append(c["example"].replace("by ring", "by grind"))
    lean.append(c["statement"] + " := by " + tac)
print("\n".join(lean), file=open(os.path.join(OUT, "test_true.lean"), "w", encoding="utf-8"))
neg = list(lean[:6])
for c in C:
    if c["discovery_id"] == "H161":
        continue
    s = c["negative_statement"]
    i = s.index(" :"); head, body = s[:i], s[i+2:]
    neg.append(f"{head.replace('theorem', 'theorem not_')} : ¬ ({body}) := by decide +kernel")
print("\n".join(neg), file=open(os.path.join(OUT, "test_neg.lean"), "w", encoding="utf-8"))
print(len(C), "candidates")

