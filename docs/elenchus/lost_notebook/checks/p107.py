"""Exact checks for lost-notebook manuscript page 107 (image lost_nb_p-143.jpg).

Run through tools/lost_notebook/validate_ledger.py. This page holds no formal power series identity in q
(prose, Euler products with Gamma-function values, numerical constants, asymptotic formulas): there is no
exact qcheck here. The numerical verifications made with mpmath are described in ledger/p107.json.
"""
from qcheck import PS, q, qpoch, agree  # noqa: F401

CHECKS = {}
