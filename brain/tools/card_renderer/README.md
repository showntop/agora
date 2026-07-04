# card_renderer — 小红书卡片渲染器

> 将 `brain/xiaohongshu/` 工作流产出的 Markdown 笔记，自动渲染为小红书图文卡片 PNG。
> 每张卡片 750×1000px（3:4 竖图，小红书标准比例）。

## 依赖

```bash
pip install playwright
playwright install chromium
```

## 用法

```bash
# 完整流程：解析 Markdown → 生成 HTML → 截图为 PNG
python -m brain.tools.card_renderer.render content/prompt-cache/published/小红书.md

# 指定输出目录
python -m brain.tools.card_renderer.render content/prompt-cache/published/小红书.md -o content/prompt-cache/assets/

# 只生成 HTML，不截图（不需要 playwright）
python -m brain.tools.card_renderer.render content/prompt-cache/published/小红书.md --no-screenshot
```

## 输出

```
content/{slug}/assets/
├── 01.png    ← 封面卡（第 1 张）
├── 02.png    ← 内容卡
├── 03.png    ← 内容卡
├── 04.png    ← 内容卡
└── 05.png    ← 互动卡（最后一张）
```

## 工作原理

```
小红书.md (Markdown)
  ↓ parse_frontmatter()    提取 title / structure / source
  ↓ parse_cards()          按 --- 分割为卡片列表
  ↓ render_html()          每张卡 → HTML <div class="card">
  ↓ screenshot_cards()     playwright 逐张截图 → PNG
  ↓
01.png ~ 05.png
```

## 卡片主题

按卡片位置自动分配主题：

| 位置 | 主题 | 背景 |
|------|------|------|
| 第 1 张（封面） | 深色渐变 | 深蓝 → 深紫 |
| 中间张（内容） | 循环 5 套配色 | 白 / 深蓝 / 浅蓝 / 暖白 / 浅灰 |
| 最后一张（互动） | 暖色渐变 | 红 → 粉 |

主题在 `render.py` 的 `COVER_THEME` / `CTA_THEME` / `CONTENT_THEMES` 中定义，可自行修改。

## 发布到小红书

1. 运行渲染器，生成 PNG 卡片
2. 打开小红书 App → 点「+」→ 选图文
3. 上传 `assets/` 下的 PNG（按顺序）
4. 标题填 Markdown frontmatter 里的 `title`
5. 正文区贴摘要 + 标签（从 Markdown 末尾复制）
6. 发布
