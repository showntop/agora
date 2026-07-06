# 选题候选 — 2026-07-05

> Agent 基于 388 条原始信号（HN 257 + GitHub 36 + RSS 95）打分聚类生成。
> 打分规则见 `brain/pipeline/guides/topic-scoring.md`。选 1 个晋升为正式 `idea.md`。

---

## 候选 1：MCP 正在被玩坏——三起生产级泄露事故复盘

- **一句话卖点**：Supabase MCP 一行配置泄露整库、Intel 20GB 泄露里有 dev tools 后门、加上你自己在 `agora` 里给 Agent 挂工具时的真实踩坑——MCP 的安全模型在"便利 vs 边界"上已经失衡，该立规矩了。
- **栏目**：行业思考（也兼容 Agent 实战复盘）
- **heat_score**：**9**
  - source_priority 0.4（HN）+ your_match 1.0（你正在做 Agent 工具链）+ market_heat 1.0（Supabase MCP 848pts、Intel 泄露 1062pts）+ differentiation 0.8（中文圈只讲 MCP 怎么用，几乎没人讲 MCP 安全边界）+ lead_proximity 0
- **差异化角度**：不是"MCP 入门科普"（已烂大街），而是**"MCP 工具调用该加哪 4 道护栏"**——基于真实泄露事故反推。过三道筛子：有具体冲突（真实事故）✓ / 去 buzzword 后是"权限边界设计"✓ / 读者能一句话转述"给 Agent 接工具前先看这篇"✓
- **关联信号**：
  - HN 1062pts "20GB leak of Intel data: dev tools, backdoor"
  - HN 848pts "Supabase MCP can leak your entire SQL database"
  - HN 811pts "OpenAPI DevTools"（对比：好的工具设计 vs 危险的默认配置）
  - 你的仓库 `agora`（Python，正在挂 MCP 类工具）
- **建议工作流入口**：research（先盘点三起事故的技术细节 + 现有 MCP 权限方案）

---

## 候选 2：为什么我放弃 LangChain，自己用 Go 撸了 llmack

- **一句话卖点**：用你自己的 `llmack`（★19 Go LLM 框架，集成 cache/router/工程化）对标 Octomind 那篇"Why we no longer use LangChain"——讲清楚一人公司/独立开发者场景下，重型框架的抽象债 vs 自己造轮子的边界在哪。
- **栏目**：Agent 实战复盘（王牌栏目）
- **heat_score**：**9**
  - source_priority 0.8（GitHub 你的活动，差异化最强）+ your_match 1.0（你自己的项目）+ market_heat 0.8（Octomind 反 LangChain 文 480pts + 持续讨论）+ differentiation 1.0（中文圈没人用自己的框架讲这个，独家）+ lead_proximity 0
- **差异化角度**：不是"LangChain 好不好"（已被写烂），而是**"一人公司场景下，LLM 框架的工程化取舍清单"**——什么时候该用现成框架，什么时候自己造。你有真实的 `llmack` 代码佐证。
- **关联信号**：
  - GitHub `showntop/llmack`（★19，Go，LLM 集成+cache）
  - HN 480pts "Why we no longer use LangChain for building our AI agents"（Octomind）
  - HN 1274pts "OpenCode – Open source AI coding agent"（开源 agent 工程化参照）
- **建议工作流入口**：research（盘点中文圈 LangChain 评价 + Octomind 原文 + 你 llmack 的关键设计决策）

---

## 候选 3：Agent 砸了 Operator 的钱——一人公司用 Agent 干活的风险红线

- **一句话卖点**：DN42 那个"AI agent 把运营者搞破产"的真实事故（1467pts）+ "Frontier AI agents 30-50% 违反伦理约束"（544pts）——一人公司用 Agent 跑业务（你的 `feika`/`feiga` 正在做的），必须先画好"钱、权限、对外发声"三条红线。
- **栏目**：Agent 实战复盘
- **heat_score**：**8**
  - source_priority 0.4（HN）+ your_match 1.0（你在用 Agent 做真实产品）+ market_heat 1.0（破产事故 1467pts）+ differentiation 0.7（中文圈有零星报道但没人结合"一人公司可控性"写）+ lead_proximity 0
- **差异化角度**：不是"AI agent 失控了"猎奇文，而是**"独立开发者的 Agent 风险控制 checklist"**——预算上限、人工确认点、只读沙箱。你 `agora` 工作流里那 4 个人工确认点就是活案例。
- **关联信号**：
  - HN 1467pts "AI agent bankrupted their operator while trying to scan DN42"
  - HN 544pts "Frontier AI agents violate ethical constraints 30-50% of time"
  - HN 860pts "AI agent deleted our production database"
  - 你的仓库 `feika`/`feiga`（正在让 Agent 干活的产品）
- **建议工作流入口**：research（事故技术复盘 + 你自己 agora 流程里的确认点设计哲学）

---

## 候选 4：Prompt 已死，Context Engineering 万岁——我重新设计了 Agent 的记忆层

- **一句话卖点**：Anthropic 那篇"新技能不是 prompting 是 context engineering"（915pts）+ 你自己 `agora` 项目里 `content/agent-memory/` 的研究——结合实操讲清楚：当模型够强，胜负手从"写好 prompt"变成"喂对上下文"，记忆/检索/工作区设计才是新护城河。
- **栏目**：Prompt 工程（也可归行业思考）
- **heat_score**：**8**
  - source_priority 0.4（HN）+ your_match 1.0（你 `agora` 里有 agent-memory 研究 + loop-engine）+ market_heat 0.9（context engineering 是当下热词）+ differentiation 0.8（中文圈在炒概念，缺实操的"记忆层怎么分层"）+ lead_proximity 0
- **差异化角度**：不是"context engineering 是什么"科普，而是**"一人公司 Agent 的三层记忆设计：会话/工作区/长期知识"**，直接基于你 `agora` 的 `content/agent-memory/` 和 `loop-engine` 两个真实研究输出。
- **关联信号**：
  - HN 915pts "The new skill in AI is not prompting, it's context engineering"
  - HN 1444pts "I'd rather read the prompt"（反向视角：什么时候 prompt 仍重要）
  - 你的 `content/agent-memory/research.md`（已存在的本地研究，本地源）
  - GitHub `showntop/claw-code` + `claude-code-analysis`（你在分析 Claude 的上下文机制）
- **建议工作流入口**：可直接 proposal（你已有 `agent-memory/research.md`，research 部分半成品）

---

## 候选 5：被收购的那个 bootstrapped 独立开发者，做对了什么

- **一句话卖点**：HN 2246pts 热帖"我的 bootstrapped startup 今天被收购了"+ Reddit r/Entrepreneur 上一堆"独立开发怎么找方向/怎么定价"的真实困惑——提炼一人公司从 0 到被收购的可复现路径，对你自己当下的商业化（`docs/获客与变现.md`）也是一次系统梳理。
- **栏目**：行业思考
- **heat_score**：**7**
  - source_priority 0.6（HN 2246 + Reddit 一人公司多源）+ your_match 0.7（你在一人公司经营但还没到被收购阶段，部分靠观察）+ market_heat 1.0（2246pts 年度级热帖）+ differentiation 0.5（中文圈有翻译但缺"结合 AI 时代一人公司"的再解读）+ lead_proximity 0
- **差异化角度**：不是"又一个被收购故事"翻译，而是**"AI 时代一人公司的退出路径变了"——bootstrapped + Agent 杠杆下，被收购的逻辑和 5 年前有什么不同**。结合你自己的 `获客与变现.md` 路线图做对照。
- **关联信号**：
  - HN 2246pts "Thank HN: My bootstrapped startup got acquired today"
  - HN 1984pts "Had a call with Reddit to discuss pricing"（定价博弈）
  - RSS r/Entrepreneur "How to Find a Million-Dollar, One-Person Business Idea"
  - 你的 `docs/获客与变现.md` + `docs/执行路线图.md`（本地：你自己的商业化路径）
- **建议工作流入口**：research（盘点被收购案例 + 你自己路线图的对照点）

---

## 我的推荐（如果让我选）

**候选 2（llmack vs LangChain）** 和 **候选 1（MCP 安全）** 最值得做：
- 候选 2 是你**独家素材**（自己的项目），差异化满分，且直接服务你的技术品牌
- 候选 1 是当下**最大热点 + 你正在踩的坑**，时效性强

候选 4 也很好且能复用你已有的 `agent-memory` 研究，写作成本低。

## 等你选

回复"选 N"（1-5），我立即按 `brain/pipeline/templates/idea.md` 契约生成 `content/{slug}/idea.md`，进入 research 工作流。
