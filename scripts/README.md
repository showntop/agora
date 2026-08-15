# scripts · 说明

> 本仓库保留两条路：
> 1. **Obsidian 插件方案**：Copilot 自主 Agent + QuickAdd + Templater + Dataview，日常写作继续可以只在 Obsidian 内完成。
> 2. **本地 CLI 辅助**：`scripts/agora.py` 用来扫描、校验、打包和回填内容状态，适合做闭环管理和批量整理。
>
> 核心流程命令见 [[使用教程]]。

## 现存脚本（辅助工具）

| 脚本 | 用途 | 是否需要 |
|------|------|---------|
| `agora.py` | 扫描内容、检查 frontmatter、生成发布包、回填发布信息、回填数据、生成周报；`package` 会同时生成 `发布包.md`、`公众号.md`、`知乎.md`、`小红书.md`；`publish` / `sync-metrics` 支持按平台入口；`discover` 选题发现（委托给 `discover.py`） | 推荐 |
| `discover.py` | 选题发现：每日抓取 HN / GitHub / RSS / 本地信号 → 去重 → 写入 `content/_inbox/`。配置见 `topic_sources.yml`，设计见 `docs/选题自动化.md`。**不调 LLM**，打分聚类留在 Agent 对话里 | 启用选题自动化后必装 |
| `proxy.py` | CORS 代理：Obsidian 插件 → 自定义中转 `zxcs99.cn`，给 Text Generator 用 | 仅当用 Text Generator 走中转时启动，否则可忽略 |
| `test_api.py` | DeepSeek API 连通性测试 | 排查问题时用 |

> 📌 **配图工具已迁移到 `brain/tools/image-providers/`**（工具层），配图业务逻辑由 `baoyu-article-illustrator` skill（已安装）负责。详见 `brain/tools/README.md`。

---

## 选题自动化（`agora.py discover`）

> 完整设计见 [`docs/选题自动化.md`](../docs/选题自动化.md)，打分规则见 [`brain/pipeline/guides/topic-scoring.md`](../brain/pipeline/guides/topic-scoring.md)。

### 依赖

```bash
pip3 install pyyaml requests feedparser
```

### 手动跑

```bash
# 抓全部源（今天），写入 content/_inbox/
python3 scripts/agora.py discover --fetch

# 只抓某个源
python3 scripts/agora.py discover --fetch --source hn     # 可选: hn|github|rss|local|all

# 补跑某天
python3 scripts/agora.py discover --fetch --date 2026-07-03

# 只测 RSS 死链，更新 content/_inbox/feed-health.md（不加新源后建议先跑一次）
python3 scripts/agora.py discover --verify
```

抓取是**确定性、无 LLM** 的：产出 `content/_inbox/signals/{date}_*.json`（原始信号）和 `content/_inbox/_candidates_raw-{date}.md`（未打分清单）。打分、聚类、出 5 候选在 Agent 对话里做（你说"今天看选题"即可）。

### GitHub token（可选但强烈推荐）

匿名抓 GitHub 容易触发限流。配一个**只读** fine-grained PAT（Public Repositories read-only 即可），写进 `.env`：

```bash
echo 'GITHUB_TOKEN=ghp_xxxxxxxx' >> .env   # .env 已在 .gitignore，不会进 git
```

配好后 `discover --fetch --source github` 会抓你自己的 events/repos（差异化最强的选题源）。

### 定时（每天自动抓）

**方案 A：cron**（Linux / macOS 通用）

```bash
crontab -e
# 每天早上 8:30 抓取选题信号（错开整点，避免和全网撞）
30 8 * * * cd "/Users/denny/Documents/Obsidian Vault/agora" && /usr/bin/env python3 scripts/agora.py discover --fetch >> content/_inbox/discover.log 2>&1
```

> 用绝对路径的 Python：如果 `feedparser` 装在特定环境，把 `python3` 换成该环境的绝对路径（`which python3` 查）。

**方案 B：macOS launchd**（推荐——Mac 合盖休眠后，launchd 会在唤醒后补跑错过的任务，cron 不会）

新建 `~/Library/LaunchAgents/com.agora.discover.plist`：

```xml
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>com.agora.discover</string>
    <key>ProgramArguments</key>
    <array>
        <string>/usr/bin/env</string>
        <string>python3</string>
        <string>scripts/agora.py</string>
        <string>discover</string>
        <string>--fetch</string>
    </array>
    <key>WorkingDirectory</key><string>/Users/denny/Documents/Obsidian Vault/agora</string>
    <key>StartCalendarInterval</key><dict><key>Hour</key><integer>8</integer><key>Minute</key><integer>30</integer></dict>
    <key>StandardOutPath</key><string>content/_inbox/discover.log</string>
    <key>StandardErrorPath</key><string>content/_inbox/discover.log</string>
</dict>
</plist>
```

加载：`launchctl load ~/Library/LaunchAgents/com.agora.discover.plist`

### 日常节奏

```
每天 08:30   cron 自动抓 → _inbox/signals/ + _candidates_raw-{date}.md
你方便时     在对话里说「今天看选题」→ Agent 打分聚类出 5 候选 → 你选 1 个
选中后       Agent 生成 content/{slug}/idea.md → 自动进入 research 工作流
每周六       agora.py weekly-report → 回填数据，反向校准打分权重
```
