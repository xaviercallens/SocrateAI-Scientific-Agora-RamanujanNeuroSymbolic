"""Tests of the rama-check phase with a simulated Lean backend and simulated provers (no Lean, no GPU)."""
import json
import re

import pytest

from src.lean.rama_check import (
    STATUS_UNVERIFIED, STATUS_VERIFIED, Candidate, RamaCheck, assemble, extract_proof, forbidden_in,
    parse_axioms, record_in_namagiri,
)


class FakeBackend:
    """Compiles iff the (statement, proof) pair is listed in `good`; reports the given axioms."""

    def __init__(self, good, axioms=("propext", "Classical.choice", "Quot.sound")):
        self.good = good          # set of (statement, proof)
        self.axioms = axioms
        self.calls = []

    def compile(self, code):
        self.calls.append(code)
        m = re.search(r"\n\n(.*?) := by\n(.*?)\n(?:\n#print axioms (\S+)\n)?$", code, re.S)
        stmt = m.group(1)
        proof = "\n".join(ln[2:] for ln in m.group(2).splitlines())
        if (stmt, proof) not in self.good:
            return False, f"error: tactic '{proof}' failed"
        name = m.group(3)
        if name is None:
            return True, ""
        if not self.axioms:
            return True, f"'{name}' does not depend on any axioms"
        return True, f"'{name}' depends on axioms: [{', '.join(self.axioms)}]"


class FakeProver:
    def __init__(self, name, answers):
        self.name = name
        self.answers = list(answers)
        self.errors_seen = []

    def propose(self, cand, last_error):
        self.errors_seen.append(last_error)
        return self.answers.pop(0) if self.answers else ""


ST = "theorem t1 (a b : ℤ) : (a + b) ^ 2 = a ^ 2 + 2 * a * b + b ^ 2"
NEG = "theorem t1 (a b : ℤ) : (a + b) ^ 2 = a ^ 2 + b ^ 2"


def cand(**kw):
    base = dict(name="t1", statement=ST, negative_statement=NEG, example="theorem t0 : (1:ℤ) = 1 := by rfl")
    base.update(kw)
    return Candidate(**base)


def test_tactic_battery_accepts_and_stops_early():
    be = FakeBackend({(ST, "ring")})
    res = RamaCheck(be, model_cascade=[]).check(cand())
    assert res.status == STATUS_VERIFIED and res.stage == "tactics" and res.proof == "ring"
    assert [a.proof for a in res.attempts] == ["decide", "norm_num", "ring"]
    assert res.axioms == ["propext", "Classical.choice", "Quot.sound"]


def test_model_gets_lean_error_and_example_then_succeeds():
    be = FakeBackend({(ST, "nlinarith [sq_nonneg (a - b)]\nring")})
    p = FakeProver("jepa", ["linarith", "nlinarith [sq_nonneg (a - b)]\nring"])
    res = RamaCheck(be, tactics=(), model_cascade=[("jepa", [p])]).check(cand())
    assert res.status == STATUS_VERIFIED and res.prover == "jepa" and len(res.attempts) == 2
    assert p.errors_seen[0] == "" and "failed" in p.errors_seen[1]


def test_three_attempts_then_fallback_model():
    be = FakeBackend({(ST, "ring")})
    jepa = FakeProver("jepa", ["bad1", "bad2", "bad3", "ring"])
    goedel = FakeProver("goedel", ["ring"])
    res = RamaCheck(be, tactics=(), model_cascade=[("jepa", [jepa]), ("fallback", [goedel])]).check(cand())
    assert res.status == STATUS_VERIFIED and res.prover == "goedel"
    assert sum(a.prover == "jepa" for a in res.attempts) == 3


@pytest.mark.parametrize("proof", ["sorry", "exact sorry", "native_decide", "admit",
                                   "set_option maxHeartbeats 0 in ring", "theorem t1 : False := by trivial"])
def test_forbidden_tokens_rejected_before_compiling(proof):
    be = FakeBackend({(ST, proof)})
    res = RamaCheck(be, tactics=(proof,), model_cascade=[]).check(cand())
    assert res.status == STATUS_UNVERIFIED and be.calls == []
    assert res.attempts[0].reason.startswith("forbidden token")


def test_forbidden_token_in_comment_is_ignored():
    assert forbidden_in("ring -- not sorry") is None
    assert forbidden_in("/- sorry -/ ring") is None


def test_non_standard_axiom_rejected():
    be = FakeBackend({(ST, "ring")}, axioms=("propext", "sorryAx"))
    res = RamaCheck(be, tactics=("ring",), model_cascade=[]).check(cand())
    assert res.status == STATUS_UNVERIFIED and "non-standard axioms: sorryAx" in res.attempts[0].reason


def test_negative_control_that_also_compiles_rejects():
    be = FakeBackend({(ST, "simp"), (NEG, "simp")})
    res = RamaCheck(be, tactics=("simp",), model_cascade=[]).check(cand())
    assert res.status == STATUS_UNVERIFIED and "negative control compiles too" in res.attempts[0].reason


def test_no_negative_control_cannot_be_accepted():
    be = FakeBackend({(ST, "ring")})
    res = RamaCheck(be, tactics=("ring",), model_cascade=[]).check(cand(negative_statement=None))
    assert res.status == STATUS_UNVERIFIED and "no negative control" in res.attempts[0].reason


def test_statement_is_never_rewritten_by_the_prover():
    # a model that restates a WEAKER theorem: the restated header is dropped, only the body is used
    weaker = "```lean\ntheorem t1 : True := by\n  trivial\n```"
    body = extract_proof(weaker)
    assert body == "trivial"
    code = assemble(cand(), ST, body, print_axioms=True)
    assert ST + " := by\n  trivial" in code and "theorem t1 : True" not in code


def test_prover_error_is_recorded_not_fatal():
    class Boom:
        name = "jepa"
        def propose(self, c, e):
            raise ConnectionError("ollama down")
    be = FakeBackend(set())
    res = RamaCheck(be, tactics=(), model_cascade=[("jepa", [Boom()])]).check(cand())
    assert res.status == STATUS_UNVERIFIED and "prover error" in res.attempts[0].reason


def test_extract_proof_variants():
    assert extract_proof("Here:\n```lean4\n  norm_num\n  linarith\n```") == "norm_num\nlinarith"
    assert extract_proof("no fence, just: ring") == "no fence, just: ring"
    two = "```lean\nfirst\n```\ntext\n```lean\nsecond\n```"
    assert extract_proof(two) == "second"


def test_parse_axioms():
    assert parse_axioms("'x' depends on axioms: [propext,\n Quot.sound]", "x") == ["propext", "Quot.sound"]
    assert parse_axioms("'x' does not depend on any axioms", "x") == []
    assert parse_axioms("nothing", "x") is None


def test_record_in_namagiri_only_accepted(tmp_path):
    from src.persistence.database import NamagiriDB
    db = NamagiriDB(str(tmp_path / "n.db"))
    did = db.insert_discovery({"conjecture": "square of a sum", "lean_status": "UNRESOLVED"})
    be = FakeBackend({(ST, "ring")})
    c = cand(discovery_id=did)
    res = RamaCheck(be, tactics=("ring",), model_cascade=[]).check(c)
    assert record_in_namagiri(db, c, res) is True
    row = db.get_discovery_by_id(did)
    assert row["lean_status"] == "VERIFIED" and "rama-check: tier C" in row["lean_error"]
    # a failure never writes
    bad = RamaCheck(FakeBackend(set()), tactics=("ring",), model_cascade=[]).check(c)
    assert record_in_namagiri(db, c, bad) is False


def test_result_is_json_serialisable():
    res = RamaCheck(FakeBackend({(ST, "ring")}), tactics=("ring",), model_cascade=[]).check(cand())
    json.dumps(res.to_json())
