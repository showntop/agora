---
cssclasses:
  - home-board
---

# 🏠

## 📍 我的待办

> 每个选题一行。点最右"详情"跳到对应文件，改 frontmatter 的 `status`，保存，watcher 自动接下一步。

<!-- AGORA_TODO_START -->
<!-- 待办表由 next_action.py 自动生成，勿手改 -->

**5 项待处理：**

| 选题 | 待办 | 详情 |
|------|------|------|
| 我给 Agent 做了摘要压缩，结果比不压还差 | 📊 回填数据：`agora.py sync-metrics agent-memory <平台>` | [→ 公众号](agent-memory/published/公众号.md) |
| 2026-06-24-agent 死锁 | 💡 review 选题值不值得做 → 改 idea.md status 为 `research` | [→ idea](agent-死锁/idea.md) |
| 为什么我放弃 LangChain，自己用 Go… | 📋 大纲已生成 → review outlines.md 选 1 版 → 改 status 为 drafting | [→ outlines](llmack-vs-langchain/outlines.md) |
| Page Index：RAG 索引策略的起点与… | ✍️ 写正文 drafts/v1.md（创作，需要你） | [→ v1](page-index/drafts/v1.md) |
| workrally-agent-upgrade | 💡 review 选题值不值得做 → 改 idea.md status 为 `research` | [→ idea](workrally-agent-upgrade/idea.md) |

<!-- AGORA_TODO_END -->

---

## 🔥 今日热点（候选信号）

```dataview
TABLE WITHOUT ID
  link(file.link, file.name) AS "原始信号清单"
FROM "content/_inbox"
WHERE startswith(file.name, "_candidates_raw")
SORT file.name DESC
LIMIT 3
```

> 想看今天抓到什么选题信号，点上面最新的。对话里说「今天看选题」让 Agent 打分出候选，或「选 N」选定。

---

## 📊 最近发布

```dataview
TABLE WITHOUT ID
  link(file.link, title) AS "已发布文章",
  platform AS "平台",
  published_at AS "发布日期"
FROM "content"
WHERE contains(file.folder, "/published") AND status = "published"
SORT published_at DESC
LIMIT 5
```

---

> **怎么推进**：点待办里的选题 → 改 frontmatter 的 `status` → 保存 → 后台 watcher 自动接手。
> **status 流转**：`research`（跑信息）/ `confirmed`（跑大纲）/ `review`（跑改写）/ `archived`（否决）
> 规则：[[brain/watcher-contract]] · 后台：[[_inbox/watcher.log]] · RSS：[[_inbox/feed-health]]
