#!/usr/bin/env python3
"""Small CLI client for the DeepSeek-Prover-V2-7B Cloud Run service.

API (observed, not documented): POST {base}/prove with JSON {"goal_state": "<lean text>"}
returns {"candidates":[{"proof": str, "score": float}], "latency_ms": float, "model": str}.
Auth: Google identity token obtained through `gcloud auth print-identity-token`
(never printed). Only pure mathematics should be sent.

Usage:
  tools/lean_prover_client.py "theorem t (a b : Nat) (h : a < b) : a + 1 <= b := by"
  echo "theorem ..." | tools/lean_prover_client.py - [--full] [--raw]

Default output: the statement followed by the tactic body (a candidate, NOT verified;
always compile with Lean). --raw prints the service text untouched. The service strips
spaces from the echoed header line, so the client discards the echoed header and keeps
only the tactic lines that follow it.
"""
import argparse
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request

BASE = os.environ.get("PROVER_URL", "https://deepseek-prover-v2-cfhmhmvv5a-uc.a.run.app")


def token() -> str:
    out = subprocess.run(["gcloud", "auth", "print-identity-token"], capture_output=True, text=True, check=True)
    return out.stdout.strip()


def call(statement: str, timeout: int = 900) -> dict:
    req = urllib.request.Request(
        BASE + "/prove",
        data=json.dumps({"goal_state": statement}).encode(),
        headers={"Authorization": "Bearer " + token(), "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.load(r)


def tactic_body(text: str) -> str:
    """Drop code fences and the echoed (space-stripped) header line; keep the tactic lines."""
    lines = [l for l in text.replace("```lean4", "```\n").replace("```lean", "```\n").split("\n")]
    lines = [l for l in lines if not l.strip().startswith("```")]
    # the header echo is the first non-empty line starting with theorem/lemma (spaces removed)
    for i, l in enumerate(lines):
        if l.strip().startswith(("theorem", "lemma")):
            lines = lines[i + 1:]
            break
    # the model may also put the first tactic on the header line; handled by caller via --raw
    body = "\n".join(lines).strip("\n").rstrip()
    if body and not body.startswith(" "):  # first tactic echoed on the header line loses its indent
        body = "  " + body
    return body


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("statement", help="Lean 4 theorem statement ending in ':= by', or '-' for stdin")
    ap.add_argument("--raw", action="store_true", help="print the raw service proof text")
    ap.add_argument("--json", action="store_true", help="print the full JSON response")
    a = ap.parse_args()
    stmt = sys.stdin.read() if a.statement == "-" else a.statement
    stmt = stmt.rstrip()
    try:
        resp = call(stmt)
    except (urllib.error.URLError, subprocess.CalledProcessError) as e:
        print("error: %s" % type(e).__name__, file=sys.stderr)
        return 2
    if a.json:
        print(json.dumps(resp, indent=1))
        return 0
    cands = resp.get("candidates") or []
    if not cands:
        print("error: no candidate", file=sys.stderr)
        return 1
    proof = cands[0]["proof"]
    print(proof if a.raw else stmt + "\n" + tactic_body(proof))
    print("-- latency_ms=%s (unverified candidate)" % resp.get("latency_ms"), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
