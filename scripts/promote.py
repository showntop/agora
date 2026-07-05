#!/usr/bin/env python3
"""Agora 候选晋升脚本（阶段 1）。

把 content/_inbox/candidates-{date}.md 里的某个候选，晋升为正式选题
content/{slug}/idea.md，按 brain/pipeline/templates/idea.md 契约生成。
候选晋升后从 _inbox/ 归档到 _inbox/archive/{YYYY-MM}/。

触发方式（阶段 1）：
  手动命令行：
    python3 scripts/promote.py --candidate _inbox/archive/2026-07/candidates-2026-07-05.md --n 2
  或从最新候选文件 + 编号：
    python3 scripts/promote.py --latest --n 2

触发方式（阶段 2，见 docs/Obsidian工作台自动化.md）：
  QuickAdd 在 Obsidian 里写一个 trigger 文件（slug + 候选编号），
  守护进程轮询到 trigger → 调本脚本。trigger 格式见文末 TRIGGER 文档。

设计原则：
  - 不调 LLM。候选里的标题/栏目/角度是 Agent 在打分阶段已经写好的，这里只是搬运 + 契约化。
  - 复用 agora.py 的 frontmatter 风格（YAML，和 idea.md 模板一致）。
  - idempotent：如果 content/{slug}/idea.md 已存在，拒绝覆盖，提示用户。
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_ROOT = ROOT / "content"
INBOX_ROOT = CONTENT_ROOT / "_inbox"
ARCHIVE_ROOT = INBOX_ROOT / "archive"

# 5 个合法栏目（来自 docs/内容策略.md）
VALID_COLUMNS = {"Agent 实战复盘", "Agent 拆解", "工具测评", "Prompt 工程", "行业思考"}
DEFAULT_PLATFORM = "wechat"
DEFAULT_TARGET_OFFSET_DAYS = 7


def parse_candidate(path: Path, n: int) -> dict:
    """从 candidates-{date}.md 解析第 N 个候选。返回结构化字段。"""
    text = path.read_text(encoding="utf-8")
    # 匹配 "## 候选 N：标题" 开头的块（到下一个 "## " 或文件末尾）
    pattern = re.compile(rf"^##\s*候选\s*{n}\s*[：:]\s*(.+?)$(.*?)(?=^##\s*候选|\Z)", re.MULTILINE | re.DOTALL)
    match = pattern.search(text)
    if not match:
        # 列出文件里所有候选编号，帮用户定位
        all_nums = re.findall(r"^##\s*候选\s*(\d+)", text, re.MULTILINE)
        raise SystemExit(
            f"在 {path.name} 里找不到候选 {n}。"
            f"该文件包含的候选编号：{', '.join(all_nums) or '（无）'}"
        )

    title = match.group(1).strip()
    body = match.group(2)

    def field(name: str) -> str:
        # 匹配 "- **字段名**：值" 或 "- 字段名：值"
        m = re.search(rf"-\s*\**{name}\**\s*[：:]\s*(.+?)$", body, re.MULTILINE)
        return m.group(1).strip() if m else ""

    column = field("栏目") or "Agent 实战复盘"
    # 栏目可能带括号注释，如 "行业思考（也兼容 Agent 实战复盘）" → 取第一个
    column = re.split(r"[（(]", column)[0].strip()
    if column not in VALID_COLUMNS:
        # 容错：模糊匹配
        for valid in VALID_COLUMNS:
            if valid in column or column in valid:
                column = valid
                break
        else:
            print(f"⚠️ 栏目 {column!r} 不在 5 个合法栏目里，保留原文。", file=sys.stderr)

    heat_match = re.search(r"-\s*\**heat_score\**\s*[：:]\s*\*?\*?(\d+)", body, re.MULTILINE)
    heat = int(heat_match.group(1)) if heat_match else 5

    # 卖点、角度：取"一句话卖点"和"差异化角度"字段
    selling_point = field("一句话卖点")
    angle = field("差异化角度")

    # 关联信号（整段，用于热度评估的"我的独特视角"）
    sig_match = re.search(r"-\s*\**关联信号\**\s*[：:].*?(?=\n-\s*\*\*|\n---|\Z)", body, re.DOTALL)
    signals_block = sig_match.group(0) if sig_match else ""

    return {
        "title": title,
        "column": column,
        "heat_score": heat,
        "selling_point": selling_point,
        "angle": angle,
        "signals_block": signals_block,
        "source_file": path.name,
        "candidate_n": n,
    }


def slugify(title: str) -> str:
    """中文标题 → slug。优先用语义化的英文/拼音片段，无则用日期 fallback。"""
    # 去掉标点
    clean = re.sub(r"[^\w\s\-]", "", title, flags=re.UNICODE).strip()
    # 如果含英文词（如 llmack、langchain），用它们
    latin = re.findall(r"[a-zA-Z]{3,}", clean)
    if latin:
        slug = "-".join(w.lower() for w in latin[:3])
    else:
        # 纯中文：保守用候选关键词的拼音太复杂，这里用 "topic-" + 短哈希
        import hashlib
        slug = "topic-" + hashlib.md5(title.encode("utf-8")).hexdigest()[:6]
    return re.sub(r"-+", "-", slug).strip("-")


def build_idea_md(c: dict, target_date: date) -> str:
    """按 brain/pipeline/templates/idea.md 契约生成 idea.md 内容。"""
    # tags：从栏目 + 标题里的英文词抽
    tags = [c["column"]]
    for w in re.findall(r"[a-zA-Z]{3,}", c["title"]):
        if w.lower() not in [t.lower() for t in tags]:
            tags.append(w.lower())
        if len(tags) >= 6:
            break

    fm = [
        "---",
        f"title: {json.dumps(c['title'], ensure_ascii=False)}",
        "status: ideas",
        f"platform: {DEFAULT_PLATFORM}",
        f'column: "{c["column"]}"',
        f"target_date: {target_date.isoformat()}",
        f"tags: {tags}",
        f"heat_score: {c['heat_score']}",
        f'source: "_inbox/archive/{date.today().strftime('%Y-%m')}/{c["source_file"]}#候选{c["candidate_n"]}"',
        "---",
        "",
        f"# {c['title']}",
        "",
        "## 一句话卖点",
        "",
        c["selling_point"] or "（待补充）",
        "",
        "## 热度评估",
        f"- 搜索量：（待 research 阶段盘点）",
        f"- 竞品覆盖：（待 research 阶段盘点）",
        f"- 我的独特视角：{c['angle'] or '（待 proposal 阶段精化）'}",
        "",
        "## 差异化切入点（待 proposal 阶段精化）",
        c["angle"] or "（待补充）",
        "",
        f"> 关联信号（来自打分阶段）：{c['signals_block']}",
        "",
    ]
    return "\n".join(fm)


def notify(title: str, message: str) -> None:
    """macOS 原生通知。非 Mac 或失败则静默降级到 stdout。

    用 stdin 传整段 AppleScript，title/message 作为 AppleScript 字符串字面量，
    避免 -e 命令行参数的引号转义地狱（中文标点、引号、破折号都不再触发解析错误）。
    """
    try:
        script = (
            'on run argv\n'
            f'  display notification (item 2 of argv) with title (item 1 of argv)\n'
            'end run\n'
        )
        subprocess.run(
            ["osascript", "-e", script, title, message],
            check=False, timeout=5, input=None,
        )
    except Exception:
        print(f"[notify] {title}: {message}")


def find_latest_candidates_file() -> Path | None:
    """找 _inbox/ 或 _inbox/archive/ 下最新的 candidates-*.md。"""
    candidates = list(INBOX_ROOT.glob("candidates-*.md")) + list(ARCHIVE_ROOT.rglob("candidates-*.md"))
    if not candidates:
        return None
    return max(candidates, key=lambda p: p.name)


def promote(candidate_path: Path, n: int, slug_override: str | None = None) -> Path:
    c = parse_candidate(candidate_path, n)
    slug = slug_override or slugify(c["title"])
    slug_dir = CONTENT_ROOT / slug
    idea_path = slug_dir / "idea.md"

    if idea_path.exists():
        raise SystemExit(
            f"❌ {idea_path.relative_to(ROOT)} 已存在，拒绝覆盖。\n"
            f"   如要换 slug，加 --slug 自定义；如要重做，先删该目录。"
        )

    target_date = date.today() + timedelta(days=DEFAULT_TARGET_OFFSET_DAYS)
    content = build_idea_md(c, target_date)

    slug_dir.mkdir(parents=True, exist_ok=True)
    idea_path.write_text(content, encoding="utf-8")

    # 归档候选文件（如果还在 _inbox/ 根，移到 archive；已在 archive 则不动）
    if candidate_path.parent == INBOX_ROOT:
        archive_dir = ARCHIVE_ROOT / date.today().strftime("%Y-%m")
        archive_dir.mkdir(parents=True, exist_ok=True)
        candidate_path.rename(archive_dir / candidate_path.name)

    notify("Agora · 选题已晋升", f"{c['title']} → content/{slug}/idea.md")
    return idea_path


def run_trigger(trigger_path: Path) -> int:
    """阶段 2 入口：读 trigger 文件（QuickAdd 写），调 promote。
    trigger 格式（JSON）：
      {"candidate_file": "candidates-2026-07-05.md", "n": 2, "slug": null}
    """
    payload = json.loads(trigger_path.read_text(encoding="utf-8"))
    name = payload.get("candidate_file", "")
    n = int(payload.get("n", 0))
    slug = payload.get("slug")

    # 在 _inbox/ 和 archive/ 下找
    candidate_path = None
    for base in [INBOX_ROOT, ARCHIVE_ROOT]:
        p = base / name
        if p.exists():
            candidate_path = p
            break
        hits = list(base.rglob(name))
        if hits:
            candidate_path = hits[0]
            break
    if not candidate_path:
        raise SystemExit(f"trigger 指向的候选文件 {name!r} 找不到")

    if not n:
        raise SystemExit("trigger 缺少 n（候选编号）")

    idea_path = promote(candidate_path, n, slug)
    trigger_path.unlink()  # 消费完删除 trigger
    print(f"✅ trigger 已处理 → {idea_path.relative_to(ROOT)}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="promote", description="把候选选题晋升为正式 idea.md")
    parser.add_argument("--candidate", help="候选文件路径（相对 content/ 或绝对）")
    parser.add_argument("--latest", action="store_true", help="自动找最新的 candidates-*.md")
    parser.add_argument("--n", type=int, required=True, help="候选编号（1-5）")
    parser.add_argument("--slug", help="自定义 slug，不指定则从标题生成")
    parser.add_argument("--trigger", help="阶段2：从 trigger JSON 文件读取参数")
    args = parser.parse_args(argv)

    if args.trigger:
        return run_trigger(Path(args.trigger))

    if args.latest:
        candidate_path = find_latest_candidates_file()
        if not candidate_path:
            raise SystemExit("找不到任何 candidates-*.md 文件")
    elif args.candidate:
        p = Path(args.candidate)
        candidate_path = p if p.is_absolute() else CONTENT_ROOT / args.candidate
        if not candidate_path.exists():
            # 尝试相对 _inbox/
            candidate_path = INBOX_ROOT / args.candidate
        if not candidate_path.exists():
            raise SystemExit(f"候选文件不存在：{args.candidate}")
    else:
        parser.error("需要 --candidate <path> 或 --latest")
        return 2

    idea_path = promote(candidate_path, args.n, args.slug)
    print(f"✅ 已晋升 → {idea_path.relative_to(ROOT)}")
    print(f"   下一步：进入工作流 2（research）。在对话里说「跑 research {idea_path.parent.name}」。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
