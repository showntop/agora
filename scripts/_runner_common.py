#!/usr/bin/env python3
"""run_*.py 执行器的共享基础：claude -p headless 调用 + 批注循环。

提取自 run_proposal.py，供 run_research / run_outline / run_rewrite / run_edit 共用，
兑现 brain/watcher-contract.md 声称的 needs_revision 批注循环
（此前全仓库只有 run_proposal.py 实现了 extract_annotations）。

护栏（所有执行器共用）：
  - --allowedTools Read,Write,Edit,WebSearch（不给 Bash / 其他 MCP）
  - 各执行器的 build_prompt 里写死"只动 content/{slug}/"
  - 幂等：产出已存在则跳过（除非 --force 或 revision 模式）
"""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_ROOT = ROOT / "content"
ALLOWED_TOOLS = "Read,Write,Edit,WebSearch"

# 批注标记正则：行内 <!-- 改：xxx --> / <!-- 改 xxx -->，callout > [!rev] xxx
_INLINE_RE = re.compile(r"<!--\s*改[:：]?\s*(.+?)-->")
_CALLOUT_RE = re.compile(r"^>\s*\[!rev\]\s*(.+)$", re.MULTILINE)


def extract_annotations(path: Path) -> list[str]:
    """从 markdown 文件提取批注指令，返回列表（空列表 = 无批注 / 文件不存在）。"""
    if not path.exists():
        return []
    text = path.read_text(encoding="utf-8")
    notes: list[str] = [m.group(1).strip() for m in _INLINE_RE.finditer(text)]
    notes += [m.group(1).strip() for m in _CALLOUT_RE.finditer(text)]
    return notes


def has_uncleared_annotations(text: str) -> bool:
    """文本里是否还有未清除的批注标记（validate 用）。"""
    return bool(_INLINE_RE.search(text)) or bool(_CALLOUT_RE.search(text))


def run_claude(prompt: str, timeout: int = 600, allowed_tools: str | None = None) -> tuple[int, str, str]:
    """调 claude -p headless。返回 (exit_code, stdout, stderr)。

    allowed_tools: 默认用 ALLOWED_TOOLS（Read,Write,Edit,WebSearch）。
    编辑 Agent 等不需联网的环节可传 "Read,Write,Edit" 收紧护栏。
    exit_code: 0 成功 / 非0 claude 自报错 / -1 超时 / -2 claude 未安装
    """
    tools = allowed_tools or ALLOWED_TOOLS
    try:
        result = subprocess.run(
            ["claude", "-p", prompt, "--allowedTools", tools],
            cwd=ROOT, capture_output=True, text=True, timeout=timeout,
        )
        return result.returncode, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return -1, "", f"超时（>{timeout}s）"
    except FileNotFoundError:
        return -2, "", "claude 命令找不到（需安装 Claude Code CLI）"


def revision_block(slug: str, annotations: list[str], target_file: str, done_sentinel: str) -> str:
    """构造批注修订指令段，供各执行器的 build_prompt 在检测到批注时追加。

    用法（在 build_prompt 末尾）：
        if annotations:
            prompt += revision_block(slug, annotations, "research.md", "RESEARCH_REVISED")
        return prompt

    target_file: 相对 content/{slug}/ 的目标文件名
    done_sentinel: 修订完成回复标记
    """
    ann_block = "\n".join(f"- {n}" for n in annotations)
    return (
        "\n\n## ⚠️ 本次是按用户批注修订（不是首次生成）\n"
        f"- **按下面批注改 `content/{slug}/{target_file}`，不要重写未提及的部分。**\n"
        "- **改完后清除所有批注标记**（`<!-- 改：xxx -->` 和 `> [!rev] xxx`），保持文件干净。\n"
        "- 仍要过该环节的方法论约束（不改事实、不越界）。\n\n"
        "## 用户批注（必须逐条响应）\n"
        f"{ann_block}\n\n"
        f"完成后回复一行：{done_sentinel} {slug}\n"
    )
