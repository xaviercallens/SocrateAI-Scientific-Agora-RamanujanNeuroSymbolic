"""
Project NAMAGIRI — intuition mode of the RAMA engine (WS-7, exact and seeded)
=============================================================================
Two things the genetic engine lacked:

1. `SupportSearch`: a genetic search whose fitness is an exact integer.  Given
   a dictionary of integer series ("atoms") and a target series, it looks for a
   cheapest subset of atoms of which the target is an exact rational
   combination on the first coefficients.  The score of a subset is
   (number of fitted coefficients that cannot be matched, cost): no floating
   point, no weights to tune.  The random generator is seeded, so a run can be
   repeated.  `exhaustive_minimal_support` is the control: on a small
   dictionary it enumerates every subset.

2. `IntuitionCard`: what the engine is allowed to say about a candidate.  A
   card is a guess to be tested later.  It cannot be built without a test and
   without a control that must fail, and its only status is INTUITION_OPEN.

Where a single eta quotient is sought, use
`src.math_engine.exact_qseries.invert_eta_quotient_exact`: it is deterministic
and needs no search.  The genetic search is for sums of several atoms, where
no such inversion exists.
"""

from __future__ import annotations

import random
import re
from dataclasses import dataclass
from itertools import product
from typing import Dict, List, Sequence, Tuple

from src.physics.lattice_theta import solve_prefix

Mask = Tuple[bool, ...]
Score = Tuple[int, int]


@dataclass(frozen=True)
class SupportResult:
    """Best subset found, its score and the best score after each generation."""

    mask: Mask
    score: Score
    history: Tuple[Score, ...]
    evaluations: int

    @property
    def exact(self) -> bool:
        return self.score[0] == 0


class SupportSearch:
    """Seeded genetic search over subsets of a dictionary, with an exact score."""

    def __init__(
        self,
        columns: Sequence[Sequence[int]],
        costs: Sequence[int],
        target: Sequence[int],
        n_fit: int,
        seed: int,
        pop_size: int = 24,
        generations: int = 30,
    ) -> None:
        if len(columns) != len(costs):
            raise ValueError("one cost per column is required")
        if len(columns) == 0:
            raise ValueError("empty dictionary")
        if pop_size < 4:
            raise ValueError("pop_size must be at least 4")
        self.columns = [list(col) for col in columns]
        self.costs = list(costs)
        self.target = list(target)
        self.n_fit = n_fit
        self.pop_size = pop_size
        self.generations = generations
        self.rng = random.Random(seed)
        self._cache: Dict[Mask, Score] = {}

    def score(self, mask: Mask) -> Score:
        """(coefficients of the fit window left unmatched, total cost of the subset); lower is better."""
        cached = self._cache.get(mask)
        if cached is not None:
            return cached
        chosen = [col for col, keep in zip(self.columns, mask) if keep]
        if chosen:
            matched = solve_prefix(chosen, self.target, self.n_fit).matched_prefix
        else:
            matched = next((i for i in range(self.n_fit) if self.target[i] != 0), self.n_fit)
        value = (self.n_fit - matched, sum(c for c, keep in zip(self.costs, mask) if keep))
        self._cache[mask] = value
        return value

    def _tournament(self, population: Sequence[Mask]) -> Mask:
        contestants = self.rng.sample(list(population), min(3, len(population)))
        return min(contestants, key=lambda m: (self.score(m), m))

    def run(self) -> SupportResult:
        n = len(self.columns)
        population: List[Mask] = [tuple([True] * n)]
        while len(population) < self.pop_size:
            population.append(tuple(self.rng.random() < 0.5 for _ in range(n)))
        history: List[Score] = []
        for _ in range(self.generations):
            population.sort(key=lambda m: (self.score(m), m))
            history.append(self.score(population[0]))
            next_gen: List[Mask] = population[: max(2, self.pop_size // 4)]
            while len(next_gen) < self.pop_size:
                a, b = self._tournament(population), self._tournament(population)
                child = [x if self.rng.random() < 0.5 else y for x, y in zip(a, b)]
                for j in range(n):
                    if self.rng.random() < 1.0 / n:
                        child[j] = not child[j]
                next_gen.append(tuple(child))
            population = next_gen
        best = min(population, key=lambda m: (self.score(m), m))
        history.append(self.score(best))
        return SupportResult(best, self.score(best), tuple(history), len(self._cache))


def exhaustive_minimal_support(
    columns: Sequence[Sequence[int]],
    costs: Sequence[int],
    target: Sequence[int],
    n_fit: int,
    max_atoms: int = 14,
) -> Tuple[Mask, Score]:
    """Every subset of a small dictionary: the control for `SupportSearch`."""
    n = len(columns)
    if n > max_atoms:
        raise ValueError(f"{n} atoms: too many for an exhaustive control (limit {max_atoms})")
    best_mask: Mask = tuple([True] * n)
    best_score: Score = (n_fit + 1, 0)
    for bits in product((False, True), repeat=n):
        chosen = [col for col, keep in zip(columns, bits) if keep]
        if chosen:
            matched = solve_prefix(chosen, target, n_fit).matched_prefix
        else:
            matched = next((i for i in range(n_fit) if target[i] != 0), n_fit)
        score = (n_fit - matched, sum(c for c, keep in zip(costs, bits) if keep))
        if (score, bits) < (best_score, best_mask):
            best_mask, best_score = bits, score
    return best_mask, best_score


CARD_STATUS = "INTUITION_OPEN"
_CARD_ID = re.compile(r"^[EI][0-9]{2}$")


@dataclass(frozen=True)
class IntuitionCard:
    """A guess, written so that it can be tested later.  Never a result."""

    card_id: str
    title: str
    domain: str
    source: str
    statement: str
    evidence: str
    test_later: str
    must_fail_control: str
    kill: str
    status: str = CARD_STATUS

    def __post_init__(self) -> None:
        if not _CARD_ID.match(self.card_id):
            raise ValueError(f"card id {self.card_id!r}: expected E or I followed by two digits")
        if self.status != CARD_STATUS:
            raise ValueError(f"a card can only have the status {CARD_STATUS}, got {self.status!r}")
        for field_name in ("title", "domain", "source", "statement", "evidence", "test_later", "must_fail_control", "kill"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"card {self.card_id}: the field {field_name!r} is empty")

    def to_markdown(self) -> str:
        return "\n".join(
            [
                f"### {self.card_id}. {self.title}",
                "",
                f"- **Status:** `{self.status}` (a guess; not tested beyond what the evidence line says)",
                f"- **Domain:** {self.domain}",
                f"- **Source:** {self.source}",
                f"- **Statement:** {self.statement}",
                f"- **Evidence so far:** {self.evidence}",
                f"- **Test later:** {self.test_later}",
                f"- **Control that must fail:** {self.must_fail_control}",
                f"- **Kill:** {self.kill}",
                "",
            ]
        )
