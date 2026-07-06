# Watcher 决策契约

> 这是**自动化守护脚本**（`scripts/watcher.py`）的行为契约。
> **核心机制：status 字段流转驱动。** 你改 status = 你在指挥系统，watcher 检测到变化就自动推进。
> 状态机真值以 `scripts/agora.py` 的 `KNOWN_STATUSES` 为准。

---

## 一、你的操作（极简，一个字段）

review 完某个文件后，**改它的 frontmatter `status` 字段**，保存。

```yaml
---
title: "..."
status: confirmed      # ← 改成下一步的 status，保存
---
```

**保存文件 = 告诉系统继续。** 不用按钮、不用切对话、不用额外字段。status 既是"现在在哪"，也是"指挥系统"的信号。

watcher 每 60 秒扫一次，对比快照（`content/_inbox/.watcher-state.json`）：
- status **变了** → 按下表触发
- status **没变** → 跳过
- **首次见到**某文件 → 只记入快照，不触发（避免启动时把历史状态当变化）

---

## 二、status 变化 → 动作映射

| 你把 status 改成 | 在哪个文件 | watcher 做什么 |
|-----------------|-----------|---------------|
| `research` | idea.md | 🤖 **自动跑** `run_research.py`（信息收集，claude headless） |
| `confirmed` | proposal.md | 🤖 **自动跑** `run_outline.py`（生成 3 版大纲） |
| `review` | drafts/v1.md | 🤖 **自动跑** `run_rewrite.py`（多平台改写） |
| `archived` | 任何文件 | 📦 归档（只标记，不动物理位置） |
| `research_done` | research.md | 🔔 通知你"该出 proposal"（判断环节，留人） |
| `proposed` | proposal.md | 🔔 通知你 review 核心论点 |
| `outlines_ready` | outlines.md | 🔔 通知你选 1 版大纲 |
| `drafting` | idea/drafts | 🔔 通知你写正文（创作留人） |
| `scheduled` | published/ | 🔔 通知你发布（发布确认留人） |
| `published` | published/ | 🔔 通知你回填数据 |

**自动跑的只有 3 个环节**：research 信息收集、大纲生成（半自动，3 版你选）、多平台改写。
其余只通知你介入——这些是判断/创作/发布，自动会毁内容。

---

## 三、护栏

每个自动动作（run_*.py）都过：
1. **工具白名单**：claude -p 用 `--allowedTools "Read,Write,Edit,WebSearch"`，**不给 Bash**
2. **目录锁定**：system prompt 写死"只动 `content/{slug}/` 下文件"
3. **产出校验**（不达标自动重跑 1 次，仍不达标通知你）：
   - research：lint 通过 + 竞品 ≥ 5 条 + 有"未满足需求"段
   - 大纲：≥ 3 版
   - 改写：公众号 ≥ 2000 字、小红书拆 ≥ 3 卡
4. **idempotent**：目标文件存在则跳过（`--force` 才覆盖）
5. **快照防重复**：status 处理后更新快照，不重复触发
6. **log**：每次动作记 `_inbox/watcher.log`

---

## 四、失败处理

- claude -p 报错 → 通知你"XX 环节失败：{错误}"，status 保持，你可改 status 重试
- 产出不达标 → 自动重跑 1 次；仍不达标 → 通知你人工介入
- watcher 自身崩溃 → launchd `KeepAlive` 自动重启

---

## 五、特殊操作

- **否决选题**：把 status 改 `archived`，watcher 通知归档
- **要改内容**：直接改文件正文，不用动 status。改完若想推进，再改 status
- **重置快照**：`python3 scripts/watcher.py --reset`（清空 `.watcher-state.json`，下次启动全部当首次见，不触发任何动作。用于排查或换机器）

---

## 六、与人工 SOP 的关系

watcher 是 `brain/conventions.md` 人工 SOP 的**自动化加速器**，不替代它：
- 自动环节 = conventions 里"可直接执行"的（信息收集等）
- 通知介入环节 = conventions 里"必须等确认"的（正文、发布）
- **status 字段就是你的"确认"**，落到了文件里、可追溯
