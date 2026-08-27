---
slug: codex-practical-tutorial-beginner-01
title: "别急着写代码：先让 Codex 把产品目标说清楚"
status: research
column: "实战复盘"
created: 2026-08-01
related_idea: content/codex-practical-tutorial/beginner/01-idea-to-project/idea.md
series: codex-practical-tutorial
level: beginner
order: 1
primary_case: Cohunt
research_snapshot: 2026-08-17
next_fact_id: F45
---

# 第 1 篇信息收集：从模糊产品想法到可执行任务

> 本文件只完成事实收集和内容供给盘点，不决定文章的最终论点、标题或叙事角度。外部教程的互动数据复用 2026-07-31 的系列研究快照；Codex 产品行为已于 2026-08-01 对照 OpenAI 官方手册刷新。

## 研究范围

这篇文章要查清四件事：

1. 市面上的 Codex / Claude Code 入门教程通常从哪里开始。
2. OpenAI 当前建议新手怎样描述任务、组织项目和定义完成。
3. 为什么真实产品不能从一句模糊指令直接跳到编码。
4. Cohunt 哪些真实材料适合初阶，哪些复杂度必须留在教程之外。

不在本轮处理：文章核心论点、标题方向、传播钩子、完整教学步骤和正文大纲。

## 1. 赛道总览

- **选题所属细分领域**：Codex 产品实战入门；具体是编码之前的产品目标澄清、项目上下文建立与验收标准定义。
- **近半年热度趋势**：上升。2026 年 3—7 月出现了大量以“最新版”“完整指南”“进阶玩法”为标题的 Claude Code / Codex 中文教程，官方文档也持续补充项目、计划、验证、`AGENTS.md` 与权限相关指导。
- **头部内容供给量级**：多（>30 篇）。供给主要集中在安装接入、功能清单、命令说明和小型编码演示。
- **关键判断**：入门教程并不稀缺，且“Goal / Context / Constraints / Done when、Plan、AGENTS.md、项目和线程管理”已经开始进入中文教程。真正覆盖较少的不是这些概念本身，而是把它们放进一个边界尚未确定、会不断膨胀的真实产品想法里，展示如何追问、删减、保留证据并形成下一篇可以直接实施的任务。

### 1.1 当前内容供给的三种常见起点

| 起点   | 常见内容                             | 默认省略的前提               |
| ---- | -------------------------------- | --------------------- |
| 工具起点 | 安装、登录、模型、命令、权限、MCP、Skills        | 用户已经知道自己要做什么          |
| 代码起点 | 从空目录生成 Todo API、页面或脚本            | 产品问题、目标用户和范围已经确定      |
| 功能起点 | 介绍 Plan、Agent、worktree、Hooks 等能力 | 读者知道何时需要这些能力，以及如何验收结果 |

本篇研究的对象位于这些教程之前：当用户只有“做一个产品机会发现工具”这类方向性想法时，如何先明确用户、场景、约束、证据和完成标准。

### 1.2 用户补充的公众号样本

用户提供的 6 组公众号正文补充了一个重要事实：中文 Agent 教程已经从“安装说明”发展到“能力总览 + 真实办公案例 + 模板领取 + 长期 Agent 作品”。它们的传播力主要来自可见结果、密集截图、口语化叙事和可下载资料，而不是单纯的技术深度。

| 样本 | 主要叙事 | 可见内容信号 | 与本篇的关系 |
|---|---|---|---|
| 《从零开始，学会让桌面 Agent 帮你干活！》 | 以 Kimi Work 拉通本地文件、浏览器、Agent 集群、Goal、插件、Skill、`Agents.md`、定时任务八大能力 | 有择校表格、PPT、电商复盘和学习 Agent 等结果；配套飞书文档；未见可分析评论 | 强调“桌面 Agent 是数字员工”，但项目目标多已预设；可借鉴能力递进和结果展示，不复制其功能清单结构。 |
| 《40 分钟学会 Codex！“零基础”终级教程》 | 视频 + 图文 + 文档，覆盖 10 个实战场景，从项目文件夹、权限、上下文、命令行到 Skill、MCP、自动化 | 明确承诺“零基础”“10 个实战”“附完整文档”；章节中已讲 Plan、`agents.md`、并行、部署 | 说明市场已能提供很完整的 Codex 功能地图；本篇必须避开“再做一篇全功能入门”，转向真实产品目标收敛。 |
| 《全网最全！60 分钟全面掌握 Claude Code》 | 从安装、番茄钟项目、回滚、上下文、记忆，到 Skill、MCP、SubAgent、Hook、插件 | 60 分钟视频 + 配套文档；页面底部可见 4.5 万等阅读区数字，但指标标签需以原页面复核 | 典型的“从零到完整能力”教程，展示了计划模式和 `claude.md`，但没有把一个模糊商业产品作为主线。 |
| 《全网最详细的 Codex 入门教程，手把手教你玩转 Vibe Coding》 | 个人周末使用故事 + Codex App 体验 + 项目/Thread 分类 + Plan、自动化、Skill、全局规则 | 作者自述一个周末解决 4—5 个过去无法独立完成的开发需求；有明显个人口吻和工具偏好 | 传播上证明“我这个小白都能做到”的身份叙事很强；但不宜把主观体验当普遍效果，也不能以模型或竞品比较替代案例证据。 |
| 《Codex App 从 0 到 1 完整入门教程》 | 18 个模块：产品介绍、项目、Local/Cloud/Worktree、Hello World、四要素、`AGENTS.md`、Diff、Skill、自动化、MCP、Computer Use | 内容把 Goal/Context/Constraints/Done When、项目和 `AGENTS.md` 写得较完整 | 这是本篇最接近的竞品：它已经覆盖“怎么描述任务”，但仍以通用登录接口和 Hello World 为例，未展示机会型产品如何收敛。 |
| 《0 基础带你上手 Hermes Agent》 | 安装模型、连接 IM、本地模型、多 Agent、学习 Agent、定时任务、Skill 自我进化 | 以“赛博导师”作为持续使用案例，展示学习记录、进度网站、错题和每日提醒；原始链接和互动数据未提供 | 说明“长期 Agent 作品”比功能列表更有吸引力；但它把产品需求文档作为已准备好的输入，本篇要展示输入如何被共同定义。 |

另有用户提供的《分享 2 个 Vibe Coding 必备的超实用 Prompt》一文，以“第一性原理”和“对抗式审查”两个强记忆点组织内容，页面显示阅读量 7.7 万、暂无评论。它证明“两个方法 + 真实事故 + 可迁移到人生/商业”的传播结构很强，但也提醒本篇不要把一个实践建议包装成“万能 Prompt”，更不能用单个作者的成功体验推导普遍效果。

## 2. 竞品内容盘点

> 互动数据为页面在 2026-07-31 的可见快照。页面没有公开评论时，不推断“读者高频反馈”。

| #   | 标题 / 链接                                                                                                                                                                                                    | 切入角度                                                   | 数据量级                          | 评论区可见反馈                                  | 与本篇相关的未覆盖部分                                     |
| --- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------ | ----------------------------- | ---------------------------------------- | ----------------------------------------------- |
| 1   | [Claude Code 完整使用教程（2026 最新版）](https://blog.csdn.net/sanchan/article/details/160063941)                                                                                                                    | 24 模块功能导航：安装、命令、Memory、MCP、Skills、Hooks、Agent Teams、成本 | 1.4 万阅读 / 19 赞 / 30 收藏 / 0 评论 | 无评论可分析                                   | 功能完整，但没有展示一个模糊产品目标如何被澄清、删减并形成验收标准。              |
| 2   | [Claude Code 2026 最新进阶玩法，附带 Skills 详解](https://juejin.cn/post/7638459369086205979)                                                                                                                         | Skills、multi-agent、worktree、Hooks、Memory、MCP           | 1,229 阅读；其余指标未见               | 评论数据不可见                                  | 以能力升级为主，没有回答第一次产品任务应给 Codex 哪些业务上下文。            |
| 3   | [Claude Code 完全指南：从安装到高级 Agent 工作流](https://www.promptnet.cn/2026/06/16/claude-code-complete-guide/)                                                                                                       | 安装、Plan、Skills、MCP、subagent、Git、Hooks                  | 单文互动不可见                       | 评论区无法提取                                  | 有单次文件改造案例，但产品目标已经给定，没有保留目标争论和范围收敛过程。            |
| 4   | [Claude Code 实战：Todo API](https://www.runoob.com/claude-code/claude-code-todo.html)                                                                                                                        | 从空目录生成 Node / Express Todo API，再用 `curl` 验证            | 互动数据不可见                       | 无可见评论                                    | 代码闭环清楚，但 Todo 的用户、问题和功能边界是预设的，无法教读者处理真实产品的不确定性。 |
| 5   | [2 分钟，教你国内爽用 Claude Code + Codex](https://www.codefather.cn/post/2064234894459990018)                                                                                                                      | 国内接入与协议路由差异                                            | 8,211 阅读 / 0 评论；另有未标注的互动数值    | 暂无评论                                     | 解决“怎么连上”，不处理“连上以后怎样把想法变成可靠任务”。                  |
| 6   | [Codex App 完全指南（2026）：安装、工作流与避坑手册](https://www.heyuan110.com/zh/posts/ai/2026-07-12-openai-codex-app-guide/)                                                                                               | App、CLI、云端、worktree、并行 Agent、diff 审查与权限                | 互动数据不可见                       | 文中转述产品边界、worktree 杂物与 Computer Use 权限等讨论 | 说明了工具表面和工作流，但缺少一条从产品访谈到项目文件的连续实战链路。             |
| 7   | [Claude Code 实战最佳实践](https://cloud.tencent.com/developer/article/2643607)                                                                                                                                  | 官方文档、团队经验与社区实践的二次整理                                    | 约 1.8K 阅读                     | 无可见评论                                    | 页面正文和原始团队证据不完整，难以复原真实决策与返工。                     |
| 8   | [OpenAI：Best practices](https://learn.chatgpt.com/guides/best-practices) / [Projects](https://learn.chatgpt.com/docs/projects) / [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | 官方基线：任务上下文、计划、项目、持久指令、测试和权限                            | 官方文档，不适用互动指标                  | 不适用                                      | 给出了正确原则，但不是围绕一个产品经理或独立开发者的完整教学案例。               |

### 2.1 可确认的未满足需求

从上述样本能确认的不是“读者评论区都在要求什么”，而是内容结构留下了哪些空位：

1. **需求默认已定义**：大多数实战从“做一个 Todo”或“改这些文件”开始，省略真实项目里最先发生的目标争论。
2. **完成标准偏工程化**：常见验证是编译通过、`curl` 返回或 diff 可读，较少验证目标用户是否得到预期价值。
3. **缺少删减过程**：教程会展示最终 prompt，却很少展示哪些目标被判为非目标、为什么本轮不做。
4. **对话没有沉淀为项目资产**：许多教程强调 prompt 技巧，较少展示产品简报、样本约定、`AGENTS.md` 和验收清单如何共同承接后续会话。
5. **真实返工不透明**：公开教程多展示顺利路径，缺少 AI 套用通用产品范式、用户纠正场景假设、重新收敛目标的完整记录。

### 2.2 评论与流量证据的边界

- 当前样本只有少数页面公开了阅读量，公开评论普遍为 0 或不可见。
- 因此不能据此声称“产品定义教程一定更有流量”，也不能编造读者 Top 3 诉求。
- 可以确认的是内容供给差异：安装、功能大全和小项目演示密集；真实产品目标收敛过程在本轮代表性样本中未形成独立教程主线。
- 是否具备传播优势，需要在 proposal 阶段结合标题、案例冲突和平台受众另行判断。

### 2.2.1 补充样本带来的研究修正

用户补充样本后，原先“市面没有讲目标、计划和持久规则”的表述需要收窄。更准确的供给结构是：

1. **工具能力层已经很拥挤**：文件读写、浏览器、终端、并行 Agent、Goal、Skill、MCP、自动化、记忆、`AGENTS.md` 和 Plan 都有较成熟的中文教程。
2. **结果展示层也很成熟**：择校报告、电商复盘、PPT、番茄钟、个人主页、学习 Agent 等案例，让读者能看到“Agent 帮我交付了什么”。
3. **传播层有稳定公式**：小白身份 → 具体工作痛点 → 连续截图 → 模板领取 → “你也能做到”的行动号召。
4. **仍然欠缺的是产品决策过程**：这些教程大多已经准备好项目、需求文档或明确任务；很少展示一个“产品机会发现系统”从大目标开始，如何区分事实与判断、砍掉非目标、规定反证和确定“本轮做完”。
5. **本篇的差异化必须从“概念首讲”升级为“真实应用”**：不能声称读者以前没听过四要素、Plan 或 `AGENTS.md`，而要证明这些工具原则在 Cohunt 这种开放性产品中如何真正改变任务边界。

### 2.2.2 可复用的传播结构，但不照搬其结论

从用户提供的样本中可以提炼出适合本系列的传播资产：

- 用一个真实结果开场，而不是先讲产品定义。
- 把复杂能力压成 3—8 个可记忆的模块，但每个模块都必须挂到主项目的一次决策或交付物上。
- 同时提供“看完能立刻试”的短模板和“后续系列会继续使用”的项目文件。
- 保留作者亲自遇到的失败、权限风险、返工或错误假设，不只展示收菜结果。

不能照搬的部分：

- “万能 Prompt”“百分百交付”“只要把任务交给它就能持续完成”等强承诺。
- 没有原始链接、页面指标标签或可复现实验的具体产品数据。
- 把作者个人的模型偏好、速度体感和会员额度写成稳定事实。

### 2.2.3 GitHub 参考项目：AI-Coding-Guide-Zh

来源：[KimYx0207/AI-Coding-Guide-Zh](https://github.com/KimYx0207/AI-Coding-Guide-Zh)。这是本轮新增的最重要参考，不应和一篇公众号教程放在同一层级比较。

#### 项目定位与规模

仓库 README 将其定位为“从个人上手到团队落地”的 Claude Code、OpenClaw、Codex 中文实战教程，作者背景强调游戏研发、项目管理、多部门协同、里程碑和数据分析。README 自报规模为 39 篇完整教程、1 张速查卡、80 万+ Markdown 内容、1,500+ 代码/命令/配置示例和 250+ 问答条目；三条线分别是 Claude Code 13 篇、OpenClaw 12 篇、Codex 14 篇。[F20][F21]

GitHub 页面抓取时显示约 5.2k stars、925 forks；这是动态页面快照，不能当作当前实时指标，但足以说明它已经是有明显传播和复用规模的中文资料库。[F26]

#### 课程分层

它明确按身份分路：新手完成低风险任务，开发者把 AI 接入真实项目，团队负责人/PM 建立规范和安全边界，企业与高校设计可讲、可练、可验收的课程路径。[F22]

Codex 线以 App 为主控台，CX-01 到 CX-02 负责安装和桌面工作流；CX-03 到 CX-10 依次覆盖 Commands、项目指令/权限、MCP、Skills、Plugins、Subagents、Automations、Review/GitHub；CX-11、CX-12 处理 Web/Cloud 和 CLI 辅助，CX-13 讲安全企业，CX-14 做 Codex 与 Claude Code 对比。[F23]

README 给出的 Codex 快速路线是 20 分钟：CX-01 安装认证 + CX-02 桌面工作流；完整路线则延伸到 12 周。[F21][F23]

#### 与第 1 篇的直接重叠

最需要关注的是 CX-02。它已经明确写出：

- 任务描述使用“目标—范围—约束—验证—交付”五要素。
- App 工作流是“目标输入 → 上下文收集 → 权限和工具选择 → 执行 → Review/diff → 人工决定提交、继续或撤销”。
- 新手先做只读建模，再做小范围写入，然后看 Review、跑验证，最后由人决定 Git 操作。
- 一个线程只承载一个目标，避免上下文污染。

这比很多公众号文章更接近可执行的工作方法，也是我们第 1 篇必须承认的已有供给。[F24][F25]

#### 它没有替我们解决的问题

即使 CX-02 已经讲清任务控制流程，它的示例仍然以通用开发任务为主：修 README、修登录页、解释仓库、从零到 PR。它没有以一个“我要做产品机会发现系统”的开放性想法为主线，回答下面这些产品判断：

1. 谁是真正的首个用户，而不是把 PM、开发者、企业培训者同时当作用户。
2. 需求真实性、竞争、付费信号和“是否适合我做”如何分开。
3. 哪些来源可以作为证据，哪些只是 LLM 的推断。
4. 原始产品设想有六个阶段时，本轮为什么只保留一个固定输入—输出纵向切片。
5. “Done”不只是测试通过，还包括机会简报是否可追溯、反证是否暴露、用户是否能据此决定下一步。

因此，AI-Coding-Guide-Zh 不是我们要避开的竞争对手，而是一个应当主动承认并借鉴的“通用工作流基线”。我们的空间从“教你什么是 Plan / AGENTS.md”收窄为“让这些控制点真正承接一个未定义产品”。

#### 对本系列的借鉴与边界

可以借鉴：

- 按身份给路线，而不是把所有读者塞进一条功能清单。
- 用低风险只读任务建立控制感，再逐步放开写入、工具和自动化。
- 把任务模板、Review 清单、权限边界和版本校验做成可复用资产。
- 在后续中阶/高阶篇承接它所覆盖的 Skills、Subagents、Automations、Review 和安全话题。

不能照搬：

- 再写一套 14 篇功能目录；这会与仓库正面重叠。
- 用“39 篇、80 万字、1,500 示例”制造规模竞争；我们的优势应是项目主线和真实证据链。
- 把其 README 的版本快照直接当成当前 Codex 产品事实；涉及产品行为仍需回到 OpenAI 官方文档和当前环境复验。

#### 竞品结论更新

加入该仓库后，赛道供给应分成三层：

| 层级 | 代表供给 | 已解决的问题 | 本系列不与其正面竞争的方式 |
|---|---|---|---|
| 功能速查 | 公众号零基础/完整教程 | 让读者知道 Agent 能做什么 | 不再写功能大全 |
| 系统课程 | AI-Coding-Guide-Zh | 用路线、模板和安全规范教会人稳定使用工具 | 只吸收其工作流基线，不复制课程目录 |
| 真实产品主线 | 本系列 | 在真实项目中连续完成产品、工作流和 Agent | 以 Cohunt → Agora → 译宝的项目递进建立差异 |

新的空位表述应为：**“中文市场已经有足够多的 Codex 能力和工作流教程，但仍缺少围绕一个真实产品机会，从目标定义到证据边界再到可交付任务的连续案例。”**

### 2.2.4 GitHub 与知乎竞品补全：知识库已经是一个供给层

本轮补查发现，前面的样本主要来自公众号、教程站和已知仓库，漏掉了 GitHub 上正在被持续维护的中文知识库、静态阅读站、PDF/电子书和资源聚合仓库。这不是一个小遗漏：它们已经把“教程”做成了可搜索、可复用、可贡献的产品。

#### 深度核验的新增样本

| 供给 | 产品化形态 | 已经覆盖的内容 | 对本系列的判断 |
|---|---|---|---|
| [freestylefly/CodexGuide](https://github.com/freestylefly/CodexGuide) | 在线知识库 + 社区 + recipes / manual / advanced 分层 | 面向初学者、创作者、开发者和团队；从入门、任务描述、验证、安全到团队实践，强调“真实工作流” | 已经是“系统化 Codex 学习产品”，不能再把通用工作流当成空白；本系列要避开功能目录，改做单一真实产品的连续决策。 |
| [xianyu110/gpt-codex](https://github.com/xianyu110/gpt-codex) | 长篇中文教程网站 / Markdown 章节 | 面向 Codex 小白，覆盖认知、安装、App、CLI、项目、Thread、任务拆解、验证、入口选择和实战；README 标注更新时间 2026-04-27 | 对“零基础从 0 到 1”已有强供给；我们的切口不能再是“让小白认识 Codex”，而是让小白在真实产品中学会判断。 |
| [bozhouDev/codex-orange-book](https://github.com/bozhouDev/codex-orange-book) | 开源橙皮书 + PDF + 静态阅读站 + Markdown / 工具 | 把 ChatGPT、Codex 和实际项目串起来，包含需求拆解 → 计划 → 实现 → 验证 → 交付，以及页面、后台、PPT、视频等案例 | 已经覆盖“标准工作流 + 多案例 + 可下载资产”；本系列不与其争夺百科式覆盖，改用项目生命周期和失败证据形成差异。 |
| [stormzhang/ai-coding-guide](https://github.com/stormzhang/ai-coding-guide) | 92 篇精修教程 + 在线阅读站 | Claude Code 53 篇、Codex 39 篇；覆盖入口、AGENTS.md、权限、安全、MCP、Skills、Subagents、Worktrees、GitHub、自动化、实战和企业治理 | 说明“从安装到熟练”的系统课程已经非常成熟，且同时覆盖 Codex 与 Claude Code；本系列必须承认这些基础已经被讲过。 |
| [xianyu110/awesome-codex-tutorial](https://github.com/xianyu110/awesome-codex-tutorial) | 资源聚合站 + 27 章图文教程 + recipes / reference | 把入口、下载、教程、图文归档、实战案例、命令与安全资料放在一个阅读系统中 | 与 `gpt-codex` 属于同一作者生态，应视为一个内容供给集群而不是两个独立品牌；其强项是“进入、阅读、套用”，不是长期产品决策。 |
| [Lling0000/Vibe_coding_guide](https://github.com/Lling0000/Vibe_coding_guide) | 中英文指南 + 在线站 + PDF | 把 prompt 实验升级成可审查、可验证、可交付的工程工作流，覆盖 spec、上下文、计划、review、测试、交接、worktree、skills 和 CI | 它已经直接覆盖“可审查的工程流程”；本系列的剩余空间只能落在产品机会判断和真实业务证据，而不是“如何建立工程闭环”。 |
| [jnMetaCode/superpowers-zh](https://github.com/jnMetaCode/superpowers-zh) | 多工具插件 / skills 汉化与扩展项目 | 面向 Claude Code、Codex、Copilot CLI、Hermes 等多种工具，把 skills、hooks、插件和工作流作为可安装资产 | 这是“能力基础设施”而非教程，但会分流“高级技巧”受众；高阶篇应把它作为可选生态资产，不把安装插件当主线。 |
| [MaoTouHU/vibecodingcn](https://github.com/MaoTouHU/vibecodingcn) | 中文资源汇编 + 方法论指南 | 从构思、技术选型、规划、开发、调试到扩展，强调规划驱动、模块化和避免失控 | 代表泛 Vibe Coding 资源池；可用于观察传播语言，但不能直接替代 Codex 的官方产品事实。 |

这些项目的共同点是：它们不是一篇孤立文章，而是把内容做成了目录、站点、PDF、案例库、插件或可贡献仓库。因此“市面上没有完整教程”这一判断已经不成立；需要改成“完整工具教程和工程工作流教程很多，但真实产品机会的连续复盘仍是较窄的供给”。

#### 三个用户指定仓库带来的直接修正

1. **CodexGuide 修正了“只有功能清单”的判断。** 它已经把学习路径、任务实践、验证、安全、团队和社区组织成产品，且 README 明确强调不是命令速查。我们不能再用“市场只讲按钮”来衬托本系列。
2. **gpt-codex 修正了“零基础缺少完整路线”的判断。** 它对小白的认知、入口、Thread、项目和第一次可验证任务给出了连贯的长文路线；初阶的价值不在补一份更长的入门手册，而在把读者带进一个真实、尚未定义好的项目。
3. **Codex 橙皮书修正了“缺少标准闭环”的判断。** 它已经明确写出需求拆解、计划、实现、验证和交付，并提供多类案例。我们的差异必须从“讲流程”变成“展示流程如何改变产品判断，以及哪些判断最后被证明是错的”。

#### 知乎链接的核验状态

用户提供的 [知乎专栏文章](https://zhuanlan.zhihu.com/p/2033918612927410238) 在本轮抓取时被知乎缓存/访问策略拦截，搜索结果未能可靠返回标题、作者、正文或互动数据。因此暂不把它归入“已核验竞品”，也不猜测其内容；它已登记为待补源，后续可用用户提供的正文、截图或可访问转载再纳入。知乎上的其他 Codex 问答和专栏内容只能作为“平台供给存在”的信号，不能替代该链接本身的证据。

#### 竞品覆盖的重新分层

| 供给层 | 代表 | 竞争强度 | 本系列的处理 |
|---|---|---|---|
| 工具入口与功能百科 | gpt-codex、CodexGuide、Storm 的 AI 编程指南 | 高 | 不复刻完整目录；只在需要时引用官方事实。 |
| 工程工作流与质量控制 | Codex 橙皮书、Vibe Coding Guide、AI-Coding-Guide-Zh | 高 | 承认 Goal / Plan / AGENTS.md / Review / 验证均已有供给；将它们作为项目中的控制点。 |
| 资源聚合与可安装资产 | awesome-codex-tutorial、superpowers-zh、vibecodingcn | 中高 | 作为生态地图和后续进阶参考，不作为主线课程。 |
| 真实产品机会与长期迭代 | 本系列拟用 Cohunt → 另一中阶项目 → 译宝 | 尚未见同等连续主线 | 以一个想法如何被追问、砍范围、找证据、形成下一步任务为差异化核心。 |

#### 研究方法纠偏：以后不能只搜“文章”

下一轮竞品研究统一按“工具 × 人群 × 产物形态 × 任务意图”检索，而不是只搜 `Codex 教程`：

- 产物形态：GitHub repo、在线 docs、PDF/电子书、知乎/公众号、课程页、插件/skills、案例库。
- 人群：小白、独立开发者、产品经理、团队负责人、企业培训、内容创作者。
- 任务意图：入门、完整教程、工作流、实战、项目管理、验证、安全、自动化、团队协作。
- 交叉查询：例如“Codex + 产品经理 + 实战”“Codex + PDF”“Codex + GitHub + recipe”“AI coding + spec + review”。

每个候选先记为“发现”，只有能打开原始仓库/页面并确认定位、结构和案例后才升级为“已核验”；星数、阅读量、更新时间统一记录抓取日期和动态口径。这样既不会漏掉知识库型竞品，也不会把搜索结果摘要误当正文证据。

#### 本轮搜索发现、暂不纳入主矩阵的站点

| 站点 | 当前核验状态 | 处理方式 |
|---|---|---|
| [Codex 实践指南网](https://www.codexcn.net/official/quickstart/) | 已打开；包含 App、IDE Extension、CLI、Cloud、Skills、Subagents、权限、安全、自动化等站内目录 | 作为“独立中文文档站”记录，后续需要单独评估更新频率、原创比例和受众，不把站内导航数量当成内容质量。 |
| [CC Codex CLI 中文站](https://codexcli-china.com/tutorials/codex-wan-zheng-jiao-cheng-si-zhong-xing-tai-pei-zhi-shi-zhan/) | 已打开；有“四种形态、配置系统与生产级实战”的长文，并分基础版/进阶版 | 作为“长文教程站”纳入候选池；它再次证明四入口、配置和生产工作流已有供给。 |
| [Codexu 教程站](https://www.codexu.net/tutorials/codex-github-integration) | 搜索结果发现，直接打开受安全策略限制 | 只记录为待深核验候选，不引用其阅读量或正文观点。 |
| [Codex 中文文档](https://codexdown.cn/) | 搜索结果发现，首页本轮无法稳定打开 | 只记录为待深核验候选，不把“有中文站”升级为用户规模事实。 |

这组站点不改变本篇的主结论，但改变研究底图：竞争不只来自“某篇文章”，还来自一批持续更新的内容站和导航站。后续每篇 research 都要把它们作为固定检索渠道。

## 2.3 OpenAI 官方能力基线

以下只记录与第 1 篇直接相关的当前产品事实。

### 一次任务应包含四类信息

OpenAI 的 Codex best practices 建议默认说明四项：

- **Goal**：要改变或构建什么。
- **Context**：哪些文件、目录、文档、示例或错误与任务有关。
- **Constraints**：要遵守的标准、架构、安全要求和约定。
- **Done when**：什么事实成立时才算完成，例如测试通过、行为改变或问题不再复现。

官方给出的作用是减少假设、限制范围，并让结果更容易审查。本篇可以把这四项翻译成产品语言，但不能把它包装成用户原创框架。

### 模糊任务应先澄清和计划

官方建议复杂、含糊或难以描述的任务先计划再编码。可使用 Plan mode，也可以直接要求 Codex 先访谈用户、挑战假设，把模糊想法变具体。`PLANS.md` 被放在更长、更复杂的进阶工作流中，因此不是第 1 篇的必要产物。

### 项目承接持续工作，聊天承接单一结果

官方 Projects 文档建议：当工作会持续一段时间、产生多个输出，或重复依赖同一批文件与来源时建立项目；自包含的一次性任务可以直接开聊天。同一项目应把相关聊天、文件、指令和来源放在一起，并按一致的结果单元组织聊天。

这支持 Cohunt 教学版采用独立项目目录，而不是把产品讨论永久留在一条长聊天里。

### `AGENTS.md` 承接可复用规则

官方把 `AGENTS.md` 定义为会自动进入上下文的开放格式 agent README。建议内容包括项目目录、运行方式、构建/测试/lint 命令、工程约定、禁止事项，以及完成和验证的定义。官方同时强调：短而准确的文件优于冗长含糊的文件；应从基础规则开始，在重复犯错后再补规则。

因此第 1 篇只需要生成一份短小初版，不能把所有产品文档都塞进 `AGENTS.md`。

### 验证和权限也是产品定义的一部分

官方建议不要停在“生成代码”，还应让 Codex 运行相关检查、确认结果并审查工作；要做到这一点，prompt 或 `AGENTS.md` 必须先说明什么叫“好”。对新手，官方建议从默认权限开始，保持审批和沙箱边界收紧，只在可信项目和明确场景中放宽。

## 2.4 Cohunt 一手项目证据

### 原始产品目标

Cohunt 的产品文档将自己定义为“需求发现与验证工具”，目标是帮助用户从“不知道做什么”走到“确定做这个”。目标用户包括独立开发者、创业者、产品经理、自由职业者和投资人。

原始方案包含六个阶段：自我评估、发现、验证、判断、监控和扩展。它明确区分两个问题：

- 这个需求是否真实。
- 即使需求真实，它是否适合当前用户去做。

这说明“做一个产品机会发现工具”并不是可直接编码的单一需求，而是包含多类用户、多阶段任务和多种证据口径的产品方向。

### 原始数据与架构复杂度

Cohunt 的数据设计从应用能力倒推 `Source → Signal → Entity → Demand → Metric → Report` 六层对象，并要求结论能回溯到原始来源。完整方案还涉及采集、分析、聚类、指标、报告、监控等职责。

这一结构对真实产品有价值，但不适合作为初阶起点。第 1 篇可保留的只有三项业务原则：

1. 结论必须能回到来源，而不是让 LLM 凭检索摘要下判断。
2. 原始事实、抽取出的信号与最终判断需要分开。
3. 样本、规则和验收口径必须在编码前写清楚。

采集器、微服务、向量检索、任务队列、时序指标和持续监控均不进入第 1 篇。

### 适合初阶的教学切片

为了保留真实性同时控制难度，教学版应把 Cohunt 的大目标切成一个固定输入、固定输出的任务：

```text
输入：一个产品想法 + 一组已提供的真实来源样本
处理：整理来源 → 标记痛点/替代方案/付费/竞争信号 → 区分事实与推断
输出：一份带证据引用的机会简报，并明确“做 / 不做 / 继续验证”的依据
```

这段只是在研究阶段确认可用的案例边界；具体 MVP 字段、界面和实现步骤留到 proposal 与大纲阶段决定。

## 2.5 历史会话证据

### OpenLearn：AI 会在场景不明时套用通用产品范式

一份 OpenLearn 的 Claude Code 历史会话显示，AI 起初按“即时交互导师”理解学习产品；用户补充“地铁、空闲时间、长时间听讲学习”后，方案才改为异步生成、通知与离线收听。随后 AI 又提出让用户提前准备输入，被用户以“不能控制用户什么时候输入”纠正。

这个案例可支持两个事实：

- 产品任务若缺少使用场景和行为约束，AI 可能给出逻辑完整但方向错误的通用方案。
- 目标澄清不是让 AI 改写一句 prompt，而是暴露并修正隐藏假设。

该会话来自 Claude Code，不能作为 Codex 当前功能证据；如果进入正文，必须标为跨工具的历史反例，并用 Codex 重做相同的澄清步骤。

### 56 份大会话聚类：常见风险不是不会生成，而是方向和验收不稳

既有系列研究对三台机器上的 56 份大会话 digest 做过聚类。与第 1 篇直接相关的估算包括：

- AI 默认套通用范式、不先问场景：约 8 份。
- 过度工程或过度抽象被用户砍掉：约 14 份。
- 端到端成品验证缺失：约 15 份。
- 计划 / spec-first 用法：约 15 份。
- `AGENTS.md` / `CLAUDE.md` / MEMORY 等持久上下文：约 18 份。

这些数字是 digest 级主题命中估算，一份会话可命中多个主题，只能用于判断内容重要性，不能写成精确发生率。

## 2.6 事实清单

> 正文中的具体产品行为、数字、项目事实和历史事件必须引用对应 fact_id。一级来源包括官方文档、内部项目原始文档和原始会话复盘；二级来源主要是公开教程或聚合研究中的转述。

| fact_id | 声明 | 数值 / 原文要点 | 来源 | 来源等级 | 核实状态 |
|---|---|---|---|---|---|
| F1 | OpenAI 建议 Codex 任务默认包含 Goal、Context、Constraints、Done when 四项 | 四项任务信息 | [OpenAI Best practices](https://learn.chatgpt.com/guides/best-practices) | 一级 | verified（2026-08-01） |
| F2 | OpenAI 建议复杂或模糊任务先计划，也可让 Codex 先访谈用户并挑战假设 | Plan mode / interview first | [OpenAI Best practices](https://learn.chatgpt.com/guides/best-practices) | 一级 | verified（2026-08-01） |
| F3 | 工作持续、多输出或依赖同一批文件时，官方建议建立项目 | project selection rule | [OpenAI Projects](https://learn.chatgpt.com/docs/projects) | 一级 | verified（2026-08-01） |
| F4 | `AGENTS.md` 会自动进入上下文，适合记录运行、验证、约束和完成标准 | open-format README for agents | [OpenAI AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) | 一级 | verified（2026-08-01） |
| F5 | OpenAI 建议新手从默认权限开始，按可信仓库和明确工作流逐步放宽 | keep approvals and sandboxing tight | [OpenAI Best practices](https://learn.chatgpt.com/guides/best-practices) | 一级 | verified（2026-08-01） |
| F6 | Cohunt 的定位是需求发现与验证，目标是从“不知道做什么”走到“确定做这个” | 六阶段产品路径 | `devc:/data/ams/cohunt/docs/product.md` | 一级（内部原始文档） | verified（2026-08-01） |
| F7 | Cohunt 区分“需求真实”与“是否适合当前用户去做” | 验证与判断为不同阶段 | `devc:/data/ams/cohunt/docs/product.md` | 一级（内部原始文档） | verified（2026-08-01） |
| F8 | Cohunt 数据设计把 Source、Signal、Entity、Demand、Metric、Report 分层，并要求结论可追溯到来源 | 六层数据对象 | `devc:/data/ams/cohunt/docs/superpowers/specs/2026-05-25-data-foundation-design.md` | 一级（内部原始文档） | verified（2026-08-01） |
| F9 | OpenLearn 历史会话中，AI 的“即时交互导师”假设被“地铁长时间收听”场景纠正 | 一次跨工具真实会话 | `/Users/denny/Work/session-lab/out/digests/linux-1/claude-code/2026-06-11-e516772f.md` | 一级（内部会话复盘） | verified（2026-08-01） |
| F10 | 三机 56 份大会话聚类中，“默认套通用范式”约命中 8 份，“端到端验证缺失”约命中 15 份 | digest 级估算，不是发生率 | `content/agent-cli-methodology/research.md` | 二级（内部聚合研究） | verified（聚合口径） |
| F11 | CSDN 代表性完整教程在快照时显示 1.4 万阅读、19 赞、30 收藏、0 评论 | 2026-07-31 页面可见值 | [CSDN 教程](https://blog.csdn.net/sanchan/article/details/160063941) | 一级（页面快照） | verified（2026-07-31） |
| F12 | 菜鸟教程 Todo 案例从预定义任务直接进入 Node / Express API 生成与 `curl` 验证 | 小型代码闭环 | [Claude Code Todo 实战](https://www.runoob.com/claude-code/claude-code-todo.html) | 一级（原页面） | verified（2026-07-31） |
| F13 | 用户提供的 Kimi Work 教程以八大能力串联本地文件、浏览器、Agent 集群、Goal、插件、Skill、`Agents.md` 和定时任务 | 8 个能力模块；包含择校、电商复盘、学习 Agent 案例 | `/Users/denny/.codex/attachments/691b89d2-7b13-4464-8a96-1fd0474f1786/pasted-text.txt` | 二级（用户提供正文，原始 URL 未提供） | observed（待外部复核） |
| F14 | 用户提供的 Codex 零基础教程采用“40 分钟视频 + 10 个实战场景 + 配套文档”的完整入门承诺 | 40 分钟 / 10 个场景 | `/Users/denny/.codex/attachments/a67b428b-88de-4cce-9939-3575daadb5ff/pasted-text.txt` | 二级（用户提供正文） | observed（待外部复核） |
| F15 | 用户提供的 Claude Code 教程采用“60 分钟视频 + 配套文档”，覆盖安装、番茄钟、计划、记忆、Skill、MCP、SubAgent、Hook 和插件 | 60 分钟；页面底部可见“4.5 万”等数字，但指标标签未确认 | `/Users/denny/.codex/attachments/d963ffe7-ff47-4ca0-924b-d4731db3b1d4/pasted-text.txt` | 二级（用户提供正文） | observed；阅读指标 unverified |
| F16 | 用户提供的 Codex Vibe Coding 文章用“一个周末解决 4—5 个过去无法独立完成的开发需求”作为作者个人体验证明 | 作者自述，不是实验结果 | `/Users/denny/.codex/attachments/c0aeecd2-dbbf-4a8e-8ac9-9858883b1c19/pasted-text.txt` | 二级（作者自述转录） | observed；不可推广 |
| F17 | 用户提供的 Codex App 入门教程已经把 Goal / Context / Constraints / Done When、项目、`AGENTS.md`、Diff、Skill、自动化、MCP 等组织成完整章节 | 18 个模块；包含 Hello World 与 JWT 登录示例 | `/Users/denny/.codex/attachments/de046d2b-0ab5-4967-9fea-de86ff8072db/pasted-text.txt` | 二级（用户提供正文） | observed（待外部复核） |
| F18 | 用户提供的 Hermes 教程以“赛博导师”为主案例，展示学习计划、记录、进度网站、错题本、定时提醒与 Skill 迭代 | 长周期学习 Agent；原始链接、作者和互动数据未提供 | 用户本轮提供的 Hermes Agent 教程正文 | 三级（来源元数据不完整） | observed（仅作结构分析） |
| F19 | 用户提供的“第一性原理 + 对抗式审查”文章页面显示阅读量 7.7 万、暂无评论 | 2 个方法；7.7 万阅读 | 用户本轮提供的公众号正文 | 二级（页面转录，原始 URL 未提供） | observed；指标待外部复核 |
| F20 | AI-Coding-Guide-Zh README 将仓库定位为从个人上手到团队落地的三线中文实战教程 | Claude Code + OpenClaw + Codex；面向企业、高校和开发团队 | [仓库 README](https://github.com/KimYx0207/AI-Coding-Guide-Zh#readme) | 一级（仓库原始文档） | verified（研究时） |
| F21 | README 自报 39 篇教程、1 张速查卡、80 万+ Markdown、1,500+ 示例、250+ 问答；Codex 线 14 篇 | 项目规模与课程数量 | [仓库 README](https://github.com/KimYx0207/AI-Coding-Guide-Zh#readme) | 一级（仓库原始文档） | verified（作者自报，需注明口径） |
| F22 | README 按新手、开发者、团队负责人/PM、企业培训/高校分配不同学习入口 | 身份分层路线 | [仓库 README](https://github.com/KimYx0207/AI-Coding-Guide-Zh#readme) | 一级（仓库原始文档） | verified（研究时） |
| F23 | Codex 线从 CX-01/CX-02 的 App 入门延伸到 Commands、权限、MCP、Skills、Plugins、Subagents、Automations、Review、Cloud、CLI、安全和对比 | CX-01 到 CX-14 | [Codex 目录](https://github.com/KimYx0207/AI-Coding-Guide-Zh/tree/main/docs/codex) | 一级（仓库原始目录） | verified（研究时） |
| F24 | CX-02 使用“目标—范围—约束—验证—交付”五要素，并把 App 工作流拆成上下文、权限、执行、Review 和人工收口 | Codex App 通用任务控制基线 | [CX-02 桌面工作流](https://github.com/KimYx0207/AI-Coding-Guide-Zh/blob/main/docs/codex/CX-02-Codex-App桌面工作流完整指南.md) | 一级（仓库原始文档） | verified（研究时） |
| F25 | CX-02 建议从只读建模、小范围写入、Review、验证和人工 Git 决策逐步训练团队 | 由低风险到高风险的训练顺序 | [CX-02 桌面工作流](https://github.com/KimYx0207/AI-Coding-Guide-Zh/blob/main/docs/codex/CX-02-Codex-App桌面工作流完整指南.md) | 一级（仓库原始文档） | verified（研究时） |
| F26 | GitHub 页面抓取时显示约 5.2k stars、925 forks | 动态页面快照，非实时承诺 | [GitHub 仓库页](https://github.com/KimYx0207/AI-Coding-Guide-Zh) | 一级（平台页面快照） | observed（时间敏感） |
| F27 | CodexGuide 将 Codex 内容组织为面向初学者、创作者、开发者和团队的在线知识库，包含 guide、start、advanced、recipes、manual 和 community 等层级 | 学习路径 + 真实工作流 + 社区/案例资产 | [CodexGuide](https://github.com/freestylefly/CodexGuide) / [PRODUCT.md](https://github.com/freestylefly/CodexGuide/blob/main/PRODUCT.md) | 一级（仓库原始文档） | verified（2026-08-01） |
| F28 | `gpt-codex` README 将项目定位为写给 Codex 小白的从 0 到 1 完整教程，更新时间标为 2026-04-27，并包含 docs、recipes、reference 等目录 | 小白长文路线 + 入口和实战资料 | [xianyu110/gpt-codex](https://github.com/xianyu110/gpt-codex) | 一级（仓库原始文档） | verified（2026-08-01） |
| F29 | Codex 橙皮书把 ChatGPT、Codex 与真实项目串联，覆盖需求拆解、计划、实现、验证、交付，以及前端、后台、PPT、宣传视频等案例，并提供 Markdown、PDF 和静态阅读资产 | 工作流闭环 + 多案例 + 可下载/可阅读资产 | [codex-orange-book](https://github.com/bozhouDev/codex-orange-book) | 一级（仓库原始文档） | verified（2026-08-01） |
| F30 | `stormzhang/ai-coding-guide` README 自报 92 篇教程，其中 Claude Code 53 篇、Codex 39 篇，并提供在线阅读站；Codex 线包含 AGENTS.md、权限、安全、MCP、Skills、Subagents、Worktrees、自动化和企业治理 | 跨工具系统课程 | [ai-coding-guide](https://github.com/stormzhang/ai-coding-guide) | 一级（仓库原始文档） | verified（2026-08-01；数量为作者自报） |
| F31 | `xianyu110/awesome-codex-tutorial` 把国内入口、完整入门、27 章图文教程、实战案例库、命令与安全资料整合成一个阅读系统 | 聚合站 + 教程归档 + recipes/reference | [awesome-codex-tutorial](https://github.com/xianyu110/awesome-codex-tutorial) | 一级（仓库原始文档） | verified（2026-08-01） |
| F32 | `Vibe_coding_guide` 明确把 AI Coding 从 prompt 实验升级为可审查、可验证、可交付的工程工作流，覆盖 spec、上下文、计划、review、测试、交接、worktree、skills 和 CI | 工程流程方法论 | [Vibe_coding_guide](https://github.com/Lling0000/Vibe_coding_guide) | 一级（仓库原始文档） | verified（2026-08-01） |
| F33 | `superpowers-zh` 将多工具可安装的 skills、hooks、插件和工作流作为主要产物，支持包括 Codex 在内的多种 AI 编程工具 | 可安装能力基础设施，不是单篇教程 | [superpowers-zh](https://github.com/jnMetaCode/superpowers-zh) | 一级（仓库原始文档） | verified（2026-08-01） |
| F34 | 用户提供的知乎专栏 URL 在本轮无法稳定抓取，未确认标题、作者、正文和互动数据 | 仅登记为待补源，不作为已核验竞品事实 | [知乎链接](https://zhuanlan.zhihu.com/p/2033918612927410238) | 三级（待补源） | blocked（2026-08-01） |
| F35 | Codex 实践指南网把 App、IDE Extension、CLI、Cloud、Skills、Subagents、权限、安全和自动化组织成独立中文文档站的导航 | 独立中文 docs 站 | [Codex 实践指南网](https://www.codexcn.net/official/quickstart/) | 一级（原始页面） | verified（2026-08-01） |
| F36 | CC Codex CLI 中文站发布“四种形态、配置系统与生产级实战”长文，并提供基础版与进阶版阅读路径 | 长文教程站 + 分层路径 | [CC Codex CLI 中文站](https://codexcli-china.com/tutorials/codex-wan-zheng-jiao-cheng-si-zhong-xing-tai-pei-zhi-shi-zhan/) | 一级（原始页面） | verified（2026-08-01） |
| F37 | 2026-04-29 的 PainRadar 产品方案 v2.0 规划六阶段闭环、中文社区采集、免费/¥99/¥299，并给出上线 12 个月 500 付费用户的保守预测 | 文档版本 v2.0，更新日期 2026-04-29 | `devc:/data/ams/cohunt/docs/product.md` | 一级（内部原始文档） | verified（2026-08-17） |
| F38 | Cohunt 仓库共 54 个提交；2026-04-30 当天 47 个，从设计文档铺开 crawler/analyzer/storage/discovery/auth/monitor/web | 47/54 提交在首日 | `devc:/data/ams/cohunt` git log | 一级（仓库历史） | verified（2026-08-17） |
| F39 | 2026-05-17 P0 规格写明管道断裂：采集入库不触发分析，分析结果不落库，Discover 页硬编码 localhost；MVP 数据源收到 HackerNews | “The pipeline is broken between services” | `devc:/data/ams/cohunt/docs/superpowers/specs/2026-05-17-p0-pipeline-design.md` | 一级（内部原始文档） | verified（2026-08-17） |
| F40 | 2026-05-22 优化方案承认当前是“抱怨聚合器”，回答不了“值得我去做吗”“适合我吗”，随后仍规划三维信号、机会报告、适合度匹配等加功能项 | “离 product.md 里描述的需求探索器 + 机会判断器还有显著距离” | `devc:/data/ams/cohunt/docs/superpowers/specs/2026-05-22-product-enhancement.md` | 一级（内部原始文档） | verified（2026-08-17） |
| F41 | 2026-05-25 reset 计划决定不新开仓库、保留微服务脚手架，把核心数据换成六层模型，并写明数据契约稳定前不加新功能 | Keep monorepo/service boundaries; reset schema | `devc:/data/ams/cohunt/docs/superpowers/plans/2026-05-25-data-foundation-reset.md` | 一级（内部原始文档） | verified（2026-08-17） |
| F42 | 最后一次提交是 2026-05-26 的 `tmp`；reset 只完成部分 V2，之后停更，未见对外开放或带停止条件的机会简报 | 2026-05-26 10:38 +0800 | `devc:/data/ams/cohunt` git log -1 | 一级（仓库历史） | verified（2026-08-17） |
| F43 | 产品文档把 GummySearch 因 Reddit API 政策于 2025.11 关闭，写成多源采集和本地存储的理由 | “单一API依赖=致命风险” | `devc:/data/ams/cohunt/docs/product.md` §十一 | 一级（内部原始文档）；关闭日期为文档转述 | verified（文档原句，2026-08-17） |
| F44 | 同一份竞品表写着 Validator AI 纯对话验证、300K+ 用户、不做采集；Exploding Topics 看趋势不看痛点、文档记约 $996K ARR | 采集平台并非表内唯一活法 | `devc:/data/ams/cohunt/docs/product.md` §十一 | 一级（内部原始文档）；规模数字为文档转述 | verified（文档原句，2026-08-17） |

一级来源占比：27 / 36；满足事实门禁要求。F13—F19 目前只用于内容结构和竞品覆盖分析，未升级为正文可直接引用的外部市场事实。F20—F33、F35—F36 是仓库或页面自身的内容事实，涉及作者自报规模和动态指标时仍需保留口径。F34 只说明来源核验状态，不得写成知乎文章内容。

## 资料使用边界

- Codex 的界面、命令、权限和行为只引用 OpenAI 官方文档。
- Claude Code / CodeBuddy 会话只用于说明跨工具的协作问题，不冒充 Codex 操作记录。
- Cohunt 只公开适合教学的产品结构和匿名化示例；内部路径、未发布实现细节和敏感数据不进入正文。
- 历史会话频次统一写“约”，并解释其为 digest 主题命中估算。
- 用户提供的公众号正文视为研究样本，不等同于已核验的公开原文；没有原始 URL 的阅读量、作者身份和产品版本信息不得直接写进正文。
- 正文若演示 Codex 操作，需在当前 Codex 环境重新走一遍并保存可展示的输入、文件 diff 与验收结果。

## 本轮仍需在后续阶段决定的事项

以下不是 research 缺口，而是 proposal / 大纲阶段的选择：

- 第 1 篇最终采用“先访谈”还是“先写产品 brief”作为开场动作。
- 教学版机会简报的最小字段数和样本规模。
- 是否展示 Codex App 与 CLI 两种入口，还是只以 App 为主、CLI 做侧栏。
- 对 Cohunt 名称、内部界面和数据样本的公开匿名化程度。
- 需将 proposal 中“市场没有 Goal / Plan / AGENTS.md 教程”的表述统一修正为“市场已有概念介绍，但缺少真实机会型产品的收敛过程”。
- AI-Coding-Guide-Zh 应作为通用工作流基线和参考链接进入后续系列，不作为 Cohunt、Agora 或译宝的主案例。

## V3 研究重启：当执行变便宜，怎样避免更快做错

> 2026-08-02 系列主轴从“把想法定义成任务”升级为“在人与 Agent 的新分工下提高决策质量，再把判断推进成真实交付”。F1—F36 全部保留，但它们主要回答工具供给、任务控制和 Cohunt 范围，尚不足以支撑 V3 论点。第 00 篇负责解释生产方式变化；第 01 篇只负责把这套变化落到第一次产品判断。

### V3 唯一研究问题

当 Agent 能快速完成调研、原型和实现时，一个人怎样系统地找出产品想法中最危险的假设，用证据、反证和低成本可逆实验决定继续、转向或停止，而不是把“定义任务”误写成填写一组模板？

### 必须补齐的证据

1. **Cohunt 的真实判断节点**：从原始 session 和项目记录中找到至少一次“方向看似合理，但因证据或反证而缩小、转向或停止”的原始过程。
2. **Agent 的实际贡献与局限**：分别保存一次支持证据搜索、一次主动反证、一次过度推断或错误归因，避免把 Agent 写成产品裁判。
3. **最低成本实验的选择依据**：说明为什么优先验证这一风险、为什么当前实验比直接开发完整产品更便宜且可逆。
4. **停止条件**：在开始实验前写清什么结果会导致继续、转向或停止，避免事后为已有方向找解释。
5. **结果到任务的转换**：只有在关键风险降低后，才把结论写成第 02 篇可执行、可验收的产品任务契约。

### 最强反方与边界

- 对低成本、可逆、目标明确的小任务，直接做一个粗原型本身就可能是最便宜的验证；V3 不能把“先研究”写成固定仪式。
- 调研材料多不等于判断质量高。Agent 可以更快搜集材料，也可能放大选择性证据、伪相关和总结偏差。
- 没有真实用户行为、付费或交付证据时，只能说降低了部分不确定性，不能说需求成立或商业机会已被发现。

### V3 责任地图

- **决策权**：人选择用户和场景、判断证据、定义停止条件，并决定继续、转向或停止。
- **Agent 责任**：澄清主张、搜集并整理来源、主动寻找反证、比较实验成本、暴露未知项。
- **协作接口**：产品假设卡、证据台账、反证清单、风险排序、实验计划和决策记录。
- **验证者**：人核对来源与推理边界，真实用户或行为数据验证产品假设；模型自评不算验证。
- **反馈回写**：实验结果先更新证据台账和产品简报，再决定是否生成下一篇的实现契约。

### 新事实编号规则

- 已有 F1—F36 不改号、不覆盖；
- V3 新增外部或内部事实从 **F37** 开始；
- 旧仓失败链以项目文档和 git 为准，不补写无会话支撑的“当时我们发现”；
- 第 00 篇已经使用的组织生产率研究不在此重复扩写，除非它直接支持第 01 篇的产品判断动作。

### 2026-08-17 旧仓失败链（一手判断—纠正—结果）

> 来源：`devc:/data/ams/cohunt`。这是遗产案例，不是教学版继续开发的对象。

**原始判断（看起来合理）**

2026-04-29，`docs/product.md` v2.0 把产品写成完整的需求雷达：六阶段（自我评估、发现、验证、判断、监控、扩展），跨中文社区采集，从“不知道做什么”走到“确定做这个”，并规划免费 / ¥99 / ¥299 和上线 12 个月 500 付费用户。[F6][F37]

第二天 2026-04-30，仓库从设计文档直接铺开 crawler / analyzer / storage / discovery / auth / monitor / web，当天 47 个提交，约占全部 54 个提交的大半。[F38]

**第一次纠正（管错层：修管道）**

2026-05-17，P0 规格自己写明：采集能入库，但不触发分析；分析函数在，结果不落库；Discover 页硬编码 `localhost:18080`。纠正动作是把数据源收到 HackerNews，补端到端管道，微服务边界保持不动。[F39]

**第二次纠正（管错层：加功能）**

2026-05-22，优化方案承认现状是“抱怨聚合器”，回答不了“值得我去做吗”“适合我吗”，离产品文档里的机会判断器还很远。纠正动作不是停止或缩小赌注，而是继续列 P0/P1 功能：三维信号、机会报告、适合度匹配、对话探索。[F40]

**第三次纠正（管错层：换数据模型）**

2026-05-25，数据基建规格和 reset 计划认定：Source / Demand 把事实、信号、指标和判断混在一张表里，结论不可追溯。决定不新开仓库、不并行两套模型，保留微服务脚手架，把核心换成 `Source → Signal → Entity → Demand → Metric → Report`，并写明“数据契约稳定前不加新功能”。[F8][F41]

**结果**

2026-05-26 最后一次提交是 `tmp`。reset 只完成部分 V2 migration 和部分读写切换，新旧路径并存。此后停更，没有对外开放，也没有一份带反证和停止条件的机会简报。[F42]

这条链证明的不是“机会发现不该做”，而是：**方向合理时，执行会先把完整系统做出来；三次纠正都发生在管道、功能和数据层，没有一次回到“该不该做、用什么最低成本实验验证”。**

**支持证据（当时为什么觉得值得做）**

- 产品文档记录 GummySearch 因 Reddit API 政策于 2025.11 关闭，据此主张多源、本地存储、采集层可替换。[F43]
- 文档主张中文社区痛点扫描是空白，英文竞品多只做 Reddit。[F37]

**反证（当时已经写在自己的材料里，但没有拿来停手）**

- 同一份竞品表写着 Validator AI 以纯对话验证做到 300K+ 用户、不做采集；Exploding Topics 看趋势不看痛点做到约 $996K ARR。这并不证明采集平台是必要路径。[F44]
- 2026-05-22 自己的诊断已经说明：系统能聚抱怨，不能做机会判断。这是产品层反证，当时被翻译成“继续加功能”。[F40]

**对教学版的含义**

旧仓证明“完整先于正确”的代价。教学版另起。01 要验证的最大假设不是“微服务能不能跑”，而是：**给一个产品想法和一组固定真实来源，人是否能得到一份可检查的机会判断（事实 / 推断 / 未知 / 反证），并据此决定继续、转向或停止。** 验证它，比重建爬虫、向量库和六阶段便宜，也可逆。

### 进入新 proposal 前的研究门禁

- [x] 至少一段 Cohunt 原始判断—纠正—结果证据（旧仓文档链 F37—F42；2026-08-17）
- [x] 至少一个支持证据与一个反证来自可追溯来源（F43 / F44 + F40）
- [x] 最便宜实验与直接开发的成本、可逆性比较（2026-08-17 用户确认）
- [x] 继续 / 转向 / 停止条件（2026-08-17 用户确认）
- [x] 第 01 篇与第 00、02 篇的边界经用户确认（2026-08-17）

门禁已关。V3 proposal 见同目录 `proposal.md`。
