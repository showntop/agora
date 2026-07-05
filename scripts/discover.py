#!/usr/bin/env python3
"""Agora 选题发现（topic discovery）。

职责：每天定时抓取公开信号源 → 去重 → 结构化写入 content/_inbox/。
不负责打分、不出角度、不调 LLM —— 那些留在 Agent 对话里做（见
brain/pipeline/guides/topic-scoring.md）。

数据源（详见 topic_sources.yml）：
  1. Hacker News（Algolia API，免 key）
  2. GitHub（你的 events/repos，token 可选：有则抓你的活动，无则跳过）
  3. RSS（feedparser 统一解析 HN/Reddit/技术博客/一人公司）
  4. 本地（content/*/published 的 metrics + leads/ 的 needs，零网络）

输出：
  - content/_inbox/signals/{date}_{source}.json   每源一份原始信号
  - content/_inbox/_candidates_raw-{date}.md      聚合的未打分候选清单（人/Agent 都能读）
  - content/_inbox/feed-health.md                 RSS 健康度报告（仅 --verify 或抓取失败时更新）

用法：
  python3 scripts/agora.py discover --fetch                 # 抓全部源，今天
  python3 scripts/agora.py discover --fetch --source hn     # 只抓 HN
  python3 scripts/agora.py discover --fetch --date 2026-07-03 --source github
  python3 scripts/agora.py discover --verify                # 只测 RSS 死链，不抓取

设计文档：docs/选题自动化.md
"""

from __future__ import annotations

import json
import os
import re
import sys
import time
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urlencode

try:
    import yaml  # type: ignore
except ImportError:  # pragma: no cover
    yaml = None

try:
    import feedparser  # type: ignore
except ImportError:  # pragma: no cover
    feedparser = None

try:
    import requests
except ImportError:  # pragma: no cover
    requests = None


ROOT = Path(__file__).resolve().parent.parent
CONTENT_ROOT = ROOT / "content"
INBOX_ROOT = CONTENT_ROOT / "_inbox"
SIGNALS_DIR = INBOX_ROOT / "signals"
ARCHIVE_DIR = INBOX_ROOT / "archive"
CONFIG_PATH = ROOT / "topic_sources.yml"
SOURCES_ROOT = ROOT / "content"

HTTP_TIMEOUT = 15
USER_AGENT = "agora-discovery/0.1 (+https://github.com/showntop)"


# ──────────────────────────────────────────────────────────
# 数据结构
# ──────────────────────────────────────────────────────────


@dataclass
class Signal:
    """一条原始信号，所有源统一成这个形状。"""

    source: str            # hackernews | github_events | github_repos | rss | local_history | local_leads
    dedup_key: str         # 去重键，源内唯一
    title: str
    url: str = ""
    summary: str = ""
    points: float = 0.0    # HN points / Reddit ups / GitHub stars，用于 market_heat
    extra: dict[str, Any] = field(default_factory=dict)
    fetched_at: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "source": self.source,
            "dedup_key": self.dedup_key,
            "title": self.title,
            "url": self.url,
            "summary": self.summary,
            "points": self.points,
            "extra": self.extra,
            "fetched_at": self.fetched_at,
        }


@dataclass
class FetchResult:
    source: str
    signals: list[Signal] = field(default_factory=list)
    error: str = ""
    skipped: bool = False          # 因配置关闭/token 缺失等主动跳过
    skipped_reason: str = ""


# ──────────────────────────────────────────────────────────
# 配置加载
# ──────────────────────────────────────────────────────────


def load_config() -> dict[str, Any]:
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(f"配置文件不存在：{CONFIG_PATH}")
    if yaml is None:
        raise RuntimeError("需要 pyyaml：pip3 install pyyaml")
    with CONFIG_PATH.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


# ──────────────────────────────────────────────────────────
# 源 1：Hacker News（Algolia API）
# ──────────────────────────────────────────────────────────


def fetch_hackernews(cfg: dict[str, Any]) -> FetchResult:
    if not cfg.get("enabled", True):
        return FetchResult(source="hackernews", skipped=True, skipped_reason="配置关闭")
    if requests is None:
        return FetchResult(source="hackernews", error="requests 未安装")

    base = cfg.get("base_url", "https://hn.algolia.com/api/v1/search")
    min_points = int(cfg.get("min_points", 50))
    per_query = int(cfg.get("hits_per_query", 20))
    keywords: dict[str, list[str]] = cfg.get("keywords", {}) or {}

    flat_keywords: list[str] = []
    for group in keywords.values():
        flat_keywords.extend(group)

    signals: list[Signal] = []
    seen_keys: set[str] = set()
    for kw in flat_keywords:
        # 注意：Algolia 的 search index 不支持 points 在 numericFilters 里过滤
        # （points 不在 numericAttributesForFiltering）。改为抓回来后用 Python 过滤。
        params = {
            "query": kw,
            "tags": "story",
            "hitsPerPage": per_query,
        }
        url = f"{base}?{urlencode(params)}"
        try:
            resp = requests.get(url, timeout=HTTP_TIMEOUT, headers={"User-Agent": USER_AGENT})
            resp.raise_for_status()
            payload = resp.json()
        except Exception as exc:  # noqa: BLE001 — 网络/解析错误统一降级
            return FetchResult(source="hackernews", error=f"关键字 {kw!r} 抓取失败：{exc}")

        for hit in payload.get("hits", []):
            points = float(hit.get("points") or 0)
            if points < min_points:
                continue  # Python 层过滤热度
            object_id = hit.get("objectID") or hit.get("url") or hit.get("title")
            if not object_id or object_id in seen_keys:
                continue
            seen_keys.add(object_id)
            signals.append(
                Signal(
                    source="hackernews",
                    dedup_key=f"hn:{object_id}",
                    title=hit.get("title") or "",
                    url=hit.get("url") or f"https://news.ycombinator.com/item?id={object_id}",
                    summary=(hit.get("story_text") or "")[:300],
                    points=points,
                    extra={
                        "keyword": kw,
                        "num_comments": hit.get("num_comments") or 0,
                        "created_at": hit.get("created_at") or "",
                    },
                    fetched_at=now_iso(),
                )
            )

    return FetchResult(source="hackernews", signals=signals)


# ──────────────────────────────────────────────────────────
# 源 2：GitHub（events + repos，token 可选）
# ──────────────────────────────────────────────────────────


def _github_headers(token: str | None) -> dict[str, str]:
    headers = {"Accept": "application/vnd.github+json", "User-Agent": USER_AGENT}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def fetch_github(cfg: dict[str, Any]) -> FetchResult:
    if not cfg.get("enabled", True):
        return FetchResult(source="github", skipped=True, skipped_reason="配置关闭")
    if requests is None:
        return FetchResult(source="github", error="requests 未安装")

    username = cfg.get("username", "").strip()
    if not username:
        return FetchResult(source="github", skipped=True, skipped_reason="未配置 username")

    token_env = cfg.get("token_env", "GITHUB_TOKEN")
    token = os.environ.get(token_env, "").strip()
    # 没有 token 不算错误 —— 降级说明，让用户知情后补
    headers = _github_headers(token or None)
    authed_note = "" if token else "（无 GITHUB_TOKEN，匿名请求，可能触发限流）"

    interesting = set(cfg.get("interesting_events") or [])
    signals: list[Signal] = []

    # --- events ---
    events_url = f"https://api.github.com/users/{username}/events/public"
    try:
        resp = requests.get(
            events_url,
            headers=headers,
            params={"per_page": int(cfg.get("events_per_page", 30))},
            timeout=HTTP_TIMEOUT,
        )
        if resp.status_code == 404:
            return FetchResult(source="github", error=f"用户 {username!r} 不存在或不可公开访问")
        if resp.status_code == 403 and "rate limit" in resp.text.lower():
            return FetchResult(
                source="github",
                error=f"GitHub 限流，匿名配额可能已耗尽。请配置 {token_env}。{authed_note}",
            )
        resp.raise_for_status()
        for event in resp.json():
            etype = event.get("type", "")
            if interesting and etype not in interesting:
                continue
            repo_name = (event.get("repo") or {}).get("name", "")
            event_id = event.get("id") or f"{repo_name}:{etype}:{event.get('created_at')}"
            title = f"[{etype}] {repo_name}".strip()
            signals.append(
                Signal(
                    source="github_events",
                    dedup_key=f"gh-event:{event_id}",
                    title=title,
                    url=f"https://github.com/{repo_name}" if repo_name else "",
                    summary="",
                    points=0.0,
                    extra={
                        "event_type": etype,
                        "repo": repo_name,
                        "created_at": event.get("created_at") or "",
                    },
                    fetched_at=now_iso(),
                )
            )
    except Exception as exc:  # noqa: BLE001
        return FetchResult(source="github", error=f"events 抓取失败：{exc}")

    # --- repos ---
    repos_url = f"https://api.github.com/users/{username}/repos"
    try:
        resp = requests.get(
            repos_url,
            headers=headers,
            params={"sort": "pushed", "per_page": int(cfg.get("repos_per_page", 20))},
            timeout=HTTP_TIMEOUT,
        )
        resp.raise_for_status()
        for repo in resp.json():
            full_name = repo.get("full_name") or repo.get("name") or ""
            signals.append(
                Signal(
                    source="github_repos",
                    dedup_key=f"gh-repo:{full_name}",
                    title=repo.get("name") or "",
                    url=repo.get("html_url") or f"https://github.com/{full_name}",
                    summary=(repo.get("description") or "")[:300],
                    points=float(repo.get("stargazers_count") or 0),
                    extra={
                        "language": repo.get("language") or "",
                        "pushed_at": repo.get("pushed_at") or "",
                        "stars": repo.get("stargazers_count") or 0,
                    },
                    fetched_at=now_iso(),
                )
            )
    except Exception as exc:  # noqa: BLE001
        # events 成功就算成功，repos 失败记进 error 但不丢已抓到的 events
        return FetchResult(source="github", signals=signals, error=f"repos 抓取失败：{exc}")

    note = f" {authed_note}" if authed_note else ""
    return FetchResult(source="github", signals=signals, error=("note:" + note) if note else "")


# ──────────────────────────────────────────────────────────
# 源 3：RSS（feedparser）
# ──────────────────────────────────────────────────────────


def _parse_feed_entry(entry: dict[str, Any], feed_name: str, group: str) -> Signal:
    link = entry.get("link") or ""
    title = entry.get("title") or ""
    summary = entry.get("summary") or entry.get("description") or ""
    summary = re.sub(r"<[^>]+>", " ", summary)
    summary = re.sub(r"\s+", " ", summary).strip()[:300]
    dedup = link or entry.get("id") or title or feed_name + ":" + (entry.get("published", ""))
    upvotes = 0.0
    for key in ("ups", "upvotes", "score"):
        if key in entry and entry[key]:
            try:
                upvotes = float(entry[key])
                break
            except (TypeError, ValueError):
                continue
    return Signal(
        source="rss",
        dedup_key=f"rss:{dedup}",
        title=title,
        url=link,
        summary=summary,
        points=upvotes,
        extra={
            "feed_name": feed_name,
            "feed_group": group,
            "published": entry.get("published") or "",
        },
        fetched_at=now_iso(),
    )


def fetch_rss(cfg: dict[str, Any], verify_only: bool = False) -> FetchResult:
    if not cfg.get("enabled", True):
        return FetchResult(source="rss", skipped=True, skipped_reason="配置关闭")
    if feedparser is None:
        return FetchResult(source="rss", error="feedparser 未安装：pip3 install feedparser")

    feeds: list[dict[str, Any]] = cfg.get("feeds") or []
    if not feeds:
        return FetchResult(source="rss", skipped=True, skipped_reason="无订阅源")

    signals: list[Signal] = []
    health_rows: list[dict[str, Any]] = []
    for feed in feeds:
        name = feed.get("name") or feed.get("url") or ""
        url = feed.get("url") or ""
        group = feed.get("group") or ""
        parsed = feedparser.parse(url, request_headers={"User-Agent": USER_AGENT})
        bozo = getattr(parsed, "bozo", 1)
        entries = list(parsed.entries or [])
        ok = bool(entries) or (not bozo)
        health_rows.append(
            {
                "name": name,
                "url": url,
                "group": group,
                "status": "ok" if ok else "fail",
                "entries": len(entries),
                "bozo": bool(bozo),
                "bozo_exception": str(getattr(parsed, "bozo_exception", ""))[:120] if bozo else "",
                "declared": feed.get("status", "pending"),
            }
        )
        if verify_only:
            continue
        if not ok:
            continue  # 死链跳过，不进信号
        for entry in entries[:15]:  # 每个 feed 最多取 15 条，控量
            signals.append(_parse_feed_entry(entry, name, group))

    # RSS 健康报告（verify 或抓取都写，方便你看到哪些 feed 挂了）
    _write_feed_health(health_rows)

    if verify_only:
        return FetchResult(source="rss", signals=[], error="verify-only: 健康报告已写入 _inbox/feed-health.md")
    return FetchResult(source="rss", signals=signals)


def _write_feed_health(rows: list[dict[str, Any]]) -> None:
    INBOX_ROOT.mkdir(parents=True, exist_ok=True)
    out = INBOX_ROOT / "feed-health.md"
    lines = [
        "# RSS Feed 健康度",
        "",
        f"> 自动生成：{now_iso()}。`status=ok` 表示能拉到 entries 或无解析错误；`fail` 表示死链/超时，该 feed 会在本次抓取中被跳过。",
        "",
        "| 名称 | 分组 | 实测 | 配置标注 | 条目数 | 异常 |",
        "|------|------|------|---------|--------|------|",
    ]
    for row in sorted(rows, key=lambda r: (r["status"], r["group"], r["name"])):
        lines.append(
            f"| {row['name']} | {row['group']} | {row['status']} | {row['declared']} | {row['entries']} | {row['bozo_exception'] or ''} |"
        )
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")


# ──────────────────────────────────────────────────────────
# 源 4：本地（content/*/published metrics + leads/ needs）
# ──────────────────────────────────────────────────────────


def _iter_published_docs() -> Iterable[tuple[str, str, dict[str, Any]]]:
    """复用 agora.py 的 parse_markdown 逻辑（本地 import，避免循环依赖时手写一份等价解析）。"""
    # 这里故意不 import agora，保持 discover.py 自包含。
    for slug_dir in sorted(CONTENT_ROOT.glob("*")):
        if not slug_dir.is_dir() or slug_dir.name.startswith("_") or slug_dir.name.startswith("."):
            continue
        published_dir = slug_dir / "published"
        if not published_dir.exists():
            continue
        for md in sorted(published_dir.glob("*.md")):
            yield slug_dir.name, str(md), _parse_frontmatter(md)


def _parse_frontmatter(path: Path) -> dict[str, Any]:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end = idx
            break
    if end is None:
        return {}
    fm: dict[str, Any] = {}
    for line in lines[1:end]:
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, raw = line.split(":", 1)
        fm[key.strip()] = raw.strip().strip('"').strip("'")
    return fm


def _to_float(value: Any) -> float:
    try:
        return float(str(value).strip())
    except (TypeError, ValueError):
        return 0.0


def fetch_local_history(cfg: dict[str, Any]) -> FetchResult:
    if not cfg.get("enabled", True):
        return FetchResult(source="local_history", skipped=True, skipped_reason="配置关闭")

    thresholds = cfg.get("high_performance_thresholds") or {}
    min_views = float(thresholds.get("min_views", 500))
    min_likes = float(thresholds.get("min_likes", 20))

    signals: list[Signal] = []
    for slug, path_str, fm in _iter_published_docs():
        views = _to_float(fm.get("views"))
        likes = _to_float(fm.get("likes"))
        if views < min_views and likes < min_likes:
            continue
        title = fm.get("title") or slug
        signals.append(
            Signal(
                source="local_history",
                dedup_key=f"local-history:{slug}",
                title=f"[历史高表现] {title}",
                url=path_str,
                summary=f"views={views:.0f} likes={likes:.0f} column={fm.get('column','')}",
                points=max(views / 100.0, likes),  # 归一到和 HN points 同量级
                extra={
                    "slug": slug,
                    "views": views,
                    "likes": likes,
                    "column": fm.get("column", ""),
                    "platform": fm.get("platform", ""),
                },
                fetched_at=now_iso(),
            )
        )
    return FetchResult(source="local_history", signals=signals)


def fetch_local_leads(cfg: dict[str, Any]) -> FetchResult:
    if not cfg.get("enabled", True):
        return FetchResult(source="local_leads", skipped=True, skipped_reason="配置关闭")

    leads_root = ROOT / "leads" / "contacts"
    if not leads_root.exists():
        return FetchResult(source="local_leads", skipped=True, skipped_reason="leads/contacts 不存在")

    signals: list[Signal] = []
    for md in sorted(leads_root.glob("*.md")):
        fm = _parse_frontmatter(md)
        name = fm.get("name") or md.stem
        intent = fm.get("intent") or ""
        # 解析 needs 字段（可能是 "[a, b]" 列表或纯文本）
        needs_raw = fm.get("needs", "")
        needs = _parse_list_field(needs_raw)
        if not needs:
            continue
        signals.append(
            Signal(
                source="local_leads",
                dedup_key=f"local-leads:{md.stem}",
                title=f"[线索需求] {name}: {needs[0] if len(needs) == 1 else '; '.join(needs[:3])}",
                url=str(md.relative_to(ROOT)),
                summary=f"意向={intent} 需求={needs}",
                points=5.0 if intent in ("高", "high", "High") else 3.0,  # 高意向 lead 权重更高
                extra={"name": name, "intent": intent, "needs": needs},
                fetched_at=now_iso(),
            )
        )
    return FetchResult(source="local_leads", signals=signals)


def _parse_list_field(raw: str) -> list[str]:
    raw = raw.strip()
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1]
        return [item.strip().strip('"').strip("'") for item in inner.split(",") if item.strip()]
    if raw:
        return [raw]
    return []


# ──────────────────────────────────────────────────────────
# 去重（跨天，近 N 天）
# ──────────────────────────────────────────────────────────


def load_recent_dedup_keys(lookback_days: int, today: date, current_source: str | None = None) -> set[str]:
    """读取近 N 天 signals/ 下的 dedup_key，本源当天的不计（避免空跑时把自己当重复）。"""
    keys: set[str] = set()
    for offset in range(1, lookback_days + 1):
        day = today - timedelta(days=offset)
        for json_file in SIGNALS_DIR.glob(f"{day.isoformat()}_*.json"):
            try:
                payload = json.loads(json_file.read_text(encoding="utf-8"))
            except Exception:  # noqa: BLE001
                continue
            for sig in payload.get("signals", []):
                if current_source and sig.get("source") != current_source:
                    continue
                key = sig.get("dedup_key")
                if key:
                    keys.add(key)
    return keys


# ──────────────────────────────────────────────────────────
# 写出
# ──────────────────────────────────────────────────────────


def write_signals(source: str, day: date, signals: list[Signal]) -> Path:
    SIGNALS_DIR.mkdir(parents=True, exist_ok=True)
    out = SIGNALS_DIR / f"{day.isoformat()}_{source}.json"
    payload = {
        "source": source,
        "date": day.isoformat(),
        "count": len(signals),
        "fetched_at": now_iso(),
        "signals": [s.to_dict() for s in signals],
    }
    out.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return out


def write_candidates_raw(day: date, results: list[FetchResult]) -> Path:
    INBOX_ROOT.mkdir(parents=True, exist_ok=True)
    out = INBOX_ROOT / f"_candidates_raw-{day.isoformat()}.md"
    lines = [
        f"# 候选主题（未打分）— {day.isoformat()}",
        "",
        f"> cron 抓取于 {now_iso()} 自动生成。这是**未打分**的原始信号聚合，等待 Agent 在对话内打分聚类出 5 候选。",
        "> 打分规则见 `brain/pipeline/guides/topic-scoring.md`。",
        "",
    ]
    total = 0
    skipped: list[str] = []
    errors: list[str] = []
    for result in results:
        if result.skipped:
            skipped.append(f"- {result.source}: {result.skipped_reason}")
            continue
        if result.error and not result.signals and not result.error.startswith("note:"):
            errors.append(f"- {result.source}: {result.error}")
            continue
        total += len(result.signals)
        lines.append(f"## {result.source}（{len(result.signals)} 条）")
        if result.error and result.error.startswith("note:"):
            lines.append(f"> {result.error[5:].strip()}")
            lines.append("")
        if not result.signals:
            lines.append("（无信号）\n")
            continue
        lines.append("")
        lines.append("| 标题 | points | url |")
        lines.append("|------|--------|-----|")
        for sig in result.signals:
            title = (sig.title or "").replace("|", "\\|")[:80]
            lines.append(f"| {title} | {sig.points:.0f} | {sig.url} |")
        lines.append("")
    lines.insert(4, f"> 本次共抓取 **{total}** 条原始信号。")
    if skipped:
        lines.append("## 跳过的源")
        lines.extend(skipped)
        lines.append("")
    if errors:
        lines.append("## ⚠️ 抓取失败（需关注）")
        lines.extend(errors)
        lines.append("")
        lines.append("> GitHub 失败通常是匿名限流，配置 `GITHUB_TOKEN` 即可解决。")
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


# ──────────────────────────────────────────────────────────
# 编排
# ──────────────────────────────────────────────────────────


SOURCE_DISPATCH = {
    "hn": ("hackernews", lambda cfg: fetch_hackernews(cfg)),
    "hackernews": ("hackernews", lambda cfg: fetch_hackernews(cfg)),
    "github": ("github", lambda cfg: fetch_github(cfg)),
    "rss": ("rss", lambda cfg: fetch_rss(cfg)),
    "local": ("local", None),  # local 拆成两个子源
}


def run_fetch(day: date, source_filter: str | None, lookback_days: int) -> int:
    config = load_config()

    # 决定要跑哪些源
    targets: list[str] = []
    if source_filter:
        if source_filter == "local":
            targets = ["local"]
        elif source_filter in SOURCE_DISPATCH:
            targets = [source_filter]
        else:
            print(f"未知源：{source_filter}（可选: hn/github/rss/local/all）")
            return 1
    else:
        targets = ["hn", "github", "rss", "local"]

    results: list[FetchResult] = []
    for target in targets:
        if target == "hn":
            results.append(_fetch_with_dedup("hackernews", config.get("hackernews", {}), fetch_hackernews, day, lookback_days))
        elif target == "github":
            results.append(_fetch_with_dedup("github", config.get("github", {}), fetch_github, day, lookback_days))
        elif target == "rss":
            results.append(_fetch_with_dedup("rss", config.get("rss", {}), fetch_rss, day, lookback_days))
        elif target == "local":
            local_cfg = config.get("local", {})
            # local 源低频，默认用全局 lookback（14）；可在 topic_sources.yml 覆盖
            local_lookback = int(local_cfg.get("dedup_lookback_days", lookback_days)) if isinstance(local_cfg, dict) else lookback_days
            r_hist = fetch_local_history(local_cfg)
            r_hist = _apply_dedup(r_hist, "local_history", day, local_lookback)
            results.append(r_hist)
            r_leads = fetch_local_leads(local_cfg)
            r_leads = _apply_dedup(r_leads, "local_leads", day, local_lookback)
            results.append(r_leads)
        # 礼貌延迟，避免被限流
        if target in ("hn", "github", "rss"):
            time.sleep(0.5)

    # 写出每源 signals
    source_map: dict[str, list[Signal]] = {}
    for result in results:
        source_map.setdefault(result.source, []).extend(result.signals)
    for source, signals in source_map.items():
        write_signals(source, day, signals)

    # 写聚合候选清单
    raw_path = write_candidates_raw(day, results)

    # 控制台小结
    print(f"=== discover --fetch @ {day.isoformat()} ===")
    for result in results:
        if result.skipped:
            print(f"  {result.source:18} SKIP  ({result.skipped_reason})")
        elif result.error and not result.signals and not result.error.startswith("note:"):
            print(f"  {result.source:18} ERROR ({result.error[:80]})")
        else:
            note = f" [{result.error[5:].strip()}]" if result.error.startswith("note:") else ""
            print(f"  {result.source:18} {len(result.signals):4d} 条{note}")
    print(f"\n候选清单 → {raw_path.relative_to(ROOT)}")
    print(f"原始信号 → {SIGNALS_DIR.relative_to(ROOT)}/{day.isoformat()}_*.json")
    return 0


def _fetch_with_dedup(label: str, cfg: dict[str, Any], fetcher, day: date, lookback_days: int) -> FetchResult:
    result = fetcher(cfg)
    # 优先用源自己的 dedup_lookback_days，没有则回退到全局默认
    per_source_lookback = cfg.get("dedup_lookback_days") if isinstance(cfg, dict) else None
    effective = int(per_source_lookback) if per_source_lookback else lookback_days
    return _apply_dedup(result, label, day, effective)


def _apply_dedup(result: FetchResult, source_label: str, day: date, lookback_days: int) -> FetchResult:
    if result.skipped or (result.error and not result.signals):
        return result
    seen = load_recent_dedup_keys(lookback_days, day, current_source=source_label)
    deduped: list[Signal] = []
    dropped = 0
    for sig in result.signals:
        if sig.dedup_key in seen:
            dropped += 1
            continue
        seen.add(sig.dedup_key)
        deduped.append(sig)
    result.signals = deduped
    if dropped:
        existing = result.error
        note = f"去重丢弃 {dropped} 条（近 {lookback_days} 天已出现）"
        result.error = f"{existing} {note}".strip() if existing else note
    return result


def run_verify() -> int:
    config = load_config()
    result = fetch_rss(config.get("rss", {}), verify_only=True)
    health = INBOX_ROOT / "feed-health.md"
    print(f"RSS 健康报告 → {health.relative_to(ROOT) if health.exists() else '(未生成)'}")
    if result.error:
        print(result.error)
    return 0


def main(argv: list[str] | None = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(prog="agora discover", description="选题发现：抓取公开信号 → _inbox/")
    parser.add_argument("--fetch", action="store_true", help="执行抓取")
    parser.add_argument("--verify", action="store_true", help="只测 RSS 死链，更新 feed-health.md")
    parser.add_argument("--source", default=None, help="只抓某个源: hn|github|rss|local|all（默认 all）")
    parser.add_argument("--date", default=None, help="指定日期 YYYY-MM-DD，默认今天（便于补跑）")
    parser.add_argument("--lookback", type=int, default=14, help="去重回看天数，默认 14")

    args = parser.parse_args(argv)

    if args.verify:
        return run_verify()
    if not args.fetch:
        parser.error("需要 --fetch 或 --verify")
        return 2

    day: date
    if args.date:
        try:
            day = date.fromisoformat(args.date)
        except ValueError:
            print(f"--date 格式错误：{args.date}（应为 YYYY-MM-DD）")
            return 1
    else:
        day = date.today()

    source = None if args.source in (None, "all") else args.source
    return run_fetch(day, source, args.lookback)


if __name__ == "__main__":
    raise SystemExit(main())
