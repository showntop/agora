from __future__ import annotations

from dataclasses import dataclass

LANES = ("事实", "推断", "未知")


@dataclass(frozen=True)
class Idea:
    title: str
    body: str


@dataclass(frozen=True)
class Sample:
    id: str
    url: str
    lane: str
    text: str


@dataclass(frozen=True)
class DemandCard:
    title: str
    facts: tuple[Sample, ...]
    inferences: tuple[Sample, ...]
    unknowns: tuple[Sample, ...]
    hypothesis: str
    plan: str
