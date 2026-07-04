#!/usr/bin/env python3
"""
小红书卡片渲染器 v3：Markdown 笔记 → PNG 卡片图片

设计标准（对标小红书知识类爆款）：
- 分辨率：1080×1440（3:4 竖图）
- 配色：每卡 ≤3 色（暖米底 + 赤陶强调 + 深棕正文）
- 字号：封面标题 72px / 卡片标题 44px / 正文 32px
- 行距：2.0 倍（行业标准 1.5-2x）
- 每行字数：~20 字（行业标准 15-20）
- 视觉组件：✅/❌/⚠️ 彩色框、序号圆点、加粗高亮

用法：
  python -m brain.tools.card_renderer.render <markdown_file> [--output-dir <dir>] [--no-screenshot]
"""

import re
import sys
import os
import html
import argparse
from pathlib import Path


# ── 设计 Token（3 色制：底 + 强调 + 文字） ────────────────────────

BG_WARM = "#f5efe0"          # 暖米白（主底色）
BG_DARK = "#2c2419"          # 深棕（深色卡底色）
BG_TINT = "#fce8e0"          # 微粉（CTA 卡底色）

TEXT_DARK = "#3d2e1f"        # 深棕（正文，浅底卡）
TEXT_LIGHT = "#faf6f0"       # 米白（正文，深底卡）
TEXT_MUTED = "#9a8770"       # 柔棕（注释/页码）

ACCENT = "#b4643c"           # 赤陶（标题、强调、装饰条）
ACCENT_LIGHT = "#d4916e"     # 浅赤陶（深色卡上的标题色）
ACCENT_BG = "rgba(180,100,60,0.10)"  # 赤陶半透明（高亮底色）

OK_BG = "rgba(106,142,96,0.12)"      # 绿色框底
OK_BORDER = "#6a8e60"
WARN_BG = "rgba(200,160,60,0.12)"    # 黄色框底
WARN_BORDER = "#c8a03c"
ERR_BG = "rgba(196,120,120,0.12)"    # 粉色框底
ERR_BORDER = "#c47878"

CARD_W = 1080
CARD_H = 1440
PAD_X = 96                   # 水平内边距（控字数：1080-192=888px ≈ 22字/行@32px）


# ── Markdown 解析 ─────────────────────────────────────────────────

def parse_frontmatter(md_text):
    fm_match = re.match(r"^---\n(.*?)\n---\n", md_text, re.DOTALL)
    if not fm_match:
        return {}, md_text
    frontmatter = {}
    for line in fm_match.group(1).split("\n"):
        if ":" in line:
            key, _, value = line.partition(":")
            frontmatter[key.strip()] = value.strip().strip('"').strip("'")
    return frontmatter, md_text[fm_match.end():]


def extract_card_content(md_text):
    match = re.search(
        r"<!--\s*CARD_CONTENT_START\s*-->(.*?)<!--\s*CARD_CONTENT_END\s*-->",
        md_text, re.DOTALL,
    )
    return match.group(1).strip() if match else md_text.strip()


def parse_cards(md_text):
    sections = re.split(r"\n---\n", md_text.strip())
    cards = []
    tags = None
    for section in sections:
        section = section.strip()
        if not section:
            continue
        lines = section.split("\n")
        if lines and re.match(r"^#\S+(?:\s+#\S+)+", lines[-1].strip()):
            tags = lines[-1].strip()
            lines = lines[:-1]
            section = "\n".join(lines).strip()
        title = None
        body_lines = []
        for line in lines:
            s = line.strip()
            if s.startswith("## ") and title is None:
                title = s[3:].strip()
            elif s.startswith("# ") and not cards:
                title = s[2:].strip()
            else:
                body_lines.append(line)
        body = "\n".join(body_lines).strip()
        cards.append({"title": title, "body": body, "tags": tags if tags and not cards else None})
    if tags and cards:
        cards[-1]["tags"] = tags
    return cards


# ── Markdown → HTML（带视觉组件） ─────────────────────────────────

def md_to_html(text):
    text = html.escape(text)

    # 代码块
    text = re.sub(r"```(\w*)\n(.*?)```", r'<pre class="code-block">\2</pre>', text, flags=re.DOTALL)
    text = re.sub(r"`([^`]+)`", r'<code class="inline-code">\1</code>', text)

    # 加粗 → 高亮标记
    text = re.sub(r"\*\*(.+?)\*\*", r'<mark>\1</mark>', text)

    lines = text.split("\n")
    result = []
    in_list = False
    in_quote = False
    list_counter = 0

    for line in lines:
        stripped = line.strip()

        if not stripped:
            if in_list:
                result.append("</ul>")
                in_list = False
            if in_quote:
                result.append("</blockquote>")
                in_quote = False
            continue

        # ✅ / ❌ / ⚠️ → 彩色提示框
        if stripped.startswith("✅"):
            if in_list:
                result.append("</ul>")
                in_list = False
            result.append(f'<div class="tip-box tip-ok">{stripped}</div>')
            continue
        if stripped.startswith("❌"):
            if in_list:
                result.append("</ul>")
                in_list = False
            result.append(f'<div class="tip-box tip-err">{stripped}</div>')
            continue
        if stripped.startswith("⚠️"):
            if in_list:
                result.append("</ul>")
                in_list = False
            result.append(f'<div class="tip-box tip-warn">{stripped}</div>')
            continue

        # 列表项 → 序号圆点
        if stripped.startswith("- "):
            if not in_list:
                result.append('<ul class="card-list">')
                in_list = True
                list_counter = 0
            list_counter += 1
            result.append(f'<li><span class="list-num">{list_counter}</span>{stripped[2:]}</li>')
            continue

        # 引用
        if stripped.startswith("> "):
            if in_list:
                result.append("</ul>")
                in_list = False
            if not in_quote:
                result.append('<blockquote class="card-quote">')
                in_quote = True
            result.append(f"<p>{stripped[2:]}</p>")
            continue

        if in_list:
            result.append("</ul>")
            in_list = False
        if in_quote:
            result.append("</blockquote>")
            in_quote = False

        result.append(f"<p>{stripped}</p>")

    if in_list:
        result.append("</ul>")
    if in_quote:
        result.append("</blockquote>")

    return "\n".join(result)


# ── 卡片渲染 ──────────────────────────────────────────────────────

def get_card_style(index, total):
    if index == 0:
        return {"bg": BG_WARM, "text": TEXT_DARK, "is_dark": False, "type": "cover"}
    if index == total - 1:
        return {"bg": BG_TINT, "text": TEXT_DARK, "is_dark": False, "type": "cta"}
    if index % 3 == 0:
        return {"bg": BG_DARK, "text": TEXT_LIGHT, "is_dark": True, "type": "content"}
    return {"bg": BG_WARM, "text": TEXT_DARK, "is_dark": False, "type": "content"}


def render_card(card, index, total, note_title, frontmatter):
    style = get_card_style(index, total)
    is_cover = style["type"] == "cover"
    is_cta = style["type"] == "cta"
    bg = style["bg"]
    text_color = style["text"]

    # 顶部标签
    if is_cover:
        structure = frontmatter.get("structure", "").replace("结构", "")
        tag = f'<div class="card-tag">{html.escape(structure)}</div>' if structure else ""
    elif is_cta:
        tag = '<div class="card-tag">互动</div>'
    else:
        tag = f'<div class="card-tag">{index} / {total}</div>'

    # 标题
    if is_cover:
        title_html = f'<h1 class="cover-title">{html.escape(card["title"] or note_title)}</h1>'
    elif card["title"]:
        title_html = f'<h2 class="card-title">{html.escape(card["title"])}</h2>'
    else:
        title_html = ""

    body_html = md_to_html(card["body"]) if card["body"] else ""

    # 标签不渲染到图片上（小红书标签贴在文字区，不放图片）
    tags_html = ""

    footer = f"""
    <div class="card-footer">
      <span class="page-num">{index + 1} / {total}</span>
      <span class="brand">Agora</span>
    </div>"""

    accent_bar = '<div class="accent-bar"></div>'

    return f"""
    <div class="card card-{index + 1}" style="background: {bg}; color: {text_color};">
      {accent_bar}
      <div class="card-inner">
        {tag}
        {title_html}
        <div class="card-body">{body_html}</div>
        {tags_html}
      </div>
      {footer}
    </div>"""


def render_html(frontmatter, cards, note_title):
    total = len(cards)
    cards_html = "\n".join(
        render_card(card, i, total, note_title, frontmatter) for i, card in enumerate(cards)
    )

    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{html.escape(note_title)} — 小红书卡片</title>
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  body {{
    background: #e8e0d0;
    font-family: "Noto Sans SC", -apple-system, "PingFang SC", "Microsoft YaHei", sans-serif;
    display: flex; flex-direction: column; align-items: center; gap: 32px; padding: 32px;
  }}

  /* ── 卡片容器 ── */
  .card {{
    width: {CARD_W}px; height: {CARD_H}px;
    border-radius: 24px; overflow: hidden; position: relative;
    display: flex; flex-direction: column;
    box-shadow: 0 8px 32px rgba(60, 40, 20, 0.12);
  }}
  .accent-bar {{ height: 8px; background: {ACCENT}; flex-shrink: 0; }}
  .card-inner {{
    flex: 1; padding: 72px {PAD_X}px 32px;
    display: flex; flex-direction: column; overflow: hidden;
  }}

  /* ── 顶部标签 ── */
  .card-tag {{
    display: inline-block; font-size: 22px; font-weight: 600;
    padding: 6px 20px; border-radius: 20px;
    background: {ACCENT}; color: {BG_WARM};
    margin-bottom: 36px; align-self: flex-start; letter-spacing: 2px;
  }}

  /* ── 封面标题（占 30-40% 面积） ── */
  .cover-title {{
    font-size: 72px; font-weight: 900; line-height: 1.3;
    margin-bottom: 48px; color: {ACCENT};
    letter-spacing: 2px;
    padding: 24px 32px; background: {ACCENT_BG}; border-radius: 16px;
    align-self: flex-start;
  }}

  /* ── 卡片标题 ── */
  .card-title {{
    font-size: 44px; font-weight: 800; line-height: 1.35;
    margin-bottom: 36px; color: {ACCENT};
    letter-spacing: 1px;
  }}

  /* ── 正文 ── */
  .card-body {{ flex: 1; overflow: hidden; }}
  .card-body p {{
    font-size: 32px; line-height: 2.0; margin-bottom: 24px;
  }}

  /* ── 加粗高亮 ── */
  .card-body mark {{
    background: {ACCENT_BG}; color: {ACCENT};
    padding: 2px 8px; border-radius: 6px; font-weight: 700;
  }}

  /* ── 序号列表 ── */
  .card-body ul.card-list {{ list-style: none; margin-bottom: 24px; }}
  .card-body ul.card-list li {{
    font-size: 32px; line-height: 1.9; padding-left: 56px;
    position: relative; margin-bottom: 20px;
  }}
  .card-body ul.card-list li .list-num {{
    position: absolute; left: 0; top: 6px;
    width: 40px; height: 40px; border-radius: 50%;
    background: {ACCENT}; color: {BG_WARM};
    font-size: 22px; font-weight: 700;
    display: flex; align-items: center; justify-content: center;
  }}

  /* ── 引用块（金句） ── */
  .card-body blockquote.card-quote {{
    background: {ACCENT_BG}; border-left: 6px solid {ACCENT};
    border-radius: 0 16px 16px 0; padding: 24px 28px;
    margin: 28px 0; font-size: 30px; font-weight: 700;
    line-height: 1.7; color: {ACCENT};
  }}
  .card-body blockquote.card-quote p {{ margin-bottom: 8px; }}

  /* ── ✅❌⚠️ 提示框 ── */
  .card-body .tip-box {{
    border-radius: 12px; padding: 16px 24px; margin-bottom: 16px;
    font-size: 30px; line-height: 1.7; font-weight: 600;
  }}
  .card-body .tip-ok {{ background: {OK_BG}; border-left: 5px solid {OK_BORDER}; }}
  .card-body .tip-err {{ background: {ERR_BG}; border-left: 5px solid {ERR_BORDER}; }}
  .card-body .tip-warn {{ background: {WARN_BG}; border-left: 5px solid {WARN_BORDER}; }}

  /* ── 代码块 ── */
  .card-body pre.code-block {{
    background: #1e1810; color: #e8dcc8;
    border-radius: 12px; padding: 28px 24px;
    font-size: 24px; line-height: 1.7;
    overflow-x: hidden; white-space: pre-wrap;
    font-family: "SF Mono", "Fira Code", "Courier New", monospace;
    margin-bottom: 24px;
  }}
  .card-body code.inline-code {{
    background: {ACCENT_BG}; padding: 4px 10px; border-radius: 6px;
    font-size: 28px; font-family: "SF Mono", "Fira Code", "Courier New", monospace;
    color: {ACCENT};
  }}

  /* ── 标签行 ── */
  .tags-row {{ margin-top: auto; padding-top: 28px; display: flex; flex-wrap: wrap; gap: 12px; }}
  .xhs-tag {{ font-size: 24px; color: {TEXT_MUTED}; }}

  /* ── 底部 ── */
  .card-footer {{
    display: flex; justify-content: space-between; align-items: center;
    padding: 20px {PAD_X}px 28px; flex-shrink: 0;
  }}
  .page-num {{ font-size: 20px; color: {TEXT_MUTED}; opacity: 0.5; letter-spacing: 2px; }}
  .brand {{ font-size: 20px; font-weight: 700; color: {ACCENT}; opacity: 0.4; letter-spacing: 3px; }}

  /* ── 深色卡覆盖 ── */
  .card[style*="{BG_DARK}"] .card-tag {{
    background: rgba(255,255,255,0.15); color: {TEXT_LIGHT};
  }}
  .card[style*="{BG_DARK}"] .cover-title,
  .card[style*="{BG_DARK}"] .card-title {{
    color: {ACCENT_LIGHT}; background: rgba(255,255,255,0.06);
  }}
  .card[style*="{BG_DARK}"] .card-body mark {{
    background: rgba(255,255,255,0.08); color: {ACCENT_LIGHT};
  }}
  .card[style*="{BG_DARK}"] .card-body ul.card-list li .list-num {{
    background: {ACCENT_LIGHT}; color: {BG_DARK};
  }}
  .card[style*="{BG_DARK}"] .card-body blockquote.card-quote {{
    background: rgba(255,255,255,0.06); border-left-color: {ACCENT_LIGHT}; color: {ACCENT_LIGHT};
  }}
  .card[style*="{BG_DARK}"] .card-body .tip-ok {{ background: rgba(106,142,96,0.15); }}
  .card[style*="{BG_DARK}"] .card-body .tip-err {{ background: rgba(196,120,120,0.15); }}
  .card[style*="{BG_DARK}"] .card-body .tip-warn {{ background: rgba(200,160,60,0.15); }}
  .card[style*="{BG_DARK}"] .card-body code.inline-code {{
    background: rgba(255,255,255,0.08); color: {ACCENT_LIGHT};
  }}
  .card[style*="{BG_DARK}"] .page-num {{ color: rgba(255,255,255,0.3); }}
  .card[style*="{BG_DARK}"] .brand {{ color: rgba(255,255,255,0.2); }}
</style>
</head>
<body>
{cards_html}
</body>
</html>"""


# ── Playwright 截图 ───────────────────────────────────────────────

def screenshot_cards(html_path, output_dir, num_cards):
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("错误：playwright 未安装。\n  pip install playwright\n  playwright install chromium", file=sys.stderr)
        return False

    os.makedirs(output_dir, exist_ok=True)
    file_url = f"file://{os.path.abspath(html_path)}"

    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page(viewport={"width": CARD_W + 100, "height": CARD_H + 100})
        page.goto(file_url)
        page.wait_for_load_state("networkidle")

        for i in range(num_cards):
            selector = f".card-{i + 1}"
            card_el = page.query_selector(selector)
            if card_el:
                output_path = os.path.join(output_dir, f"{i + 1:02d}.png")
                card_el.screenshot(path=output_path)
                print(f"  ✓ {output_path}")
            else:
                print(f"  ✗ 未找到卡片 {selector}", file=sys.stderr)

        browser.close()
    return True


# ── 主流程 ────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="小红书卡片渲染器：Markdown → PNG")
    parser.add_argument("markdown_file", help="小红书 Markdown 文件路径")
    parser.add_argument("--output-dir", "-o", default=None, help="PNG 输出目录")
    parser.add_argument("--no-screenshot", action="store_true", help="只生成 HTML")
    parser.add_argument("--html-output", default=None, help="HTML 输出路径")
    args = parser.parse_args()

    md_path = Path(args.markdown_file)
    if not md_path.exists():
        print(f"错误：文件不存在: {md_path}", file=sys.stderr)
        sys.exit(1)

    md_text = md_path.read_text(encoding="utf-8")
    frontmatter, remaining = parse_frontmatter(md_text)
    card_content = extract_card_content(remaining)
    cards = parse_cards(card_content)

    if not cards:
        print("错误：未解析到任何卡片", file=sys.stderr)
        sys.exit(1)

    note_title = frontmatter.get("title", md_path.stem)
    print(f"解析到 {len(cards)} 张卡片 | 标题: {note_title} | 结构: {frontmatter.get('structure', '?')}")

    html_content = render_html(frontmatter, cards, note_title)
    html_path = args.html_output or str(md_path.parent / "cards-preview.html")
    Path(html_path).write_text(html_content, encoding="utf-8")
    print(f"HTML: {html_path}")

    if args.no_screenshot:
        print(f"浏览器打开 {html_path} 查看效果。")
        return

    output_dir = args.output_dir or str(md_path.parent.parent / "assets")
    print(f"截图 → {output_dir}/")
    success = screenshot_cards(html_path, output_dir, len(cards))
    if success:
        print(f"\n✅ {len(cards)} 张卡片已保存到 {output_dir}/")
    else:
        print(f"\n⚠️ 截图失败，HTML: {html_path}")


if __name__ == "__main__":
    main()
