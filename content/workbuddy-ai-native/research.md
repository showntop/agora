---
slug: "workbuddy-ai-native"
title: "AI 产品越来越强，为什么用起来还是很累"
status: research_done
column: "行业思考"
created: 2026-07-28
related_idea: "content/workbuddy-ai-native/idea.md"
research_scope: "V2 事实审校补全"
---

# AI 产品越来越强，为什么用起来还是很累 · Research

> 本文件补齐 V2 的事实门禁。重点核对 ChatGPT → Manus → 类 Claw → 后 Claw 产品化的演进描述，以及 WorkBuddy、Hermes Agent 的具体能力。文章中的“后 Claw 阶段”是作者提出的观察框架，不是行业公认分期。

## 模块 1：赛道总览

- 选题所属细分领域：AI Agent 产品形态 / AI native 产品设计
- 近半年热度趋势：上升
- 头部内容供给量级：多（概念科普、产品发布与工具测评较多）
- 关键判断：市场不缺“某产品又新增了什么能力”的介绍，仍缺少从任务状态、异常处理、验证成本和用户责任重新判断 AI native 的文章。

## 模块 2：资料与同类观点盘点

> 本轮任务以事实审校为主，优先盘点官方产品定义和能力文档；互动数据与评论区反馈不作为事实依据。

| # | 标题/来源（带链接） | 切入角度 | 可验证信息 | 文章可用之处 | 局限 |
|---|---|---|---|---|---|
| 1 | [Introducing ChatGPT](https://openai.com/index/chatgpt/) | 对话式模型发布 | 2022-11-30 发布；以 dialogue format 交互 | 支撑“对话成为 AI 使用入口” | 不能单独证明“大众入口”或市场份额 |
| 2 | [Welcome to Manus](https://manus.im/docs/introduction/welcome) | 自主通用 Agent | 规划、执行并交付完整工作产物；提供沙箱、网络和持久文件系统 | 支撑“从回答走向任务交付” | 属于官方自我定位，不能证明实际成功率 |
| 3 | [Manus Cloud Browser](https://manus.im/docs/features/cloud-browser) | 浏览器自主操作 | 浏览、点击、填表、提取数据、执行多步流程 | 支撑 Manus 可操作网页 | 高风险任务仍需要用户授权或接管 |
| 4 | [OpenClaw README](https://github.com/openclaw/openclaw/blob/main/README.md) | 本地优先个人 Agent | 自有设备、多消息渠道、Gateway、工具、Skills、Cron、Sessions | 支撑“类 Claw 提供持续运行环境” | OpenClaw 不能代表所有“类 Claw”产品 |
| 5 | [OpenClaw FAQ](https://docs.openclaw.ai/faq) | 产品定位与架构 | own devices、stateful sessions、memory、tools、local-first | 支撑本地、记忆、工具与持续状态 | 官方定位不等同于用户实际体验 |
| 6 | [Hermes Agent 官方说明](https://github.com/nousresearch/hermes-agent/blob/main/website/docs/user-guide/skills/bundled/autonomous-ai-agents/autonomous-ai-agents-hermes-agent.md) | 可积累的自主 Agent | 持久记忆、从经验保存技能、多平台 Gateway、多模型支持 | 支撑“后 Claw 阶段继续强化积累” | “后 Claw”仍是本文分析框架 |
| 7 | [WorkBuddy 简介](https://www.codebuddy.cn/docs/workbuddy/Overview) | 商业桌面工作台 | 腾讯出品、全场景 AI 办公工作台 | 支撑 WorkBuddy 定位 | 不支持“国内 top”等排名判断 |
| 8 | [WorkBuddy 更新日志](https://www.codebuddy.cn/docs/workbuddy/Changelog) | 产品能力演进 | Claw、Skill、工作空间、文件与终端、专家中心、MCP、插件市场、长期记忆、项目等持续加入 | 支撑“能力被组织成入口” | 更新日志不能证明设计一定增加认知负担 |
| 9 | [WorkBuddy 专家](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Expert-Center) | 专家与专家团 | 专家为角色机制；专家团可拆解、并行执行并整合交付 | 支撑专家入口与任务拆解能力 | 实际效果需实测，官方文档只证明功能存在 |
| 10 | [WorkBuddy 记忆](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Memory) | 跨会话记忆 | 从会话提取个人信息并在后续任务中作为背景 | 支撑长期记忆能力 | 官方同时提示可能存在概括偏差与时效问题 |

### 资料中没有直接回答的问题

- 官方文档通常罗列能力，但很少讨论能力入口增加后，是否把编排责任重新交给用户。
- “自主”常被用于产品定位，却缺少统一标准区分任务规划、异常恢复和结果验证分别由谁完成。
- 对话框、生成式界面与 Agent 内核经常被混在一起讨论，缺少界面究竟服务操作还是服务审核的分析。
- “后 Claw 阶段”尚无统一行业定义，正文必须明确它是作者基于当前产品变化提出的观察。

## 模块 2.5：事实清单（正文事实门禁的基础）

| fact_id | 声明（一句话） | 数值/原文 | 来源 URL | 来源等级 | 核实状态 |
|---|---|---|---|---|---|
| F1 | OpenAI 于 2022-11-30 发布 ChatGPT，官方将其描述为以对话方式交互、可回答追问的模型 | “interacts in a conversational way”; “answer followup questions” | https://openai.com/index/chatgpt/ | 一级 | verified |
| F2 | Manus 官方将其定位为能规划、执行并交付完整工作产物的自主通用 AI Agent | “designed to complete tasks and deliver results”; “planning, executing, and delivering complete work products” | https://manus.im/docs/introduction/welcome | 一级 | verified |
| F3 | Manus 具备云端浏览器，可访问网站、点击、填表、提取数据并执行多页工作流 | “visiting websites, clicking buttons, filling forms, extracting data, and completing multi-step workflows” | https://manus.im/docs/features/cloud-browser | 一级 | verified |
| F4 | OpenClaw 官方定位是运行在用户自有设备上的个人 AI 助手，可从多种消息渠道访问 | “personal AI assistant you run on your own devices”; supported channels list | https://github.com/openclaw/openclaw/blob/main/README.md | 一级 | verified |
| F5 | OpenClaw 的 Gateway 管理 sessions、channels、tools 和 events，并提供 Skills、Cron 等能力 | “Local-first Gateway”; “First-class tools — browser, canvas, nodes, cron, sessions” | https://github.com/openclaw/openclaw/blob/main/README.md | 一级 | verified |
| F6 | OpenClaw 官方说明其具有有状态会话、记忆与工具，并可将工作空间和会话历史保留在本地 | “stateful sessions, memory, and tools”; “keep the workspace and session history local” | https://docs.openclaw.ai/faq | 一级 | verified |
| F7 | Hermes Agent 支持跨会话持久记忆，并能把解决复杂问题的过程保存为后续可复用的技能 | “Persistent memory across sessions”; “saving reusable procedures as skills” | https://github.com/nousresearch/hermes-agent/blob/main/website/docs/user-guide/skills/bundled/autonomous-ai-agents/autonomous-ai-agents-hermes-agent.md | 一级 | verified |
| F8 | WorkBuddy 官方定位为腾讯出品的全场景 AI 办公工作台 | “WorkBuddy 是腾讯出品的全场景 AI 办公工作台” | https://www.codebuddy.cn/docs/workbuddy/Overview | 一级 | verified |
| F9 | WorkBuddy 4.5.0 于 2026-03-04 正式发布，初始能力包含自然语言对话、工作空间、Claw 模式、Skill、文件读写和终端执行 | 4.5.0 changelog | https://www.codebuddy.cn/docs/workbuddy/Changelog | 一级 | verified |
| F10 | WorkBuddy 后续加入专家中心、MCP、插件市场、连接器、项目协作和长期记忆等能力 | 4.6.0、5.0.0、5.3.3 等版本记录 | https://www.codebuddy.cn/docs/workbuddy/Changelog | 一级 | verified |
| F11 | WorkBuddy 专家团支持由团长自动拆解任务、分配成员、并行执行并整合交付 | “自动拆解、分配、执行并返回完整结果” | https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Expert-Center | 一级 | verified |
| F12 | WorkBuddy 记忆会从会话历史提取信息，并在后续对话或任务中作为相关背景 | “后续对话或任务执行时，会将与当前请求相关的记忆作为背景信息” | https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Memory | 一级 | verified |
| F13 | WorkBuddy 的 Skill 可封装脚本与工作流，在授权下执行文件读写或调用第三方 API 等动作 | “封装一组可执行的脚本与工作流” | https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market | 一级 | verified |
| F14 | WorkBuddy 项目以项目和任务两层结构让团队共享上下文、标准与知识 | 项目和任务两层结构 | https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Project | 一级 | verified |

## 事实审校结论

- “ChatGPT → Manus → 类 Claw → 后 Claw”可以作为本文叙事顺序，但“后 Claw”必须明确为作者的体感和分析框架。
- WorkBuddy 可写成“国内这轮后 Claw 商业化产品中有代表性的一个”，不能写“国内 top”，除非另有权威排名或市场数据。
- “铺天盖地的广告”“不少渠道都能看到”属于作者个人观察，不进入事实清单，也不应写成可量化的市场结论。
- WorkBuddy 功能入口持续增加可以由 Changelog 证明；“因此增加用户认知负担”是本文观点，需要用作者实际体验承接。
- 官方资料能证明功能存在，不能证明功能在所有任务中稳定有效。正文涉及效果时保持第一人称经验表达。

