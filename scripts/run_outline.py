#!/usr/bin/env python3
"""自动大纲生成（工作流 4，claude -p headless 封装）。

由 watcher.py 在检测到 (confirmed, approved) 时调用。
让 claude headless 读 proposal.md，生成 **3 版**大纲写到 outlines.md。
**半自动**：生成后不自动进 drafting，等用户在对话/侧边栏选 1 版，手动改 status drafting。

支持批注循环：若 outlines.md 已存在且含 `<!-- 改：xxx -->` 或 `> [!rev]` 标记，
把批注作为修订指令传给 claude，让它按批注改而不是重写。
（批注机制由 _runner_common.py 提供，与 research/proposal/rewrite 共用。）

护栏：--allowedTools Read,Write,Edit,WebSearch，目录锁定。

用法：
  python3 scripts/run_outline.py --slug llmack-vs-langchain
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

TIMEOUT_SEC = 600


def build_prompt(slug: str, annotations: list[str] | None = None) -> str:
    prompt = f"""你在 Agora 内容生产系统里。任务：为选题 `{slug}` 生成 **3 版不同角度的大纲**，写到 outlines.md。

## 必读
1. `content/{slug}/proposal.md` — 核心论点、差异化角度、爆款策略（大纲要围着核心论点）
2. `content/{slug}/research.md` — 竞品盘点、未满足需求（章节设计要回应这些）
3. `brain/pipeline/guides/research.md` 的"角度质量过滤器"（大纲里的每章标题也要过筛子）
4. `brain/pipeline/templates/draft.md` — 看正文模板的章节约定（如果存在）

## 严格约束
- **只动 `content/{slug}/` 下**，不要碰其他文件。
- **不要写正文**，只写大纲（章节标题 + 每章 1-2 句要点）。
- **生成 3 版**，每版风格不同：
  - 版本 A：标准实战复盘结构（背景→选型→设计→踩坑→效果→复现）
  - 版本 B：立场文结构（观点先行→层层论证→反方观点→结论）
  - 版本 C：故事驱动（从 {slug} 的真实经历切入）
- 每版标明：适合的标题方向、目标字数分配、核心章节。

## 产出
创建 `content/{slug}/outlines.md`：
- frontmatter（slug/title/created/status=outlines_ready）
- 三版大纲，清晰分隔
- 末尾提示用户："review 三版后，在对话里选 1 版，再把 idea.md 的 status 改 drafting"

完成后回复一行：OUTLINE_DONE {slug}
"""
    if annotations:
        prompt += revision_block(slug, annotations, "outlines.md", "OUTLINE_REVISED")
    return prompt


def validate(slug: str, revision_mode: bool = False) -> tuple[bool, list[str]]:
    problems: list[str] = []
    path = CONTENT_ROOT / slug / "outlines.md"
    if not path.exists():
        return False, ["outlines.md 未生成"]
    text = path.read_text(encoding="utf-8")

    # 修订模式：批注应该被清除
    if revision_mode and has_uncleared_annotations(text):
        problems.append("批注标记未清除（<!-- 改 --> / > [!rev]）")

    # 3 版的粗略判定：出现 版本A/版本B/版本C 或 3 个分级标题
    versions = len(re.findall(r"版本\s*[ABCabc123]", text)) + len(re.findall(r"^##\s*(?:A|B|C|[123])\b", text, re.MULTILINE))
    if versions < 3:
        problems.append(f"只检测到 {versions} 版（要求 3 版，每版清晰分隔）")
    return (not problems), problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="run_outline", description="自动生成 3 版大纲（claude -p）")
    parser.add_argument("--slug", required=True)
    parser.add_argument("--revision", action="store_true", help="带批注重跑（自动检测，一般不用手动指定）")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    slug = args.slug
    if not (CONTENT_ROOT / slug / "proposal.md").exists():
        print(f"❌ proposal.md 不存在：content/{slug}/proposal.md（大纲要基于 proposal）")
        return 1

    out_path = CONTENT_ROOT / slug / "outlines.md"

    # 自动检测批注：outlines.md 已存在 + 有批注 = 修订模式
    annotations = extract_annotations(out_path)
    revision_mode = args.revision or bool(annotations)
    if revision_mode and not annotations:
        print(f"⚠️  修订模式但没检测到批注（<!-- 改：xxx --> 或 > [!rev]）。将正常重跑。")

    if args.dry_run:
        print("=== PROMPT ==="); print(build_prompt(slug, annotations)); return 0

    if out_path.exists() and not revision_mode and not args.force:
        print(f"⏭️  outlines.md 已存在，跳过（用 --force 重跑，或写批注带批注改）"); return 0

    mode = "带批注重跑" if revision_mode else "首次生成"
    print(f"▶ {mode} 3 版大纲（slug={slug}）" + (f"，批注 {len(annotations)} 条" if annotations else ""))
    code, out, err = run_claude(build_prompt(slug, annotations), timeout=TIMEOUT_SEC)
    if code != 0:
        print(f"❌ claude 失败（exit {code}）：{err[:200]}"); return 1

    ok, problems = validate(slug, revision_mode)
    if ok:
        print(f"✅ 3 版大纲 {mode}完成\n   {out.strip()[:150]}")
        print(f"   下一步：你 review outlines.md，选 1 版，把 idea.md status 改 drafting")
        return 0

    print(f"⚠️  校验未通过：{problems}，重跑一次...")
    code, out, err = run_claude(build_prompt(slug, annotations), timeout=TIMEOUT_SEC)
    if code != 0:
        print(f"❌ 重跑失败：{err[:200]}"); return 1
    ok, problems = validate(slug, revision_mode)
    if ok:
        print(f"✅ 重跑后通过"); return 0
    print(f"❌ 重跑仍不达标，需人工。问题：{problems}"); return 2


if __name__ == "__main__":
    raise SystemExit(main())
