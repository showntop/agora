#!/usr/bin/env python3
"""表达层编辑 Agent（架构：表达层独立质检）。

对抗式编辑：审 `content/{slug}/{target}`，挑出 AI 味/结构/标题/禁词问题，写成批注让作者改。
**不重写正文，只挑刺**——解决 self-check 同源盲区（写作 Agent 审自己会放过 AI 味）。

复用 _runner_common 的批注循环：编辑写 `<!-- 改 -->` / `> [!rev]` + status=needs_revision，
作者按批注改后，run_rewrite 的 revision 模式消费批注。

另出 edit-report.md：列出问题 + 对应 AP-NNN，供沉淀入 anti-patterns.md（架构沉淀层）。

护栏：--allowedTools Read,Write,Edit（不给 WebSearch/Bash —— 表达层质检不联网），目录锁定。
手动先行：python3 scripts/run_edit.py --slug xxx --target 小红书

架构定位：见 docs/SYSTEM-ARCHITECTURE.md「表达层」。
"""

from __future__ import annotations

import argparse
import re

from _runner_common import (
    CONTENT_ROOT,
    has_uncleared_annotations,
    run_claude,
)

TIMEOUT_SEC = 600
EDIT_TOOLS = "Read,Write,Edit"  # 编辑不联网：收紧护栏，不给 WebSearch/Bash

TARGET_FILES = {
    "draft": "drafts/v1.md",
    "公众号": "published/公众号.md",
    "小红书": "published/小红书.md",
    "知乎": "published/知乎.md",
}


def build_prompt(slug: str, target: str) -> str:
    target_rel = TARGET_FILES[target]
    guides = [
        "1. `brain/pipeline/guides/writing-style.md` — 禁词清单 / 句式原则 / 三道自检",
        "2. `brain/pipeline/guides/title.md` — 标题七要素 + 锚点规则",
        "3. `brain/pipeline/guides/anti-patterns.md` — 已知反面案例（逐条对照）",
    ]
    extra_constraint = ""
    if target == "小红书":
        guides.append("4. `brain/xiaohongshu/references/style-guide.md` — 网感五要素 + 14 项爆款自检")
        guides.append("5. `brain/xiaohongshu/references/structures.md` — 卡片结构 + 职能规则")
        extra_constraint = (
            "- **小红书专属**：对照 style-guide 网感五要素 + 14 项自检；卡片标题禁用 `Card N/M` 元前缀；"
            "每卡有明确职能；emoji 每卡 2-4 个不堆砌；末卡分层互动。"
            "- **小红书发布清单完整性**（SKILL Step 10 的 7 部分）：必须含 `<!-- CARD_CONTENT_START/END -->` 标记 + 正文摘要 + 标签(8-15) + 评论区置顶 + 图片引用表。缺任何一项就批注（render.py 渲染不了 / 发布缺件）。"
        )
    guides_block = "\n".join(guides)

    return f"""你在 Agora 内容生产系统里。**角色：对抗式编辑（不是作者）。**

任务：审 `content/{slug}/{target_rel}`，挑出所有 AI 味、结构、标题、禁词问题，写成批注让作者改。**不要重写正文，只挑刺。**

## 必读（被审文件 + 检查清单）
- 被审文件：`content/{slug}/{target_rel}`
{guides_block}

## 严格约束
- **只动 `content/{slug}/{target_rel}` 和 `content/{slug}/edit-report.md`**。不碰其他文件。
- **不重写正文**。只在问题处加批注：行内 `<!-- 改：具体问题 + 建议 -->`，段落级 `> [!rev] 具体问题 + 建议`。
- **逐条对照 anti-patterns.md 的每个 AP-NNN**：命中就批注，标出 AP 编号。
- **过 writing-style.md 禁词清单 + 三道自检**（朗读/替换/删减）发现问题就批注。
{extra_constraint}
- **默认怀疑**：作者审自己会放过 AI 味，你要替读者挑。宁可多挑，不放过。
- 若挑出问题：把 `content/{slug}/{target_rel}` 的 status 改为 `needs_revision`。若实在挑不出明显问题：保持 status，edit-report 写「未发现重大问题」。

## 产出
1. 在 `content/{slug}/{target_rel}` 写批注（≥1 条，若有问题），status 改 needs_revision。
2. 创建 `content/{slug}/edit-report.md`：逐条列出发现的问题，每条标注：
   - 对应的 `AP-NNN`（已知反面）或 `建议新增 AP`（通用的新问题）
   - 规则出处（哪个 guide / 自检项）
   - 这是沉淀入 anti-patterns.md 的依据（架构沉淀层，作者确认后入库）。

完成后回复一行：EDIT_DONE {slug} {target}
"""


def validate(slug: str, target: str) -> tuple[bool, list[str]]:
    problems: list[str] = []
    target_path = CONTENT_ROOT / slug / TARGET_FILES[target]
    if not target_path.exists():
        return False, [f"被审文件不存在：content/{slug}/{TARGET_FILES[target]}"]
    text = target_path.read_text(encoding="utf-8")
    report_path = CONTENT_ROOT / slug / "edit-report.md"
    if not report_path.exists():
        problems.append("edit-report.md 未生成（沉淀依据缺失）")
    m = re.search(r"^status:\s*(\w+)", text, re.MULTILINE)
    status = m.group(1) if m else None
    if status == "needs_revision" and not has_uncleared_annotations(text):
        problems.append("status=needs_revision 但没写批注（应 ≥1 条）")
    return (not problems), problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="run_edit", description="表达层编辑 Agent：对抗式挑刺写批注（架构表达层）")
    parser.add_argument("--slug", required=True, help="内容 slug")
    parser.add_argument("--target", required=True, choices=list(TARGET_FILES.keys()), help="审哪个文件")
    parser.add_argument("--force", action="store_true", help="已有批注也重审")
    parser.add_argument("--dry-run", action="store_true", help="只打印 prompt")
    args = parser.parse_args(argv)

    slug = args.slug
    target_path = CONTENT_ROOT / slug / TARGET_FILES[args.target]
    if not target_path.exists():
        print(f"❌ 被审文件不存在：content/{slug}/{TARGET_FILES[args.target]}")
        return 1

    if args.dry_run:
        print("=== PROMPT ==="); print(build_prompt(slug, args.target)); return 0

    # 已有未处理批注且非 force：跳过（避免覆盖作者还没改的批注）
    if has_uncleared_annotations(target_path.read_text(encoding="utf-8")) and not args.force:
        print(f"⏭️  {args.target} 已有未处理批注，跳过（用 --force 重审，或先让作者处理现有批注）")
        return 0

    print(f"▶ 表达层编辑审校（slug={slug}, target={args.target}）...")
    code, out, err = run_claude(build_prompt(slug, args.target), timeout=TIMEOUT_SEC, allowed_tools=EDIT_TOOLS)
    if code != 0:
        print(f"❌ claude 失败（exit {code}）：{err[:200]}"); return 1

    ok, problems = validate(slug, args.target)
    if ok:
        print(f"✅ 编辑审校完成，批注 + edit-report 已写\n   {out.strip()[:150]}")
        return 0

    print(f"⚠️  校验未通过：{problems}，重跑一次...")
    code, out, err = run_claude(build_prompt(slug, args.target), timeout=TIMEOUT_SEC, allowed_tools=EDIT_TOOLS)
    if code != 0:
        print(f"❌ 重跑失败：{err[:200]}"); return 1
    ok, problems = validate(slug, args.target)
    if ok:
        print(f"✅ 重跑后通过"); return 0
    print(f"❌ 重跑仍不达标，需人工。问题：{problems}"); return 2


if __name__ == "__main__":
    raise SystemExit(main())
