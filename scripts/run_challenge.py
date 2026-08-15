#!/usr/bin/env python3
"""论点锤炼对抗器（架构：生产层 idea 环节的论点质检）。

evaluator 角色：读 idea.md 的核心论点，用四法（苏格拉底/钢化人/devil's advocate/第一性原理）
挑战它，输出 challenge.md（对抗过程 + 反方钢化版 + 修订方向 + 钢化测试判定 + 事实缺口）。

解决「论点没锤炼 = 正确的废话」问题。多轮迭代：跑 challenge → 看挑战 → 修订 idea 判断 →
--force 再跑，直到过钢化测试（论点驳倒反方最强版本）。

护栏（防对抗跑偏，见 workflows.md 工作流 1.5）：
- 终止：过钢化测试就停，不无限挑
- 人格锚：锐化用户原始判断，不替换成折中废话
- 案例缺口：记需 research 查证的点

护栏：--allowedTools Read,Write,Edit（论点对抗不联网）。手动先行。
架构定位：见 docs/SYSTEM-ARCHITECTURE.md「生产层·论点锤炼」。
"""

from __future__ import annotations

import argparse

from _runner_common import (
    CONTENT_ROOT,
    run_claude,
)

TIMEOUT_SEC = 600
CHALLENGE_TOOLS = "Read,Write,Edit"  # 论点对抗不联网：收紧护栏


def build_prompt(slug: str) -> str:
    return f"""你在 Agora 内容生产系统里。**角色：论点对抗 evaluator（魔鬼代言人）**。

任务：读 `content/{slug}/idea.md` 的核心论点/初步判断，用**四法对抗**挑战它，锤炼成「经得起最强反驳、带人格的判断」。**不是帮写文章，是挑论点的刺。**

## 必读
1. `content/{slug}/idea.md` — 选题 + 用户的初步判断/感觉

## 四法对抗（逐条都用）
1. **苏格拉底追问**：这个论点凭什么？反例呢？底层假设是什么？逐层追问到最底。
2. **钢化人（steelman）**：把**反方最强版本**立起来（不是稻草人），再用论点驳它——驳得倒吗？驳不倒的部分是什么？
3. **devil's advocate**：故意站反方挑——这个论点是不是「为反而反」？是不是非黑即白？有没有忽略中间地带？
4. **第一性原理**：拆到最确定的事实，从底重建——论点从底层推，站得住吗？

## 护栏（防对抗跑偏，必须遵守）
- **人格锚**：目标是**锐化用户的原始判断**，不是替换成折中废话。对抗后论点应更尖锐、更稳，绝不能变成「两边都有理」。
- **终止条件**：判断是否「过钢化测试」——论点能驳倒反方最强版本就过。过了明确写「论点过钢化测试」，不再无限挑刺。
- **记缺口**：对抗锤炼的是逻辑。记下「需 research 查证的事实点」（案例/数据），留给工作流 2。

## 产出
创建 `content/{slug}/challenge.md`，结构：
1. **原始论点**（摘自 idea.md）
2. **四法对抗过程**（每法的挑战 + 反方钢化版 + 你的反驳）
3. **钢化测试判定**：过 / 没过（没过则论点还差什么）
4. **锐化后的核心论点**（before → after，更尖锐更稳，带人格）
5. **需 research 查证的事实缺口**（案例/数据清单，留给工作流 2）

完成后回复一行：CHALLENGE_DONE {slug}
"""


def validate(slug: str) -> tuple[bool, list[str]]:
    problems: list[str] = []
    path = CONTENT_ROOT / slug / "challenge.md"
    if not path.exists():
        return False, ["challenge.md 未生成"]
    text = path.read_text(encoding="utf-8")
    # 四法必须都用
    required = ["苏格拉底", "钢化", "devil", "第一性原理"]
    missing = [k for k in required if k.lower() not in text.lower()]
    if missing:
        problems.append(f"缺对抗方法：{missing}（四法必须都用）")
    if "钢化测试" not in text:
        problems.append("缺「钢化测试判定」（过/没过）")
    if "锐化" not in text and "after" not in text.lower():
        problems.append("缺「锐化后的核心论点」(before→after)")
    return (not problems), problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="run_challenge", description="论点锤炼对抗器：四法挑战 idea 论点（架构生产层）")
    parser.add_argument("--slug", required=True, help="内容 slug")
    parser.add_argument("--force", action="store_true", help="已有 challenge.md 也重跑（多轮迭代）")
    parser.add_argument("--dry-run", action="store_true", help="只打印 prompt")
    args = parser.parse_args(argv)

    slug = args.slug
    idea_path = CONTENT_ROOT / slug / "idea.md"
    if not idea_path.exists():
        print(f"❌ idea.md 不存在：content/{slug}/idea.md（论点锤炼需要 idea 的初步判断）")
        return 1

    challenge_path = CONTENT_ROOT / slug / "challenge.md"

    if args.dry_run:
        print("=== PROMPT ==="); print(build_prompt(slug)); return 0

    if challenge_path.exists() and not args.force:
        print(f"⏭️  challenge.md 已存在，跳过（多轮迭代：改 idea 判断后 --force 再跑，直到过钢化测试）")
        return 0

    print(f"▶ 论点对抗锤炼（slug={slug}）...")
    code, out, err = run_claude(build_prompt(slug), timeout=TIMEOUT_SEC, allowed_tools=CHALLENGE_TOOLS)
    if code != 0:
        print(f"❌ claude 失败（exit {code}）：{err[:200]}"); return 1

    ok, problems = validate(slug)
    if ok:
        print(f"✅ 论点对抗完成，challenge.md 已写\n   {out.strip()[:150]}")
        return 0

    print(f"⚠️  校验未通过：{problems}，重跑一次...")
    code, out, err = run_claude(build_prompt(slug), timeout=TIMEOUT_SEC, allowed_tools=CHALLENGE_TOOLS)
    if code != 0:
        print(f"❌ 重跑失败：{err[:200]}"); return 1
    ok, problems = validate(slug)
    if ok:
        print(f"✅ 重跑后通过"); return 0
    print(f"❌ 重跑仍不达标，需人工。问题：{problems}"); return 2


if __name__ == "__main__":
    raise SystemExit(main())
