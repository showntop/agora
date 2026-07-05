#!/usr/bin/env python3
"""Agora 守护脚本（watcher）——纯 status 流转驱动版。

常驻后台，每 60 秒扫描 content/*/ 下 frontmatter 的 `status` 字段。
检测到 status **变化**（和上次快照不同）时，按映射表触发动作。

设计：status 既是"现在在哪"也是"指挥系统"的信号。
  你手动改 status = 你在指挥。watcher 看到 status 变化 → 跑对应自动环节。
  跑完 watcher 把 status 推到下一站（或不推，留给你判断的环节）。

状态 → 动作映射（详见 brain/watcher-contract.md）：
  idea.md 进入 `research`            → 自动 run_research.py
  proposal.md 进入 `confirmed`       → 自动 run_outline.py（生成 3 版大纲）
  drafts/v1.md 进入 `review`         → 自动 run_rewrite.py（多平台改写）
  任何文件进入 `archived`            → 归档（标记，不动物理位置）
  其他状态变化                       → 只记日志（判断环节，等你在对话推进）

快照：content/_inbox/.watcher-state.json 记录每个文件上次见到的 status。
首次见到某文件 = 不触发（避免启动时把全部历史 status 当成变化）。

用法：
  python3 scripts/watcher.py            # 前台常驻
  python3 scripts/watcher.py --once     # 扫一轮退出
  python3 scripts/watcher.py --reset    # 清空快照（下次启动全部当首次见）
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SCRIPTS_DIR))
from agora import parse_markdown, set_field, get_field, dump_markdown  # type: ignore

ROOT = SCRIPTS_DIR.parent
CONTENT_ROOT = ROOT / "content"
INBOX_ROOT = CONTENT_ROOT / "_inbox"
LOG_PATH = INBOX_ROOT / "watcher.log"
STATE_PATH = INBOX_ROOT / ".watcher-state.json"

# status 进入某值 → (动作类型, 动作参数)
# auto: 跑 run_*.py；notify: 只通知；archive: 归档
# 触发还依赖文件名（idea.md / proposal.md / drafts/*.md）
TRANSITIONS = {
    # (file_pattern, new_status) → action
    ("idea", "research"): ("auto", "run_research.py"),
    ("proposal", "confirmed"): ("auto", "run_outline.py"),
    ("draft", "review"): ("auto", "run_rewrite.py"),
}
# 这些 status 变化值得通知你（判断环节，等你在场）
NOTIFY_STATUSES = {
    "research_done": "research 完成，该出 proposal（策略判断，在对话推进）",
    "proposed": "proposal 已生成，请 review 核心论点",
    "outlines_ready": "3 版大纲已生成，请选 1 版（在对话里）",
    "drafting": "大纲已选定，该写正文（创作，留你）",
    "scheduled": "已就绪待发布（发布确认留你）",
    "published": "已发布，记得回填数据（agora.py sync-metrics）",
}


def log(message: str) -> None:
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{ts}] {message}"
    INBOX_ROOT.mkdir(parents=True, exist_ok=True)
    with LOG_PATH.open("a", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line, flush=True)


def notify(title: str, message: str) -> None:
    try:
        script = (
            "on run argv\n"
            "  display notification (item 2 of argv) with title (item 1 of argv)\n"
            "end run\n"
        )
        subprocess.run(["osascript", "-e", script, title, message], check=False, timeout=5)
    except Exception:
        log(f"[notify 失败] {title}: {message}")


def load_state() -> dict[str, str]:
    """加载快照：{文件相对路径: 上次见到的 status}"""
    if not STATE_PATH.exists():
        return {}
    try:
        return json.loads(STATE_PATH.read_text(encoding="utf-8"))
    except Exception:
        return {}


def save_state(state: dict[str, str]) -> None:
    INBOX_ROOT.mkdir(parents=True, exist_ok=True)
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def _refresh_next_action() -> None:
    """每次扫描后刷新 Home.md 的待办区。失败不阻塞主循环。"""
    try:
        subprocess.run(
            [sys.executable, str(SCRIPTS_DIR / "next_action.py")],
            cwd=ROOT, capture_output=True, text=True, timeout=15,
        )
    except Exception as exc:
        log(f"刷新待办清单失败（忽略）：{exc}")


def file_key(path: Path) -> str:
    """快照用的相对路径键。"""
    try:
        return str(path.relative_to(CONTENT_ROOT))
    except ValueError:
        return str(path)


def file_pattern_of(path: Path) -> str:
    """idea.md → 'idea'；proposal.md → 'proposal'；drafts/v1.md → 'draft'。"""
    name = path.stem  # 不含扩展名
    if name in ("idea", "research", "proposal"):
        return name
    if path.parent.name == "drafts":
        return "draft"
    if path.parent.name == "published":
        return "published"
    return name


def scan_files() -> list[tuple[Path, str, str]]:
    """扫所有 content/{slug}/ 下的关键文件。返回 [(path, file_pattern, status), ...]"""
    results: list[tuple[Path, str, str]] = []
    if not CONTENT_ROOT.exists():
        return results
    for slug_dir in sorted(CONTENT_ROOT.iterdir()):
        if not slug_dir.is_dir() or slug_dir.name.startswith(("_", ".")):
            continue
        candidates = [
            slug_dir / "idea.md",
            slug_dir / "research.md",
            slug_dir / "proposal.md",
        ]
        if (slug_dir / "drafts").exists():
            candidates.extend(sorted((slug_dir / "drafts").glob("*.md")))
        for path in candidates:
            if not path.exists():
                continue
            try:
                doc = parse_markdown(path)
            except Exception:
                continue
            status = str(get_field(doc, "status", "")).strip()
            results.append((path, file_pattern_of(path), status))
    return results


def run_auto(slug: str, script: str) -> bool:
    script_path = SCRIPTS_DIR / script
    if not script_path.exists():
        msg = f"自动脚本不存在：{script}（{slug}）"
        log(f"  ⚠️ {msg}")
        notify("Agora · 环节未就绪", msg)
        return False
    log(f"  → 自动跑 {script} (slug={slug})")
    try:
        result = subprocess.run(
            [sys.executable, str(script_path), "--slug", slug],
            cwd=ROOT, capture_output=True, text=True, timeout=600,
        )
    except subprocess.TimeoutExpired:
        log(f"  ✗ {script} 超时（>10min）")
        notify("Agora · 环节超时", f"{slug} 的 {script} 超 10 分钟")
        return False
    if result.returncode == 0:
        log(f"  ✓ {script} 完成\n    {result.stdout.strip()[:200]}")
        notify("Agora · 环节完成", f"{slug} → {script} 跑完，请 review")
        return True
    err = (result.stderr or result.stdout).strip()[:200]
    log(f"  ✗ {script} 失败（exit {result.returncode}）\n    {err}")
    notify("Agora · 环节失败", f"{slug} 的 {script} 失败：{err[:80]}")
    return False


def handle_transition(path: Path, pattern: str, new_status: str, old_status: str, slug: str) -> None:
    """处理一个 status 变化。"""
    log(f"status 变化: {slug}/{path.name}  {old_status or '(首次)'} → {new_status}")

    # archived：归档（只通知，状态已经是 archived 了）
    if new_status == "archived":
        notify("Agora · 选题已归档", f"{slug} → archived")
        return

    # 自动动作
    action = TRANSITIONS.get((pattern, new_status))
    if action:
        kind, payload = action
        if kind == "auto":
            run_auto(slug, payload)
        return

    # 通知动作（判断环节）
    if new_status in NOTIFY_STATUSES:
        msg = NOTIFY_STATUSES[new_status]
        notify("Agora · 需要你介入", f"{slug}: {msg}")
        log(f"  → 通知：{msg}")
        return

    # 其他变化：只记日志，不动作
    log(f"  → 仅记录（{pattern}/{new_status} 无自动动作）")


def scan_once(state: dict[str, str]) -> dict[str, str]:
    """扫一轮，返回更新后的 state。"""
    files = scan_files()
    current_keys = set()
    for path, pattern, status in files:
        key = file_key(path)
        current_keys.add(key)
        old = state.get(key)
        # 首次见到，或 status 没变 → 不触发
        if old is None:
            state[key] = status  # 记下，下次变化才触发
            continue
        if old == status:
            continue
        # status 变了 → 处理
        slug = path.parent.parent.name if path.parent.name in ("drafts", "published") else path.parent.name
        try:
            handle_transition(path, pattern, status, old, slug)
        except Exception as exc:
            log(f"  ✗ 处理 {key} 出错：{exc}")
            notify("Agora · watcher 出错", f"{path.name}: {exc!s:.80}")
        state[key] = status  # 无论成败，更新快照

    # 清理已删除文件的快照
    for key in list(state.keys()):
        if key not in current_keys:
            del state[key]
    return state


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="watcher", description="Agora 守护脚本（status 流转驱动）")
    parser.add_argument("--once", action="store_true", help="扫一轮退出")
    parser.add_argument("--interval", type=int, default=60, help="轮询间隔秒数，默认 60")
    parser.add_argument("--reset", action="store_true", help="清空快照（下次启动全部当首次见，不触发）")
    args = parser.parse_args(argv)

    if args.reset:
        STATE_PATH.unlink(missing_ok=True)
        log("快照已清空")
        return 0

    state = load_state()
    log(f"watcher 启动（{'单次' if args.once else f'每 {args.interval}s'}），快照 {len(state)} 个文件")

    if args.once:
        state = scan_once(state)
        save_state(state)
        _refresh_next_action()
        log("单次扫描完成")
        return 0

    while True:
        try:
            state = scan_once(state)
            save_state(state)
            _refresh_next_action()
        except Exception as exc:
            log(f"扫描异常（已吞掉继续）：{exc}")
        time.sleep(args.interval)


if __name__ == "__main__":
    raise SystemExit(main())
