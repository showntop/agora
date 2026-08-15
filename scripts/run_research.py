#!/usr/bin/env python3
"""自动 research 信息收集（工作流 2，claude -p headless 封装）。

由 watcher.py 在检测到 (idea, approved) 时调用。
让 claude headless 按 brain/workflows.md 工作流 2 执行，只做事实盘点（模块1+2），
不做策略判断（留人在场）。跑完后外层校验产出，不达标重跑一次。

支持批注循环：若 research.md 已存在且含 `<!-- 改：xxx -->` 或 `> [!rev]` 标记，
把批注作为修订指令传给 claude，让它按批注改而不是重写。
（批注机制由 _runner_common.py 提供，与 run_proposal/outline/rewrite 共用。）

护栏：
  - --allowedTools 只给 Read,Write,Edit,WebSearch（不给 Bash）
  - system prompt 写死"只动 content/{slug}/"
  - idempotent：research.md 已存在则跳过（除非 --force 或带批注重跑）

用法：
  python3 scripts/run_research.py --slug llmack-vs-langchain
  python3 scripts/run_research.py --slug xxx --force   # 重跑覆盖
"""

from __future__ import annotations

import argparse
import re

from _runner_common import (
    CONTENT_ROOT,
    extract_annotations,
    has_uncleared_annotations,
    revision_block,
    run_claude,
)

TIMEOUT_SEC = 600  # 10 分钟


def build_prompt(slug: str, annotations: list[str] | None = None) -> str:
    prompt = f"""你在 Agora 内容生产系统里。任务：为选题 `{slug}` 执行工作流 2（信息收集），**只做事实盘点，不做策略判断**。

## 必读（按顺序）
1. `content/{slug}/idea.md` — 明确标题、栏目、一句话卖点、热度评估
2. `brain/workflows.md` 的「工作流 2：信息收集」— 执行步骤
3. `brain/pipeline/guides/research.md` — 方法论（信息收集渠道、产出结构）

## 严格约束
- **只动 `content/{slug}/` 下的文件**。不要碰其他 slug、不要碰 brain/、不要碰 scripts/。
- **只做模块 1（赛道总览）+ 模块 2（竞品内容盘点，至少 5-8 条）**。
- **不要做模块 3-6**（差异化切入点、爆款策略等是 proposal 阶段，留人）。
- 不要修改 idea.md 的标题、栏目、tags。**把 idea.md 的 status 改为 `research_done`**（research 完成，会触发自动出 proposal）。

## 产出
1. 创建 `content/{slug}/research.md`，包含 frontmatter（slug/title/column/created/related_idea/status）+ 模块 1 + 模块 2。
2. 模块 2 的竞品盘点表至少 5 条，每条含：标题/链接、切入角度、数据量级、评论区反馈、没做好的点。
3. 末尾加「评论区未满足需求」段（这是后续 proposal 的弹药）。
4. 末尾加「事实清单」表（模块 2.5）：把正文会用到的具体声明（人名/数字/引语/事件）单列成可溯源表，含 fact_id/声明/数值/来源URL/来源等级/核实状态。至少 5 条，一级来源占比 ≥ 50%。这是后续正文事实门禁（`agora.py fact-check`）的比对源。

## 信息源要求
- 优先一手：HN/Reddit/官方文档/原作者博客
- 中文圈：公众号/知乎/掘金/少数派
- 数据必须标来源；不可考的数据（如"17.3s 启动"）必须标注"据其称"，不可当事实引

完成后回复一行：RESEARCH_DONE {slug}
"""
    if annotations:
        prompt += revision_block(slug, annotations, "research.md", "RESEARCH_REVISED")
    return prompt


def validate(slug: str, revision_mode: bool = False) -> tuple[bool, list[str]]:
    """跑完后校验产出。返回 (是否达标, 问题列表)。"""
    problems: list[str] = []
    research_path = CONTENT_ROOT / slug / "research.md"
    idea_path = CONTENT_ROOT / slug / "idea.md"

    if not research_path.exists():
        return False, [f"research.md 未生成：{research_path}"]
    text = research_path.read_text(encoding="utf-8")

    # 修订模式：批注应该被清除
    if revision_mode and has_uncleared_annotations(text):
        problems.append("批注标记未清除（<!-- 改 --> / > [!rev]）")

    # 竞品盘点条数（表格行，粗略数 "| ---" 之后的数据行）
    table_rows = [l for l in text.splitlines() if l.startswith("| ") and "----" not in l and "标题" not in l]
    if len(table_rows) < 5:
        problems.append(f"竞品盘点只有 {len(table_rows)} 条（要求 ≥ 5）")

    # 必须有"未满足需求"段
    if "未满足" not in text and "未满足需求" not in text:
        problems.append("缺「评论区未满足需求」段")

    # 必须有事实清单表（模块 2.5，发布前 fact-check 的比对源）
    if "核实状态" not in text and "fact_id" not in text.lower():
        problems.append("缺「事实清单」表（模块 2.5）")

    # idea.md 的 status 应已推进到 research 及之后（proposal 阶段也正常，说明流程往前走了）
    if idea_path.exists():
        idea_text = idea_path.read_text(encoding="utf-8")
        m = re.search(r"^status:\s*(\w+)", idea_text, re.MULTILINE)
        research_ok_statuses = {"research_done", "proposed", "confirmed", "drafting", "review"}
        if m and m.group(1) not in research_ok_statuses:
            problems.append(f"idea.md status 仍停在 {m.group(1)}（应推进到 research_done）")

    return (not problems), problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="run_research", description="自动 research 信息收集（claude -p）")
    parser.add_argument("--slug", required=True, help="内容 slug")
    parser.add_argument("--revision", action="store_true", help="带批注重跑（自动检测，一般不用手动指定）")
    parser.add_argument("--force", action="store_true", help="research.md 已存在也重跑覆盖")
    parser.add_argument("--dry-run", action="store_true", help="只打印 prompt，不调 claude")
    args = parser.parse_args(argv)

    slug = args.slug
    research_path = CONTENT_ROOT / slug / "research.md"

    if not (CONTENT_ROOT / slug / "idea.md").exists():
        print(f"❌ idea.md 不存在：content/{slug}/idea.md")
        return 1

    # 自动检测批注：research.md 已存在 + 有批注 = 修订模式
    annotations = extract_annotations(research_path)
    revision_mode = args.revision or bool(annotations)
    if revision_mode and not annotations:
        print(f"⚠️  修订模式但没检测到批注（<!-- 改：xxx --> 或 > [!rev]）。将正常重跑。")

    if args.dry_run:
        print("=== PROMPT ===")
        print(build_prompt(slug, annotations))
        return 0

    # 首次生成且已存在：除非 --force 或 revision，跳过
    if research_path.exists() and not revision_mode and not args.force:
        print(f"⏭️  research.md 已存在，跳过（用 --force 重跑，或写批注 + status: needs_revision 带批注改）")
        return 0

    mode = "带批注重跑" if revision_mode else "首次生成"
    print(f"▶ research {mode}（slug={slug}）" + (f"，批注 {len(annotations)} 条" if annotations else ""))

    # 第一轮
    code, out, err = run_claude(build_prompt(slug, annotations), timeout=TIMEOUT_SEC)
    if code != 0:
        print(f"❌ claude 失败（exit {code}）：{err[:200]}")
        return 1

    ok, problems = validate(slug, revision_mode)
    if ok:
        print(f"✅ research {mode}完成，校验通过\n   {out.strip()[:150]}")
        return 0

    # 不达标，重跑一次（带提示）
    print(f"⚠️  首次校验未通过：{problems}，重跑一次...")
    code, out, err = run_claude(build_prompt(slug, annotations), timeout=TIMEOUT_SEC)
    if code != 0:
        print(f"❌ 重跑失败（exit {code}）：{err[:200]}")
        return 1
    ok, problems = validate(slug, revision_mode)
    if ok:
        print(f"✅ 重跑后通过")
        return 0

    print(f"❌ 重跑仍不达标，需人工介入。问题：{problems}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
