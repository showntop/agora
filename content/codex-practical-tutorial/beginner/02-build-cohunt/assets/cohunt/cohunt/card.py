from __future__ import annotations

from cohunt.models import DemandCard, Idea, Sample

HYPOTHESIS = (
    "给定想法和来源，先产出可检查的判断，可能比继续堆积灵感更接近用户要的东西。\n"
    "系统到此停住，不宣布值得做。"
)

PLAN = (
    "找五名符合描述的独立开发者，每人只看这张卡，写下「继续研究 / 联系用户 / 放弃」之一及理由。\n"
    "五人中无人能据此选下一步，或认为直接问人更快且这张卡没有增量，就停。\n"
    "本轮仍不采集、不登录、不收费。"
)


def build_card(idea: Idea, samples: list[Sample]) -> DemandCard:
    return DemandCard(
        title=idea.title,
        facts=tuple(s for s in samples if s.lane == "事实"),
        inferences=tuple(s for s in samples if s.lane == "推断"),
        unknowns=tuple(s for s in samples if s.lane == "未知"),
        hypothesis=HYPOTHESIS,
        plan=PLAN,
    )


def _bullets(samples: tuple[Sample, ...]) -> str:
    if not samples:
        return "（本轮摘录没有落入这一栏）"
    lines = []
    for sample in samples:
        cite = f"- {sample.text} [{sample.id}]"
        if sample.url:
            cite += f"（{sample.url}）"
        lines.append(cite)
    return "\n".join(lines)


def render_card(card: DemandCard) -> str:
    return (
        f"# 需求卡：{card.title}\n\n"
        f"## 事实\n\n{_bullets(card.facts)}\n\n"
        f"## 推断\n\n{_bullets(card.inferences)}\n\n"
        f"## 未知\n\n{_bullets(card.unknowns)}\n\n"
        f"## 机会假设\n\n{card.hypothesis}\n\n"
        f"## 七天验证计划\n\n{card.plan}\n"
    )
