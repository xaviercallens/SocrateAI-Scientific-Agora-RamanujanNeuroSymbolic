"""
tests/test_physics_intuition.py
===============================
Tests of the physics intuition mode: exact lattice counts, exact rational fits
with held-out coefficients, the Epstein reading, the seeded genetic search with
its exhaustive control, the cards, and the corrections made to the older
engine (seed, exact check, sign of the central charge, domain mapper).

Every positive test has a control that must fail next to it.
"""

import math
import unittest
from fractions import Fraction

import numpy as np

from src.evolution.genetic_rama import GeneticRAMAEngine
from src.evolution.intuition import IntuitionCard, SupportSearch, exhaustive_minimal_support
from src.math_engine.exact_qseries import CLASSICAL_CATALOG, compute_eta_invariants, eta_quotient_coeffs
from src.physics.domain_mapper import DomainMapper
from src.physics.holoalg import CentralChargeOperator, HoloAlgMasterEngine, RamanujanState
from src.physics.lattice_theta import (
    ConstantAtom,
    DivisorSumAtom,
    SeriesAtom,
    cubic_lattice_theta,
    dilate,
    eisenstein_dictionary,
    first_disagreement,
    read_epstein,
    root_moduli_squared,
    solve_prefix,
    triangular_hole_theta,
    triangular_theta,
    zero_abscissa,
)
from rama_framework import EtaQuotientState

N = 120
N_FIT = 40


class TestLatticeCounts(unittest.TestCase):
    def test_cubic_prefixes(self):
        self.assertEqual(cubic_lattice_theta(2, 12), [1, 4, 4, 0, 4, 8, 0, 0, 4, 4, 8, 0])
        self.assertEqual(cubic_lattice_theta(8, 3), [1, 16, 112])
        self.assertEqual(cubic_lattice_theta(8, 5, alternating=True), [1, -16, 112, -448, 1136])

    def test_triangular_prefixes(self):
        self.assertEqual(triangular_theta(10), [1, 6, 0, 6, 6, 0, 0, 12, 0, 6])
        self.assertEqual(triangular_theta(10, "z3"), [1, -3, 0, 6, -3, 0, 0, -6, 0, 6])
        self.assertEqual(triangular_hole_theta(8), [3, 3, 6, 0, 6, 3, 6, 0])

    def test_counts_agree_with_products(self):
        # Two independent routes: lattice points counted one by one, and infinite products.
        self.assertEqual(cubic_lattice_theta(8, N, alternating=True), eta_quotient_coeffs({1: 16, 2: -8}, N))
        self.assertEqual(triangular_theta(N, "z3"), eta_quotient_coeffs({1: 3, 3: -1}, N))
        self.assertEqual(triangular_hole_theta(N), [3 * c for c in eta_quotient_coeffs({3: 3, 1: -1}, N)])

    def test_control_wrong_product_differs(self):
        self.assertNotEqual(triangular_theta(N, "z3"), eta_quotient_coeffs({1: 3, 2: -1}, N))

    def test_unknown_charge_rejected(self):
        with self.assertRaises(ValueError):
            triangular_theta(10, "z2")


class TestExactFit(unittest.TestCase):
    def setUp(self):
        self.atoms = eisenstein_dictionary(8, 1, (1, 2, 4))
        self.columns = [a.coeffs(N) for a in self.atoms]
        self.target = cubic_lattice_theta(8, N, alternating=True)

    def test_lost_notebook_p117_01(self):
        # 15 theta_4^8 = -Q(x) + 16 Q(x^2), i.e. theta_4^8 = 1 - 16 sigma_3(n) + 256 sigma_3(n/2).
        fit = solve_prefix(self.columns, self.target, N_FIT)
        self.assertTrue(fit.exact_on_fit)
        self.assertTrue(fit.unique)
        self.assertEqual(fit.coefficients, (Fraction(1), Fraction(-16), Fraction(256), Fraction(0)))
        self.assertIsNone(first_disagreement(self.columns, self.target, fit.coefficients, N_FIT, N))

    def test_control_one_coefficient_changed(self):
        mutated = list(self.target)
        mutated[7] += 1
        fit = solve_prefix(self.columns, mutated, N_FIT)
        self.assertFalse(fit.exact_on_fit)
        self.assertEqual(fit.matched_prefix, 7)

    def test_control_held_out_coefficient_changed(self):
        # A change outside the fit window is invisible to the fit and must be caught by the held-out check.
        mutated = list(self.target)
        mutated[90] += 1
        fit = solve_prefix(self.columns, mutated, N_FIT)
        self.assertTrue(fit.exact_on_fit)
        self.assertEqual(first_disagreement(self.columns, mutated, fit.coefficients, N_FIT, N), 90)

    def test_control_wrong_character(self):
        atoms = eisenstein_dictionary(2, 4, (1, 2, 4))
        fit = solve_prefix([a.coeffs(N) for a in atoms], triangular_theta(N), N_FIT)
        self.assertFalse(fit.exact_on_fit)

    def test_window_larger_than_data_rejected(self):
        with self.assertRaises(ValueError):
            solve_prefix(self.columns, self.target, N + 1)

    def test_dependent_columns_are_not_called_unique(self):
        doubled = self.columns + [self.columns[1]]
        fit = solve_prefix(doubled, self.target, N_FIT)
        self.assertTrue(fit.exact_on_fit)
        self.assertFalse(fit.unique)


class TestEpsteinReading(unittest.TestCase):
    def _reading(self, rank, conductor, dilations, target):
        atoms = eisenstein_dictionary(rank, conductor, dilations)
        fit = solve_prefix([a.coeffs(N) for a in atoms], target, N_FIT)
        self.assertTrue(fit.exact_on_fit)
        return read_epstein(atoms, fit.coefficients, rank)

    def test_charged_cubic_lattices_on_the_critical_line(self):
        for rank, conductor in ((2, 4), (4, 1), (8, 1)):
            reading = self._reading(rank, conductor, (1, 2, 4), cubic_lattice_theta(rank, N, alternating=True))
            self.assertTrue(reading.factorised)
            self.assertEqual(max(reading.zero_lines), Fraction(rank, 2))
            self.assertIn("exactly 0", reading.reading)

    def test_uncharged_z8_left_of_the_critical_line(self):
        reading = self._reading(8, 1, (1, 2, 4), cubic_lattice_theta(8, N))
        self.assertEqual(reading.zero_lines, (Fraction(2),))
        self.assertIn("at most 0", reading.reading)

    def test_three_charges_on_the_triangular_lattice(self):
        reading = self._reading(2, 3, (1, 3, 9), triangular_theta(N, "z3"))
        self.assertEqual(reading.elementary_factor, "(-3) + (9)*3^(-s)")
        self.assertEqual(reading.zero_lines, (Fraction(1),))

    def test_charged_z6_is_not_one_product(self):
        reading = self._reading(6, 4, (1, 2, 4), cubic_lattice_theta(6, N, alternating=True))
        self.assertFalse(reading.factorised)
        self.assertEqual(len(reading.l_products), 2)

    def test_series_atoms_are_not_read(self):
        a = triangular_theta(N)
        atoms = [SeriesAtom("a(q^3)", tuple(dilate(a, 3, 0, N))), SeriesAtom("q*hole(q^3)", tuple(dilate(triangular_hole_theta(N), 3, 1, N)))]
        fit = solve_prefix([x.coeffs(N) for x in atoms], a, N_FIT)
        self.assertEqual(fit.coefficients, (Fraction(1), Fraction(2)))
        self.assertIn("not read", read_epstein(atoms, fit.coefficients, 2).reading)

    def test_weight_above_half_rank_is_not_read(self):
        atoms = [ConstantAtom(), DivisorSumAtom(3, "1", "1", 1)]
        self.assertIn("not read", read_epstein(atoms, (Fraction(1), Fraction(240)), 2).reading)

    def test_exact_root_helpers(self):
        self.assertEqual(root_moduli_squared([Fraction(-16), Fraction(256)]), [Fraction(1, 256)])
        self.assertEqual(zero_abscissa(2, Fraction(1, 256)), Fraction(4))
        self.assertIsNone(zero_abscissa(2, Fraction(1, 3)))
        self.assertIsNone(root_moduli_squared([Fraction(1), Fraction(3), Fraction(1)]))


class TestSupportSearch(unittest.TestCase):
    def setUp(self):
        a = triangular_theta(N)
        self.atoms = [
            ConstantAtom(),
            DivisorSumAtom(0, "1", "chi3", 1),
            DivisorSumAtom(0, "1", "chi3", 3),
            DivisorSumAtom(0, "1", "chi3", 9),
            SeriesAtom("a(q)", tuple(a)),
            SeriesAtom("a(q^3)", tuple(dilate(a, 3, 0, N))),
            SeriesAtom("q*hole(q^3)", tuple(dilate(triangular_hole_theta(N), 3, 1, N))),
        ]
        self.columns = [x.coeffs(N) for x in self.atoms]
        self.costs = [x.cost for x in self.atoms]
        self.target = triangular_theta(N, "z3")

    def test_genetic_search_reaches_the_exhaustive_optimum(self):
        _, control_score = exhaustive_minimal_support(self.columns, self.costs, self.target, N_FIT)
        self.assertEqual(control_score[0], 0)
        for seed in range(5):
            result = SupportSearch(self.columns, self.costs, self.target, N_FIT, seed=seed).run()
            self.assertEqual(result.score, control_score, f"seed {seed}")

    def test_same_seed_same_run(self):
        one = SupportSearch(self.columns, self.costs, self.target, N_FIT, seed=11).run()
        two = SupportSearch(self.columns, self.costs, self.target, N_FIT, seed=11).run()
        self.assertEqual((one.mask, one.score, one.history), (two.mask, two.score, two.history))

    def test_control_mutated_target_has_no_exact_support(self):
        mutated = list(self.target)
        mutated[5] += 1
        _, control_score = exhaustive_minimal_support(self.columns, self.costs, mutated, N_FIT)
        result = SupportSearch(self.columns, self.costs, mutated, N_FIT, seed=3).run()
        self.assertGreater(control_score[0], 0)
        self.assertFalse(result.exact)

    def test_empty_dictionary_rejected(self):
        with self.assertRaises(ValueError):
            SupportSearch([], [], self.target, N_FIT, seed=0)


class TestIntuitionCard(unittest.TestCase):
    FIELDS = dict(
        card_id="I01", title="t", domain="d", source="s", statement="st", evidence="e",
        test_later="later", must_fail_control="control", kill="k",
    )

    def test_card_renders_with_its_only_status(self):
        text = IntuitionCard(**self.FIELDS).to_markdown()
        self.assertIn("INTUITION_OPEN", text)
        self.assertIn("Control that must fail", text)

    def test_card_without_control_rejected(self):
        with self.assertRaises(ValueError):
            IntuitionCard(**{**self.FIELDS, "must_fail_control": "  "})

    def test_card_cannot_claim_a_result(self):
        for status in ("VERIFIED", "PROVED", "keep"):
            with self.assertRaises(ValueError):
                IntuitionCard(**{**self.FIELDS, "status": status})

    def test_card_id_format(self):
        with self.assertRaises(ValueError):
            IntuitionCard(**{**self.FIELDS, "card_id": "H77"})


class TestOlderEngineCorrections(unittest.TestCase):
    def setUp(self):
        self.partitions = np.array(CLASSICAL_CATALOG["partition_p"]["coeffs"][:20], dtype=np.float64)

    def test_seeded_runs_are_identical(self):
        runs = []
        for _ in range(2):
            engine = GeneticRAMAEngine(self.partitions, pop_size=12, max_generations=4, seed=5)
            state, history = engine.run()
            runs.append((state.q_shift_24, sorted(state.exponents.items()), history, engine.last_exact_prefix))
        self.assertEqual(runs[0], runs[1])

    def test_exact_prefix_counts_coefficients(self):
        engine = GeneticRAMAEngine(self.partitions, pop_size=12, max_generations=1, seed=0)
        self.assertEqual(engine.fitness.exact_matched_prefix(EtaQuotientState(0, {1: -1})), 20)
        self.assertEqual(engine.fitness.exact_matched_prefix(EtaQuotientState(0, {1: -2})), 1)
        self.assertEqual(engine.fitness.exact_matched_prefix(EtaQuotientState(0, {2: -1})), 1)

    def test_central_charge_sign(self):
        operator = CentralChargeOperator()
        for exponents in ({1: -1}, {1: -24}, {1: 24}, {1: 2, 2: -1}):
            exact = Fraction(compute_eta_invariants(exponents)["c_eff_cusp0"])
            self.assertAlmostEqual(operator.act(RamanujanState(exponents=exponents)), float(exact), places=12)
        self.assertEqual(operator.act(RamanujanState(exponents={1: -1})), 1.0)

    def test_entropy_follows_the_corrected_sign(self):
        # ln p(n) ~ 2 pi sqrt(n/6) for partitions (1/eta); no exponential growth for eta^24.
        engine = HoloAlgMasterEngine(n_level=1.0)
        grows = engine.analyze_state({1: -1})
        flat = engine.analyze_state({1: 24})
        self.assertAlmostEqual(grows["category_G"].bps_entropy, 2.0 * math.pi / math.sqrt(6.0), places=12)
        self.assertEqual(flat["category_G"].bps_entropy, 0.0)
        self.assertTrue(grows["operators"]["is_unitary"])
        self.assertFalse(flat["operators"]["is_unitary"])

    def test_domain_mapper_does_not_crash_and_says_what_it_is(self):
        out = DomainMapper().map_domain("kerr", -91.5, -1.0, {1: 1})
        self.assertEqual(out["epistemic_status"], "keyword label, no derivation")
        self.assertIn("undefined", out["physics_detail"])


if __name__ == "__main__":
    unittest.main()
