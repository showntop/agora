# Watcher 决策契约

> 自动化守护脚本（`scripts/watcher.py`）的行为契约。**status 流转驱动 + 批注循环**。
> 状态机真值以 `scripts/agora.py` 的 `KNOWN_STATUSES` 为准。

---

## 一、完整状态流（含 proposal 自动 + 批注）

```
ideas ─► research ─► research_done ─► proposed ─► confirmed ─► drafting ─► review ─► scheduled ─► published
                                ↑          ↑          ↑
                   run_proposal 自动出草稿  │          │
                                └── needs_revision（带批注打回，重跑 proposal）
```

**每步谁干**：

| status 变到 | 谁 | 干什么 |
|------------|-----|--------|
| `idea → research` | 你改 status | 触发 watcher 自动跑 `run_research.py` |
| `research → research_done` | run_research 自动 | research.md 写完，status 推进 |
| `research_done → proposed` | watcher 自动 | 触发 `run_proposal.py` 出 proposal 草稿 |
| `proposed` | 你 review | 看核心论点、改角度 |
| `proposed → confirmed` | 你改 status | 通过，触发 `run_outline.py` |
| `proposed → needs_revision` | 你改 status + 写批注 | 触发 `run_proposal.py` 带批注重跑 → 改回 proposed |
| `confirmed` | watcher 自动 | 生成 3 版大纲 |
| `drafting` | 你 | 写正文 |
| `review` | watcher 自动 | 多平台改写 |
| `scheduled` → `published` | 你发布 | 回填数据 |

---

## 二、批注循环（核心）

review 自动产物（research/proposal/大纲/草稿）时，你不只"通过/否决"，而是**写批注让 Agent 按你的意见改**。

### 批注格式（两种都支持）

**行内**（不影响渲染，看 markdown 源码时可见）：
```markdown
LangChain 的抽象层让调试困难。<!-- 改：这里加一句具体例子，栈深到 8 层 -->
```

**段落 callout**（渲染显眼）：
```markdown
> [!rev] 这个角度太空，改成"按团队规模收税"的具体冲突
```

### 批注循环流程

1. watcher 自动出了某文件（如 proposal.md）
2. 你在 Obsidian 打开它，**直接在文件里写批注**（上面两种格式都行）
3. 你改 `status: needs_revision`，保存
4. watcher 检测到 `needs_revision` → 调对应 run_*.py，**整个文件（含批注）作为输入**喂给 claude
5. claude prompt 含"按 `<!-- 改 -->` 和 `> [!rev]` 标记修改本文，改完清掉标记"
6. claude 改完写回，status 改回上一阶段（如 proposed），清掉批注
7. Home 弹卡片"已按批注改完，再 review"

### 适用环节

| 环节 | 自动草稿 | 批注打回（needs_revision） |
|------|---------|---------------------------|
| research | ✓ run_research | ✓（带批注重跑信息收集） |
| **proposal** | ✓ run_proposal | ✓（带批注改角度/论点） |
| 大纲 | ✓ run_outline | ✓（带批注调章节） |
| 草稿 | ✗（你写） | ✓（带批注改文风/细节） |
| 改写 | ✓ run_rewrite | ✓（带批注调平台版） |

---

## 三、你的操作（极简，改 status）

```yaml
---
status: needs_revision   # ← 改这个值，保存
---
```

`status` 的合法值（watcher 识别）：

| 值 | 含义 | watcher 行为 |
|----|------|-------------|
| `research` | 跑信息收集 | 🤖 自动 run_research |
| `research_done` | research 完成 | 🤖 自动 run_proposal（出草稿） |
| `proposed` | proposal 草稿就绪 | 等你 review |
| `confirmed` | 核心论点确认 | 🤖 自动 run_outline |
| `needs_revision` | 带批注打回 | 🤖 带批注重跑上一环节 |
| `review` | 草稿完成 | 🤖 自动 run_rewrite |
| `archived` | 否决/完结 | 📦 归档 |
| `published` | 已发布 | 🔔 提醒回填数据 |

---

## 四、护栏

每个自动动作（run_*.py）都过：
1. **工具白名单**：`--allowedTools "Read,Write,Edit,WebSearch"`（不给 Bash）
2. **目录锁定**：system prompt 写"只动 `content/{slug}/` 下"
3. **产出校验**：不达标自动重跑 1 次，仍不达标通知你
4. **idempotent**：`--force` 才覆盖
5. **快照防重复**：status 处理后更新快照
6. **批注清除**：needs_revision 重跑后清掉 `<!-- 改 -->` 和 `> [!rev]` 标记
