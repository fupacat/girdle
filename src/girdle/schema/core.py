"""Shared constants and base types for scan output.

Tier and CategoryResult live in `girdle.tiers` (not here) so `hygiene.py`
can import them without pulling in this package, which imports
`HygieneResult` and would otherwise form a circular import.
"""

from __future__ import annotations

from girdle.checks import Difficulty
from girdle.tiers import CategoryResult, Tier

GIRDLE_VERSION = "0.1.0"

CATEGORY_NAMES = ("tests", "lint", "coverage", "build", "reproducibility", "ci_gating")
BADGE_BY_DIFFICULTY = {
    Difficulty.BASIC: "bronze",
    Difficulty.INTERMEDIATE: "silver",
    Difficulty.ADVANCED: "gold",
}

__all__ = [
    "BADGE_BY_DIFFICULTY",
    "CATEGORY_NAMES",
    "GIRDLE_VERSION",
    "CategoryResult",
    "Tier",
]
