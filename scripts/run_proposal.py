#!/usr/bin/env python3
"""自动 proposal 生成（工作流 3，claude -p headless 封装）。

由 watcher.py 检测到 (research → research_done) 或 needs_revision 时调用。
基于 research.md 出 proposal 草稿：核心论点 + 2-3 角度（过三道筛子）+ 爆款策略。

支持批注循环：若 proposal.md 已存在且含 `<!-- 改：xxx -->` 或 `> [!rev]` 标记，
把整段批注作为修订指令传给 claude，让它按批注改而不是重写。

护栏：--allowedTools Read,Write,Edit,WebSearch，目录锁定。
用法：
  python3 scripts/run_proposal.py --slug xxx
  python3 scripts/run_proposal.py --slug xxx --revision  # 带批注重跑
"""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_ROOT = ROOT / "content"
ALLOWED_TOOLS = "Read,Write,Edit,WebSearch"
TIMEOUT_SEC = 600


def extract_annotations(path: Path) -> list[str]:
    """从 markdown 文件提取批注。返回批注指令列表。"""
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    notes: list[str] = []
    # 行内：<!-- 改：xxx --> 或 <!-- 改 xxx -->
    for m in re.finditer(r"<!--\s*改[:：]?\s*(.+?)-->", text):
        notes.append(m.group(1).strip())
    # callout：> [!rev] xxx
    for m in re.finditer(r"^>\s*\[!rev\]\s*(.+)$", text, re.MULTILINE):
        notes.append(m.group(1).strip())
    return notes


def build_prompt(slug: str, annotations: list[str]) -> str:
    revision_mode = bool(annotations)
    if revision_mode:
        ann_block = "\n".join(f"- {n}" for n in annotations)
        return f"""你在 Agora 内容生产系统里。任务：**按用户的批注修订** `content/{slug}/proposal.md`，不要重写。

## 必读
1. `content/{slug}/proposal.md` — 当前 proposal（含用户批注）
2. `content/{slug}/research.md` — 事实基础（修订不能违背事实）

## 用户批注（必须逐条响应）
{ann_block}

## 严格约束
- **只动 `content/{slug}/proposal.md`**。
- **按批注改**，不重写未提及的部分。
- **改完后清除所有批注标记**（`<!-- 改：xxx -->` 和 `> [!rev] xxx`），保持文件干净。
- 仍要过 `brain/pipeline/guides/research.md` 的角度质量过滤器（有冲突 / 去 buzzword / 能一句话转述）。
- status 改回 `proposed`（已修订待 review）。

完成后回复：PROPOSAL_REVISED {slug}
"""
    # 首次生成
    return f"""你在 Agora 内容生产系统里。任务：为选题 `{slug}` 出 **proposal 草稿**（核心论点 + 差异化角度），写到 proposal.md。

## 必读
1. `content/{slug}/research.md` — 事实盘点 + 「评论区未满足需求」（你的角度弹药）
2. `content/{slug}/idea.md` — 标题、栏目、卖点
3. `brain/pipeline/guides/research.md` — 模块 3-6 结构 + **角度质量过滤器三道筛子**（必须过）

## 严格约束
- **只动 `content/{slug}/proposal.md`**。不改 research.md。
- **只做判断类产出**（模块 3-6）：核心论点、差异化切入点、爆款策略、受众平台、风险评估。
- **每个角度必须过三道筛子**：有具体冲突 / 去 buzzword 还剩东西 / 读者能一句话转述。
- **不写正文**（那是 drafting 阶段）。
- 把 idea.md 的 status 改为 `proposed`。

## 产出
创建 `content/{slug}/proposal.md`（frontmatter: slug/title/column/created/related_idea/related_research/status=proposed）：
- 模块 3：核心论点（一句话亮立场）+ 2-3 个差异化角度（每个含：为什么别人没做/你的独特优势/读者 Aha 时刻）
- 模块 4：爆款策略（情绪钩子/数字冲击点/标题方向/开头 hook/传播路径）
- 模块 5：目标受众与首发平台
- 模块 6：风险评估（技术准确性/时效性/争议性/信息源可靠性）

完成后回复：PROPOSAL_DONE {slug}
"""


def run_claude(prompt: str) -> tuple[int, str, str]:
    try:
        result = subprocess.run(
            ["claude", "-p", prompt, "--allowedTools", ALLOWED_TOOLS],
            cwd=ROOT, capture_output=True, text=True, timeout=TIMEOUT_SEC,
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", f"超时（>{TIMEOUT_SEC}s）"
    except FileNotFoundError:
        return -2, "", "claude 命令找不到"


def validate(slug: str) -> tuple[bool, list[str]]:
    problems: list[str] = []
    path = CONTENT_ROOT / slug / "proposal.md"
    if not path.exists():
        return False, ["proposal.md 未生成"]
    text = path.read_text(encoding="utf-8")
    # 必须有核心论点段
    if "核心论点" not in text and "核心论" not in text:
        problems.append("缺核心论点段")
    # 至少 2 个角度（粗略数"角度 N"或"切入点"）
    angles = len(re.findall(r"角度\s*\d|切入点", text))
    if angles < 2:
        problems.append(f"只检测到 {angles} 个角度（要求 ≥ 2）")
    # 修订模式：批注应该被清除
    if "<!-- 改" in text or "[!rev]" in text:
        problems.append("批注标记未清除")
    return (not problems), problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="run_proposal", description="自动 proposal 生成（claude -p）")
    parser.add_argument("--slug", required=True)
    parser.add_argument("--revision", action="store_true", help="带批注重跑（自动检测，一般不用手动指定）")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args(argv)

    slug = args.slug
    proposal_path = CONTENT_ROOT / slug / "proposal.md"
    if not (CONTENT_ROOT / slug / "research.md").exists():
        print(f"❌ research.md 不存在：content/{slug}/research.md（proposal 要基于 research）")
        return 1

    # 自动检测批注：proposal.md 已存在 + 有批注 = 修订模式
    annotations = extract_annotations(proposal_path)
    revision_mode = args.revision or bool(annotations)
    if revision_mode and not annotations:
        print(f"⚠️  修订模式但没检测到批注（<!-- 改：xxx --> 或 > [!rev]）。将正常重跑。")

    if args.dry_run:
        print("=== PROMPT ==="); print(build_prompt(slug, annotations)); return 0

    # 首次生成且已存在：除非 --force，跳过
    if proposal_path.exists() and not revision_mode and not args.force:
        print(f"⏭️  proposal.md 已存在，跳过（用 --force 重跑，或写批注 + status: needs_revision 带批注改）")
        return 0

    mode = "带批注重跑" if revision_mode else "首次生成"
    print(f"▶ proposal {mode}（slug={slug}）" + (f"，批注 {len(annotations)} 条" if annotations else ""))

    code, out, err = run_claude(build_prompt(slug, annotations))
    if code != 0:
        print(f"❌ claude 失败（exit {code}）：{err[:200]}"); return 1

    ok, problems = validate(slug)
    if ok:
        print(f"✅ proposal {mode}完成，校验通过\n   {out.strip()[:150]}")
        return 0

    print(f"⚠️  首次校验未通过：{problems}，重跑一次...")
    code, out, err = run_claude(build_prompt(slug, annotations))
    if code != 0:
        print(f"❌ 重跑失败：{err[:200]}"); return 1
    ok, problems = validate(slug)
    if ok:
        print(f"✅ 重跑后通过"); return 0
    print(f"❌ 重跑仍不达标，需人工。问题：{problems}"); return 2


if __name__ == "__main__":
    raise SystemExit(main())
