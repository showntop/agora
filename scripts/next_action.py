#!/usr/bin/env python3
"""生成"下一步行动"待办表，直接写进 content/Home.md 的待办区。

扫描所有选题，按 slug 聚合（不按文件），用每个选题"最靠后的文件 status"
判定它处于哪一步，输出对应的下一步行动。结果写到 Home.md 的
<!-- AGORA_TODO_START/END --> 标记之间。

解决 status 漂移：一个选题的 idea/research/proposal/draft 可能有不同 status，
以"最靠后"的为准（最靠后 = 进展最远，代表选题真实位置）。

用法：python3 scripts/next_action.py（watcher 每次扫描后自动调用）
"""

from __future__ import annotations

import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from agora import parse_markdown, get_field  # type: ignore

ROOT = SCRIPTS_DIR.parent
CONTENT_ROOT = ROOT / "content"
HOME_PATH = CONTENT_ROOT / "Home.md"

# 阶段优先级（越靠后进展越远）。用于判定一个选题"最远走到哪"。
STAGE_ORDER = [
    "ideas", "idea", "research", "research_done",
    "proposed", "confirmed", "outlines_ready", "drafting", "draft",
    "review", "scheduled", "published", "archived",
]
# 规范化别名
STAGE_NORMALIZE = {"idea": "ideas", "draft": "drafting"}

# 每个阶段 → 点链接该跳到哪个文件（review 哪个文件）
STAGE_TARGET_FILE = {
    "ideas": "idea.md",
    "idea": "idea.md",
    "research_done": "research.md",
    "proposed": "proposal.md",
    "confirmed": "outlines.md",      # 大纲生成中/已生成，review outlines
    "outlines_ready": "outlines.md",  # 选大纲，review outlines
    "drafting": "drafts/v1.md",       # 写正文
    "draft": "drafts/v1.md",
    "scheduled": "published/公众号.md",
    "published": "published/公众号.md",
}

# 每个阶段 → 下一步行动（emoji 便于扫读）
# kind: done(完成) / wait_user(等你) / wait_agent(等我) / auto(后台跑) / blocked(卡住)
ACTIONS = {
    "ideas":        ("💡", "wait_user", "review 选题值不值得做 → 改 idea.md status 为 `research`"),
    "research":     ("🔍", "auto",      "后台自动跑信息收集（watcher）→ 等它生成 research.md"),
    "research_done":("📝", "wait_agent","该出 proposal 了（策略判断）→ 在对话里说「出 proposal {slug}」"),
    "proposed":     ("👀", "wait_user", "review proposal 核心论点 → 改 proposal.md status 为 `confirmed`"),
    "confirmed":    ("📋", "auto",      "后台自动生成 3 版大纲（watcher）→ 等它生成 outlines.md"),
    "outlines_ready": ("📋", "wait_user", "大纲已生成 → review outlines.md 选 1 版 → 改 status 为 drafting"),
    "drafting":     ("✍️", "wait_user", "写正文 drafts/v1.md（创作，需要你）"),
    "review":       ("🔄", "auto",      "后台自动改写多平台（watcher）→ 等它生成 published/"),
    "scheduled":    ("📢", "wait_user", "确认发布 → 发布后改 status 为 `published`"),
    "published":    ("📊", "wait_user", "回填数据：`agora.py sync-metrics {slug} <平台>`"),
    "archived":     ("📦", "done",      "已归档（否决或完结）"),
}


def stage_rank(status: str) -> int:
    status = STAGE_NORMALIZE.get(status, status)
    try:
        return STAGE_ORDER.index(status)
    except ValueError:
        return -1  # 未知状态排最前


def slug_files(slug_dir: Path) -> list[tuple[str, str]]:
    """返回 [(文件名, status), ...] 按阶段顺序。"""
    result = []
    for name in ("idea.md", "research.md", "proposal.md", "outlines.md"):
        p = slug_dir / name
        if p.exists():
            try:
                doc = parse_markdown(p)
                result.append((name, str(get_field(doc, "status", "")).strip()))
            except Exception:
                result.append((name, ""))
    if (slug_dir / "drafts").exists():
        for d in sorted((slug_dir / "drafts").glob("*.md")):
            try:
                doc = parse_markdown(d)
                result.append((f"drafts/{d.name}", str(get_field(doc, "status", "")).strip()))
            except Exception:
                result.append((f"drafts/{d.name}", ""))
    if (slug_dir / "published").exists():
        for d in sorted((slug_dir / "published").glob("*.md")):
            try:
                doc = parse_markdown(d)
                result.append((f"published/{d.name}", str(get_field(doc, "status", "")).strip()))
            except Exception:
                pass
    return result


def slug_stage(files: list[tuple[str, str]]) -> str:
    """选题最靠后的 status。"""
    best_rank = -1
    best = "ideas"
    for _, status in files:
        if not status:
            continue
        r = stage_rank(status)
        if r > best_rank:
            best_rank = r
            best = STAGE_NORMALIZE.get(status, status)
    return best


def slug_title(slug_dir: Path) -> str:
    for name in ("idea.md", "research.md", "proposal.md"):
        p = slug_dir / name
        if p.exists():
            try:
                doc = parse_markdown(p)
                t = get_field(doc, "title", "")
                if t:
                    return str(t).strip().strip('"').strip("'")
            except Exception:
                pass
    return slug_dir.name


def main() -> int:
    rows: list[tuple[str, str, str, str, str]] = []  # (slug, title, stage, emoji_action, kind)
    for slug_dir in sorted(CONTENT_ROOT.iterdir()):
        if not slug_dir.is_dir() or slug_dir.name.startswith(("_", ".")):
            continue
        files = slug_files(slug_dir)
        if not files:
            continue
        stage = slug_stage(files)
        title = slug_title(slug_dir)
        action = ACTIONS.get(stage, ("❓", "blocked", f"未知阶段 {stage!r}，需人工看"))
        rows.append((slug_dir.name, title, stage, action, slug_dir.name))

    # 排序：只保留 wait_user（需要你做的），其余过滤掉
    todo_rows = [r for r in rows if r[3][1] == "wait_user"]
    todo_rows.sort(key=lambda r: r[0])

    # 生成待办表内容（纯表格行，不含文件头）
    if not todo_rows:
        todo_block = ["🎉 **没有待办。** 后台该跑的在跑，跑完会弹通知提醒你。"]
    else:
        todo_block = [f"**{len(todo_rows)} 项待处理：**", "", "| 选题 | 待办 | 详情 |", "|------|------|------|"]
        for slug, title, stage, (emoji, kind, action), _ in todo_rows:
            action_text = action.replace("{slug}", slug)
            short_title = title if len(title) <= 24 else title[:23] + "…"
            target = STAGE_TARGET_FILE.get(stage, "idea.md")
            target_name = target.split("/")[-1].replace(".md", "")
            # 标准 markdown 链接，避开 wiki link 的 | 和表格列冲突
            link = f"[→ {target_name}]({slug}/{target})"
            todo_block.append(f"| {short_title} | {emoji} {action_text} | {link} |")

    # 直接更新 Home.md 的待办区（AGORA_TODO_START/END 之间）
    if HOME_PATH.exists():
        home_text = HOME_PATH.read_text(encoding="utf-8")
        start_marker = "<!-- AGORA_TODO_START -->"
        end_marker = "<!-- AGORA_TODO_END -->"
        if start_marker in home_text and end_marker in home_text:
            prefix = home_text.split(start_marker)[0]
            suffix = home_text.split(end_marker)[1]
            block = start_marker + "\n<!-- 待办表由 next_action.py 自动生成，勿手改 -->\n\n" + "\n".join(todo_block) + "\n\n" + end_marker
            HOME_PATH.write_text(prefix + block + suffix, encoding="utf-8")
            print(f"✓ 更新 Home.md 待办区（{len(todo_rows)} 项待办）")
        else:
            print("⚠️ Home.md 里没找到 AGORA_TODO_START/END 标记，未更新")
    else:
        print("⚠️ Home.md 不存在")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
