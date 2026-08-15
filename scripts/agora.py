#!/usr/bin/env python3
"""Agora 内容状态机 CLI。

这个工具先解决三件事：
1. 扫描 content/ 下的内容资产
2. 校验 frontmatter 和状态字段
3. 生成发布包并回填发布结果

它不负责直接发帖，只负责把内容闭环中的“状态、资产、回填”固定下来。
"""

from __future__ import annotations

import argparse
import ast
import json
import re
from dataclasses import dataclass
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parent.parent
CONTENT_ROOT = ROOT / "content"
DEFAULT_PLATFORM_FILES = ("公众号.md", "知乎.md", "小红书.md")
PLATFORM_ADAPTER_FILES = {
    "wechat": "公众号.md",
    "zhihu": "知乎.md",
    "xiaohongshu": "小红书.md",
}
KNOWN_STATUSES = {
    "ideas",
    "idea",
    "picked",
    "research",
    "research_done",
    "proposed",
    "confirmed",
    "draft",
    "drafting",
    "review",
    "scheduled",
    "published",
    "archived",
    "approved",
    "measured",
    "iterated",
}


@dataclass
class MarkdownDoc:
    path: Path
    frontmatter: list[tuple[str, Any]]
    body: str


def parse_scalar(raw: str) -> Any:
    text = raw.strip()
    if not text:
        return ""
    if text.lower() in {"true", "false"}:
        return text.lower() == "true"
    if text.lower() == "null" or text == "~":
        return None
    if (text.startswith('"') and text.endswith('"')) or (text.startswith("'") and text.endswith("'")):
        try:
            return ast.literal_eval(text)
        except Exception:
            return text[1:-1]
    if text.startswith("[") or text.startswith("{"):
        try:
            return ast.literal_eval(text)
        except Exception:
            return text
    if re.fullmatch(r"-?\d+", text):
        try:
            return int(text)
        except ValueError:
            return text
    if re.fullmatch(r"-?\d+\.\d+", text):
        try:
            return float(text)
        except ValueError:
            return text
    return text


def parse_date_value(value: Any) -> date | None:
    if value is None:
        return None
    if isinstance(value, date) and not isinstance(value, datetime):
        return value
    if isinstance(value, datetime):
        return value.date()
    text = str(value).strip()
    if not text:
        return None
    try:
        return date.fromisoformat(text[:10])
    except ValueError:
        return None


def dump_scalar(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if isinstance(value, list):
        return json.dumps(value, ensure_ascii=False)
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False)
    text = str(value)
    if text == "":
        return '""'
    if re.fullmatch(r"[A-Za-z0-9._/\-:]+", text):
        return text
    return json.dumps(text, ensure_ascii=False)


def parse_markdown(path: Path) -> MarkdownDoc:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return MarkdownDoc(path=path, frontmatter=[], body=text)

    end_index = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_index = idx
            break

    if end_index is None:
        return MarkdownDoc(path=path, frontmatter=[], body=text)

    frontmatter_lines = lines[1:end_index]
    body = "\n".join(lines[end_index + 1 :])
    if text.endswith("\n") and body:
        body += "\n"

    pairs: list[tuple[str, Any]] = []
    for line in frontmatter_lines:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, raw_value = line.split(":", 1)
        pairs.append((key.strip(), parse_scalar(raw_value)))

    return MarkdownDoc(path=path, frontmatter=pairs, body=body)


def dump_markdown(doc: MarkdownDoc) -> str:
    frontmatter_lines = ["---"]
    for key, value in doc.frontmatter:
        frontmatter_lines.append(f"{key}: {dump_scalar(value)}")
    frontmatter_lines.append("---")
    body = doc.body.lstrip("\n")
    if body and not body.endswith("\n"):
        body += "\n"
    return "\n".join(frontmatter_lines) + "\n" + body


def get_field(doc: MarkdownDoc, key: str, default: Any = None) -> Any:
    for current_key, value in doc.frontmatter:
        if current_key == key:
            return value
    return default


def set_field(doc: MarkdownDoc, key: str, value: Any) -> None:
    for idx, (current_key, _) in enumerate(doc.frontmatter):
        if current_key == key:
            doc.frontmatter[idx] = (key, value)
            return
    doc.frontmatter.append((key, value))


def iter_slug_dirs(root: Path) -> Iterable[Path]:
    for child in sorted(root.iterdir()):
        if not child.is_dir():
            continue
        if child.name.startswith("."):
            continue
        if not any((child / name).exists() for name in ("idea.md", "research.md", "proposal.md")):
            continue
        yield child


def iter_content_docs(root: Path) -> Iterable[Path]:
    for slug_dir in iter_slug_dirs(root):
        for name in ("idea.md", "research.md", "proposal.md"):
            candidate = slug_dir / name
            if candidate.exists():
                yield candidate
        drafts_dir = slug_dir / "drafts"
        if drafts_dir.exists():
            for candidate in sorted(drafts_dir.glob("*.md")):
                yield candidate
        published_dir = slug_dir / "published"
        if published_dir.exists():
            for candidate in sorted(published_dir.glob("*.md")):
                yield candidate


def slug_from_path(path: Path) -> str:
    if path.parent.name in {"drafts", "published"} and path.parent.parent.name:
        return path.parent.parent.name
    return path.parent.name


def read_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8") if path.exists() else ""


def markdown_preview(text: str, limit: int = 800) -> str:
    compact = re.sub(r"\n{3,}", "\n\n", text.strip())
    if len(compact) <= limit:
        return compact
    return compact[: limit - 1].rstrip() + "…"


def week_bounds(today: date | None = None) -> tuple[date, date, str]:
    current = today or date.today()
    monday = current - timedelta(days=current.weekday())
    sunday = monday + timedelta(days=6)
    iso_year, iso_week, _ = monday.isocalendar()
    return monday, sunday, f"{iso_year}-W{iso_week:02d}"


def in_range(value: Any, start: date, end: date) -> bool:
    parsed = parse_date_value(value)
    if not parsed:
        return False
    return start <= parsed <= end


def normalize_platform(platform: str) -> str:
    value = platform.strip().lower()
    if value not in PLATFORM_ADAPTER_FILES:
        raise ValueError(f"不支持的平台: {platform}")
    return value


def platform_path_for_slug(slug: str, platform: str) -> Path:
    normalized = normalize_platform(platform)
    return CONTENT_ROOT / slug / "published" / PLATFORM_ADAPTER_FILES[normalized]


def build_platform_package_doc(slug_dir: Path, source_doc: MarkdownDoc, template_text: str) -> MarkdownDoc:
    title = article_title(source_doc, source_doc.path)
    source_rel = str(source_doc.path.relative_to(CONTENT_ROOT))
    body_preview = markdown_preview(source_doc.body, 900)

    body = "\n".join(
        [
            f"# {title}（公众号发布包）",
            "",
            "## 发布状态",
            "- [ ] 排版检查（段落间距、代码块、引用）",
            "- [ ] 封面图（16:9，带标题文字）",
            "- [ ] 摘要（120 字以内，有钩子）",
            "- [ ] 文末 CTA（关注/加微信/资料领取）",
            "- [ ] 话题标签",
            "- [ ] 原文链接（知乎/网站）",
            "- [ ] 定时发布 or 立即发布",
            "",
            "## 文章来源",
            f"- 选题目录: {slug_dir.name}",
            f"- 原稿路径: {source_rel}",
            "",
            "## 发布动作",
            "1. 打开公众号后台草稿箱，核对标题和摘要",
            "2. 粘贴正文并检查标题层级、代码块与引用",
            "3. 上传封面图并确认缩略图显示正常",
            "4. 回填发布链接、发布时间和平台 ID",
            "",
            "## 公众号模板",
            template_text.strip(),
            "",
            "## 原稿预览",
            body_preview,
        ]
    )

    frontmatter = [
        ("title", f"{title}｜公众号发布包"),
        ("slug", slug_dir.name),
        ("status", "review"),
        ("platform", "wechat"),
        ("source", source_rel),
        ("created", date.today()),
        ("content_version", source_doc.path.name),
    ]
    return MarkdownDoc(path=slug_dir / "published" / "公众号.md", frontmatter=frontmatter, body=body + "\n")


def build_zhihu_package_doc(slug_dir: Path, source_doc: MarkdownDoc) -> MarkdownDoc:
    title = article_title(source_doc, source_doc.path)
    source_rel = str(source_doc.path.relative_to(CONTENT_ROOT))
    body_preview = markdown_preview(source_doc.body, 1000)

    body = "\n".join(
        [
            f"# {title}（知乎发布包）",
            "",
            "## 发布状态",
            "- [ ] 先选合适问题",
            "- [ ] 开头 2 段直接回答问题",
            "- [ ] 保留核心事实与代码块",
            "- [ ] 补充背景、推理和结尾引导",
            "- [ ] 话题标签（≤5 个）",
            "- [ ] 发布后回填链接和 ID",
            "",
            "## 文章来源",
            f"- 选题目录: {slug_dir.name}",
            f"- 原稿路径: {source_rel}",
            "",
            "## 发布动作",
            "1. 在知乎里找到对应提问或新建回答草稿",
            "2. 粘贴正文并检查标题和开头是否先回答问题",
            "3. 确认代码块、引用、列表格式显示正常",
            "4. 回填发布链接、发布时间和平台 ID",
            "",
            "## 原稿预览",
            body_preview,
        ]
    )

    frontmatter = [
        ("title", f"{title}｜知乎发布包"),
        ("slug", slug_dir.name),
        ("status", "review"),
        ("platform", "zhihu"),
        ("source", source_rel),
        ("created", date.today()),
        ("content_version", source_doc.path.name),
    ]
    return MarkdownDoc(path=slug_dir / "published" / "知乎.md", frontmatter=frontmatter, body=body + "\n")


def build_xiaohongshu_package_doc(slug_dir: Path, source_doc: MarkdownDoc) -> MarkdownDoc:
    title = article_title(source_doc, source_doc.path)
    source_rel = str(source_doc.path.relative_to(CONTENT_ROOT))
    body_preview = markdown_preview(source_doc.body, 1000)

    body = "\n".join(
        [
            f"# {title}（小红书发布包）",
            "",
            "## 发布状态",
            "- [ ] 卡片标题有钩子",
            "- [ ] 正文拆成 3-5 张卡片",
            "- [ ] emoji 和数字不过量",
            "- [ ] 评论区置顶准备好",
            "- [ ] 标签 8-15 个",
            "- [ ] 卡片图片已渲染并检查",
            "- [ ] 发布后回填链接和 ID",
            "",
            "## 文章来源",
            f"- 选题目录: {slug_dir.name}",
            f"- 原稿路径: {source_rel}",
            "",
            "## 发布动作",
            "1. 确认小红书标题与卡片封面一致",
            "2. 按顺序上传图片并检查第 1 张封面和最后一张互动卡",
            "3. 贴上正文摘要、标签和评论区置顶",
            "4. 回填发布链接、发布时间和平台 ID",
            "",
            "## 原稿预览",
            body_preview,
        ]
    )

    frontmatter = [
        ("title", f"{title}｜小红书发布包"),
        ("slug", slug_dir.name),
        ("status", "review"),
        ("platform", "xiaohongshu"),
        ("source", source_rel),
        ("created", date.today()),
        ("content_version", source_doc.path.name),
    ]
    return MarkdownDoc(path=slug_dir / "published" / "小红书.md", frontmatter=frontmatter, body=body + "\n")


def build_bundle_doc(slug_dir: Path, source_doc: MarkdownDoc) -> MarkdownDoc:
    title = article_title(source_doc, source_doc.path)
    published_dir = slug_dir / "published"
    rows = []
    for platform, filename in PLATFORM_ADAPTER_FILES.items():
        path = published_dir / filename
        rows.append(
            {
                "platform": platform,
                "filename": filename,
                "exists": "yes" if path.exists() else "no",
            }
        )

    body_lines = [
        f"# {title} 发布包",
        "",
        "## 平台文件",
        "| 平台 | 文件 | 状态 |",
        "|---|---|---|",
    ]
    for row in rows:
        status = "已生成" if row["exists"] == "yes" else "待生成"
        body_lines.append(f"| {row['platform']} | `{row['filename']}` | {status} |")

    body_lines.extend(
        [
            "",
            "## 回填字段",
            "- `status`",
            "- `published_at`",
            "- `platform_url`",
            "- `platform_id`",
            "- `metrics_last_synced_at`",
            "",
            "## 用法",
            f"- 公众号适配器输出：`{published_dir / '公众号.md'}`",
            f"- 知乎适配器输出：`{published_dir / '知乎.md'}`",
            f"- 小红书适配器输出：`{published_dir / '小红书.md'}`",
            f"- 回填发布结果：`python3 scripts/agora.py mark-published content/{slug_dir.name}/published/公众号.md --url ...`",
        ]
    )

    frontmatter = [
        ("title", f"{title} 发布包"),
        ("slug", slug_dir.name),
        ("status", "review"),
        ("platform", "multi"),
        ("source", str(source_doc.path.relative_to(CONTENT_ROOT))),
        ("generated_at", date.today()),
    ]
    return MarkdownDoc(path=published_dir / "发布包.md", frontmatter=frontmatter, body="\n".join(body_lines) + "\n")


def classify_path(path: Path) -> str:
    if path.name in {"idea.md", "research.md", "proposal.md"}:
        return path.stem
    if path.parent.name == "drafts":
        return "draft"
    if path.parent.name == "published":
        return "published"
    return "content"


def article_title(doc: MarkdownDoc, path: Path) -> str:
    title = get_field(doc, "title")
    if isinstance(title, str) and title.strip():
        return title.strip()
    return path.stem


def normalize_status(status: Any) -> str:
    if status is None:
        return ""
    return str(status).strip()


def scan_command(root: Path) -> int:
    rows: list[dict[str, str]] = []
    for path in iter_content_docs(root):
        doc = parse_markdown(path)
        rows.append(
            {
                "slug": slug_from_path(path),
                "phase": classify_path(path),
                "status": normalize_status(get_field(doc, "status")),
                "platform": str(get_field(doc, "platform", "")),
                "title": article_title(doc, path),
                "path": str(path.relative_to(root)),
            }
        )

    if not rows:
        print("未找到内容文件。")
        return 0

    widths = {
        key: max(len(key), *(len(row[key]) for row in rows))
        for key in ("slug", "phase", "status", "platform", "title", "path")
    }
    header = "  ".join(key.ljust(widths[key]) for key in ("slug", "phase", "status", "platform", "title", "path"))
    print(header)
    print("  ".join("-" * widths[key] for key in ("slug", "phase", "status", "platform", "title", "path")))
    for row in rows:
        print("  ".join(row[key].ljust(widths[key]) for key in ("slug", "phase", "status", "platform", "title", "path")))
    return 0


def lint_doc(doc: MarkdownDoc, root: Path) -> list[str]:
    issues: list[str] = []
    title = get_field(doc, "title")
    status = normalize_status(get_field(doc, "status"))
    platform = str(get_field(doc, "platform", "") or "").strip()
    rel_path = doc.path.relative_to(root)

    if not title:
        issues.append(f"{rel_path}: 缺少 title")
    if not status:
        issues.append(f"{rel_path}: 缺少 status")
    elif status not in KNOWN_STATUSES:
        issues.append(f"{rel_path}: status={status} 不在已知状态列表里")

    if doc.path.parent.name == "published":
        if not platform:
            issues.append(f"{rel_path}: published 文件缺少 platform")
        slug = get_field(doc, "slug")
        if not slug:
            issues.append(f"{rel_path}: published 文件缺少 slug")
        source = get_field(doc, "source")
        if not source:
            issues.append(f"{rel_path}: published 文件缺少 source")
        if status and status not in {"review", "scheduled", "published"}:
            issues.append(f"{rel_path}: published 文件 status={status} 建议收敛为 review/scheduled/published")

    if doc.path.parent.name == "drafts" and not platform:
        issues.append(f"{rel_path}: drafts 文件缺少 platform")

    if doc.path.name == "idea.md":
        if not get_field(doc, "column"):
            issues.append(f"{rel_path}: idea 缺少 column")
        if not platform:
            issues.append(f"{rel_path}: idea 缺少 platform")

    if status == "published" and doc.path.parent.name != "published":
        issues.append(f"{rel_path}: status=published 但文件不在 published/ 目录")

    return issues


def lint_command(root: Path) -> int:
    issues: list[str] = []
    for path in iter_content_docs(root):
        issues.extend(lint_doc(parse_markdown(path), root))

    if not issues:
        print("没有发现明显结构问题。")
        return 0

    print("发现以下问题：")
    for issue in issues:
        print(f"- {issue}")
    return 1


def newest_draft(slug_dir: Path) -> Path | None:
    drafts_dir = slug_dir / "drafts"
    if not drafts_dir.exists():
        return None
    candidates = sorted(drafts_dir.glob("*.md"))
    return candidates[-1] if candidates else None


def ensure_dir(path: Path) -> None:
    path.mkdir(parents=True, exist_ok=True)


def choose_source_doc(slug_dir: Path) -> MarkdownDoc:
    draft_path = newest_draft(slug_dir)
    if draft_path and draft_path.exists():
        return parse_markdown(draft_path)

    for fallback in ("proposal.md", "research.md", "idea.md"):
        candidate = slug_dir / fallback
        if candidate.exists():
            return parse_markdown(candidate)

    raise FileNotFoundError(f"{slug_dir.name} 没有可用于生成发布包的文档")


def package_command(root: Path, slug: str, force: bool = False) -> int:
    slug_dir = root / slug
    if not slug_dir.exists():
        print(f"找不到 slug: {slug}")
        return 1

    published_dir = slug_dir / "published"
    ensure_dir(published_dir)
    source_doc = choose_source_doc(slug_dir)
    template_path = ROOT / "brain" / "pipeline" / "templates" / "publish-checklist.md"
    template_text = read_text_file(template_path) or "# 发布检查清单\n"

    wechat_doc = build_platform_package_doc(slug_dir, source_doc, template_text)
    zhihu_doc = build_zhihu_package_doc(slug_dir, source_doc)
    xhs_doc = build_xiaohongshu_package_doc(slug_dir, source_doc)

    targets = [wechat_doc, zhihu_doc, xhs_doc, published_dir / "发布包.md"]
    for doc in targets:
        if isinstance(doc, MarkdownDoc):
            candidate = doc.path
        else:
            candidate = doc
        if candidate.exists() and not force:
            print(f"{candidate.relative_to(root)} 已存在，使用 --force 覆盖。")
            return 1

    for doc in (wechat_doc, zhihu_doc, xhs_doc):
        doc.path.write_text(dump_markdown(doc), encoding="utf-8")

    pack_doc = build_bundle_doc(slug_dir, source_doc)
    pack_doc.path.write_text(dump_markdown(pack_doc), encoding="utf-8")

    print(f"已生成发布包: {pack_doc.path.relative_to(root)}")
    print(f"已生成公众号交接单: {wechat_doc.path.relative_to(root)}")
    print(f"已生成知乎交接单: {zhihu_doc.path.relative_to(root)}")
    print(f"已生成小红书交接单: {xhs_doc.path.relative_to(root)}")
    return 0


def update_frontmatter(path: Path, updates: dict[str, Any]) -> None:
    doc = parse_markdown(path)
    for key, value in updates.items():
        set_field(doc, key, value)
    path.write_text(dump_markdown(doc), encoding="utf-8")


def mark_published_command(path: Path, url: str, published_at: str | None, platform_id: str | None, extra: dict[str, Any]) -> int:
    if not path.exists():
        print(f"找不到文件: {path}")
        return 1

    updates: dict[str, Any] = {
        "status": "published",
        "platform_url": url,
        "published_at": published_at or date.today().isoformat(),
    }
    if platform_id:
        updates["platform_id"] = platform_id
    updates.update(extra)
    update_frontmatter(path, updates)
    print(f"已标记发布: {path}")
    return 0


def publish_platform_command(slug: str, platform: str, url: str, published_at: str | None, platform_id: str | None, extra: dict[str, Any]) -> int:
    try:
        path = platform_path_for_slug(slug, platform)
    except ValueError as exc:
        print(str(exc))
        return 1
    return mark_published_command(path, url, published_at, platform_id, extra)


def record_metrics_command(path: Path, collected_at: str | None, extra: dict[str, Any]) -> int:
    if not path.exists():
        print(f"找不到文件: {path}")
        return 1

    updates: dict[str, Any] = {
        "status": "measured",
        "metrics_last_synced_at": collected_at or date.today().isoformat(),
    }
    updates.update(extra)
    update_frontmatter(path, updates)
    print(f"已回填数据: {path}")
    return 0


def sync_metrics_platform_command(slug: str, platform: str, collected_at: str | None, extra: dict[str, Any]) -> int:
    try:
        path = platform_path_for_slug(slug, platform)
    except ValueError as exc:
        print(str(exc))
        return 1
    return record_metrics_command(path, collected_at, extra)


def parse_fact_table(text: str) -> list[dict]:
    """从 research.md 解析事实清单表（表头含「核实状态」/「来源等级」/ fact_id）。
    返回事实列表，每条 {fact_id, claim, value, url, level, status}。"""
    lines = text.splitlines()
    facts: list[dict] = []
    i, n = 0, len(lines)
    while i < n:
        s = lines[i].strip()
        if s.startswith("|") and ("核实状态" in s or "来源等级" in s or "fact_id" in s.lower()):
            i += 1  # 跳过表头
            if i < n and lines[i].strip().startswith("|") and set(lines[i]) <= set("|-: "):
                i += 1  # 跳过分隔行
            while i < n:
                row = lines[i].strip()
                if not row.startswith("|"):
                    break
                if set(row) <= set("|-: "):
                    i += 1
                    continue
                cells = [c.strip() for c in row.strip("|").split("|")]
                if len(cells) >= 6:
                    facts.append({
                        "fact_id": cells[0], "claim": cells[1], "value": cells[2],
                        "url": cells[3], "level": cells[4], "status": cells[5],
                    })
                i += 1
            break
        i += 1
    return facts


def fact_check_command(root: Path, slug: str, platform: str | None = None) -> int:
    """事实门禁（软门禁）：扫正文 [F] 锚点 → 比对 research 事实库 → 输出未核实清单
    + 写 fact_check_status（passed/partially/failed）。不阻塞 status 流转。"""
    slug_dir = CONTENT_ROOT / slug
    research_path = slug_dir / "research.md"
    if not research_path.exists():
        print(f"❌ research.md 不存在：content/{slug}/research.md（事实门禁需要事实库）")
        return 1

    # 定位正文：--platform 指定 → published/{平台}.md；否则 drafts/v1.md → published/公众号.md
    if platform:
        try:
            article_path = platform_path_for_slug(slug, platform)
        except ValueError as exc:
            print(str(exc))
            return 1
    else:
        article_path = slug_dir / "drafts" / "v1.md"
        if not article_path.exists():
            article_path = slug_dir / "published" / "公众号.md"
    if not article_path.exists():
        print(f"❌ 找不到正文（指定 --platform，或先生稿）")
        return 1

    facts = parse_fact_table(research_path.read_text(encoding="utf-8"))
    article_text = article_path.read_text(encoding="utf-8")
    cited_ids = {f"F{m}" for m in re.findall(r"\[F(\d+)\]", article_text)}

    total = len(facts)
    verified = [f for f in facts if "verified" in f["status"].lower() and "unverified" not in f["status"].lower()]
    unverified = [f for f in facts if "unverified" in f["status"].lower() or (f["status"].strip() == "")]
    disputed = [f for f in facts if "disput" in f["status"].lower()]
    level1 = [f for f in facts if "一级" in f["level"]]
    level1_ratio = (len(level1) / total) if total else 0.0
    cited_unverified = [f for f in facts if f["fact_id"] in cited_ids and (f in unverified or f in disputed)]

    print(f"=== 事实核查报告：{slug} ===")
    print(f"正文：{article_path.relative_to(root)}")
    print(f"事实库：{total} 条 | verified {len(verified)} | unverified {len(unverified)} | disputed {len(disputed)}")
    if total:
        ratio_str = f"{len(level1)}/{total} = {level1_ratio:.0%}"
        print(f"一级来源占比：{ratio_str}" + (" ✅" if level1_ratio >= 0.5 else " ⚠️ <50%"))
    print(f"正文引用锚点：{sorted(cited_ids) if cited_ids else '（无 [F] 锚点）'}")

    if cited_unverified:
        print(f"\n⚠️  正文引用了未核实事实（{len(cited_unverified)} 条）：")
        for f in cited_unverified:
            print(f"   {f['fact_id']}: {f['claim']}  [{f['status'] or '空'}]")
    other_unverified = [f for f in unverified if f["fact_id"] not in cited_ids]
    if other_unverified:
        print(f"\n⚠️  事实库另有未核实项（{len(other_unverified)} 条，发布前建议核实）：")
        for f in other_unverified:
            print(f"   {f['fact_id']}: {f['claim']}")
    if total and not cited_ids:
        print("\n⚠️  正文没有任何 [F] 锚点——无法溯源声明到事实库。")

    if not total:
        status = "failed"
    elif cited_unverified or (total and not cited_ids):
        status = "failed"
    elif other_unverified or level1_ratio < 0.5:
        status = "partially"
    else:
        status = "passed"

    note = " ✅" if status == "passed" else "（软门禁，不阻塞发布——请核实上述 ⚠️ 项后再发）"
    print(f"\nfact_check_status: {status}{note}")

    update_frontmatter(article_path, {
        "fact_check_status": status,
        "fact_checked_at": date.today().isoformat(),
    })
    return 0


def collect_numeric_metric(doc: MarkdownDoc, key: str) -> float | None:
    value = get_field(doc, key)
    if value is None:
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def publish_date_for_doc(doc: MarkdownDoc) -> date | None:
    for key in ("published_at", "created"):
        parsed = parse_date_value(get_field(doc, key))
        if parsed:
            return parsed
    return None


def display_title_for_doc(doc: MarkdownDoc, path: Path) -> str:
    source = get_field(doc, "source")
    if source:
        source_path = Path(str(source))
        if not source_path.is_absolute():
            source_path = CONTENT_ROOT / source_path.relative_to("content") if source_path.parts and source_path.parts[0] == "content" else CONTENT_ROOT / source_path
        if source_path.exists():
            return article_title(parse_markdown(source_path), source_path)
    return article_title(doc, path)


def report_command(root: Path, week: str | None = None, output: str | None = None) -> int:
    if week:
        match = re.fullmatch(r"(\d{4})-W(\d{2})", week.strip())
        if not match:
            print("week 参数格式应为 YYYY-Wxx，例如 2026-W27")
            return 1
        iso_year = int(match.group(1))
        iso_week = int(match.group(2))
        monday = date.fromisocalendar(iso_year, iso_week, 1)
        sunday = monday + timedelta(days=6)
        label = week.strip()
    else:
        monday, sunday, label = week_bounds()

    rows: list[dict[str, Any]] = []
    for slug_dir in iter_slug_dirs(root):
        published_dir = slug_dir / "published"
        if not published_dir.exists():
            continue
        for path in sorted(published_dir.glob("*.md")):
            doc = parse_markdown(path)
            row = {
                "slug": slug_dir.name,
                "platform": str(get_field(doc, "platform", "")),
                "title": display_title_for_doc(doc, path),
                "status": normalize_status(get_field(doc, "status")),
                "published_at": get_field(doc, "published_at"),
                "created": get_field(doc, "created"),
                "metrics_last_synced_at": get_field(doc, "metrics_last_synced_at"),
                "views": collect_numeric_metric(doc, "views"),
                "likes": collect_numeric_metric(doc, "likes"),
                "comments": collect_numeric_metric(doc, "comments"),
                "favorites": collect_numeric_metric(doc, "favorites"),
                "shares": collect_numeric_metric(doc, "shares"),
                "followers_delta": collect_numeric_metric(doc, "followers_delta"),
                "structure": str(get_field(doc, "structure", "") or ""),
                "column": str(get_field(doc, "column", "") or ""),
                "path": str(path.relative_to(root)),
            }
            row["event_date"] = publish_date_for_doc(doc)
            rows.append(row)

    published_rows = [row for row in rows if row["event_date"] and monday <= row["event_date"] <= sunday]
    measured_rows = [row for row in rows if in_range(row["metrics_last_synced_at"], monday, sunday)]
    in_flight_rows = []
    for slug_dir in iter_slug_dirs(root):
        for candidate_name in ("idea.md", "research.md", "proposal.md"):
            candidate = slug_dir / candidate_name
            if candidate.exists():
                doc = parse_markdown(candidate)
                if candidate_name == "idea.md" and normalize_status(get_field(doc, "status")) in {"ideas", "idea", "research", "research_done"}:
                    in_flight_rows.append(
                        {
                            "slug": slug_dir.name,
                            "phase": candidate_name.replace(".md", ""),
                            "status": normalize_status(get_field(doc, "status")),
                            "title": article_title(doc, candidate),
                            "path": str(candidate.relative_to(root)),
                        }
                    )

    pending_publications = [
        row
        for row in rows
        if row["status"] in {"review", "scheduled"}
        or not row["published_at"]
    ]

    platform_counts: dict[str, int] = {}
    for row in published_rows:
        platform_counts[row["platform"]] = platform_counts.get(row["platform"], 0) + 1

    report_lines = [
        f"# Agora 周报：{label}",
        "",
        f"- 周期：{monday.isoformat()} ~ {sunday.isoformat()}",
        f"- 生成时间：{date.today().isoformat()}",
        f"- 发布条目：{len(published_rows)}",
        f"- 回填数据条目：{len(measured_rows)}",
        "",
        "## 本周发布",
    ]
    if published_rows:
        report_lines.extend(["| slug | 平台 | 标题 | 日期 | 状态 |", "|---|---|---|---|---|"])
        for row in sorted(published_rows, key=lambda item: (item["event_date"] or date.min, item["slug"], item["platform"])):
            report_lines.append(
                f"| {row['slug']} | {row['platform']} | {row['title']} | {row['event_date'].isoformat() if row['event_date'] else ''} | {row['status']} |"
            )
    else:
        report_lines.append("- 本周没有检测到已发布内容。")

    report_lines.extend(
        [
            "",
            "## 本周数据回填",
        ]
    )
    if measured_rows:
        report_lines.extend(["| slug | 平台 | 标题 | 采集时间 | 浏览 | 点赞 | 收藏 | 评论 | 分享 | 涨粉 |", "|---|---|---|---|---|---|---|---|---|---|"])
        for row in sorted(measured_rows, key=lambda item: (parse_date_value(item["metrics_last_synced_at"]) or date.min, item["slug"], item["platform"])):
            report_lines.append(
                f"| {row['slug']} | {row['platform']} | {row['title']} | {parse_date_value(row['metrics_last_synced_at']).isoformat() if parse_date_value(row['metrics_last_synced_at']) else ''} | "
                f"{'' if row['views'] is None else int(row['views'])} | {'' if row['likes'] is None else int(row['likes'])} | {'' if row['favorites'] is None else int(row['favorites'])} | {'' if row['comments'] is None else int(row['comments'])} | {'' if row['shares'] is None else int(row['shares'])} | {'' if row['followers_delta'] is None else int(row['followers_delta'])} |"
            )
    else:
        report_lines.append("- 本周没有检测到数据回填。")

    report_lines.extend(
        [
            "",
            "## 平台分布",
        ]
    )
    if platform_counts:
        for platform_name in sorted(platform_counts.keys()):
            report_lines.append(f"- {platform_name}: {platform_counts[platform_name]} 篇")
    else:
        report_lines.append("- 本周没有发布分布数据。")

    # 爆款归因：基于全部有 views 数据的 published 文件（不限本周，数据越多规律越清）
    def _heat(r: dict) -> float:
        return ((r["views"] or 0) + (r["likes"] or 0) * 5 + (r["comments"] or 0) * 3
                + (r["favorites"] or 0) * 2 + (r["shares"] or 0) * 4)
    scored = [r for r in rows if r["views"] is not None]
    for r in scored:
        r["heat"] = _heat(r)
        idea_path = CONTENT_ROOT / r["slug"] / "idea.md"
        r["heat_score"] = collect_numeric_metric(parse_markdown(idea_path), "heat_score") if idea_path.exists() else None
    scored.sort(key=lambda r: r["heat"], reverse=True)
    report_lines.extend(["", "## 爆款归因（按互动热度，跨全部历史）"])
    if len(scored) < 2:
        report_lines.append(f"- 数据不足（{len(scored)} 篇有 views），至少回填 2 篇才能对比爆/扑。")
    else:
        report_lines.append("> 热度 = views + likes×5 + comments×3 + favorites×2 + shares×4")
        report_lines.extend(["", "### 🔥 热度 TOP", "| 标题 | 平台 | 热度 | views | structure/栏目 |", "|---|---|---|---|---|"])
        for r in scored[:3]:
            tag = r["structure"] or r["column"] or ""
            report_lines.append(f"| {r['title'][:24]} | {r['platform']} | {int(r['heat'])} | {int(r['views'])} | {tag} |")
        if len(scored) > 3:
            report_lines.extend(["", "### 🪦 热度 BOTTOM", "| 标题 | 平台 | 热度 | views | structure/栏目 |", "|---|---|---|---|---|"])
            for r in scored[-3:]:
                tag = r["structure"] or r["column"] or ""
                report_lines.append(f"| {r['title'][:24]} | {r['platform']} | {int(r['heat'])} | {int(r['views'])} | {tag} |")
        report_lines.extend(["", "### 归因信号"])
        top_tags = [r["structure"] or r["column"] for r in scored[:3] if (r["structure"] or r["column"])]
        if top_tags:
            from collections import Counter
            common = Counter(top_tags).most_common(2)
            report_lines.append(f"- TOP 常用结构/栏目：{', '.join(t for t, _ in common)} —— 后续选题可多走这类")
        else:
            report_lines.append("- published 文件缺 structure/column 字段，补上后归因更准（小红书 SKILL 已要求 structure 字段）")
        # 选题打分校准：heat_score（选题时预测）vs 实际热度背离
        calibrated = [(r, r["heat_score"]) for r in scored if r["heat_score"] is not None]
        if len(calibrated) >= 2:
            report_lines.extend(["", "### 选题打分校准（预测 heat_score vs 实际热度）", "| 标题 | 平台 | 预测分 | 实际热度 | 信号 |", "|---|---|---|---|---|"])
            for r, hs in calibrated[:5]:
                signal = "实际更爆（预测偏低）" if r["heat"] > hs * 100 else ("实际更扑（预测偏高）" if r["heat"] < hs * 30 else "吻合")
                report_lines.append(f"| {r['title'][:20]} | {r['platform']} | {int(hs)} | {int(r['heat'])} | {signal} |")
            report_lines.append("- 系统性预测偏高 → 降 market_heat/differentiation 权重；偏低 → 升。详见 brain/pipeline/guides/topic-scoring.md 第七节。")

    report_lines.extend(
        [
            "",
            "## 待处理",
        ]
    )
    if pending_publications:
        for row in pending_publications:
            report_lines.append(f"- [{row['path']}]({CONTENT_ROOT / row['path']})：{row['title']}（{row['platform']}，状态 {row['status']}）")
    else:
        report_lines.append("- 没有明显待处理条目。")

    report_lines.extend(
        [
            "",
            "## 进行中",
        ]
    )
    if in_flight_rows:
        for row in in_flight_rows:
            report_lines.append(f"- [{row['path']}]({CONTENT_ROOT / row['path']})：{row['title']}（{row['status']}）")
    else:
        report_lines.append("- 没有处于选题/调研中的活跃条目。")

    report_lines.extend(
        [
            "",
            "## 建议",
        ]
    )
    if len(published_rows) == 0:
        report_lines.append("- 本周没有发布，优先把草稿推进到 `review` 或 `scheduled`。")
    elif len(measured_rows) < len(published_rows):
        report_lines.append("- 有发布没回填数据，优先把数据回填补齐，不然复盘会断档。")
    else:
        report_lines.append("- 发布和回填都比较完整，可以开始按平台表现优化选题和标题。")

    if platform_counts.get("wechat", 0) and platform_counts.get("zhihu", 0) and platform_counts.get("xiaohongshu", 0):
        report_lines.append("- 三平台都已覆盖，下一步可以增加视频脚本和 B 站 / 抖音适配。")

    report_text = "\n".join(report_lines) + "\n"
    report_dir = ROOT / "analytics" / "weekly"
    ensure_dir(report_dir)
    report_path = report_dir / f"{label}.md"
    if output:
        report_path = Path(output)
        if not report_path.is_absolute():
            report_path = root.parent / output if output.startswith("analytics/") else ROOT / output
        ensure_dir(report_path.parent)
    report_path.write_text(report_text, encoding="utf-8")
    print(f"已生成周报: {report_path.relative_to(ROOT)}")
    return 0


def resolve_path(root: Path, raw: str) -> Path:
    candidate = Path(raw)
    if candidate.is_absolute():
        return candidate
    if candidate.parts and candidate.parts[0] == "content":
        return root / candidate.relative_to("content")
    return root / candidate


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="agora", description="Agora 内容状态机工具")
    parser.add_argument("--root", default=str(CONTENT_ROOT), help="内容根目录，默认是仓库里的 content/")

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("scan", help="扫描内容资产并输出清单")
    subparsers.add_parser("lint", help="检查 frontmatter 和状态字段")

    package_parser = subparsers.add_parser("package", help="生成某个 slug 的发布包")
    package_parser.add_argument("slug", help="内容 slug，例如 loop-engine")
    package_parser.add_argument("--force", action="store_true", help="覆盖已有发布包")

    publish_parser = subparsers.add_parser("mark-published", help="回填某个已发布文件的发布信息")
    publish_parser.add_argument("path", help="要回填的 markdown 文件路径")
    publish_parser.add_argument("--url", required=True, help="平台发布链接")
    publish_parser.add_argument("--published-at", help="发布时间，默认今天")
    publish_parser.add_argument("--platform-id", help="平台内容 ID")
    publish_parser.add_argument("--views")
    publish_parser.add_argument("--likes")
    publish_parser.add_argument("--comments")
    publish_parser.add_argument("--favorites")
    publish_parser.add_argument("--shares")
    publish_parser.add_argument("--followers-delta")

    publish_platform_parser = subparsers.add_parser("publish", help="按 slug + platform 回填发布结果")
    publish_platform_parser.add_argument("slug", help="内容 slug，例如 loop-engine")
    publish_platform_parser.add_argument("platform", choices=sorted(PLATFORM_ADAPTER_FILES.keys()), help="平台名称")
    publish_platform_parser.add_argument("--url", required=True, help="平台发布链接")
    publish_platform_parser.add_argument("--published-at", help="发布时间，默认今天")
    publish_platform_parser.add_argument("--platform-id", help="平台内容 ID")
    publish_platform_parser.add_argument("--views")
    publish_platform_parser.add_argument("--likes")
    publish_platform_parser.add_argument("--comments")
    publish_platform_parser.add_argument("--favorites")
    publish_platform_parser.add_argument("--shares")
    publish_platform_parser.add_argument("--followers-delta")

    metrics_parser = subparsers.add_parser("metrics", help="回填已发布内容的数据指标")
    metrics_parser.add_argument("path", help="要回填的 markdown 文件路径")
    metrics_parser.add_argument("--collected-at", help="采集时间，默认今天")
    metrics_parser.add_argument("--views")
    metrics_parser.add_argument("--likes")
    metrics_parser.add_argument("--comments")
    metrics_parser.add_argument("--favorites")
    metrics_parser.add_argument("--shares")
    metrics_parser.add_argument("--followers-delta")

    sync_metrics_parser = subparsers.add_parser("sync-metrics", help="按 slug + platform 回填数据指标")
    sync_metrics_parser.add_argument("slug", help="内容 slug，例如 loop-engine")
    sync_metrics_parser.add_argument("platform", choices=sorted(PLATFORM_ADAPTER_FILES.keys()), help="平台名称")
    sync_metrics_parser.add_argument("--collected-at", help="采集时间，默认今天")
    sync_metrics_parser.add_argument("--views")
    sync_metrics_parser.add_argument("--likes")
    sync_metrics_parser.add_argument("--comments")
    sync_metrics_parser.add_argument("--favorites")
    sync_metrics_parser.add_argument("--shares")
    sync_metrics_parser.add_argument("--followers-delta")

    report_parser = subparsers.add_parser("weekly-report", help="生成周报")
    report_parser.add_argument("--week", help="指定周次，格式 YYYY-Wxx")
    report_parser.add_argument("--output", help="输出路径，默认 analytics/weekly/YYYY-Wxx.md")

    fact_check_parser = subparsers.add_parser("fact-check", help="事实门禁：扫正文声明比对事实库，输出未核实清单（软门禁，不阻塞）")
    fact_check_parser.add_argument("slug", help="内容 slug")
    fact_check_parser.add_argument("--platform", choices=sorted(PLATFORM_ADAPTER_FILES.keys()), help="检查 published/{平台}.md，默认 drafts/v1.md")

    # discover：选题发现（抓取公开信号 → content/_inbox/）。详见 scripts/discover.py
    discover_parser = subparsers.add_parser("discover", help="选题发现：抓取公开信号 → _inbox/（详见 docs/选题自动化.md）")
    discover_parser.add_argument("--fetch", action="store_true", help="执行抓取")
    discover_parser.add_argument("--verify", action="store_true", help="只测 RSS 死链，更新 _inbox/feed-health.md")
    discover_parser.add_argument("--source", default=None, help="只抓某个源: hn|github|rss|local|all（默认 all）")
    discover_parser.add_argument("--date", default=None, help="指定日期 YYYY-MM-DD，默认今天（便于补跑）")
    discover_parser.add_argument("--lookback", type=int, default=14, help="去重回看天数，默认 14")

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    root = Path(args.root).resolve()

    if args.command == "scan":
        return scan_command(root)
    if args.command == "lint":
        return lint_command(root)
    if args.command == "package":
        return package_command(root, args.slug, force=args.force)
    if args.command == "mark-published":
        extra = {}
        for key in ("views", "likes", "comments", "favorites", "shares", "followers_delta"):
            value = getattr(args, key)
            if value is None:
                continue
            extra[key] = parse_scalar(value)
        target = resolve_path(root, args.path)
        return mark_published_command(target, args.url, args.published_at, args.platform_id, extra)
    if args.command == "publish":
        extra = {}
        for key in ("views", "likes", "comments", "favorites", "shares", "followers_delta"):
            value = getattr(args, key)
            if value is None:
                continue
            extra[key] = parse_scalar(value)
        return publish_platform_command(args.slug, args.platform, args.url, args.published_at, args.platform_id, extra)
    if args.command == "metrics":
        extra = {}
        for key in ("views", "likes", "comments", "favorites", "shares", "followers_delta"):
            value = getattr(args, key)
            if value is None:
                continue
            extra[key] = parse_scalar(value)
        target = resolve_path(root, args.path)
        return record_metrics_command(target, args.collected_at, extra)
    if args.command == "sync-metrics":
        extra = {}
        for key in ("views", "likes", "comments", "favorites", "shares", "followers_delta"):
            value = getattr(args, key)
            if value is None:
                continue
            extra[key] = parse_scalar(value)
        return sync_metrics_platform_command(args.slug, args.platform, args.collected_at, extra)
    if args.command == "weekly-report":
        return report_command(root, week=args.week, output=args.output)
    if args.command == "fact-check":
        return fact_check_command(root, args.slug, platform=args.platform)
    if args.command == "discover":
        # 委托给 scripts/discover.py —— 选题发现是独立模块，避免撑大本文件。
        from discover import main as discover_main  # type: ignore

        discover_argv: list[str] = []
        if args.fetch:
            discover_argv.append("--fetch")
        if args.verify:
            discover_argv.append("--verify")
        if args.source:
            discover_argv.extend(["--source", args.source])
        if args.date:
            discover_argv.extend(["--date", args.date])
        if args.lookback != 14:
            discover_argv.extend(["--lookback", str(args.lookback)])
        return discover_main(discover_argv)

    parser.error("未知命令")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
