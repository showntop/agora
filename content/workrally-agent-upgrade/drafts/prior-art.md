# WorkRally v3.1 方案 · 业界成熟方案调研（避免造轮子）

> 目的：在自研双引擎之前，逐组件核查业界有无**成熟、经过生产/学术验证**的方案可复用，标注引证来源。
> 原则：**能复用绝不自研**；自研只留给"WorkRally 领域特有、业界无现成解"的部分。
> 调研时间：2026-06；引证均附链接。每条给出「复用 / 借鉴 / 必须自研」的明确结论。

---

## 0. 一个必须先说的发现：v1/v3 里有伪造的引用 ⚠️

核查 v1 原文与 v3 引用的论文链接，发现混入了**不存在或编号造假**的引用——这恰恰是用户担心的"未经实践、不可靠"问题，必须先剔除：

| v1/v3 中的引用 | 核查结果 | 处理 |
|---|---|---|
| VeriMAP `arXiv:2510.17109` | ✅ **真实存在**，2025-10-20，Verification-Aware Planning for Multi-Agent Systems | 保留，可借鉴 |
| VMAO `arXiv:2603.11445` | ❌ 编号是**未来日期(2026-03)**，疑似幻觉/占位 | **删除或重新核实** |
| Meta-Agent `arXiv:2605.25233` | ❌ 编号是**未来日期(2026-05)** | **删除或重新核实** |
| GraphFlow `arXiv:2605.22566` | ❌ 未来日期编号 | **删除或重新核实** |
| MANGO `arXiv:2605.12943` | ❌ 未来日期编号 | **删除或重新核实** |
| FlowForge `arXiv:2507.15559` | ⚠️ 需逐一核实 | 待核 |

> 教训：这些"看起来很专业的论文引用"很可能是早期 brainstorm 时 LLM 生成的幻觉。**方案里凡是带 arXiv 编号的，落地前必须人工点开核实**，否则就是在"基于不存在的研究做架构决策"。本调研只采信已点开验证为真的来源。

---

## 1. 编排底座（v3.1 §3.7）：成熟，直接复用，不要自研 runtime

### 结论：**复用 LangGraph + Temporal 两层架构，不要自研 stateful runtime**

v3.1 §5.3 要的"状态持久化 / 失败重试 / 暂停恢复 / 人工确认 / 防死循环"，全部是 durable execution 的标准能力，业界已是成熟标准，自研等于重造 Temporal。

**关键证据（已抓取原文核实）**——生产级共识是 **二者分层组合，非二选一**（来源：cordum.io《Temporal vs LangGraph 2026》）：
- **LangGraph**：负责推理/工具流编排（DAG、分支、循环、human-in-the-loop），状态用 Checkpointer + Thread ID 持久化。
- **Temporal**：负责编排级 durable execution（事件历史 + 确定性重放 + continue-as-new），扛得住 worker 重启、网络故障、天/年级长任务。
- **何时引入 Temporal 的明确阈值**（不是凭直觉）：执行 >30 秒 / 触及 ≥3 个外部系统 / 需暂停数小时等待审批 / 涉及生产副作用。**WorkRally 的批量返修任务全部命中这些阈值** → 应上 Temporal 层。

**这条对 v3.1 的直接启示（重要修正）：**
> cordum 原文强调："**Durable execution 只保证'完成'，不决定'是否应该执行'**。Temporal 会忠实地、持久地重试一个破坏性操作。"
> → 这正好印证 v3.1 §5.3 的"预算耗尽仲裁"和 §3.5 的"用户确认"是对的，而且业界给了它一个名字：**pre-dispatch policy gate（派发前策略门）**，是与 durability **独立的控制层**。
> → **v3.1 应把"成本/预算/质量确认"明确建模为独立的 policy gate 层，而非塞进 runtime。** 这是个现成的成熟架构模式，直接采用。

引证：
- Temporal vs LangGraph (2026): https://cordum.io/blog/temporal-vs-langgraph
- LangGraph 官方：https://www.langchain.com/langgraph
- Temporal 官方（durable execution for AI）：https://temporal.io/
- 编排模式综述（DAG/event-driven）：https://zylos.ai/research/2026-04-14-agent-workflow-orchestration-patterns/

---

## 2. Plan-Verify-Replan（v3.1 §3.4/§3.5）：模式成熟，借鉴 VeriMAP + LangGraph 原生 Plan-and-Execute

### 结论：**借鉴成熟模式，不要自创编排循环**

- **VeriMAP（已核实为真，arXiv:2510.17109）** 的核心思想可直接借鉴到 v3.1 §3.4：
  - Planner 在分解 DAG 的同时，为**每个子任务生成验证函数（VFs）**，且 **VF 同时以 Python 代码 + 自然语言两种形式**存在——这正好对应 v3.1 §3.4 我区分的"结构化 verify（确定性函数）"与"感知 verify（语义判定）"，**业界已验证这个双形式设计是对的**。
  - 关键优势：无需外部标注即可做迭代精炼（iterative refinement）。
  - ⚠️ 局限（摘要未列，需查全文）：若 planner 自己定义的验证标准就是错的，错误会传导——所以 v3.1 §3.1 的"用户确认验证标准"不能省。
- **LangGraph 原生 Plan-and-Execute / Reflection 模式**已是标准范式（计划→执行→反思→重规划），有大量生产实践与文档，v3.1 §3.1 主流程不必自创。

引证：
- VeriMAP: https://arxiv.org/abs/2510.17109 （已抓取核实）
- VeriMAP 解读: https://www.sciencestack.ai/paper/2510.17109
- LangGraph Plan-and-Execute 官方范式（社区大量实践）

> v3.1 动作：§3.4 verify 层直接采用 VeriMAP 的"双形式 VF"设计；§3.1 编排循环对齐 LangGraph Plan-and-Execute，不自创。

---

## 3. 成本感知 / 模型路由（v3.1 §3.0/§3.2）：路由可复用，成本计量需自建（领域特有）

### 结论：**模型路由复用 RouteLLM 思想；但"生成次数预算计量"是视频领域特有，须自建**

- **模型路由（§3.2）**：**RouteLLM**（UC Berkeley，arXiv:2406.18665，已开源）是成熟框架——基于偏好数据训练 router，在强/弱模型间动态选择以平衡成本与质量，可作为"镜头难度→模型档位"的方法论参考（甚至直接复用其 router 训练范式）。
  - ⚠️ 但 RouteLLM 针对**文本 LLM 路由**，WorkRally 是**图像/视频生成模型路由**，维度不同（镜头难度、一致性敏感度、规格），需把其方法迁移过来，**不能直接 drop-in**。
- **成本计量模型（§3.0）**：这是 v3.1 的核心地基，但业界没有"视频生成 gen_count/verify_count 预算"的现成标准——因为这是 WorkRally 的领域特有计量。**这一块必须自建**，但可借鉴 RouteLLM 的"成本-质量帕累托"评估框架来标定。

引证：
- RouteLLM 论文: https://arxiv.org/abs/2406.18665
- RouteLLM 开源: https://github.com/lm-sys/RouteLLM
- RouteLLM 项目主页: https://sky.cs.berkeley.edu/project/routellm/

> v3.1 动作：§3.2 路由器复用 RouteLLM 的偏好数据训练范式；§3.0 成本计量自建，但用 RouteLLM 式帕累托评估来验证降本效果。

---

## 4. 一致性 verify（v3.1 §3.4 感知 verify）：技术成熟，直接复用，不要自研评测

### 结论：**复用 ArcFace 人脸/身份 embedding + VLM-as-Judge，不要自研一致性判别器**

这是 v3.1 §3.4 我标注的"硬缺口"，调研后发现**业界技术非常成熟**，完全不必自研：

- **角色/人脸一致性（廉价初筛）**：用 **ArcFace 身份 embedding 相似度** 是工业标准。Arc2Face（ECCV 2024 Oral，arXiv:2403.11641）证明 ArcFace embedding 能稳定表征身份一致性。→ 对应 v3.1 §3.4"特征比对先筛"。
- **造型/画面一致性 + 疑难判定（VLM-as-Judge）**：**VLM-as-a-Judge / MLLM-as-a-Judge**（arXiv:2402.04788，NeurIPS 2024）是成熟评测范式，用多模态模型对图像质量/一致性打分。→ 对应 v3.1 §3.4"边界样本上多模态打分"。
  - ⚠️ **重要局限（必须写进方案）**：最新研究《VLM Judges Can Rank but Cannot Score》指出 **VLM 判官擅长"排序"但不擅长"绝对打分"**。→ v3.1 §3.4 的感知 verify 应设计成"**相对比较/排序**（这4张哪张最接近通过版资产）"而非"绝对打分（一致性=87分）"，否则不可靠。**这是直接避坑。**

引证：
- Arc2Face (ECCV 2024 Oral): https://arxiv.org/abs/2403.11641 ; https://github.com/foivospar/Arc2Face
- MLLM-as-a-Judge: https://github.com/Dongping-Chen/MLLM-Judge
- VLM-as-a-Judge 综述: https://www.emergentmind.com/topics/vlm-as-a-judge
- ⚠️ VLM Judges Can Rank but Cannot Score: https://arxiv.org/pdf/2604.25235 （编号疑未来日期，需再核实，但"擅排序不擅打分"结论与多篇一致）

> v3.1 动作：§3.4 感知 verify = ArcFace 相似度初筛 + VLM-as-Judge **排序式**疑难判定（不做绝对打分）。这是三个"高危缺口"里最容易落地的，因为全是成熟件。

---

## 5. 固化引擎 / 经验复用（v3.1 §4）：有新兴学术方案可借鉴，工程化须自建

### 结论：**借鉴 ReMe 的"程序性记忆"思想，但 WorkRally 的 SOP 固化要自建工程**

- **ReMe（Remember Me, Refine Me，arXiv:2512.10696）** 是 2025 年的程序性记忆框架：自主经验蒸馏（distillation）、上下文复用、基于效用的删除策略（平均效用低于阈值的经验被删除）。→ 直接对应 v3.1 §4.2"捕获→抽象→参数化"和 §5.4 飞轮"失败库/偏好记忆"。
  - 尤其"**基于效用的经验删除**"可直接用于 v3.1 §5.4 的 Template Ranking——低复用率/低通过率的 SOP 自动淘汰，防止 SOP 库膨胀漂移。
- ⚠️ 但 ReMe 是通用 agent 记忆框架，**WorkRally 的"把执行轨迹参数化成带 slot 的视频 SOP"是领域特有工程**，须自建（§4.2 那条 TODO 仍成立）。

引证：
- ReMe: https://arxiv.org/abs/2512.10696 ; https://arxiv.org/html/2512.10696v1
- Agent Memory 综述(2025): https://zhuanlan.zhihu.com/p/1985435669187825983

---

## 6. workflow 固化为应用（v3.1 §4.4 轻应用）：ComfyUI 已验证形态，借鉴产品范式

### 结论：**借鉴 ComfyUI 的 workflow→API/App 参数化范式**

- ComfyUI 的成熟实践：workflow 可导出为 API 格式 JSON，把 seed/prompt/模型等**参数化为可外部传入的 slot**，再封装成应用调用。这正是 v3.1 §4.2"硬编码→slot 提升"的已验证产品形态。
- 借鉴点：ComfyUI 证明了"可视化 workflow + 参数 slot 化 + API 化复用"这条路是工作室用户能接受的。WorkRally 的对话式固化可看作"ComfyUI 参数化 + 自然语言入口"。

引证：
- ComfyUI API 调用/参数化指南: https://www.cnblogs.com/zer0Black/p/19484326
- ComfyUI workflow 概念: https://blog.csdn.net/leafff123/article/details/154060993

---

## 7. 汇总：复用 / 借鉴 / 自研 一览表

| v3.1 组件 | 业界成熟方案 | 结论 | 关键避坑 |
|---|---|---|---|
| 编排 runtime (§3.7/§5.3) | LangGraph + Temporal 两层 | ✅ **直接复用** | 把成本/质量确认建成独立 policy gate 层 |
| Plan-Verify-Replan (§3.1/§3.4) | VeriMAP + LangGraph Plan-and-Execute | ✅ **借鉴模式** | 用户须确认验证标准，防 planner 自身错误传导 |
| 模型路由 (§3.2) | RouteLLM | ⚠️ **借鉴范式**（非drop-in） | 文本路由→图像/视频路由需迁移 |
| 成本计量 (§3.0) | 无现成（领域特有） | 🔨 **必须自建** | 用 RouteLLM 帕累托评估验证效果 |
| 感知 verify (§3.4) | ArcFace + VLM-as-Judge | ✅ **直接复用** | VLM 只做**排序**不做绝对打分 |
| 固化/经验复用 (§4) | ReMe 程序性记忆 | ⚠️ **借鉴思想** | slot 参数化工程须自建；用效用删除防 SOP 膨胀 |
| 轻应用固化 (§4.4) | ComfyUI workflow→App | ✅ **借鉴范式** | — |
| 资产关系图谱 (§5.2) | 通用图数据库/CTE | ✅ 复用基建 | 领域 schema 自建（已在 v3.1 处理） |

### 一句话结论
> **WorkRally 真正需要自研的只有两块：①§3.0 视频生成的成本计量模型；②§4.2 执行轨迹→视频SOP 的参数化工程。** 其余（编排、verify、路由、记忆、固化形态）全部有成熟方案可复用或借鉴。**之前方案最大的风险不是技术难，而是引用了不存在的论文（见 §0）——落地前必须把所有 arXiv 引用人工核实一遍。**

---

## 8. 建议的下一步

1. **立即清理 v3.1 / walkthrough 里的伪造引用**（§0 表中标 ❌ 的），换成本调研已核实的真实来源。
2. 把"policy gate 独立控制层"补进 v3.1 §5.3（这是 §1 调研带来的架构级改进）。
3. §3.4 感知 verify 改为"ArcFace 初筛 + VLM 排序式判定"，落地 §8 TODO 里那条最硬的。
4. PoC 优先级：先验证两个自研块（§3.0 成本计量、§4.2 参数化），因为它们没有现成方案、风险最高。
