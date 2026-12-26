"""
Project NAMAGIRI — lattice theta series and Epstein zeta factors (exact)
========================================================================
Physics side of the intuition mode of the RAMA engine.

What this module does, and nothing more:

1. It counts lattice points exactly (integers only): cubic lattices Z^d with or
   without alternating charges, the triangular lattice with or without three
   charges, and the hole translate of the triangular lattice.
2. It builds "atoms": divisor sums  S(n) = sum_{d | n} chi1(n/d) chi2(d) d^m,
   read at q^(dilation * n).  The Dirichlet series of an atom is
   dilation^(-s) L(s, chi1) L(s - m, chi2), a product of known L-functions.
3. It solves, over the rationals and exactly, "target = combination of atoms" on
   the first coefficients, and reports how many further coefficients agree.
4. From a combination it reads the Epstein zeta function of the lattice as
   (Dirichlet polynomial) x (product of L-functions), and, when the polynomial
   is a polynomial in p^(-s) for one prime p, the vertical lines that carry its
   zeros.

Epistemic status of every output: agreement on finitely many coefficients is a
candidate, not a theorem.  Nothing here proves an identity of power series, and
nothing here locates a zero of an L-function.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from src.math_engine.exact_qseries import divisors, poly_pow_int

# Real Dirichlet characters used by the atoms: values on residues 0 .. modulus-1.
CHARACTER_TABLE: Dict[str, Tuple[int, ...]] = {
    "1": (1,),
    "chi3": (0, 1, -1),
    "chi4": (0, 1, 0, -1),
}


def character(name: str, n: int) -> int:
    """Value at n of the character called `name` (trivial, odd mod 3, odd mod 4)."""
    table = CHARACTER_TABLE[name]
    return table[n % len(table)]


# ---------------------------------------------------------------------------
# 1. Exact counts of lattice points
# ---------------------------------------------------------------------------


def line_theta(n_terms: int, alternating: bool = False) -> List[int]:
    """Coefficients of sum_{k in Z} e_k q^(k^2), e_k = (-1)^k if alternating else 1."""
    out = [0] * n_terms
    if n_terms > 0:
        out[0] = 1
    k = 1
    while k * k < n_terms:
        out[k * k] += -2 if (alternating and k % 2 == 1) else 2
        k += 1
    return out


def cubic_lattice_theta(dim: int, n_terms: int, alternating: bool = False) -> List[int]:
    """Coefficient of q^n: sum over x in Z^dim with |x|^2 = n of the charge of x.

    The charge is 1, or (-1)^(x_1 + ... + x_dim) when `alternating` is set.
    """
    if dim < 1:
        raise ValueError(f"dim must be at least 1, got {dim}")
    return poly_pow_int(line_theta(n_terms, alternating), dim, n_terms)


def triangular_theta(n_terms: int, charge: str = "none") -> List[int]:
    """Coefficient of q^k: sum over (m, n) with m^2 + mn + n^2 = k of the charge.

    charge "none": 1 (the series a(q)).
    charge "z3":   the real part of omega^(m - n), omega = exp(2 pi i / 3)
                   (the series b(q); the imaginary parts cancel).
    """
    if charge not in ("none", "z3"):
        raise ValueError(f"unknown charge {charge!r}")
    doubled = [0] * n_terms
    bound = math.isqrt(4 * max(n_terms, 1) // 3) + 2
    for m in range(-bound, bound + 1):
        for n in range(-bound, bound + 1):
            norm = m * m + m * n + n * n
            if norm < n_terms:
                if charge == "none" or (m - n) % 3 == 0:
                    doubled[norm] += 2
                else:
                    doubled[norm] -= 1
    if any(v % 2 for v in doubled):
        raise ArithmeticError("charged triangular count is not an integer")
    return [v // 2 for v in doubled]


def triangular_hole_theta(n_terms: int) -> List[int]:
    """Coefficient of q^k: number of (m, n) with m^2 + mn + n^2 + m + n = k.

    This is c(q) / q^(1/3), where c is the theta series of the triangular
    lattice translated to a hole.
    """
    out = [0] * n_terms
    bound = math.isqrt(4 * max(n_terms, 1) // 3) + 3
    for m in range(-bound, bound + 1):
        for n in range(-bound, bound + 1):
            norm = m * m + m * n + n * n + m + n
            if 0 <= norm < n_terms:
                out[norm] += 1
    return out


# ---------------------------------------------------------------------------
# 2. Atoms
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class ConstantAtom:
    """The series 1."""

    name: str = "1"
    cost: int = 0

    def coeffs(self, n_terms: int) -> List[int]:
        out = [0] * n_terms
        if n_terms > 0:
            out[0] = 1
        return out


@dataclass(frozen=True)
class DivisorSumAtom:
    """The series sum_{n >= 1} ( sum_{d | n} chi1(n/d) chi2(d) d^power ) q^(dilation n)."""

    power: int
    chi_cofactor: str = "1"
    chi_divisor: str = "1"
    dilation: int = 1

    @property
    def name(self) -> str:
        return f"S[{self.chi_cofactor},{self.chi_divisor};{self.power}](q^{self.dilation})"

    @property
    def cost(self) -> int:
        return 1 if self.dilation == 1 else 2

    @property
    def l_product(self) -> str:
        """The product of L-functions whose Dirichlet series this atom is, up to dilation^(-s)."""
        left = "zeta(s)" if self.chi_cofactor == "1" else f"L(s,{self.chi_cofactor})"
        shift = "s" if self.power == 0 else f"s-{self.power}"
        right = f"zeta({shift})" if self.chi_divisor == "1" else f"L({shift},{self.chi_divisor})"
        return f"{left} {right}"

    def coeffs(self, n_terms: int) -> List[int]:
        out = [0] * n_terms
        n = 1
        while self.dilation * n < n_terms:
            total = 0
            for d in divisors(n):
                total += character(self.chi_cofactor, n // d) * character(self.chi_divisor, d) * d**self.power
            out[self.dilation * n] = total
            n += 1
        return out


@dataclass(frozen=True)
class SeriesAtom:
    """Any integer series given by its coefficients (for example another lattice count).

    It has no Dirichlet series attached: a combination that uses one is not read
    as a product of L-functions.
    """

    name: str
    series: Tuple[int, ...]
    cost: int = 2

    def coeffs(self, n_terms: int) -> List[int]:
        if n_terms > len(self.series):
            raise ValueError(f"atom {self.name}: {len(self.series)} coefficients stored, {n_terms} asked")
        return list(self.series[:n_terms])


Atom = ConstantAtom | DivisorSumAtom | SeriesAtom


def dilate(series: Sequence[int], factor: int, shift: int, n_terms: int) -> List[int]:
    """Coefficients of q^shift * f(q^factor), truncated to n_terms."""
    out = [0] * n_terms
    for i, value in enumerate(series):
        index = shift + factor * i
        if index >= n_terms:
            break
        out[index] = value
    return out


def eisenstein_dictionary(rank: int, conductor: int, dilations: Sequence[int]) -> List[Atom]:
    """Atoms of weight rank/2 for an even rank: the constant and the divisor sums.

    conductor 1: trivial characters only (rank divisible by 4).
    conductor 3 or 4: the odd character on the divisor or on the cofactor.
    For power 0 the two placements give the same series; only one is kept.
    """
    if rank % 2 != 0:
        raise ValueError("divisor-sum atoms exist only for even rank (integer weight)")
    power = rank // 2 - 1
    chi = {1: "1", 3: "chi3", 4: "chi4"}[conductor]
    atoms: List[Atom] = [ConstantAtom()]
    for dil in dilations:
        if chi == "1":
            atoms.append(DivisorSumAtom(power, "1", "1", dil))
        elif power == 0:
            atoms.append(DivisorSumAtom(0, "1", chi, dil))
        else:
            atoms.append(DivisorSumAtom(power, chi, "1", dil))
            atoms.append(DivisorSumAtom(power, "1", chi, dil))
    return atoms


# ---------------------------------------------------------------------------
# 3. Exact rational fit with a matched-prefix score
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Decomposition:
    """Result of an exact solve of  target = sum_j x_j column_j  on the rows 0 .. n_fit-1."""

    coefficients: Tuple[Fraction, ...]
    matched_prefix: int
    n_fit: int
    rank: int

    @property
    def exact_on_fit(self) -> bool:
        return self.matched_prefix == self.n_fit

    @property
    def unique(self) -> bool:
        return self.rank == len(self.coefficients)


def solve_prefix(columns: Sequence[Sequence[int]], target: Sequence[int], n_fit: int) -> Decomposition:
    """Exact Gaussian elimination over Q, one row (one coefficient) at a time.

    `matched_prefix` is the largest m <= n_fit such that the first m rows have a
    common solution.  It is an integer score: no floating point, no norm.  The
    returned coefficients solve those first m rows (free unknowns set to 0).
    """
    n_atoms = len(columns)
    if n_fit > len(target) or any(n_fit > len(col) for col in columns):
        raise ValueError("n_fit exceeds the number of available coefficients")
    pivots: List[Tuple[int, List[Fraction]]] = []
    matched = n_fit
    for i in range(n_fit):
        row = [Fraction(col[i]) for col in columns] + [Fraction(target[i])]
        for pivot_col, pivot_row in pivots:
            factor = row[pivot_col]
            if factor != 0:
                row = [a - factor * b for a, b in zip(row, pivot_row)]
        lead = next((j for j in range(n_atoms) if row[j] != 0), None)
        if lead is None:
            if row[-1] != 0:
                matched = i
                break
            continue
        scale = row[lead]
        row = [a / scale for a in row]
        reduced: List[Tuple[int, List[Fraction]]] = []
        for pivot_col, pivot_row in pivots:
            factor = pivot_row[lead]
            if factor != 0:
                pivot_row = [a - factor * b for a, b in zip(pivot_row, row)]
            reduced.append((pivot_col, pivot_row))
        pivots = reduced + [(lead, row)]
    coefficients = [Fraction(0)] * n_atoms
    for pivot_col, pivot_row in pivots:
        coefficients[pivot_col] = pivot_row[-1]
    return Decomposition(tuple(coefficients), matched, n_fit, len(pivots))


def first_disagreement(
    columns: Sequence[Sequence[int]],
    target: Sequence[int],
    coefficients: Sequence[Fraction],
    start: int,
    stop: int,
) -> Optional[int]:
    """First index in [start, stop) where the combination differs from the target, or None."""
    for i in range(start, stop):
        value = sum((c * col[i] for c, col in zip(coefficients, columns)), Fraction(0))
        if value != target[i]:
            return i
    return None


# ---------------------------------------------------------------------------
# 4. Epstein zeta function: Dirichlet polynomial times L-functions
# ---------------------------------------------------------------------------


def epstein_terms(atoms: Sequence[Atom], coefficients: Sequence[Fraction]) -> Dict[str, Dict[int, Fraction]]:
    """Group the divisor-sum atoms of a combination by their product of L-functions.

    Result: {L-product: {dilation: coefficient}}.  The Dirichlet series of the
    combination (without its constant term) is the sum over the keys of
    ( sum_dil coefficient * dil^(-s) ) * L-product.
    """
    out: Dict[str, Dict[int, Fraction]] = {}
    for atom, coefficient in zip(atoms, coefficients):
        if isinstance(atom, DivisorSumAtom) and coefficient != 0:
            out.setdefault(atom.l_product, {})[atom.dilation] = coefficient
    return out


def polynomial_in_prime(dirichlet_polynomial: Dict[int, Fraction]) -> Optional[Tuple[int, List[Fraction]]]:
    """Write sum_dil c_dil dil^(-s) as a polynomial in u = p^(-s), if every dil is a power of one prime p.

    Returns (p, [c_0, c_1, ...]) with c_j the coefficient of u^j, or None.
    A polynomial with the single dilation 1 is returned with p = 0 (constant).
    """
    dilations = sorted(dirichlet_polynomial)
    primes = set()
    exponents: Dict[int, int] = {}
    for dil in dilations:
        if dil == 1:
            exponents[dil] = 0
            continue
        p = next(q for q in range(2, dil + 1) if dil % q == 0)
        e, rest = 0, dil
        while rest % p == 0:
            rest //= p
            e += 1
        if rest != 1:
            return None
        primes.add(p)
        exponents[dil] = e
    if len(primes) > 1:
        return None
    degree = max(exponents.values())
    coeffs = [Fraction(0)] * (degree + 1)
    for dil, e in exponents.items():
        coeffs[e] = dirichlet_polynomial[dil]
    return (primes.pop() if primes else 0, coeffs)


def _fraction_sqrt(x: Fraction) -> Optional[Fraction]:
    if x < 0:
        return None
    num, den = math.isqrt(x.numerator), math.isqrt(x.denominator)
    if num * num == x.numerator and den * den == x.denominator:
        return Fraction(num, den)
    return None


def root_moduli_squared(coeffs: Sequence[Fraction]) -> Optional[List[Fraction]]:
    """|u|^2 for the roots u of c_0 + c_1 u + c_2 u^2, exactly, for degree <= 2.

    Returns None when the degree exceeds 2 or when the roots are real and irrational.
    """
    trimmed = list(coeffs)
    while trimmed and trimmed[-1] == 0:
        trimmed.pop()
    if len(trimmed) <= 1:
        return []
    if len(trimmed) == 2:
        return [(trimmed[0] / trimmed[1]) ** 2]
    if len(trimmed) == 3:
        c0, c1, c2 = trimmed
        disc = c1 * c1 - 4 * c0 * c2
        if disc < 0:
            return [c0 / c2, c0 / c2]
        root = _fraction_sqrt(disc)
        if root is None:
            return None
        return [((-c1 + root) / (2 * c2)) ** 2, ((-c1 - root) / (2 * c2)) ** 2]
    return None


def zero_abscissa(prime: int, modulus_squared: Fraction) -> Optional[Fraction]:
    """Real part of the zeros of p^(-s) = u when |u|^2 = p^(-e) for an integer e: e/2.

    Returns None when |u|^2 is not such a power (the line exists but its
    abscissa is not half an integer; it is then not reported).
    """
    if modulus_squared <= 0:
        return None
    inverse = 1 / modulus_squared
    value, e = Fraction(1), 0
    if inverse >= 1:
        while value < inverse:
            value *= prime
            e += 1
    else:
        while value > inverse:
            value /= prime
            e -= 1
    return Fraction(e, 2) if value == inverse else None


@dataclass(frozen=True)
class EpsteinReading:
    """What a combination of atoms says about the Epstein zeta function of the target."""

    factorised: bool
    l_products: Tuple[str, ...]
    elementary_factor: str
    zero_lines: Tuple[Fraction, ...]
    critical_abscissa: Fraction
    reading: str


def _format_polynomial(prime: int, coeffs: Sequence[Fraction]) -> str:
    parts = []
    for j, c in enumerate(coeffs):
        if c == 0:
            continue
        unit = "" if j == 0 else (f"{prime}^(-s)" if j == 1 else f"{prime}^(-{j}s)")
        parts.append(f"({c}){'*' + unit if unit else ''}")
    return " + ".join(parts) if parts else "0"


def read_epstein(atoms: Sequence[Atom], coefficients: Sequence[Fraction], rank: int) -> EpsteinReading:
    """Epstein zeta reading of a combination: one product of L-functions, or several.

    With one product, the zeros of the elementary factor lie on the reported
    lines; the other zeros are those of the L-functions, which all have real
    part smaller than rank/2.  The words "frustration index" follow the
    FrustratedOptimality repository: sup of Re(zero) minus rank/2.
    """
    critical = Fraction(rank, 2)
    if any(isinstance(atom, SeriesAtom) and c != 0 for atom, c in zip(atoms, coefficients)):
        return EpsteinReading(False, (), "", (), critical, "uses atoms without a known Dirichlet series: not read")
    terms = epstein_terms(atoms, coefficients)
    if not terms:
        return EpsteinReading(False, (), "", (), critical, "constant series: nothing to read")
    products = tuple(sorted(terms))
    if len(products) != 1:
        return EpsteinReading(
            factorised=False,
            l_products=products,
            elementary_factor="",
            zero_lines=(),
            critical_abscissa=critical,
            reading="sum of several products of L-functions: zeros not determined by this decomposition",
        )
    powers = [
        atom.power for atom, c in zip(atoms, coefficients) if isinstance(atom, DivisorSumAtom) and c != 0
    ]
    if 2 * (max(powers) + 1) > rank:
        # The L-functions themselves may then have zeros to the right of rank/2.
        return EpsteinReading(True, products, "", (), critical, "one product, of weight above rank/2: not read")
    in_prime = polynomial_in_prime(terms[products[0]])
    if in_prime is None:
        return EpsteinReading(True, products, "", (), critical, "one product; elementary factor mixes several primes")
    prime, coeffs = in_prime
    moduli = root_moduli_squared(coeffs)
    lines: List[Fraction] = []
    if moduli is not None and prime:
        for modulus in moduli:
            line = zero_abscissa(prime, modulus)
            if line is not None:
                lines.append(line)
    if moduli is None or (moduli and len(lines) != len(moduli)):
        reading = "one product; zero lines of the elementary factor not all at half-integers: not reported"
    elif lines and max(lines) == critical:
        reading = "one product; the elementary factor has zeros on Re s = rank/2: frustration index exactly 0"
    elif lines and max(lines) > critical:
        reading = "one product; the elementary factor has zeros to the right of rank/2: frustration index > 0"
    else:
        reading = (
            "one product; elementary zeros left of rank/2: frustration index at most 0, "
            "equal to -1/2 if the L-functions satisfy the Riemann hypothesis"
        )
    return EpsteinReading(True, products, _format_polynomial(prime, coeffs), tuple(sorted(set(lines))), critical, reading)
