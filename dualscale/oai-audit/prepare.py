"""Download the statement file of openai/math at a pinned commit, and check its SHA-256."""
import hashlib
import pathlib
import urllib.request

COMMIT = "a2bbc6fd79ca59f967fa6599169d1e688ca75185"
PATH = "ComparatorChallenges/GrandRiemannHypothesis.lean"
SHA256 = "35b28e01fdf53bb6660f08b9fb4296f437a0c586e1113510d15f21ab74816754"

with urllib.request.urlopen(f"https://raw.githubusercontent.com/openai/math/{COMMIT}/lean/{PATH}", timeout=60) as r:
    data = r.read()
got = hashlib.sha256(data).hexdigest()
if got != SHA256:
    raise SystemExit(f"SHA-256 mismatch for {PATH}: {got}")
out = pathlib.Path(__file__).parent / PATH
out.parent.mkdir(exist_ok=True)
out.write_bytes(data)
print(f"{PATH}: {len(data)} bytes, SHA-256 ok")
