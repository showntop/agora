---
slug: agent-cli-methodology
title: "165次AI协作后，我开始造系统"
status: draft_complete
source_proposal: content/agent-cli-methodology/proposal.md
source_research: content/agent-cli-methodology/research.md
selected_outline: A-engineering-progression
updated: 2026-07-31
---

# Proposal 覆盖契约

> 用途：正文每章写完后逐项核对。`preserved` 说明该承诺必须保留；`pending` 只表示正文尚未生成，不代表可以删除。

## 系列级承诺

| id | proposal 承诺 | 正文落点 | 状态 |
|---|---|---|---|
| P1 | 核心论点：Loop 管局部收敛，Graph 管全局编排，资产化让经验跨任务复利 | 三篇总引言 + 各篇结尾 | covered |
| P2 | 叙事结构：业界方法 → 自身正例 → 自身反例 → 最终资产 | 每篇至少 2 组正反案例 | covered |
| P3 | 数据口径：165 个主会话中的 56 份深读；不写成 165 份全部深读 | 系列引言 / 数据说明框 | covered |
| P4 | 工作项目匿名化；只保留技术冲突、过程证据和方法 | 全文案例 | covered |
| P5 | 不把低采用率等同低价值；高级能力按任务匹配 | 第二、三篇 | covered |
| P6 | 单一用户纵向样本不能代表行业平均 | 系列引言 / 结尾限制 | covered |

## 第一篇：Loop

| id | proposal 承诺 | 章节落点 | 状态 |
|---|---|---|---|
| L1 | 反例：测试全绿但产品仍错；GUI 不可见时 AI 盲调 | `绿灯也会骗人` | covered |
| L2 | 正例：先写 sim 跑千局，在动真系统前暴露模型错误 | `先跑一千次` | covered |
| L3 | 业界基线：Anthropic 的 tests/build/screenshot；Google ADK 的退出条件 | `循环要有出口` | covered |
| L4 | verifier 分代码、系统、感知三层 | `谁来判对错` | covered |
| L5 | 连续调参不收敛时升级到结构诊断；无新证据不重复同一路线 | `别再改一次` | covered |
| L6 | 本篇交付：最小 Loop 模板、验收命令、截图基线、诊断脚手架、失败检查表 | `把它留下来` | covered |

## 第二篇：Graph

| id | proposal 承诺 | 章节落点 | 状态 |
|---|---|---|---|
| G1 | 正例：同一症状逐层路由到不同根因，并跨机器接力 | `还是不行` | covered |
| G2 | 业界方法：ADK、LangGraph、Temporal；节点、路由、持久状态与人工审批 | `一张能恢复的图` | covered |
| G3 | Graph 五要素：节点、状态、路由、人工门、持久化 | `五件事` | covered |
| G4 | 正例：status、needs_revision、LOOP USER、批注重跑 | `把人画进去` | covered |
| G5 | 反例：AI 越界把搭链路做成跑内容；长会话漂移 | `长对话不是图` | covered |
| G6 | 边界：一句话小改不该上 Graph；机械任务套双 Agent 会更慢 | `小事别画大图` | covered |
| G7 | 本篇交付：任务路由表、handoff、revision contract、发布门禁 | `下一节点接得住` | covered |

## 第三篇：资产化

| id | proposal 承诺 | 章节落点 | 状态 |
|---|---|---|---|
| A1 | 核心冲突：失败只留在聊天里，同类错误会跨会话复发 | `同一个坑` | covered |
| A2 | 资产演化链：纠正 → 案例 → 规则/测试 → prompt/Skill → runner/Graph | `纠正要写回去` | covered |
| A3 | 展示真实资产：仓库指令、Prompt/契约、Skill、MCP/外部工具、自建 runner、数据资产 | `资产不是一个文件夹` | covered |
| A4 | 反例：不存在的 brain/prompts 仍被引用；“用过”不等于可维护 | `资产也会腐烂` | covered |
| A5 | 高级能力路由：Skill、MCP、subagent/worktree、Hook/自动化分别何时启用 | `工具要有位置` | covered |
| A6 | 本篇交付：从一次性 prompt 到可观测 Graph 的资产沉淀阶梯 | `下次不用重学` | covered |

## 事实与来源门禁

| id | 要求 | 状态 |
|---|---|---|
| F1 | 具体数字、引语、版本、论文结论必须挂 research.md 的 `[F{id}]` | pending |
| F2 | Graph 仅使用已核验的一手来源：Google ADK、LangGraph、Claude Dynamic Workflows、VeriMAP、Temporal | preserved |
| F3 | MCP / Skill 必须区分“仓库实存”“外部扩展”“会话证据” | preserved |
| F4 | 内部主题频次使用“约 / 至少”，不伪装成脚本精确分类 | preserved |
