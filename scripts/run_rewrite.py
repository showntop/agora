#!/usr/bin/env python3
"""自动多平台改写（工作流 7，claude -p headless 封装）。

由 watcher.py 在检测到 (review, approved) 时调用。
把 drafts/v1.md 正文改写成公众号版 / 知乎版 / 小红书版，写到 published/{平台}.md。

支持批注循环：若 published/ 下任一平台文件含 `<!-- 改：xxx -->` 或 `> [!rev]` 标记，
把批注（带 [平台] 前缀，便于 claude 定位）作为修订指令传入，按批注改对应平台版而不是全量重写。
（批注机制由 _runner_common.py 提供，与 research/proposal/outline 共用。）

护栏：--allowedTools Read,Write,Edit,WebSearch，目录锁定。

用法：
  python3 scripts/run_rewrite.py --slug llmack-vs-langchain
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

TIMEOUT_SEC = 900  # 多平台改写量大，给 15 分钟

PLATFORMS = [
    ("公众号", "公众号.md", 2000, "深度长文，2000-4000 字，排版精美，文末留钩子"),
    ("知乎", "知乎.md", 1500, "公众号版 1:1 搬运，挑热门问题布局关键词"),
    ("小红书", "小红书.md", 300, "拆成 3-5 张图文卡片，突出踩坑/结论/数字，引导关注公众号"),
]


def collect_rewrite_annotations(slug: str) -> list[str]:
    """从 published/ 下各平台文件收集批注，每条前缀加 [平台] 便于 claude 定位。"""
    pub_dir = CONTENT_ROOT / slug / "published"
    annotations: list[str] = []
    if pub_dir.exists():
        for f in sorted(pub_dir.glob("*.md")):
            platform = f.stem  # 公众号 / 知乎 / 小红书
            for a in extract_annotations(f):
                annotations.append(f"[{platform}] {a}")
    return annotations


def build_prompt(slug: str, annotations: list[str] | None = None) -> str:
    platforms_str = "\n".join(f"- {name}（{file}）：{spec}，最少 {min_words} 字" for name, file, min_words, spec in PLATFORMS)
    prompt = f"""你在 Agora 内容生产系统里。任务：把 `{slug}` 的正文初稿改写成 3 个平台版本。

## 必读
1. `content/{slug}/drafts/v1.md` — 正文初稿（改写源）
2. `brain/wechat/SKILL.md` — 公众号写作规范
3. `brain/xiaohongshu/SKILL.md` — 小红书改写规范
4. `brain/pipeline/guides/writing-style.md` — 写作风格约束（禁词、句式、AI 味自检）—— **所有平台版本都要过**
5. `brain/pipeline/guides/anti-patterns.md` — 已知反面案例（**逐条对照，产出不得违反任何 AP-NNN**）

## 严格约束
- **只动 `content/{slug}/published/` 下的文件**。不要碰 drafts/、不要碰其他 slug。
- **不要改写观点、不要加料**——只做格式/风格转换，原稿的事实和立场必须保留。
- 知乎版 = 公众号版的搬运（不是重写）。
- 小红书版 = 拆条成 3-5 张卡片（每卡 < 300 字 + 1 句钩子标题）。
- **逐条对照 anti-patterns.md**：产出不得违反任何 AP-NNN（如 AP-001 三段排比 = AI 味），自检命中就改。

## 产出（写到 content/{slug}/published/）
{platforms_str}

每个文件 frontmatter 含：slug/platform/status=scheduled/converted_at=今天。

**小红书版必须严格按 `brain/xiaohongshu/SKILL.md` Step 10 发布清单结构产出**（不只是 Card 内容，否则 render.py 渲染不了、发布缺件）：
1. frontmatter（加 `structure`/`cards` 字段）
2. 发布状态 checklist
3. 卡片图片引用表（`![](../assets/NN.png)` × N）
4. 小红书标题（≤20 字，前 10 字含关键词）
5. 正文（App 文字区摘要，30-80 字）
6. 标签（8-15 个，大词+精准词）
7. 评论区置顶
8. `<!-- CARD_CONTENT_START -->` ~ `<!-- CARD_CONTENT_END -->`（卡片内容，每卡 `---` 分隔，render.py 渲染用；标签放末尾但不渲染到图）

完成后回复：REWRITE_DONE {slug}
"""
    if annotations:
        prompt += revision_block(slug, annotations, "published/", "REWRITE_REVISED")
    return prompt


def count_chinese_chars(text: str) -> int:
    """粗略字数：中文字符 + 英文词。"""
    chinese = len(re.findall(r"[一-鿿]", text))
    english_words = len(re.findall(r"[a-zA-Z]+", text))
    return chinese + english_words


def validate(slug: str, revision_mode: bool = False) -> tuple[bool, list[str]]:
    problems: list[str] = []
    pub_dir = CONTENT_ROOT / slug / "published"
    if not pub_dir.exists():
        return False, [f"published/ 目录未生成"]
    for name, file, min_words, _ in PLATFORMS:
        path = pub_dir / file
        if not path.exists():
            problems.append(f"{file} 未生成")
            continue
        text = path.read_text(encoding="utf-8")
        # 修订模式：批注应该被清除
        if revision_mode and has_uncleared_annotations(text):
            problems.append(f"{file} 批注标记未清除")
        chars = count_chinese_chars(text)
        if chars < min_words:
            problems.append(f"{file} 字数 {chars}（要求 ≥ {min_words}）")
    return (not problems), problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="run_rewrite", description="自动多平台改写（claude -p）")
    parser.add_argument("--slug", required=True)
    parser.add_argument("--revision", action="store_true", help="带批注重跑（自动检测，一般不用手动指定）")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    slug = args.slug
    if not (CONTENT_ROOT / slug / "drafts" / "v1.md").exists():
        print(f"❌ drafts/v1.md 不存在：content/{slug}/drafts/v1.md（改写需要正文初稿）")
        return 1

    # 自动检测批注：published/ 下任一平台文件有批注 = 修订模式
    annotations = collect_rewrite_annotations(slug)
    revision_mode = args.revision or bool(annotations)
    if revision_mode and not annotations:
        print(f"⚠️  修订模式但没检测到批注（在 published/下文件写 <!-- 改：xxx --> 或 > [!rev]）。将正常重跑。")

    if args.dry_run:
        print("=== PROMPT ==="); print(build_prompt(slug, annotations)); return 0

    pub_dir = CONTENT_ROOT / slug / "published"
    if pub_dir.exists() and any(pub_dir.glob("*.md")) and not revision_mode and not args.force:
        print(f"⏭️  published/ 已有改写版本，跳过（用 --force 重跑，或在 published/文件写批注带批注改）"); return 0

    mode = "带批注重跑" if revision_mode else "首次生成"
    print(f"▶ 多平台改写 {mode}（slug={slug}）" + (f"，批注 {len(annotations)} 条" if annotations else ""))
    code, out, err = run_claude(build_prompt(slug, annotations), timeout=TIMEOUT_SEC)
    if code != 0:
        print(f"❌ claude 失败（exit {code}）：{err[:200]}"); return 1

    ok, problems = validate(slug, revision_mode)
    if ok:
        print(f"✅ 三平台改写 {mode}完成，字数校验通过\n   {out.strip()[:150]}")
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
