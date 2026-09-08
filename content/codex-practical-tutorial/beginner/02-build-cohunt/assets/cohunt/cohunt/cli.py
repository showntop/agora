from __future__ import annotations

import sys
from pathlib import Path

from cohunt.card import build_card, render_card
from cohunt.loader import SampleError, load_idea, load_samples

MISSING_SAMPLES = "缺少样本，无法判断"


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print("用法：python -m cohunt <idea.md> <samples目录>", file=sys.stderr)
        return 2
    idea_path = Path(argv[1])
    samples_dir = Path(argv[2])
    if not idea_path.is_file():
        print(f"找不到想法文件：{idea_path}", file=sys.stderr)
        return 2
    if not samples_dir.is_dir():
        print(f"找不到摘录目录：{samples_dir}", file=sys.stderr)
        return 2
    try:
        samples = load_samples(samples_dir)
    except SampleError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if not samples:
        print(MISSING_SAMPLES)
        return 1
    print(render_card(build_card(load_idea(idea_path), samples)), end="")
    return 0


def run() -> None:
    raise SystemExit(main(sys.argv))
