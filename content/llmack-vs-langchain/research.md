---
slug: llmack-vs-langchain
title: "为什么我放弃 LangChain，自己用 Go 撸了 llmack"
column: "Agent 实战复盘"
created: 2026-07-05
related_idea: content/llmack-vs-langchain/idea.md
status: research
---

# Research：为什么我放弃 LangChain

> 本文件只做**事实盘点**（赛道总览 + 竞品内容盘点）。判断/角度/爆款设计留到 `proposal.md`。
> 方法论见 `brain/pipeline/guides/research.md`。

---

## 模块 1：赛道总览

- **选题所属细分领域**：LLM 应用框架选型 / Agent 工程化。具体子赛道 = "重型抽象框架 vs 薄轮子"的工程取舍讨论。
- **近半年热度趋势**：**上升**。2025 下半年起出现密集的"去 LangChain 化"声音（Octomind 移除、Zen Van Riel "Plain Python"、vellum 15 替代盘点），2026 年仍在持续（LangChain 自己发布 State of Agent Engineering 报告回应）。
- **头部内容供给量级**：**中（10-30 篇）**。英文有深度一线复盘（Octomind / Zen Van Riel），中文多为概念科普 + 数据搬运（腾讯云/掘金的"LangChain 已死"），缺**"用自己造的轮子从工程取舍角度写"**的一手实战。
- **关键判断**：赛道有热度、有空隙。空隙在 = **中文圈几乎没有人拿自己的框架代码、从"薄 vs 厚"的工程决策角度复盘过**。现有中文内容要么是"LangChain 入门"，要么是"翻译 Octomind"，停在概念层。

---

## 模块 2：竞品内容盘点

### 2.1 英文一线复盘（深度最高，直接竞品）

| # | 标题/链接 | 切入角度 | 数据量级 | 评论区 Top 反馈 | 他们没做好的点 |
|---|----------|---------|---------|----------------|-------------|
| 1 | [Why we no longer use LangChain for building our AI agents](https://octomind.dev/blog/why-we-no-longer-use-langchain-for-building-our-ai-agents)（Octomind，Fabian Both，Staff DL Engineer） | 跑了两年生产 agent，最终移除 LangChain，换成 TS 模块化构建块。核心论点："抽象该帮忙时才用，不帮忙就删" | HN 480pts，被广泛引用 | HN 热议："大多数 LLM 应用只需要字符串处理 + API 调用 + 循环 + 可选向量库"（[HN 40739982](https://news.ycombinator.com/item?id=40739982)） | **他们用 TS 自己重写，没讲 Go 视角；没讲国产模型**；偏大团队场景 |
| 2 | [Why Senior Engineers Are Ditching LangChain for Plain Python](https://zenvanriel.com/ai-engineer-blog/ditching-langchain-for-plain-python/)（Zen Van Riel） | "成功的 AI 公司用简单 Python 循环搭 agent，而不是框架" | 中等热度 | 共鸣强：框架=复杂度+成本 | **只讲 Python，没讲静态语言（Go/Rust）的取舍** |
| 3 | [I reverse-engineered LangChain's actual usage](https://www.reddit.com/r/LangChain/comments/1mjq5sm/)（Reddit） | 分析 10000 个生产部署，发现 LangChain 的抽象"实际并不难自己实现" | Reddit 热帖 | 两极分化：支持者强调团队互操作 | 数据驱动，但**没给替代方案的工程细节** |

### 2.2 中文圈批评（概念科普为主，数据搬运）

| # | 标题/链接 | 切入角度 | 数据量级 | 反馈 | 他们没做好的点 |
|---|----------|---------|---------|------|-------------|
| 4 | [LangChain 已死？不，是时候重新思考 AI 工程范式了](https://cloud.tencent.com/developer/article/2547939)（腾讯云） | 抽象泄漏/调试难/性能损耗 → 微核架构、DSPy | 转载广泛 | 提出"透明性、无状态"理念 | **纯概念，无一线代码佐证**；数据未标来源 |
| 5 | 同上 [掘金版](https://juejin.cn/post/7531888171585224739) | 给出具体数据：**启动 17.3 秒、内存高 42%** | 掘金热度 | 数据被反复引用 | **数据来源不可考**（无 benchmark 复现）；无替代实现 |
| 6 | [LangChain 居然不香了？一线程序员现身说法](https://hub.baai.ac.cn/view/38284) | "抽象程度过高，简单需求配合好，高级抽象维护困难" | 中 | 共鸣强 | 一线视角但**太泛，没落到具体设计决策** |
| 7 | [Langchain 隐藏风险分析](https://www.secrss.com/articles/59635)（SecRSS） | **安全视角**：OpenAI key 泄漏、任意命令执行、数据破坏 | 安全圈关注 | 触发安全讨论 | **只讲安全，不讲工程取舍**（安全只是薄框架优势的副产品） |

### 2.3 替代方案盘点（横向，不深做）

| # | 标题/链接 | 切入角度 | 反馈 | 没做好的点 |
|---|----------|---------|------|-----------|
| 8 | [The Top 15 LangChain Alternatives in 2026](https://www.vellum.ai/blog/top-langchain-alternatives)（vellum） | 横向对比 LlamaIndex/Haystack/AutoGen/CrewAI/Mastra/Vercel AI SDK/Pydantic AI 等 | 广度全 | **全是 Python/TS，无 Go**；停在功能清单，不讲取舍 |
| 9 | [LangChain Alternatives: 深度对比](https://www.metacto.com/blogs/langchain-alternatives-a-deep-dive-into-llm-app-development-frameworks)（metacto） | 同上，加 OpenAI Agents SDK | 中 | 同上，**无"自己造薄轮子"路径** |

### 2.4 Go 生态（直接相关，稀缺）

| # | 标题/链接 | 切入角度 | 反馈 | 没做好的点 |
|---|----------|---------|------|-----------|
| 10 | [LangChainGo](https://github.com/tmc/langchaingo)（tmc） | LangChain 的 Go 移植 | star 中等 | **照搬 LangChain 抽象到 Go**——继承同样的"厚"问题，没反思 |
| 11 | [Eino：字节的 Go LLM 框架](https://www.youtube.com/watch?v=_Cw11aRhcBQ) | 大厂 Go 框架 | 2026 新起 | **大厂全栈框架，不是独立开发者薄轮子视角** |
| 12 | [Python vs Go vs Rust for AI Agents 2026](https://dev.to/thedailyagent/python-vs-go-vs-rust-for-ai-agents-in-2026-a-pragmatic-field-guide-5fda) | 语言选型实战 | dev.to 热度 | 讲语言对比，**没落到"框架该多薄"** |

---

## 评论区未满足需求（最佳切入空隙）

从 HN/Reddit/掘金评论区聚合，读者反复问但没人答好的：

1. **"我知道 LangChain 重，但具体哪些抽象该砍、哪些该留？"** —— 现有内容停在"重，别用"，没给**取舍清单**。
2. **"独立开发者 / 一人公司场景，到底该用框架还是自己写？"** —— Octomind 是大团队（Staff Engineer）、Zen Van Riel 讲大公司，**没人讲一人公司的边界**。
3. **"自己造薄轮子，最小该包含哪些组件？"** —— llmack 的真实答案（LLM + Prompt + RAG + Engine，砍掉 Speech/Optimizer 看场景）。
4. **"Go/静态语言做 LLM 应用，和 Python 取舍有何不同？"** —— 几乎空白。
5. **"国产模型（GLM/DeepSeek/Qwen）原生支持"** —— 中文开发者痛点，现有英文框架默认 OpenAI 中心主义。

> **这 5 条未满足需求，就是 proposal 阶段角度的弹药库。** 不在这里展开（research 只盘点，不出角度）。

---

## 我的一手素材清单（llmack 真实情况，待 proposal 阶段调用）

- **llmack**（`showntop/llmack`，★19，Go）：全栈框架，组件 = LLM + Prompt + RAG + Speech + Optimizer + Engine。默认示例用**智谱 GLM-4-Flash**（国产模型原生）。
- **使用状态**：早期生产环境真实跑过，用过一段时间，**现在久未维护**。
- **诚实定位**：不是"我做了完美框架"，而是"我造过、用过、后来没维护——这个过程本身就说明薄轮子的价值在于'够用就能扔'，而不是长成庞然大物"。
- **可调用的代码佐证**：`llm.WithSingleConfig` / `llm.NewInstance(zhipu.Name)` 的多模型路由设计、Prompt 管理模块、RAG 模块。

---

## 信息源可靠性备注

- **Octomind 原文**（#1）：一手、Staff Engineer 署名、可验证。✅ 高可靠
- **腾讯云/掘金"已死"文**（#4/#5）：数据（17.3s/42%）**来源不可考，无 benchmark 复现**。引用时必须标注"据其称"或自行复测。⚠️ 中可靠
- **SecRSS 安全分析**（#7）：安全圈专业站，技术细节可信。✅ 高可靠
- **vellum/metacto 替代盘点**（#8/#9）：营销向博客，功能清单可参考，评价偏主观。⚠️ 中可靠
- **llmack README**：你自己仓库，一手。✅ 可验证

---

## 下一步

事实盘点完成。呈现给你确认后，进入**工作流 3（proposal）**：基于这些事实 + 5 条未满足需求，过角度质量过滤器的三道筛子，提出 2-3 个差异化切入点。
