WorkRally 思考
两个核心问题（现状）：

核心流程及产品特点：
小说/剧本 -> 剧集 -> 场次/镜头 -> 角色/道具/场景资产 -> 分镜/关键帧 -> 图生视频 -> 配音/后期 -> 审核/返修 -> 成片交付
作为视频创作类产品，天然存在的特点：多阶段、批量化、强状态、强资产依赖；另一方面面向工作室，存在 TOB的场景中定制化功能？；
痛点（待补充数据，最好有一些复用功能的数据，一个合格视频的成本构成数据）：
1. 能力分散或者碎片化，工作室用起来需要一定成本？
剧本拆解、资产识别、关键帧生成、图生视频等等都存在，但用户需要手动串流程或者完全依赖agent 实时编排；
2. 通过的功能/工作流无法复用，只能重新给agent描述
一次成功的生产经验很难沉淀成可复用 SOP。不同项目、不同用户会重复摸索。且漂移
3.批量生产或者极其复杂任务 单上下文下 Agent 的完成效果？正常理解应该不可靠
例如：把第2集所有苏辰角色不一致的镜头找出来，沿用苏辰通过版资产，每个镜头重跑4张关键帧，预算不超过100次生成，完成后提交审核列表。
4.一条合格视频的生成成本过高？

如何解决？先确定目标和思路：
1.+工具越多 -> 可组合能力越强
2.+skill越多
3.+Workflow 越多 -> SOP 越丰富
4.+运行越多 -> 质量评估越准
5.成本当前多少 -> 多少？视频粒度/项目粒度作为指标？
成本=各个环节固有成本+返工成本（一致性返工，难镜头返工）
环节包括哪些：规划/生图/渲染/音频/剪辑/质检，大头是谁？

思路：其实上面的问题本质都可以推演到一个问题 agentic workflow如何做，因为核心都是动态编排+固化，从而可组合，可复用，降成本。
大概逻辑是：用户描述目标 -> Agent 生成 workflow 草案 -> 系统展示 DAG / Varimap 图 -> 用户确认范围、成本、风险 -> 后台执行 -> 失败可重试，阶段可暂停 -> 完成后提交审核包 -> 可保存为轻应用 / workflow。

业界情况，comfyui 的app mode. 再调研一下看看TODO。

那如何做？（实现细节再想）

能力治理
1.能力治理，要做好编排必须有足够好的能力列表，描述，最好是统一的schema 契约等；核心是有什么，怎么有
这里的能力治理可能需要按层建设（应该是codesign，认知跟各方一致）
分层，粒度（解耦），契约化（标准化）
1.Tool（可执行的原子动作） 如 list_shots、generate_keyframes、submit_review、rollback_version。
2.Skill（领域专业方法） 如剧本拆解、角色一致性返修、镜头提示词生成、视频质检。边界可以描述流程，但不负责长期执行。
3.Workflow（多步骤编排，需承载状态）执行和状态
承载多阶段执行、进度、失败重试、暂停恢复、人工确认、审计。
4.轻应用（入口），应该是workflow沉淀之后的标准化产物，这里有一个核心问题是要用户选，还是推荐式的？
5.agent（用户自然语言交互决策调度者） 
理解用户目标，选择 Skill / Tool，生成 Workflow Plan。
这里需要着重注意的是 Skill 和 Workflow 要边界清晰，不会造成后面的维护混乱（但也不要教条不可更改，跟业界以前发展迭代）
workflow: 跨多次模型调用+持久化状态+支持暂停/重试/人工确认
skill 不应该有状态维护，要么一次性干完，要么靠模型恢复现场

我理解能力这里主要解决的几个问题：
1.怎么管理/注册，三种方案
方案 A：三套独立的注册/发现（Tool 一套、Skill 一套、Workflow 一套）
●优点：各自演进快，互不干扰，实现心智简单
●缺点：Agent 编排时要查三个地方。而真实编排是混合的——一个 plan 里既有 Tool（list_shots）又有 Skill（一致性返修）又有 Workflow（批量重跑）。三套独立发现，没法在一个语义空间里统一检索和组合，需要在Agent 里再做一次推理才能靠谱？。"选能力"的复杂度转嫁给了 Agent。
方案 B：统一成一套东西，不废话，不可行 xxx
方案 C：统一注册和发现，但是通过类型标记
●所有 Tool/Skill/Workflow 注册到同一个 Capability Registry，对 Agent 暴露统一的发现接口（一次语义检索就能召回三类）
●但每个能力带 type 字段（tool/skill/workflow），保留类型差异
	✅ 选方案 C，但这里问题在于统一一个语义空间一次检索真的有必要吗，
 ps：可以先不纠结这个问题，初始阶段（量不大的情况）可以全量（by 类型）丢给模型，后续视情况迭代？
2.怎么给模型最好的schema，能看懂，这里name,description及其它字段的规范
3.怎么筛选最合适的workflow，或者实时编排最合适的workflow，或者直接走skill，或者单次工具调用。
1.粗筛，按照上面的选型 C，在统一的空间语义召回workflow，skill，tool
2.按层级逐层分桶排序
3.规则+小模型/直接用 LLM 优选可复用的workflow
4.使用skill + tool 实时推理生成规划 workflow DAG



1.context 工程（TODO，细化确认）
我理解视频创作过程中的context应该是极其复杂的，怎么在合适的时机给到合适的信息。
User Context
用户身份、角色、权限、团队、可用额度。
Page Context
当前项目、剧集、选中镜头、当前页面模块。
Domain Context
镜头描述、资产关系、历史生成、审核状态、版本信息。
Creative Context
导演要求、风格设定、角色设定、项目提示词模板。
Runtime Context
预算、任务状态、失败原因、模型可用性、队列压力。
Model Context
不同镜头类型推荐不同模型。

1.时机，什么时候，什么场景，有哪些context，哪些是摘要/ID，agentic全文
2.context 的结构，尤其是 Domain Context，这里有没有必要上图谱/graph rag或者类似的技术，获取全塞进上下文可行吗？
3.安全问题，权限隔离（团队/额度/资产可见性）？
2.如何编排
agentic workflow 的核心，task+goal驱动，即要考虑任务的完成率，还要考虑成本约束？
难点：
方案：
1.动态脚本型 Workflow，Claude Code Dynamic Workflows。核心思想：
LLM 写一段 JS workflow
runtime 后台执行
脚本调度大量 subagents
中间结果留在脚本变量里
最终只把总结交给用户
2.Graph / DAG / Stateful Agent Runtime。
代表：LangGraph、Google ADK Graph Workflows、AutoGen Core、CrewAI Flows、LlamaIndex Workflows。
多步骤 Agent 怎么可靠运行
状态怎么持久化
人怎么介入
失败怎么恢复
分支/循环/并行怎么表达
3.VeriMAP 同类：Verification-aware Workflow
计划->执行->verify->replan/retry/不认 re-execute，
VeriMAP：Planner 生成 DAG，同时生成结构化 I/O 和 verification functions，解决多 agent handoff 错误、格式错、下游不可消费的问题。https://arxiv.org/abs/2510.17109 
VMAO：Plan-Execute-Verify-Replan，把复杂问题拆成 DAG，并用 verifier 驱动自适应重规划。https://arxiv.org/abs/2603.11445 
Meta-Agent：从自然语言任务自动构建 agent graph，带 input/output contracts、verification criteria、错误归因和局部恢复。https://arxiv.org/abs/2605.25233 

可靠性：防止编排死循环，1000次生成这种问题的产生，本质是harness

飞轮(数据工程)
Workflow 设计/优化/演化
代表：FlowForge、GraphFlow、MANGO。它们关注的不是单次执行，而是 workflow 怎么设计得更好、怎么复用成功经验。
●FlowForge：用可视化帮助设计 multi-agent workflow，分 task planning、agent assignment、agent optimization 三层。https://arxiv.org/abs/2507.15559 
●GraphFlow：把 workflow 表示成统一图 wGraph，再根据任务语义动态实例化 workflow，并优化 agent serving 的 KV cache。https://arxiv.org/abs/2605.22566 
●MANGO：从历史成功 workflow 中构造 flow network，用强化学习和 textual gradients 优化协作路径和 agent 行为。https://arxiv.org/abs/2605.12943 

Workflow Template Ranking
根据成功率、通过率、成本、耗时排序。
Skill Auto-Refinement
从人工修改和审核意见中优化 Skill 提示词/策略。
Model Routing Optimization
不同镜头类型推荐不同模型。
Failure Pattern Library
沉淀失败原因和修复策略。
SOP Versioning
模板版本化，支持 A/B 测试和回滚。
User/Team Preference Memory
记录团队风格偏好、审核标准、导演要求。



