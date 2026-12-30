"""
Project NAMAGIRI: rama-check, a fast Lean 4 verification phase for candidates.

Asked for by the owner on 2026-12-29: after a candidate statement is produced, try to prove it in Lean quickly and
mark it "verified in Lean" (tier C) only when every acceptance check holds. Otherwise it stays unverified. Nothing
here relaxes a failure.

The cascade, for one candidate:
  0. The exact Lean statement is fixed by the caller (`Candidate.statement`, rule R3). This module never rewrites it.
     It only supplies the text after `:= by`.
  1. A battery of automatic tactics (decide, norm_num, ring, omega, simp, nlinarith, positivity,
     linear_combination). CPU, a few seconds each with a warm Lean server.
  2. If they all fail: jepa-leanlm (v4 once promoted, else v3), at most 3 attempts. Each attempt gets the last Lean
     error and an already proved neighbour lemma as an example.
  3. If that fails too: the fallback models (Goedel-Prover-V2 8B, then Pythagoras 4B), same protocol.
  4. A proof is accepted only if ALL of the following hold:
     - the assembled file compiles;
     - the statement is unchanged: the file is built here from the fixed statement, and the proof text may not
       declare anything;
     - no forbidden token appears (sorry, admit, native_decide, axiom, ...);
     - `#print axioms` lists only propext, Classical.choice, Quot.sound;
     - the negative control (the same proof on `Candidate.negative_statement`, a statement that must be false or
       unprovable that way) FAILS to compile. Without a negative control the candidate cannot be accepted.
  5. Status: VERIFIED_LEAN_C ("verified in Lean", tier C) or UNVERIFIED, with the full log.

Backends:
  - `LakeBackend`: runs `lake env lean` in a Lean project (cold: minutes with Mathlib).
  - `ServerBackend`: POSTs the file to a Lean server that keeps Mathlib loaded (warm: 10-15 s). The server is NOT
    part of this repository; it must run on the machine that has the GPU and Mathlib (node1). URL in
    RAMA_CHECK_LEAN_SERVER. Protocol: POST {"code": str} -> {"ok": bool, "output": str}.
Provers:
  - `TacticBattery`: no model.
  - `OllamaProver`: Ollama /api/generate at RAMA_CHECK_OLLAMA_URL (default http://127.0.0.1:11434), temperature 0.
    Model names come from RAMA_CHECK_JEPA_MODEL, RAMA_CHECK_GOEDEL_MODEL and RAMA_CHECK_PYTHAGORAS_MODEL, with the
    defaults below.

Written 2026-12-29 by an AI agent; tested here with simulated backends and provers only (tests/test_rama_check.py).
The real models and the warm server have not been exercised from this code.
"""
from __future__ import annotations

import json
import logging
import os
import re
import sys
import time
import urllib.request
from dataclasses import dataclass, field
from typing import Callable, Dict, Iterable, List, Optional, Protocol, Sequence, Tuple

STANDARD_AXIOMS = frozenset({"propext", "Classical.choice", "Quot.sound"})
DEFAULT_TACTICS: Tuple[str, ...] = (
    "decide", "decide +kernel", "norm_num", "ring", "omega", "simp", "nlinarith", "positivity", "linear_combination",
)
# Tokens a proof body may not contain. Word-boundary match, comments stripped first.
FORBIDDEN = (
    "sorry", "admit", "native_decide", "axiom", "opaque", "implemented_by", "extern", "unsafe",
    "set_option", "macro", "elab", "syntax", "theorem", "lemma", "def", "instance", "example",
    "#exit", "attribute", "local", "open private", "Lean.Elab", "decreasing_by", "termination_by",
)
STATUS_VERIFIED = "VERIFIED_LEAN_C"
STATUS_UNVERIFIED = "UNVERIFIED"


# ---------------------------------------------------------------------------------------------------------------
# Data
# ---------------------------------------------------------------------------------------------------------------
@dataclass
class Candidate:
    """A statement to check. `statement` is the full declaration head WITHOUT `:=`, e.g.
    `theorem foo (n : ℕ) (h : 0 < n) : 0 < n ^ 2`. `negative_statement` uses the same name pattern and must not be
    provable by the accepted proof (a mutant of the statement)."""
    name: str
    statement: str
    imports: str = "import Mathlib"
    negative_statement: Optional[str] = None
    example: str = ""          # an already proved neighbour lemma (full text), shown to the models
    discovery_id: Optional[str] = None


@dataclass
class Attempt:
    stage: str
    prover: str
    proof: str
    ok: bool
    reason: str
    seconds: float


@dataclass
class RamaCheckResult:
    name: str
    status: str
    stage: Optional[str] = None
    prover: Optional[str] = None
    proof: Optional[str] = None
    axioms: List[str] = field(default_factory=list)
    attempts: List[Attempt] = field(default_factory=list)
    reason: str = ""

    def to_json(self) -> Dict:
        d = self.__dict__.copy()
        d["attempts"] = [a.__dict__ for a in self.attempts]
        return d


# ---------------------------------------------------------------------------------------------------------------
# Backends and provers
# ---------------------------------------------------------------------------------------------------------------
class LeanBackend(Protocol):
    def compile(self, code: str) -> Tuple[bool, str]:
        """Return (compiled_without_error, combined_output)."""


class LakeBackend:
    """Cold backend: `lake env lean` through the existing LeanVerifier."""

    def __init__(self, lean_project_dir: str = "dualscale/lean"):
        from .verifier import LeanVerifier
        self._v = LeanVerifier(lean_project_dir)

    def compile(self, code: str) -> Tuple[bool, str]:
        ok, _, err = self._v.verify(code, filename="RamaCheck.lean", retries=1)
        return ok, err


class ServerBackend:
    """Warm backend: a Lean server that keeps Mathlib loaded (runs on node1, not in this repository)."""

    def __init__(self, url: Optional[str] = None, timeout: float = 120.0):
        self.url = url or os.environ.get("RAMA_CHECK_LEAN_SERVER", "http://127.0.0.1:8095/check")
        self.timeout = timeout

    def compile(self, code: str) -> Tuple[bool, str]:
        req = urllib.request.Request(self.url, data=json.dumps({"code": code}).encode(),
                                     headers={"Content-Type": "application/json"})
        # A slow or dead server is a failed compile for this one attempt, never a crash of the whole pass
        # (reported from node1 on 2026-12-30: one 120 s timeout stopped the run).
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                d = json.loads(r.read().decode())
        except Exception as exc:  # socket.timeout, URLError, bad JSON
            return False, f"lean server error: {type(exc).__name__}: {exc}"
        return bool(d.get("ok")), str(d.get("output", ""))


class Prover(Protocol):
    name: str

    def propose(self, cand: Candidate, last_error: str) -> str:
        """Return a proof body (the text after `:= by`)."""


class OllamaProver:
    def __init__(self, model: str, url: Optional[str] = None, timeout: float = 120.0, num_ctx: int = 8192,
                 raw: bool = False):
        self.name = model
        self.model = model
        self.url = (url or os.environ.get("RAMA_CHECK_OLLAMA_URL", "http://127.0.0.1:11434")).rstrip("/")
        self.timeout = timeout
        self.num_ctx = num_ctx
        self.raw = raw

    def prompt(self, cand: Candidate, last_error: str) -> str:
        parts = ["Complete the Lean 4 (Mathlib) proof. Answer with the tactic proof only, in a ```lean block, "
                 "without restating the theorem. Lean 4 syntax only (no `begin ... end`)."]
        if cand.example:
            parts.append("An already proved lemma from the same file:\n```lean\n" + cand.example.strip() + "\n```")
        parts.append("Statement:\n```lean\n" + cand.imports + "\n\n" + cand.statement + " := by\n```")
        if last_error:
            parts.append("Your previous attempt failed with this Lean error:\n```\n" + last_error[-2000:] + "\n```")
        return "\n\n".join(parts)

    def propose(self, cand: Candidate, last_error: str) -> str:
        body = {"model": self.model, "prompt": self.prompt(cand, last_error), "stream": False, "raw": self.raw,
                "keep_alive": 0, "options": {"temperature": 0, "num_ctx": self.num_ctx, "num_predict": 4096}}
        req = urllib.request.Request(self.url + "/api/generate", data=json.dumps(body).encode(),
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=self.timeout) as r:
            d = json.loads(r.read().decode())
        # Some models answer only in the "thinking" field (seen with Goedel-Prover-V2 on 2026-12-29).
        return extract_proof(d.get("response") or d.get("thinking") or "")


def default_model_cascade() -> List[Tuple[str, List[Prover]]]:
    jepa = os.environ.get("RAMA_CHECK_JEPA_MODEL", "callensxavier/jepa-leanlm:v3")
    goedel = os.environ.get("RAMA_CHECK_GOEDEL_MODEL", "hf.co/mradermacher/Goedel-Prover-V2-8B-GGUF:Q6_K")
    pyth = os.environ.get("RAMA_CHECK_PYTHAGORAS_MODEL", "pythagoras-prover:4b-q8_0")
    return [("jepa", [OllamaProver(jepa)]),
            ("fallback", [OllamaProver(goedel), OllamaProver(pyth)])]


# ---------------------------------------------------------------------------------------------------------------
# Text helpers
# ---------------------------------------------------------------------------------------------------------------
_FENCE = re.compile(r"```(?:lean4?|Lean)?\s*\n(.*?)```", re.S)


def extract_proof(text: str) -> str:
    """Take the last fenced block (or the whole text), drop a restated header up to `:= by`, dedent."""
    blocks = _FENCE.findall(text or "")
    body = blocks[-1] if blocks else (text or "")
    m = re.search(r":=\s*by\b(.*)", body, re.S)
    if m and re.search(r"^\s*(theorem|lemma)\b", body, re.M):
        body = m.group(1)
    lines = [ln.rstrip() for ln in body.strip("\n").splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    indent = min((len(ln) - len(ln.lstrip()) for ln in lines if ln.strip()), default=0)
    return "\n".join(ln[indent:] for ln in lines).strip()


def strip_comments(s: str) -> str:
    s = re.sub(r"/-.*?-/", " ", s, flags=re.S)
    return re.sub(r"--[^\n]*", " ", s)


def forbidden_in(proof: str) -> Optional[str]:
    t = strip_comments(proof)
    for tok in FORBIDDEN:
        if re.search(r"(?<![\w.])" + re.escape(tok) + r"(?![\w])", t):
            return tok
    return None


def assemble(cand: Candidate, statement: str, proof: str, print_axioms: bool) -> str:
    body = "\n".join("  " + ln for ln in proof.splitlines())
    code = f"{cand.imports}\n\n{statement} := by\n{body}\n"
    if print_axioms:
        code += f"\n#print axioms {cand.name}\n"
    return code


def parse_axioms(output: str, name: str) -> Optional[List[str]]:
    """Axioms from the `#print axioms` message; [] if it says none; None if the message is absent."""
    if re.search(rf"'{re.escape(name)}' does not depend on any axioms", output):
        return []
    m = re.search(rf"'{re.escape(name)}' depends on axioms:\s*\[([^\]]*)\]", output, re.S)
    if not m:
        return None
    return [a.strip() for a in m.group(1).replace("\n", " ").split(",") if a.strip()]


# ---------------------------------------------------------------------------------------------------------------
# The check
# ---------------------------------------------------------------------------------------------------------------
class RamaCheck:
    def __init__(self, backend: LeanBackend, tactics: Sequence[str] = DEFAULT_TACTICS,
                 model_cascade: Optional[List[Tuple[str, List[Prover]]]] = None, attempts_per_model: int = 3,
                 clock: Callable[[], float] = time.monotonic, precheck: bool = False):
        self.backend = backend
        # precheck: compile the statement with `sorry` first; if it does not elaborate (missing import, typo),
        # stop there instead of failing every tactic with "does not compile" for the wrong reason.
        self.precheck = precheck
        self.tactics = tuple(tactics)
        self.model_cascade = model_cascade if model_cascade is not None else default_model_cascade()
        self.attempts_per_model = attempts_per_model
        self.clock = clock

    def _accept(self, cand: Candidate, proof: str) -> Tuple[bool, str, List[str], str]:
        """Return (accepted, reason, axioms, lean_output)."""
        tok = forbidden_in(proof)
        if tok:
            return False, f"forbidden token in proof: {tok}", [], ""
        ok, out = self.backend.compile(assemble(cand, cand.statement, proof, print_axioms=True))
        if not ok:
            return False, "does not compile", [], out
        axioms = parse_axioms(out, cand.name)
        if axioms is None:
            return False, "no #print axioms output", [], out
        extra = sorted(set(axioms) - STANDARD_AXIOMS)
        if extra:
            return False, "non-standard axioms: " + ", ".join(extra), axioms, out
        if not cand.negative_statement:
            return False, "compiles, but no negative control given: cannot accept", axioms, out
        neg_ok, _ = self.backend.compile(assemble(cand, cand.negative_statement, proof, print_axioms=False))
        if neg_ok:
            return False, "negative control compiles too: the proof does not discriminate", axioms, out
        return True, "accepted", axioms, out

    def check(self, cand: Candidate) -> RamaCheckResult:
        res = RamaCheckResult(name=cand.name, status=STATUS_UNVERIFIED)
        if forbidden_in(cand.statement) not in (None, "theorem", "lemma"):
            res.reason = "statement itself contains a forbidden token"
            return res
        # 0. does the statement elaborate? (the `sorry` here is the tool's own probe, never an accepted proof)
        if self.precheck:
            t0 = self.clock()
            ok, out = self.backend.compile(assemble(cand, cand.statement, "sorry", print_axioms=False))
            res.attempts.append(Attempt("precheck", "elaboration", "sorry", ok,
                                        "statement elaborates" if ok else "statement does not elaborate",
                                        round(self.clock() - t0, 3)))
            if not ok:
                res.reason = "statement does not elaborate: " + out[-500:]
                return res
        # 1. tactic battery
        for tac in self.tactics:
            t0 = self.clock()
            ok, why, axioms, _ = self._accept(cand, tac)
            res.attempts.append(Attempt("tactics", "battery", tac, ok, why, round(self.clock() - t0, 3)))
            if ok:
                return self._done(res, "tactics", "battery", tac, axioms)
        # 2-3. models
        for stage, provers in self.model_cascade:
            for prover in provers:
                last_error = ""
                for _ in range(self.attempts_per_model):
                    t0 = self.clock()
                    try:
                        proof = prover.propose(cand, last_error)
                    except Exception as exc:  # network, model missing: recorded, never fatal
                        res.attempts.append(Attempt(stage, prover.name, "", False, f"prover error: {exc}",
                                                    round(self.clock() - t0, 3)))
                        break
                    if not proof.strip():
                        why, axioms, out = "empty proof", [], ""
                        ok = False
                    else:
                        ok, why, axioms, out = self._accept(cand, proof)
                    res.attempts.append(Attempt(stage, prover.name, proof, ok, why, round(self.clock() - t0, 3)))
                    if ok:
                        return self._done(res, stage, prover.name, proof, axioms)
                    last_error = out or why
        res.reason = "no accepted proof"
        return res

    @staticmethod
    def _done(res: RamaCheckResult, stage: str, prover: str, proof: str, axioms: List[str]) -> RamaCheckResult:
        res.status, res.stage, res.prover, res.proof, res.axioms = STATUS_VERIFIED, stage, prover, proof, axioms
        res.reason = "accepted"
        return res


# ---------------------------------------------------------------------------------------------------------------
# Namagiri wiring
# ---------------------------------------------------------------------------------------------------------------
def record_in_namagiri(db, cand: Candidate, res: RamaCheckResult) -> bool:
    """Write an ACCEPTED result back to the discoveries table (lean_status VERIFIED, lean_code the full proof).
    Unaccepted results are not written: an existing status is never downgraded or upgraded by a failure."""
    if res.status != STATUS_VERIFIED or not cand.discovery_id:
        return False
    code = assemble(cand, cand.statement, res.proof or "", print_axioms=False)
    note = f"rama-check: tier C, stage {res.stage}, prover {res.prover}, axioms {res.axioms}"
    with db._connect() as conn:
        cur = conn.execute("UPDATE discoveries SET lean_status='VERIFIED', lean_code=?, lean_error=? WHERE id=?",
                           (code, note, cand.discovery_id))
        return cur.rowcount == 1


def load_candidates(path: str) -> List[Candidate]:
    """JSONL, one object per line with the fields of `Candidate`; other keys (notes, how a mutant was chosen)
    are ignored."""
    import dataclasses
    keys = {f.name for f in dataclasses.fields(Candidate)}
    out = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                d = json.loads(line)
                out.append(Candidate(**{k: v for k, v in d.items() if k in keys}))
    return out


def main(argv: Optional[Iterable[str]] = None) -> int:
    import argparse
    p = argparse.ArgumentParser(description="rama-check: fast Lean verification of Namagiri candidates")
    p.add_argument("candidates", help="JSONL file of candidates")
    p.add_argument("--backend", choices=["server", "lake"], default="server")
    p.add_argument("--lean-project", default="dualscale/lean")
    p.add_argument("--no-models", action="store_true", help="tactic battery only (no GPU)")
    p.add_argument("--no-precheck", action="store_true", help="skip the elaboration check of each statement")
    p.add_argument("--db", help="namagiri.db: write accepted results (by discovery_id)")
    p.add_argument("--out", default="-", help="JSONL results (default stdout)")
    a = p.parse_args(list(argv) if argv is not None else None)
    backend = ServerBackend() if a.backend == "server" else LakeBackend(a.lean_project)
    rc = RamaCheck(backend, model_cascade=[] if a.no_models else None, precheck=not a.no_precheck)
    db = None
    if a.db:
        from src.persistence.database import NamagiriDB
        db = NamagiriDB(a.db)
    # One line per candidate, written and flushed as soon as it is known: a crash keeps what was done.
    fh = sys.stdout if a.out == "-" else open(a.out, "w", encoding="utf-8")
    try:
        for cand in load_candidates(a.candidates):
            res = rc.check(cand)
            if db is not None:
                record_in_namagiri(db, cand, res)
            fh.write(json.dumps(res.to_json(), ensure_ascii=False) + "\n")
            fh.flush()
            logging.info("%s: %s (%s)", cand.name, res.status, res.reason)
    finally:
        if fh is not sys.stdout:
            fh.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
