"""Cohunt 教学版：给定想法和摘录，产出可检查的需求卡。"""

from cohunt.models import Idea, Sample
from cohunt.card import build_card

__all__ = ["Idea", "Sample", "build_card"]
