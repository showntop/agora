# 选题打分指南（topic scoring）

> Agent 在对话内执行选题打分时**必读**。每次候选打分都按本文件执行，权重迭代直接改这里。
>
> 配套：`topic_sources.yml`（权重和源优先级的真值源）、`docs/选题自动化.md`（完整设计）、`brain/pipeline/templates/idea.md`（晋升契约）。

---

## 一、为什么打分放在对话里，不放 cron

打分含两项**只能由 LLM 判断**的维度：`your_match`（和你技能栈/栏目的匹配度）和 `differentiation`（市面已覆盖程度）。这两项是选题质量的核心，必须可见、可调、可注入你的判断。cron 只负责抓取和数值去重（`market_heat` 这种纯数值项），判断项留在对话里。

---

## 二、heat_score 公式（1-10 分）

```
heat_score = round(10 * (
    0.30 * source_priority
  + 0.25 * your_match
  + 0.20 * market_heat
  + 0.15 * differentiation
  + 0.10 * lead_proximity
))
```

每个子项取值 0-1。权重总和 = 1.0（如改权重，保持总和为 1）。

---

## 三、五项子分怎么判

### 1. source_priority（0-1）— 信号源本身的优先级
直接查 `topic_sources.yml` 的 `source_priority_map`，除以 5 归一：
| 信号来源 | 原始值 | 归一值 |
|---------|--------|--------|
| 本地线索 needs | 5 | 1.0 |
| GitHub 你的活动 | 4 | 0.8 |
| 本地历史高表现选题 | 3 | 0.6 |
| Hacker News | 2 | 0.4 |
| RSS | 1 | 0.2 |

> 候选若由多条信号聚类而成，取**最高优先级那条**作为该候选的 source（不是平均）。

### 2. your_match（0-1）— 和你的定位匹配度
判断依据：你的一人公司定位 = "AI Agent 实战 + 一人公司经营"。打分锚点：
- **1.0**：直接命中你的实战项目（你 GitHub 上的 release/项目）或核心栏目
- **0.7**：在你技能栈内，你能写出独到见解
- **0.4**：相关但你不是深度实践者，只能做盘点型
- **0.1**：和你定位无关，纯蹭热点 → **这类直接淘汰，不进候选**

### 3. market_heat（0-1）— 市场热度（纯数值，可由 cron 算好）
- HN points：`points / 500` 封顶 1.0（500 分即满分）
- Reddit ups：`ups / 2000` 封顶 1.0
- 多源时取**归一后的最大值**
- 本地源（线索/历史）此项固定 0.5（不冷不热，靠其它项拉分）

### 4. differentiation（0-1）— 差异化空间
过这三道筛子（和 `research.md` 的角度质量过滤器同源）：
- **1.0**：市面空白/严重不足，你能独家
- **0.6**：有覆盖但角度浅/过时，你能深做
- **0.3**：覆盖充分，你只能拼个人视角
- **0.0**：烂大街（如"MCP 入门科普"已有上百篇）→ **淘汰**

### 5. lead_proximity（0 或 1）— 是否对应真实线索 need
- 二值：该候选明确回应当前 `leads/contacts/` 里某条未被覆盖的 need → 1.0
- 否则 → 0
- 这一项是"离成交最近"的硬信号，1.0 直接 +1 分

---

## 四、淘汰规则（不进候选）

打分时若命中任一，直接丢弃，不出现在 5 候选里：
- `your_match ≤ 0.1`（和定位无关）
- `differentiation = 0`（烂大街）
- 近 14 天已在 `_inbox/signals/` 出现过（去重，cron 层已处理，Agent 二次确认）

---

## 五、栏目映射（晋升时填 idea.md 的 `column` 字段）

| 信号特征 | column |
|---------|--------|
| 你的 GitHub release/实战项目、自己踩的坑 | **Agent 实战复盘** |
| 市面某 Agent 产品拆解分析 | **Agent 拆解** |
| 某工具（MCP/Dify/Coze）更新或实测 | **工具测评** |
| prompt 技巧/调优方法 | **Prompt 工程** |
| 趋势判断、商业化、一人公司经营思考 | **行业思考** |

> 五个栏目的定义见 `docs/内容策略.md`。匹配模糊时，优先归到"Agent 实战复盘"（王牌栏目，一人公司阶段最该积累的）。

---

## 六、出 5 候选的格式（写进 `_inbox/candidates-{date}.md`）

每个候选必须含：

```markdown
### 候选 N：{标题}
- **一句话卖点**：{一句}
- **栏目**：{5 栏目之一}
- **heat_score**：{1-10}（source_priority {} + your_match {} + market_heat {} + differentiation {} + lead_proximity {}）
- **差异化角度**：{一句话，过三道筛子}
- **关联信号**：{哪几条信号聚来的，带 source 链接}
- **建议工作流入口**：{默认 research；若是线索 need 直击，可跳到 proposal}
```

写完 5 个，`LOOP USER` 让你选 1 个。

---

## 七、权重迭代方式

每周周报生成后（`agora.py weekly-report`），回看：
- 上周候选的 `heat_score` 预测 vs 实际 `views/leads` 的相关性
- 若某项（如 `market_heat`）系统性高估/低估，调整 `topic_sources.yml` 的权重
- 改权重 = 改 `topic_sources.yml` 的 `scoring.weights`，本文件公式描述同步更新

> 周报的「爆款归因 → 选题打分校准」段已自动输出 `heat_score`（选题预测）vs 实际热度（views+互动加权）的背离信号——直接看那一段，不用手算。
