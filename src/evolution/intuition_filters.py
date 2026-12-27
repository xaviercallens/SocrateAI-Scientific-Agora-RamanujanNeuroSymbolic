"""
Project NAMAGIRI — filters around the intuition mode (exact, no search)
=======================================================================
Three cheap exact checks that run before or after `SupportSearch`.  None of
them changes the fitness of the search, which stays (unmatched coefficients,
cost): the decomposition of a given target is fixed by linear algebra, so a
bonus in the fitness could only make the search prefer a wrong answer.

1. Product class of a decomposition: one product of L-functions, or a sum of
   several.  It is used to order *targets* (which ones to look at first), not
   to score subsets of atoms.
2. Symmetry filter for a claimed modular S matrix S = M / sqrt(n), M an integer
   matrix: S^2 = 1 and invariance of a diagonal hermitian form.  It also solves
   for the diagonal forms that M does preserve.
3. L-values of real Dirichlet characters at negative integers (generalised
   Bernoulli numbers) and the ratio test for a tail c_0, c_1, c_2 that is
   claimed to be  k! c_k = kappa lambda^k L(-2k, chi).

Everything is integer or `Fraction` arithmetic.  A filter that passes proves
nothing about the candidate; a filter that fails kills the form it was given.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import comb, gcd
from typing import Dict, List, Optional, Sequence, Tuple

IntMatrix = Sequence[Sequence[int]]
FracMatrix = List[List[Fraction]]

# ---------------------------------------------------------------------------
# 1. Product class (ordering of targets)
# ---------------------------------------------------------------------------

SINGLE_PRODUCT = "one product of L-functions"
SEVERAL_PRODUCTS = "sum of several products of L-functions"
NOT_READ = "no Dirichlet series read"


def product_class(l_products: Sequence[str]) -> str:
    """Class of a decomposition from the list of its distinct products of L-functions."""
    distinct = sorted(set(l_products))
    if not distinct:
        return NOT_READ
    return SINGLE_PRODUCT if len(distinct) == 1 else SEVERAL_PRODUCTS


def target_order_key(l_products: Sequence[str], exact: bool, held_out_agree: bool) -> Tuple[int, int, int]:
    """Sort key for targets, smallest first: sums of several products, then single products, then the rest.

    A target whose fit is not exact, or disagrees on held-out coefficients, goes
    last whatever its class: an attractive reading of a wrong fit is worth nothing.
    """
    if not (exact and held_out_agree):
        return (3, 0, 0)
    cls = product_class(l_products)
    rank = {SEVERAL_PRODUCTS: 0, SINGLE_PRODUCT: 1, NOT_READ: 2}[cls]
    return (rank, -len(set(l_products)), 0)


# ---------------------------------------------------------------------------
# 2. Symmetry filter for S = M / sqrt(n)
# ---------------------------------------------------------------------------


def _mat_mul(a: Sequence[Sequence[Fraction]], b: Sequence[Sequence[Fraction]]) -> FracMatrix:
    size = len(a)
    return [[sum((a[i][k] * b[k][j] for k in range(size)), Fraction(0)) for j in range(size)] for i in range(size)]


def _as_fractions(m: Sequence[Sequence[int | Fraction]]) -> FracMatrix:
    size = len(m)
    if size == 0 or any(len(row) != size for row in m):
        raise ValueError("a non-empty square matrix is required")
    return [[Fraction(x) for x in row] for row in m]


def renormalise(m: Sequence[Sequence[int | Fraction]], scale: Sequence[int | Fraction]) -> FracMatrix:
    """Matrix of the same map on the functions f_i / scale_i when `m` acts on the f_i."""
    mat = _as_fractions(m)
    if len(scale) != len(mat) or any(Fraction(s) == 0 for s in scale):
        raise ValueError("one non-zero scale per function is required")
    return [[mat[i][j] * Fraction(scale[j]) / Fraction(scale[i]) for j in range(len(mat))] for i in range(len(mat))]


def is_scaled_involution(m: Sequence[Sequence[int | Fraction]], n: int) -> bool:
    """True when (M / sqrt(n))^2 is the identity, that is M M = n."""
    mat = _as_fractions(m)
    square = _mat_mul(mat, mat)
    return all(square[i][j] == (n if i == j else 0) for i in range(len(mat)) for j in range(len(mat)))


def preserves_diagonal_form(m: Sequence[Sequence[int | Fraction]], n: int, weights: Sequence[int | Fraction]) -> bool:
    """True when sum_i w_i |x_i|^2 is unchanged by x -> M x / sqrt(n) (M real): M^T W M = n W."""
    mat = _as_fractions(m)
    size = len(mat)
    if len(weights) != size:
        raise ValueError("one weight per coordinate is required")
    w = [Fraction(x) for x in weights]
    for i in range(size):
        for j in range(size):
            entry = sum((mat[k][i] * w[k] * mat[k][j] for k in range(size)), Fraction(0))
            if entry != (n * w[i] if i == j else 0):
                return False
    return True


def invariant_diagonal_form_2x2(m: Sequence[Sequence[int | Fraction]], n: int) -> Optional[Tuple[Fraction, Fraction]]:
    """Weights (1, lambda), lambda > 0, of the diagonal form preserved by a 2x2 matrix M / sqrt(n), or None.

    The off-diagonal condition  m00 m01 + lambda m10 m11 = 0  fixes lambda; the
    two diagonal conditions are then checked.
    """
    mat = _as_fractions(m)
    if len(mat) != 2:
        raise ValueError("2x2 matrices only")
    denominator = mat[1][0] * mat[1][1]
    if denominator == 0:
        return None
    lam = -mat[0][0] * mat[0][1] / denominator
    if lam <= 0 or not preserves_diagonal_form(mat, n, (1, lam)):
        return None
    return (Fraction(1), lam)


@dataclass(frozen=True)
class SymmetryVerdict:
    """Outcome of the symmetry filter on one claimed normalisation."""

    involution: bool
    form_preserved: bool
    preserved_form: Optional[Tuple[Fraction, Fraction]]

    @property
    def passes(self) -> bool:
        return self.involution and self.form_preserved


def symmetry_filter_2x2(
    m: Sequence[Sequence[int | Fraction]], n: int, scale: Sequence[int | Fraction], weights: Sequence[int | Fraction]
) -> SymmetryVerdict:
    """Filter for "the functions f_i / scale_i transform by M / sqrt(n) and sum w_i |.|^2 is invariant"."""
    mat = renormalise(m, scale)
    return SymmetryVerdict(
        involution=is_scaled_involution(mat, n),
        form_preserved=preserves_diagonal_form(mat, n, weights),
        preserved_form=invariant_diagonal_form_2x2(mat, n),
    )


# ---------------------------------------------------------------------------
# 3. L-values at negative integers and the ratio test for a tail
# ---------------------------------------------------------------------------

_BERNOULLI: List[Fraction] = [Fraction(1)]


def bernoulli_number(n: int) -> Fraction:
    """B_n with B_1 = -1/2."""
    while len(_BERNOULLI) <= n:
        m = len(_BERNOULLI)
        _BERNOULLI.append(-sum((comb(m + 1, k) * _BERNOULLI[k] for k in range(m)), Fraction(0)) / (m + 1))
    return _BERNOULLI[n]


def bernoulli_polynomial(n: int, x: Fraction) -> Fraction:
    return sum((comb(n, k) * bernoulli_number(k) * x ** (n - k) for k in range(n + 1)), Fraction(0))


def l_value(table: Sequence[int], m: int) -> Fraction:
    """L(-m, chi) for m >= 0, chi given by its values on 0 .. f-1 (any modulus f of chi).

    L(1 - n, chi) = -B_{n,chi} / n  with  B_{n,chi} = f^(n-1) sum_{a=1}^{f} chi(a) B_n(a / f).
    """
    if m < 0:
        raise ValueError("m must be non-negative")
    f = len(table)
    n = m + 1
    total = sum((table[a % f] * bernoulli_polynomial(n, Fraction(a, f)) for a in range(1, f + 1)), Fraction(0))
    return -Fraction(f) ** (n - 1) * total / n


def _prime_factors(n: int) -> List[int]:
    out, p = [], 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    if n > 1:
        out.append(n)
    return out


def kronecker(d: int, n: int) -> int:
    """Kronecker symbol (d / n) for a fundamental discriminant d and n >= 1."""
    if n < 1:
        raise ValueError("n must be positive")
    value = 1
    for p in _prime_factors(n):
        if p == 2:
            factor = 0 if d % 2 == 0 else (1 if d % 8 in (1, 7) else -1)
        else:
            r = pow(d % p, (p - 1) // 2, p)
            factor = 0 if r == 0 else (1 if r == 1 else -1)
        value *= factor
        if value == 0:
            return 0
    return value


def is_fundamental_discriminant(d: int) -> bool:
    if d == 1:
        return True
    a = abs(d)

    def squarefree(x: int) -> bool:
        factors = _prime_factors(x)
        return len(factors) == len(set(factors))

    if d % 4 == 1:
        return squarefree(a)
    if d % 4 == 0:
        q = d // 4
        return q % 4 in (2, 3) and squarefree(abs(q))
    return False


def real_characters(modulus: int) -> Dict[str, Tuple[int, ...]]:
    """Every real Dirichlet character whose modulus divides `modulus`, primitive or not.

    Name "(d|.) mod N": the character n -> (d / n) for gcd(n, N) = 1 and 0
    otherwise, d a fundamental discriminant with |d| dividing N.  Two names
    with the same values as functions on the integers are kept once.
    """
    seen: Dict[Tuple[int, ...], str] = {}
    for big_n in [k for k in range(1, modulus + 1) if modulus % k == 0]:
        for d in range(-big_n, big_n + 1):
            if d == 0 or big_n % abs(d) or not is_fundamental_discriminant(d):
                continue
            table = tuple(0 if gcd(a, big_n) != 1 else kronecker(d, a) for a in range(1, big_n + 1))
            table = (table[-1],) + table[:-1]  # index a mod N, a = 0 .. N-1
            periodic = tuple(table[a % big_n] for a in range(modulus))
            if periodic not in seen:
                seen[periodic] = f"({d}|.) mod {big_n}"
    return {name: periodic for periodic, name in seen.items()}


def is_odd(table: Sequence[int]) -> bool:
    return table[-1 % len(table)] == -1


def shift_tail(c: Sequence[Fraction], delta: Fraction) -> List[Fraction]:
    """Coefficients c'_k of  (sum c_k (-t)^k) * exp(-delta t) = sum c'_k (-t)^k, to the order of the input."""
    out: List[Fraction] = []
    power: List[Fraction] = [Fraction(1)]
    for k in range(1, len(c)):
        power.append(power[-1] * delta / k)
    for k in range(len(c)):
        out.append(sum((Fraction(c[j]) * power[k - j] for j in range(k + 1)), Fraction(0)))
    return out


def tail_ratio(c: Sequence[Fraction]) -> Optional[Fraction]:
    """(0! c_0)(2! c_2) / (1! c_1)^2: independent of kappa and lambda in k! c_k = kappa lambda^k L_k."""
    if len(c) < 3:
        raise ValueError("three coefficients are required")
    if c[1] == 0:
        return None
    return Fraction(c[0]) * 2 * Fraction(c[2]) / Fraction(c[1]) ** 2


def l_ratio(table: Sequence[int]) -> Optional[Fraction]:
    """L(0, chi) L(-4, chi) / L(-2, chi)^2, or None when L(-2, chi) = 0 (every even character)."""
    middle = l_value(table, 2)
    if middle == 0:
        return None
    return l_value(table, 0) * l_value(table, 4) / middle**2


def characters_matching_tail(c: Sequence[Fraction], characters: Dict[str, Tuple[int, ...]]) -> List[str]:
    """Names of the characters whose ratio equals the ratio of the tail, exactly."""
    wanted = tail_ratio(c)
    if wanted is None:
        return []
    return sorted(name for name, table in characters.items() if l_ratio(table) == wanted)
