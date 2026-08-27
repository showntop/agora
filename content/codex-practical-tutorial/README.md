# 一个人用 AI，把想法做成产品

> 一个人用 Agent，把想法做成别人能用的产品，并且下一次还能做成。

阶段任务：做成一次 → 能再做成 → 能让 Agent 多干而不失控。执行越来越便宜，判断、组织和责任越来越重要。Codex 是本季的手，不是课名。不承诺赚钱。

## 这套教程真正讨论什么

桌面 Agent 的价值不只在写代码。它扩大了个人可以调度的执行能力，也改变了需求、开发、测试、交付和协作之间的责任分配。

```text
Vibe Coding
自然语言描述 → AI 生成 → 人凭运行结果调整

桌面 Agent
读取项目 → 调用工具 → 执行多步任务 → 检查结果 → 保存状态

Agent 化生产
人设计目标、分工、反馈和控制 → Agent 在系统中持续工作
```

本系列训练四种跨阶段能力：

| 能力 | 学员要学会什么 |
|---|---|
| 决策 | 选择值得验证的事，用证据、反证和低成本实验降低方向错误的代价 |
| 执行 | 把目标变成可以运行、检查和交付的真实结果 |
| 组织 | 把分工、状态和经验写成可以跨任务复用的系统 |
| 治理 | 在权限、验证、接管和恢复机制下有限放权 |

## 进阶主线

```text
做成：选择值得做的事，并完成一次真实交付
→ 复用：把个人方法变成可以重复的组织能力
→ 放权：扩大 Agent 执行权，同时保留人的责任和控制
```

进阶标准不是功能、工具或 Agent 数量，而是人可以安全交出多大的执行责任。

## 系列导航

1. [00 导论：当执行力不再稀缺，一个人怎样重新组织生产](00-agent-production-shift/idea.md)
2. [阶段一·做成：Cohunt](beginner/README.md)
3. [阶段二·复用：Agora](intermediate/README.md)
4. [阶段三·放权：译宝](advanced/README.md)

配套总控文件：

- [系列定位与边界](series-brief.md)
- [案例分工](shared/case-map.md)
- [统一文章契约](shared/article-contract.md)
- [配套资产](shared/asset-map.md)
- [证据与素材使用规则](shared/evidence-policy.md)
- [重定位设计记录](series-redesign.md)

## 十篇课程职责

> 下表是内部课程职责，不是最终公开标题。每篇标题仍需经过各自 research 与 proposal 后单独确认。

| 阶段  |  序号 | 课程职责                      | 主案例    | 状态       |
| --- | --: | ------------------------- | ------ | -------- |
| 导论  |  00 | 解释执行力扩大后，决策、协作和责任为什么成为新瓶颈 | 跨案例    | research |
| 做成  |  01 | 用来源、反证和低成本实验，避免把错误想法高效做出来 | Cohunt | research |
| 做成  |  02 | 让桌面 Agent 做出能独立验证价值的最小产品  | Cohunt | ideas    |
| 做成  |  03 | 用测试、真实场景和交付证据确认产品是否真的完成   | Cohunt | ideas    |
| 复用  |  04 | 让 Agent 找到组织当前真正相信的事实与状态  | Agora  | ideas    |
| 复用  |  05 | 把个人经验写成可以重复的协作机制          | Agora  | ideas    |
| 复用  |  06 | 让工作跨任务、跨会话继续，并在关键节点找人判断   | Agora  | ideas    |
| 放权  |  07 | 设计人和 Agent 的分工、状态与行动循环    | 译宝     | ideas    |
| 放权  |  08 | 扩大 Agent 权限，同时保留确认、让行和接管  | 译宝     | ideas    |
| 放权  |  09 | 让失败可见、结果可信、状态可恢复、错误不重复    | 译宝     | ideas    |

## 三个真实项目

| 项目 | 负责证明什么 |
|---|---|
| Cohunt | 一个人怎样改善产品判断，并和 Agent 完成第一次真实交付 |
| Agora | 怎样把个人经验、历史决定和业务状态变成可重复的组织能力 |
| 译宝 | 怎样扩大 Agent 的真实行动能力，同时保留权限、验证、接管和恢复 |

## 工具位置

- Codex 是第一季主要操作界面和当前复验环境；
- Claude Code、CodeBuddy 的历史会话提供失败、返工和演化案例；
- 工具功能只在承担具体生产职责时进入正文；
- 每篇都区分工具操作与工具无关的决策、协作和验证原则。

## 文件组织

00 与 01—09 分别作为独立内容项目维护，不把 research、proposal、大纲和正文塞进系列总控文件：

```text
00-agent-production-shift/
  idea.md
  research.md
  proposal.md

beginner|intermediate|advanced/{article}/
  idea.md
  research.md
  proposal.md
  revision-contract.md
  drafts/
  assets/
  published/
```

