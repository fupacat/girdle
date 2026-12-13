"""Per-ecosystem and active-harm detection results that a scan collects."""

from __future__ import annotations

from dataclasses import dataclass, field

from girdle.schema.core import CATEGORY_NAMES
from girdle.tiers import CategoryResult, Tier


@dataclass
class ActiveHarmFinding:
    path: str
    kind: str
    reason: str
    evidence: str

    def to_dict(self) -> dict:
        return {
            "path": self.path,
            "kind": self.kind,
            "reason": self.reason,
            "evidence": self.evidence,
        }


@dataclass
class ActiveHarmResult:
    findings: list[ActiveHarmFinding] = field(default_factory=list)

    @property
    def present(self) -> bool:
        return bool(self.findings)

    def to_dict(self) -> dict:
        return {
            "present": self.present,
            "findings": [finding.to_dict() for finding in self.findings],
        }


@dataclass
class EcosystemResult:
    id: str
    language: str
    toolchain: str
    root: str
    variants: list[str] = field(default_factory=list)
    categories: dict[str, CategoryResult] = field(default_factory=dict)
    applicable_categories: list[str] = field(default_factory=lambda: list(CATEGORY_NAMES))

    @property
    def _applicable_tiers(self) -> list[Tier]:
        return [self.categories[c].tier for c in self.applicable_categories if c in self.categories]

    @property
    def category_min(self) -> int:
        return min((int(t) for t in self._applicable_tiers), default=0)

    @property
    def category_avg(self) -> float:
        applicable = self._applicable_tiers
        if not applicable:
            return 0.0
        return round(sum(int(t) for t in applicable) / (len(applicable) * Tier.VERIFIED), 4)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "language": self.language,
            "toolchain": self.toolchain,
            "variants": self.variants,
            "root": self.root,
            "categories": {k: v.to_dict() for k, v in self.categories.items()},
            "category_min": self.category_min,
            "category_avg": self.category_avg,
            "applicable_categories": self.applicable_categories,
        }


__all__ = ["ActiveHarmFinding", "ActiveHarmResult", "EcosystemResult"]
