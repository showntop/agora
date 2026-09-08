from __future__ import annotations

from pathlib import Path

from cohunt.models import LANES, Idea, Sample


class SampleError(ValueError):
    pass


def load_idea(path: Path) -> Idea:
    text = path.read_text(encoding="utf-8")
    title = "未命名想法"
    for line in text.splitlines():
        if line.startswith("# "):
            title = line[2:].strip()
            break
    return Idea(title=title, body=text)


def parse_sample(path: Path) -> Sample:
    lines = path.read_text(encoding="utf-8").splitlines()
    meta: dict[str, str] = {}
    body: list[str] = []
    in_body = False
    for line in lines:
        if not in_body and line.startswith("编号："):
            meta["id"] = line.split("：", 1)[1].strip()
        elif not in_body and line.startswith("来源："):
            meta["url"] = line.split("：", 1)[1].strip()
        elif not in_body and line.startswith("分栏："):
            meta["lane"] = line.split("：", 1)[1].strip()
        else:
            in_body = True
            body.append(line)
    if "id" not in meta or "lane" not in meta:
        raise SampleError(f"{path.name} 缺少编号或分栏")
    if meta["lane"] not in LANES:
        raise SampleError(f"{path.name} 的分栏必须是 {' / '.join(LANES)}")
    return Sample(
        id=meta["id"],
        url=meta.get("url", ""),
        lane=meta["lane"],
        text="\n".join(body).strip(),
    )


def load_samples(samples_dir: Path) -> list[Sample]:
    files = sorted(p for p in samples_dir.glob("*.md") if p.is_file())
    return [parse_sample(p) for p in files]
