"""
Project NAMAGIRI — Fitness Gate & Energy Evaluator (WS-7)
Calculates raw RAMA energy and applies Lean 4 verification as an absolute fitness gate.
"""
import logging
import os
import sys
import uuid
from typing import Tuple

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from rama_framework import EnergyWeights, EtaQuotientState, TrackAInverseEngineering
from src.lean.code_generator import LeanCodeGenerator
from src.lean.verifier import LeanVerifier
from src.math_engine.exact_qseries import eta_quotient_coeffs


class FitnessEvaluator:
    def __init__(self, target_coeffs, weights: EnergyWeights = None):
        self.track_a = TrackAInverseEngineering(target_coeffs, d_max=12)
        # Shifted weights: low alpha to tolerate complexity, high beta to punish fit errors
        self.weights = weights or EnergyWeights(alpha=0.05, beta=10.0, gamma=0.1)

        self.lean_gen = LeanCodeGenerator()
        self.lean_ver = LeanVerifier()

    def evaluate_energy(self, state: EtaQuotientState) -> Tuple[float, float, float, float]:
        """Returns total energy, C, I, D."""
        C, I, D = self.track_a.compute_metrics(state)
        energy = self.weights.alpha * C + self.weights.beta * I + self.weights.gamma * D
        return energy, C, I, D

    def exact_matched_prefix(self, state: EtaQuotientState) -> int:
        """Number of leading target coefficients that the state reproduces exactly.

        Integers only, no tolerance: the energy above is a float and a small energy is not an identity.
        The q-shift of the state plays no part, as in the energy.
        """
        target = [int(round(float(x))) for x in self.track_a.target_coeffs]
        exponents = {int(d): int(r) for d, r in state.exponents.items() if r != 0}
        series = eta_quotient_coeffs(exponents, len(target))
        for i, (a, b) in enumerate(zip(series, target)):
            if a != b:
                return i
        return len(target)

    def lean_fitness_gate(self, state: EtaQuotientState) -> bool:
        """
        The absolute Lean 4 fitness gate.
        If the state's arithmetic coefficients can't be structurally verified, it dies.
        """
        # We only pass low-energy candidates to the Lean compiler to save time
        _, _, I, _ = self.evaluate_energy(state)

        # If the fit is terrible, don't even bother waking up Lean
        if I > 0.5:
            return False

        conjecture_id = f"gen_cand_{uuid.uuid4().hex[:8]}"
        lean_code = self.lean_gen.generate_verification_file(
            conjecture_id,
            {
                "exponents": state.exponents,
                "q_shift": state.q_shift_24,
                "shadow": "Evolutionary Candidate",
                "domain": "RAMA Track A",
            },
        )

        # We don't retry here - evolutionary pressure requires strict survival
        success, _, _ = self.lean_ver.verify(
            lean_code, filename=f"evo_gate_{conjecture_id}.lean", retries=1, cleanup=True
        )

        if success:
            logging.info("    [FITNESS GATE PASSED] Candidate %s verified mathematically.", conjecture_id)
        else:
            logging.debug("    [FITNESS GATE FAILED] Candidate %s killed.", conjecture_id)

        return success
