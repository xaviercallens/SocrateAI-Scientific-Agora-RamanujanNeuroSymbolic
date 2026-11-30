"""Exact checks for lost-notebook manuscript page 066 (image lost_nb_p-102.jpg).

Run through tools/lost_notebook/validate_ledger.py (qcheck on sys.path, precision 60).
This page is scratch work: no entry is a formal power series identity with two written sides
whose general term is determined by the ink, so there is no exact check. Every entry of
ledger/p066.json is NOT_CHECKED with its reason; see pages/p066.md.
"""
from qcheck import PS, q, qpoch, agree

CHECKS = {}
