"""
tests/test_intuition_filters.py
===============================
Tests of the exact filters around the intuition mode: product class, symmetry
filter for a claimed S matrix, L-values at negative integers, ratio test.

Every positive test has a control that must fail next to it.
"""

import unittest
from fractions import Fraction

from src.evolution.intuition_filters import (
    NOT_READ,
    SEVERAL_PRODUCTS,
    SINGLE_PRODUCT,
    bernoulli_number,
    characters_matching_tail,
    invariant_diagonal_form_2x2,
    is_fundamental_discriminant,
    is_odd,
    is_scaled_involution,
    kronecker,
    l_ratio,
    l_value,
    preserves_diagonal_form,
    product_class,
    real_characters,
    renormalise,
    shift_tail,
    symmetry_filter_2x2,
    tail_ratio,
    target_order_key,
)

M_A2 = ((1, 2), (1, -1))


class TestProductClass(unittest.TestCase):
    def test_classes(self) -> None:
        self.assertEqual(product_class([]), NOT_READ)
        self.assertEqual(product_class(["zeta(s) zeta(s-3)", "zeta(s) zeta(s-3)"]), SINGLE_PRODUCT)
        self.assertEqual(product_class(["L(s,chi4) zeta(s-2)", "zeta(s) L(s-2,chi4)"]), SEVERAL_PRODUCTS)

    def test_order_puts_sums_first_and_wrong_fits_last(self) -> None:
        several = target_order_key(["x", "y"], True, True)
        single = target_order_key(["x"], True, True)
        unread = target_order_key([], True, True)
        self.assertLess(several, single)
        self.assertLess(single, unread)
        # Control: a sum of several products whose fit is not exact, or fails held out, is not promoted.
        self.assertGreater(target_order_key(["x", "y"], False, True), unread)
        self.assertGreater(target_order_key(["x", "y"], True, False), unread)


class TestSymmetryFilter(unittest.TestCase):
    def test_a2_matrix_is_an_involution_and_preserves_1_2(self) -> None:
        self.assertTrue(is_scaled_involution(M_A2, 3))
        self.assertTrue(preserves_diagonal_form(M_A2, 3, (1, 2)))
        self.assertEqual(invariant_diagonal_form_2x2(M_A2, 3), (Fraction(1), Fraction(2)))
        self.assertTrue(symmetry_filter_2x2(M_A2, 3, (1, 1), (1, 2)).passes)

    def test_controls_fail(self) -> None:
        self.assertFalse(is_scaled_involution(M_A2, 2))
        self.assertFalse(is_scaled_involution(((1, 3), (1, -1)), 3))
        self.assertFalse(preserves_diagonal_form(M_A2, 3, (1, 1)))
        self.assertFalse(preserves_diagonal_form(M_A2, 3, (1, 3)))

    def test_i08_normalisation_with_the_3_is_rejected(self) -> None:
        verdict = symmetry_filter_2x2(M_A2, 3, (1, 3), (1, 2))
        self.assertTrue(verdict.involution)  # S^2 = 1 alone does not see the error
        self.assertFalse(verdict.form_preserved)
        self.assertFalse(verdict.passes)
        self.assertEqual(verdict.preserved_form, (Fraction(1), Fraction(18)))  # |a|^2 + 18 |c/3|^2 = |a|^2 + 2 |c|^2

    def test_renormalise(self) -> None:
        self.assertEqual(renormalise(M_A2, (1, 3)), [[Fraction(1), Fraction(6)], [Fraction(1, 3), Fraction(-1)]])
        with self.assertRaises(ValueError):
            renormalise(M_A2, (1, 0))

    def test_no_positive_form(self) -> None:
        self.assertIsNone(invariant_diagonal_form_2x2(((1, 1), (1, 1)), 2))
        self.assertIsNone(invariant_diagonal_form_2x2(((1, 2), (0, 1)), 1))


class TestLValues(unittest.TestCase):
    def setUp(self) -> None:
        self.chars = real_characters(120)

    def test_bernoulli(self) -> None:
        self.assertEqual([bernoulli_number(n) for n in (0, 1, 2, 4, 12)],
                         [1, Fraction(-1, 2), Fraction(1, 6), Fraction(-1, 30), Fraction(-691, 2730)])

    def test_kronecker_and_discriminants(self) -> None:
        self.assertEqual([kronecker(-4, n) for n in range(1, 9)], [1, 0, -1, 0, 1, 0, -1, 0])
        self.assertEqual([kronecker(-8, n) for n in range(1, 9)], [1, 0, 1, 0, -1, 0, -1, 0])
        self.assertEqual([kronecker(5, n) for n in range(1, 6)], [1, -1, -1, 1, 0])
        fundamental = [d for d in range(-24, 25) if d and is_fundamental_discriminant(d)]
        self.assertEqual(fundamental, [-24, -23, -20, -19, -15, -11, -8, -7, -4, -3, 1, 5, 8, 12, 13, 17, 21, 24])

    def test_known_values(self) -> None:
        zeta, chi3, chi4, chi8 = (self.chars[k] for k in ("(1|.) mod 1", "(-3|.) mod 3", "(-4|.) mod 4", "(-8|.) mod 8"))
        self.assertEqual([l_value(zeta, m) for m in (0, 1, 3, 11)],
                         [Fraction(-1, 2), Fraction(-1, 12), Fraction(1, 120), Fraction(691, 32760)])
        self.assertEqual([l_value(chi4, m) for m in (0, 2, 4, 6)], [Fraction(1, 2), Fraction(-1, 2), Fraction(5, 2), Fraction(-61, 2)])
        self.assertEqual([l_value(chi3, m) for m in (0, 2)], [Fraction(1, 3), Fraction(-2, 9)])
        self.assertEqual([l_value(chi8, m) for m in (0, 2, 4)], [1, -3, 57])
        # Control: the values depend on the character.
        self.assertNotEqual(l_value(chi3, 2), l_value(chi4, 2))

    def test_value_does_not_depend_on_the_modulus_used(self) -> None:
        chi4 = (0, 1, 0, -1)
        self.assertEqual(l_value(chi4 * 3, 4), l_value(chi4, 4))

    def test_imprimitive_character_has_the_euler_factor(self) -> None:
        primitive, induced = self.chars["(-3|.) mod 3"], self.chars["(-3|.) mod 6"]
        # L(s, induced) = (1 - chi(2) 2^(-s)) L(s, primitive), chi(2) = -1, at s = -2: factor 1 + 4.
        self.assertEqual(l_value(induced, 2), 5 * l_value(primitive, 2))

    def test_parity(self) -> None:
        self.assertTrue(is_odd(self.chars["(-8|.) mod 8"]))
        self.assertFalse(is_odd(self.chars["(8|.) mod 8"]))
        self.assertIsNone(l_ratio(self.chars["(8|.) mod 8"]))
        self.assertEqual(len(self.chars), 45)


class TestRatio(unittest.TestCase):
    def setUp(self) -> None:
        self.chars = real_characters(120)

    def test_planted_tail_is_recovered(self) -> None:
        table = self.chars["(-15|.) mod 15"]
        lam, kappa = Fraction(-2, 9), Fraction(7, 5)
        tail = [kappa * lam**k * l_value(table, 2 * k) / f for k, f in enumerate((1, 1, 2))]
        self.assertEqual(characters_matching_tail(tail, self.chars), ["(-15|.) mod 15"])
        # Control: one coefficient changed.
        tail[2] += Fraction(1, 1000)
        self.assertEqual(characters_matching_tail(tail, self.chars), [])

    def test_tail_of_p021_02(self) -> None:
        tail = [Fraction(1), Fraction(3), Fraction(57, 2)]
        self.assertEqual(tail_ratio(tail), Fraction(19, 3))
        self.assertEqual(characters_matching_tail(tail, self.chars), ["(-8|.) mod 8"])
        # Controls: the factor exp(-+ 11t/60), and the characters of modulus 7.
        for delta in (Fraction(11, 60), Fraction(-11, 60)):
            self.assertEqual(characters_matching_tail(shift_tail(tail, delta), self.chars), [])
        self.assertEqual(characters_matching_tail(tail, real_characters(7)), [])

    def test_shift_tail(self) -> None:
        # (1 - t) * exp(-t) = 1 - 2t + (3/2) t^2 - ...; coefficients of (-t)^k: 1, 2, 3/2.
        self.assertEqual(shift_tail([Fraction(1), Fraction(1), Fraction(0)], Fraction(1)), [1, 2, Fraction(3, 2)])
        self.assertEqual(shift_tail([Fraction(1), Fraction(3)], Fraction(0)), [1, 3])

    def test_degenerate_tail(self) -> None:
        self.assertIsNone(tail_ratio([Fraction(1), Fraction(0), Fraction(2)]))
        self.assertEqual(characters_matching_tail([Fraction(1), Fraction(0), Fraction(2)], self.chars), [])
        with self.assertRaises(ValueError):
            tail_ratio([Fraction(1), Fraction(1)])


if __name__ == "__main__":
    unittest.main()
