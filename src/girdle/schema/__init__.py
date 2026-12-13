"""Data shapes for a girdle scan result.

This package is the single source of truth: the CLI's JSON output is a
direct serialization of `ScanResult`, and the HTML dashboard renders the
same object. Never build a second, dashboard-only representation.

It is split by concern so unrelated changes land in different files:

- `core`: shared constants (version, category names, badge levels).
- `detection`: what a scan collects (`EcosystemResult`, active-harm results).
- `reporting`: `ScanResult`, which composes the rest and computes scores.

Import from `girdle.schema`, not the submodules, so call sites don't move
when a type does.
"""

from __future__ import annotations

from dataclasses import asdict

from girdle.schema.core import BADGE_BY_DIFFICULTY, CATEGORY_NAMES, GIRDLE_VERSION
from girdle.schema.detection import ActiveHarmFinding, ActiveHarmResult, EcosystemResult
from girdle.schema.reporting import ScanResult
from girdle.tiers import CategoryResult, Tier

__all__ = [
    "Tier",
    "CategoryResult",
    "EcosystemResult",
    "ScanResult",
    "ActiveHarmFinding",
    "ActiveHarmResult",
    "BADGE_BY_DIFFICULTY",
    "CATEGORY_NAMES",
    "GIRDLE_VERSION",
    "asdict",
]
