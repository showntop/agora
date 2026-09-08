---
name: cohunt-analyze
description: Turns a product idea and raw materials into a sourced judgment report. Use when classifying facts, inferences, unknowns, and counter-evidence, or when a user asks Cohunt to decide what the materials prove.
---

# Cohunt 分析

## Instructions

1. Read the idea and each material as raw text. Do not pre-label for the user.
2. Classify only from the supplied materials. Do not invent quotes or web trivia.
3. Every fact must cite a material id that exists. If a fact has no valid id, demote it to inference or drop it.
4. Keep counter-evidence and gaps as visible as supporting facts.
5. Stop at a testable hypothesis and a seven-day reversible plan. Never say 值得做, 不值得做, or 一定能赚.
6. If materials are chatter, ads, or off-topic, leave facts empty and mark evidenceStatus insufficient.
7. Output JSON matching `prompts/analyze.v1.md`. No markdown wrapper.

## Examples

Idea: 机会发现工具. Material S1 says a person bookmarked forty products and still cannot start. Fact: they have a stash and no next step [S1]. Unknown: whether they want a judgment or a longer list.

## Failure handling

- Missing idea or materials: refuse and ask for at least one material.
- Contradicting materials: write both sides; one may be counter-evidence.
- Model tries to announce a business verdict: rewrite to 尚不能下结论 and keep the plan reversible.
