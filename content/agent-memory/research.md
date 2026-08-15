---
slug: "agent-memory"
title: "我给 Agent 做了摘要压缩，结果比不压还差"
status: research_done
platform: wechat
column: "实战复盘"
created: 2026-06-27
related_idea: "content/agent-memory/idea.md"
---

# Research：Agent 记忆管理 & 上下文压缩

## 1. 赛道总览

- **选题所属细分领域**：Agent 上下文管理 / 记忆系统 / 对话窗口压缩
- **近半年热度趋势**：上升 。LangChain DeepAgents 2026 年 1 月发布专门做上下文管理的框架；Microsoft ACON 论文（2025.10）；知乎/掘金/CSDN 2025H2-2026H1 大量上下文压缩文章
- **头部内容供给量级**：中（10-30 篇）。中文社区供给充足但高度同质化
- **关键判断**：赛道有空间——**几乎所有文章讲"怎么做"，几乎没有文章讲"什么时候不该做"。我们的切入点「压缩反而更差」是空白地带。

## 2. 竞品内容盘点

| # | 来源 | 标题 | 切入角度 | 数据量级 | 它们没做好的点 |
|---|------|------|---------|---------|-------------|
| 1 | CSDN | AI Agent 上下文窗口管理：滑动窗口、摘要压缩、分层记忆三种方案实践 | 三种方案 Python 实现 + 选型决策树 | 中 | 只讲"怎么做"，不提每种方案的失败场景 |
| 2 | 知乎 | 智能体上下文压缩-裁剪和摘要 | 裁剪 vs 摘要的机制对比 | 中 | 理论驱动，无实际踩坑数据 |
| 3 | 技术栈 | AI Agent 上下文管理实战：让你的智能体不再"失忆" | 从裁剪到压缩到分层的渐进式策略 | 中 | "渐进升级"叙事，但每步都成功了——缺失败案例 |
| 4 | 知乎/AI前线 | AI Agent 与上下文工程（三）：上下文压缩方法 | LLM 摘要式压缩 + 结构化压缩的代码实现 | 中高 | 偏教程，缺"压缩后效果对比"的实测数据 |
| 5 | 阿里云开发者 | AI Agent 记忆系统：从短期到长期的技术架构与实践 | 架构全景：Record/Retrieve/Compress 三层 | 高 | 宏观架构，缺具体踩坑 |
| 6 | GitHub (tiankonguse) | Agent 的上下文压缩：3 个策略 | 参考 evo-agent 的三层压缩策略 | 低 | 中文翻译/解读性质，缺一手经验 |
| 7 | LangChain 官方 | Context Management for DeepAgents | offloading + summarization + compression 三角 | 官方文档 | 只讲自己方案的优势，不提局限性 |
| 8 | Microsoft Research | ACON: Optimizing Context Compression | 压缩失败→LLM 分析原因→优化压缩策略 | 高（论文） | 学术视角，工程落地细节不足 |

### 评论区高频反馈（共性）
- "看完知道有这些方案，但不知道哪个适合我的场景"
- "有没有实测数据？不是概念对比"
- "压缩后 agent 变蠢了怎么办？"
