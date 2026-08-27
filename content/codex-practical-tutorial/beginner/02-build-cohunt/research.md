---
slug: codex-practical-tutorial/beginner/02-build-cohunt
title: "不堆功能：让 Agent 独立做完一个最小产品闭环"
status: research_done
column: "实战复盘"
created: 2026-08-26
related_idea: content/codex-practical-tutorial/beginner/02-build-cohunt/idea.md
series: codex-practical-tutorial
level: beginner
order: 2
primary_case: Cohunt
research_snapshot: 2026-08-26
next_fact_id: F48
---

# 第 2 篇信息收集：从已确认的范围到最小纵向闭环

> 本文件只完成事实收集与供给盘点，不决定最终论点、标题或叙事。系列级事实 F1—F44 已在第 01 篇 research.md 中核验，本篇直接复用，不改号；02 专属新事实从 F45 起编。

## 研究范围

这一篇要查清四件事：

1. 当判断已收成范围（01 篇产物），把范围交给 Agent 实现时，公开方法论有没有"纵向路径"的工程依据。
2. OpenAI 官方对"计划先行、项目承接、可复用规则"的当前指导，哪些直接约束本篇的实现协作。
3. Cohunt 旧仓的失败链中，哪些事实精确支撑"横向完整先于纵向闭环"的论证。
4. 教学版 Cohunt 的最小闭环，边界是否已在系列文档中确认、无需重新发明。

不在本轮处理：文章论点、标题、爆款结构、正文大纲。

## 1. 方法论供给：纵向切片与 walking skeleton

"最小产品不是功能最少，而是一条打通的纵向路径"不是本系列原创口号，工程界有成熟脉络：

| 概念 | 内容 | 来源 | 核验状态 |
|---|---|---|---|
| Walking Skeleton | 项目最初几天内，用最粗糙但真实的实现把数据流从一端打到另一端，先确立真实数据流、延迟包络与运行约束 | Alistair Cockburn 提出，[DistilledPatterns 模式库](https://distilledpatterns.org/patterns/walking-skeleton/) 收录 | verified（2026-08-26） |
| Vertical Slice | 以功能为单位纵向切分（含 UI、逻辑、数据的完整路径），区别于横向分层实现；敏捷需求拆分与 Vertical Slice Architecture 均以此为基线 | [Baeldung 垂直切片架构](https://www.baeldung-cn.com/java-vertical-slice-architecture)、[腾讯云开发者文章](https://cloud.tencent.com/developer/article/2473853) | verified（2026-08-26） |

对本篇的含义：AI 时代重提这个老概念的理由变了——以前搭骨架需要克制"把每层写好"的工程本能，现在可以直接命令 Agent"先丑着，通了再说"，骨架的边际成本降到接近零，但"是否先走通一条路"的判断价值反而更高。

## 2. 官方能力基线（复用第 01 篇事实）

与本篇实现协作直接相关的已核验事实：

- **F1**：任务默认包含 Goal / Context / Constraints / Done when 四项——本篇中它是工单结构，不是澄清工具。
- **F2**：复杂或含糊任务先计划再编码（Plan mode）——本篇中"人审计划不审代码"的依据。
- **F3**：持续、多输出、依赖同一批文件的工作建立项目——教学版 Cohunt 采用独立项目目录。
- **F4**：`AGENTS.md` 自动进入上下文，承接运行命令、工程约定与完成定义；短而准优于长而全，规则在重复犯错后再补。
- **F5**：新手从默认权限开始，审批与沙箱收紧——本篇 Agent"自己运行、自己修"的安全边界。

以上均在 2026-08-01 对照 OpenAI 官方手册核验，写作前需按当时版本复核界面细节。

## 3. Cohunt 失败链（复用 F37—F44，本篇的镜子）

本篇论证"横向完整先于纵向闭环"的精确证据：

| fact_id | 本篇用法 |
|---|---|
| F37 | 2026-04-29 方案定稿六阶段、定价与 500 付费用户预测——方案本身不算差，问题不在文档 |
| F38 | 次日 47/54 提交铺开 crawler/analyzer/storage/discovery/auth/monitor/web——"每个服务单独看都没错"的横向完整 |
| F39 | 5-17 P0 规格自认管道断裂：入库不触发分析、结果不落库、页面硬编码 localhost——组件齐全、闭环不通 |
| F40 | 5-22 自诊"抱怨聚合器"后仍继续加功能——纠正发生在功能层，未回到价值层 |
| F41 | 5-25 reset 换六层数据模型——纠正发生在数据层 |
| F42 | 5-26 最后提交 `tmp`，无对外开放、无带停止条件的机会简报——"完整"从未兑换成"做成" |

三次纠正（修管道、加功能、换模型）全部发生在实现层，没有一次回到"该不该做、值不值得继续"——这是本篇"范围裁决必须有人执掌"的一手依据。

## 4. 教学版闭环边界（已确认，无需重新发明）

## 事实清单（本篇新增）

| fact_id | 声明 | 数值 / 要点 | 来源 | 来源等级 | 核实状态 |
|---|---|---|---|---|---|
| F45 | 教学版 Cohunt 最小闭环范围为：输入产品想法+固定真实信号样本 → 生成需求卡（区分事实/推断/未知）→ 展示支持证据与反证 → 输出机会假设 → 生成七天验证计划 | 系列已确认口径 | `beginner/README.md`「Cohunt 教学版范围」 | 一级（系列文档，2026-08-17 用户确认） | verified |
| F46 | Walking Skeleton 由 Alistair Cockburn 提出，指最初几天用最粗糙的真实实现打通端到端数据流 | 模式定义 | [DistilledPatterns](https://distilledpatterns.org/patterns/walking-skeleton/) | 一级（模式库页面） | verified（2026-08-26） |
| F47 | 第 01 篇「继续」结论的交接产物为 `product-brief.md`、`mvp-scope.md`、`acceptance-checklist.md`，是本篇任务契约的输入 | 交接定义 | `01-idea-to-project/idea.md`「本篇产物」 | 一级（系列文档） | verified |
| F48 | 旧仓首日八服务中，采集入库不触发分析、分析结果不落库、Discover 页硬编码 localhost，即输入、处理、输出三环各自存在但未连通 | "组件齐全≠闭环"的直接证据 | F38+F39 合成 | 一级（仓库历史+内部文档） | verified（合成口径，写作时引用 F38/F39 原号） |

一级来源占比满足事实门禁。

## 资料使用边界

- Codex 的 Plan、diff、权限与沙箱行为只引用 OpenAI 官方文档（F1—F5），演示操作需在当前环境重走并留存记录。
- 旧仓只作镜子与失败对照，不继续开发，不写成验尸报告；数字（47/54、八服务、27 天）只作镜子，不进标题主语。
- Walking Skeleton / Vertical Slice 作为方法论出处一笔带过，不展开成架构课。
- 教学版实现细节（字段、界面、框架）属于 proposal 与大纲阶段的选择，本轮不决定。

## 进入 proposal 前的研究门禁

- [x] 纵向路径的方法论出处已核验（F46）
- [x] 官方"计划先行 / 项目 / AGENTS.md / 权限"指导已核验（F1—F5）
- [x] 旧仓失败链与"横向完整"论证的对应关系已逐条落位（F37—F42、F48）
- [x] 教学版闭环边界已确认（F45），01→02 交接产物已确认（F47）
- [x] 与 01、03 的边界：01 只管判断与契约；02 只管把范围做通；验收证据归 03

门禁已关。proposal 见同目录 `proposal.md`。
