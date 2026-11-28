"""
Tests for RAMA Monitoring and Database Query Engines
====================================================
"""
import unittest
import sys
import os
import json
import tempfile

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from tools.monitor_rama import RAMAProgressMonitor
from query_db import show_stats, list_discoveries, export_json_dataset, format_dirac_state, format_partition_projection, parse_state_spectrum, classify_symmetry_class
from src.persistence.database import NamagiriDB


class TestMonitoringAndQuery(unittest.TestCase):
    def setUp(self):
        self.db = NamagiriDB()
        self.monitor = RAMAProgressMonitor()

    def test_monitor_parse_state(self):
        state = self.monitor.parse_state()
        self.assertIn("log", state)
        self.assertIn("db", state)
        self.assertIn("total", state["db"])
        self.assertGreater(state["db"]["total"], 0)
        self.assertGreater(state["db"]["verified"], 0)

    def test_sync_web_json(self):
        state = self.monitor.parse_state()
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = os.path.join(tmpdir, "dashboard_data.json")
            self.monitor.sync_web_json(state, output_path=out_path)
            self.assertTrue(os.path.exists(out_path))

            with open(out_path, "r") as f:
                data = json.load(f)

            self.assertIn("stats", data)
            self.assertIn("verified_theorems", data)
            self.assertGreaterEqual(data["stats"]["total"], 0)

    def test_database_stats_retrieval(self):
        stats = self.db.get_stats()
        self.assertIn("total", stats)
        self.assertIn("verified", stats)
        self.assertIn("failed", stats)

    def test_export_json_dataset(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            tmp_export = os.path.join(tmpdir, "test_namagiri_export.json")
            export_json_dataset(self.db, tmp_export)
            self.assertTrue(os.path.exists(tmp_export))

    def test_dirac_state_formatting(self):
        from tools.monitor_rama import format_vector_braket

        # Verify canonical cusp-0 sign convention c_eff(0) = -sum(r_d / d):
        # 1/eta(tau) = {1: -1} has c_eff(0) = +1.0; Deep Burn has c_eff(0) = -823/2310 < 0.
        _, k_part, c_part = parse_state_spectrum('{"1": -1}')
        self.assertAlmostEqual(k_part, -0.5, places=6)
        self.assertAlmostEqual(c_part, 1.0, places=6)
        self.assertIn("Ĉ = 1.0000", format_vector_braket({1: -1}))

        deep_burn_exps = {1: 24, 2: 23, 3: -14, 4: -24, 5: -24, 6: -24, 7: -24, 8: -24, 9: -24, 10: -24, 11: -24, 12: -24}
        _, k_db, c_db = parse_state_spectrum(json.dumps(deep_burn_exps))
        self.assertAlmostEqual(k_db, -91.5, places=6)
        self.assertAlmostEqual(c_db, -823.0 / 2310.0, places=6)
        self.assertIn("Ĉ = -0.3563", format_vector_braket(deep_burn_exps))

        exps = {1: 1, 5: -1, 6: 2}
        # -sum(r_d / d) = -(1 - 1/5 + 2/6) = -17/15 ≈ -1.1333
        dirac = format_dirac_state(exps, q_shift=2, k_weight=1.0)
        self.assertIn("r₁=1", dirac)
        self.assertIn("r₅=-1", dirac)
        self.assertIn("r₆=2", dirac)
        self.assertIn("Ŵ = 1", dirac)
        self.assertIn("Ĉ = -1.1333", dirac)

        proj = format_partition_projection(exps, q_shift=2)
        self.assertIn("⟨τ|Ω_r⟩", proj)
        self.assertIn("η(τ)", proj)
        self.assertIn("η(5τ)⁻¹", proj)

        # Classification
        self.assertIn("Classe I", classify_symmetry_class(0.5))
        self.assertIn("Classe II", classify_symmetry_class(0.0))
        self.assertIn("Classe III", classify_symmetry_class(8.0))
        self.assertIn("Classe III", classify_symmetry_class(-91.5))

    def test_f1_wald_kerr_standalone_script(self):
        from test_f1_wald_kerr import execute_f1_test
        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = os.path.join(tmpdir, "f1_wald_falsification_certificate.json")
            verdict = execute_f1_test(verbose=False, output_path=out_path)
            self.assertTrue(os.path.exists(out_path))
            self.assertEqual(verdict["epistemic_tier"], "X")
            self.assertEqual(verdict["central_charge_c_eff_exact"], "-823/2310")
            self.assertLess(verdict["central_charge_c_eff_float"], 0.0)
            self.assertEqual(verdict["c_eff_ratio_to_kerr_exact"], "-823/6930")
            self.assertLess(verdict["arnold_enstrophy_casimir"], 0.0)
            self.assertEqual(verdict["verdict"]["direct_kerr_identity"], "FALSIFIED")
            self.assertEqual(verdict["verdict"]["holographic_subcft"], "FALSIFIED")
            self.assertEqual(verdict["verdict"]["arnold_hydrodynamics"], "FALSIFIED")

    def test_failed_diagnostics(self):
        from query_db import show_failed_diagnostics
        show_failed_diagnostics(self.db)


if __name__ == "__main__":
    unittest.main()
