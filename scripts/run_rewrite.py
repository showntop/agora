#!/usr/bin/env python3
"""自动多平台改写（工作流 7，claude -p headless 封装）。

由 watcher.py 在检测到 (review, approved) 时调用。
把 drafts/v1.md 正文改写成公众号版 / 知乎版 / 小红书版，写到 published/{平台}.md。
**全自动**（格式转换，确定性高），跑完字数校验。

护栏同前：--allowedTools Read,Write,Edit,WebSearch，目录锁定。

用法：
  python3 scripts/run_rewrite.py --slug llmack-vs-langchain
"""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_ROOT = ROOT / "content"
ALLOWED_TOOLS = "Read,Write,Edit,WebSearch"
TIMEOUT_SEC = 900  # 多平台改写量大，给 15 分钟

PLATFORMS = [
    ("公众号", "公众号.md", 2000, "深度长文，2000-4000 字，排版精美，文末留钩子"),
    ("知乎", "知乎.md", 1500, "公众号版 1:1 搬运，挑热门问题布局关键词"),
    ("小红书", "小红书.md", 300, "拆成 3-5 张图文卡片，突出踩坑/结论/数字，引导关注公众号"),
]


def build_prompt(slug: str) -> str:
    platforms_str = "\n".join(f"- {name}（{file}）：{spec}，最少 {min_words} 字" for name, file, min_words, spec in PLATFORMS)
    return f"""你在 Agora 内容生产系统里。任务：把 `{slug}` 的正文初稿改写成 3 个平台版本。

## 必读
1. `content/{slug}/drafts/v1.md` — 正文初稿（改写源）
2. `brain/wechat/SKILL.md` — 公众号写作规范
3. `brain/xiaohongshu/SKILL.md` — 小红书改写规范
4. `brain/pipeline/guides/writing-style.md` — 写作风格约束（禁词、句式、AI 味自检）—— **所有平台版本都要过**

## 严格约束
- **只动 `content/{slug}/published/` 下的文件**。不要碰 drafts/、不要碰其他 slug。
- **不要改写观点、不要加料**——只做格式/风格转换，原稿的事实和立场必须保留。
- 知乎版 = 公众号版的搬运（不是重写）。
- 小红书版 = 拆条成 3-5 张卡片（每卡 < 300 字 + 1 句钩子标题）。

## 产出（写到 content/{slug}/published/）
{platforms_str}

每个文件 frontmatter 含：slug/platform/status=scheduled/converted_at=今天。
完成后回复：REWRITE_DONE {slug}
"""


def run_claude(slug: str) -> tuple[int, str, str]:
    try:
        result = subprocess.run(
            ["claude", "-p", build_prompt(slug), "--allowedTools", ALLOWED_TOOLS],
            cwd=ROOT, capture_output=True, text=True, timeout=TIMEOUT_SEC,
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", f"超时（>{TIMEOUT_SEC}s）"
    except FileNotFoundError:
        return -2, "", "claude 命令找不到"


def count_chinese_chars(text: str) -> int:
    """粗略字数：中文字符 + 英文词。"""
    import re
    chinese = len(re.findall(r"[一-鿿]", text))
    english_words = len(re.findall(r"[a-zA-Z]+", text))
    return chinese + english_words


def validate(slug: str) -> tuple[bool, list[str]]:
    problems: list[str] = []
    pub_dir = CONTENT_ROOT / slug / "published"
    if not pub_dir.exists():
        return False, [f"published/ 目录未生成"]
    for name, file, min_words, _ in PLATFORMS:
        path = pub_dir / file
        if not path.exists():
            problems.append(f"{file} 未生成")
            continue
        chars = count_chinese_chars(path.read_text(encoding="utf-8"))
        if chars < min_words:
            problems.append(f"{file} 字数 {chars}（要求 ≥ {min_words}）")
    return (not problems), problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="run_rewrite", description="自动多平台改写（claude -p）")
    parser.add_argument("--slug", required=True)
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    slug = args.slug
    if not (CONTENT_ROOT / slug / "drafts" / "v1.md").exists():
        print(f"❌ drafts/v1.md 不存在：content/{slug}/drafts/v1.md（改写需要正文初稿）")
        return 1

    if args.dry_run:
        print("=== PROMPT ==="); print(build_prompt(slug)); return 0

    pub_dir = CONTENT_ROOT / slug / "published"
    if pub_dir.exists() and any(pub_dir.glob("*.md")) and not args.force:
        print(f"⏭️  published/ 已有改写版本，跳过（用 --force 重跑）"); return 0

    print(f"▶ 多平台改写（slug={slug}）...")
    code, out, err = run_claude(slug)
    if code != 0:
        print(f"❌ claude 失败（exit {code}）：{err[:200]}"); return 1

    ok, problems = validate(slug)
    if ok:
        print(f"✅ 三平台改写完成，字数校验通过\n   {out.strip()[:150]}")
        return 0

    print(f"⚠️  校验未通过：{problems}，重跑一次...")
    code, out, err = run_claude(slug)
    if code != 0:
        print(f"❌ 重跑失败：{err[:200]}"); return 1
    ok, problems = validate(slug)
    if ok:
        print(f"✅ 重跑后通过"); return 0
    print(f"❌ 重跑仍不达标，需人工。问题：{problems}"); return 2


if __name__ == "__main__":
    raise SystemExit(main())
