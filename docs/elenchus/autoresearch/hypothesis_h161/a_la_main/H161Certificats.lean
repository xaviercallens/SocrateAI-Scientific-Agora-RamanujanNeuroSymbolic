/-
  H161 : certificats algébriques, vérifiés par le noyau de Lean 4 (sans Mathlib).

  Ce fichier ne démontre PAS H161 en entier : il vérifie les identités polynomiales
  de la preuve (sections 2, 4 et 5 du document). Les identités analytiques
  (produit triple de Jacobi, relation de Weierstrass) n'y sont pas.
  Aucun `axiom`, `sorry` ni `native_decide`.
-/

namespace H161

/-- M = j₄ + x j₁ et K = j₇ − x j₂ (section 1). -/
def M (x j1 j4 : Int) : Int := j4 + x * j1
def K (x j2 j7 : Int) : Int := j7 - x * j2

/-- W = j₆ K − x j₃ M, qui vaut E² (section 2). -/
def W (x j1 j2 j3 j4 j6 j7 : Int) : Int :=
  j6 * K x j2 j7 - x * j3 * M x j1 j4

/-- Les relations R1 à R6 (section 5) : chacune vaut 0. -/
def R1 (x j1 j2 j3 j4 j6 j7 : Int) : Int := j3*j4*j7 - j2*j6*j7 - x^2*j1*j2*j3
def R2 (x j1 j2 j3 j4 j6 j7 : Int) : Int := j3^2*j6 - j1*j7^2 - x*j2^2*j4
def R3 (x j1 j2 j3 j4 j6 j7 : Int) : Int := j4^2*j7 - j3*j6^2 - x^3*j1^2*j2
def R4 (x j1 j2 j3 j4 j6 j7 : Int) : Int := j2*j4*j6 - j1*j6*j7 - x*j1*j3*j4
def R5 (x j1 j2 j3 j4 j5 j6 j7 : Int) : Int :=
  j3*j4^2*j6 - j1*j6^2*j7 - x*j2*j3^2*j5

/-- Section 2 : le changement de variables a = 2m + n, b = m − 2n. -/
theorem changement_variables (m n : Int) :
    (2*m + n)^2 + (m - 2*n)^2 = 5 * (m^2 + n^2) ∧
    3*(2*m + n) - (m - 2*n) = 5 * (m + n) := by
  constructor <;> grind

/-- Section 3 : le produit sur les trois racines cubiques, sous forme polynomiale. -/
theorem cube (A y : Int) : (A - y) * (A^2 + A*y + y^2) = A^3 - y^3 := by grind

/-- Section 4 : développement de u = N/T, avec x = q³.
    (j₆ − qM)(K² + q² j₃ K + q⁴ j₃²) = K W + q (x j₆ j₃² − M K²) + q² j₃ W. -/
theorem numerateur_u (q j1 j2 j3 j4 j6 j7 : Int) :
    let x := q^3
    (j6 - q * M x j1 j4) * ((K x j2 j7)^2 + q^2 * j3 * K x j2 j7 + q^4 * j3^2)
      = K x j2 j7 * W x j1 j2 j3 j4 j6 j7
        + q * (x * j6 * j3^2 - M x j1 j4 * (K x j2 j7)^2)
        + q^2 * (j3 * W x j1 j2 j3 j4 j6 j7) := by
  intro x
  simp only [x, M, K, W]
  grind

/-- Section 4 : développement de 1/u = T/N, avec x = q³. -/
theorem numerateur_inv_u (q j1 j2 j3 j4 j6 j7 : Int) :
    let x := q^3
    (K x j2 j7 - q^2 * j3) * (j6^2 + q * M x j1 j4 * j6 + q^2 * (M x j1 j4)^2)
      = j6 * W x j1 j2 j3 j4 j6 j7
        + q * (M x j1 j4 * W x j1 j2 j3 j4 j6 j7)
        + q^2 * (K x j2 j7 * (M x j1 j4)^2 - j3 * j6^2) := by
  intro x
  simp only [x, M, K, W]
  grind

/-- (C1) : donne A₁. -/
theorem C1 (x j1 j2 j3 j4 j6 j7 : Int) :
    j3 * (M x j1 j4 * (K x j2 j7)^2 - x * j6 * j3^2) - j2 * j7 * W x j1 j2 j3 j4 j6 j7
      = K x j2 j7 * R1 x j1 j2 j3 j4 j6 j7 - x * j3 * R2 x j1 j2 j3 j4 j6 j7 := by
  simp only [M, K, W, R1, R2]
  grind

/-- (C2) : donne B₂. -/
theorem C2 (x j1 j2 j3 j4 j6 j7 : Int) :
    j6 * (K x j2 j7 * (M x j1 j4)^2 - j3 * j6^2) - x * j1 * j4 * W x j1 j2 j3 j4 j6 j7
      = j6 * R3 x j1 j2 j3 j4 j6 j7 - x * M x j1 j4 * R4 x j1 j2 j3 j4 j6 j7 := by
  simp only [M, K, W, R3, R4]
  grind

/-- (C3) : donne la forme de B₁. -/
theorem C3 (x j1 j2 j3 j4 j5 j6 j7 : Int) :
    M x j1 j4 * j3 * j4 * j6 - j2 * j4 * j6^2 - x * j2 * j3^2 * j5
      = R5 x j1 j2 j3 j4 j5 j6 j7 - j6 * R4 x j1 j2 j3 j4 j6 j7 := by
  simp only [M, R4, R5]
  grind

/-- Conséquence de (C1) : si R1 = R2 = 0, alors j₃ (M K² − x j₆ j₃²) = j₂ j₇ W. -/
theorem A1_cle (x j1 j2 j3 j4 j6 j7 : Int)
    (h1 : R1 x j1 j2 j3 j4 j6 j7 = 0) (h2 : R2 x j1 j2 j3 j4 j6 j7 = 0) :
    j3 * (M x j1 j4 * (K x j2 j7)^2 - x * j6 * j3^2) = j2 * j7 * W x j1 j2 j3 j4 j6 j7 := by
  have h := C1 x j1 j2 j3 j4 j6 j7
  rw [h1, h2] at h
  grind

end H161
