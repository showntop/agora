---
slug: agent-cli-methodology
title: "Claude Code / Codex 使用方法论系列 — 双轨研究（3 机 × 56 份 session 深读 + 外部竞品盘点）"
column: 实战复盘
status: research
track: dual
created: 2026-07-31
related_idea: content/agent-cli-methodology/idea.md
related_spec: content/agent-cli-methodology/extraction-spec.md
data_source: ~/Work/session-lab/out/digests/{mbp,linux-1,mac2}/{claude-code,codex}/*.md
sample: 56 份深读 digest（mbp 21 / linux-1 20 / mac2 15）
---

# 双轨研究：3 机 × 56 份 session 深读聚类 + 外部竞品盘点

> 本文件是 `agent-cli-methodology` 系列 research 阶段的**双轨**产出：内部轨为 `session-lab` 56 份大会话深读聚类（extraction-spec §6 聚合层），外部轨为 2026-07-31 完成的 Claude Code / Codex 教程竞品盘点。
> 数据口径：内部轨 56 份均为 `text_bytes ≥ 20KB` 的大会话全量深读（不抽样），覆盖 2026-06 至 2026-07；外部轨以可公开访问的代表性教程/官方文档为样本，互动数据只记录页面可见值。
> 下文频次为 digest 级别的估算（一份 digest 可能命中多个主题），用于排序而非精确统计。

---

## 一、摩擦点主题聚类（频次 × 严重度排序）

按"出现 session 数 × 返工代价"综合排序，前 12 个主题：

### T1. AI 看不见 GUI / 真机渲染 → 盲改循环  ★最高频
- **频次**：~23 份（mac2 biebeiaitidai 系列 ~10 / linux-1 6 / mbp 7）
- **典型现象**：AI 看不到真实渲染结果，硬猜视觉 bug。mac2「黑底图标」被用户当场拆穿（AI 凭诊断日志说"图标 60.7px 正确"，截图却"完全不正常"）；linux-1 终端 TUI（Bubble Tea）/ Cocos 编辑器 / 微信前端三种 UI 形态都出现 ~15 轮盲改；mbp NSWorkspace 缓存只出 1 条日志、传送带卡牌 0.1s 消失、tray 图标不显示、光晕被身体遮住、点击整屏误识别。
- **主导归因**：工具限制（AI 无 GUI 感知）+ 模型能力（单方调参猜效果）
- **严重度**：高 — 反复返工，最长一例盲改 15 轮
- **用户纠正范式**：截图即真理 + 真机验收门；人机分工（AI 加日志脚手架 → 用户真机跑 → 贴日志 → AI 定根因）

### T2. AI 味 / 审美打磨多轮，形容词指令无效  ★~20 份
- **频次**：mbp 9（agora×4 / feiga / yibao）/ mac2 ~8（biebeiaitidai 视觉返工）/ linux-1 ~3
- **典型现象**："满满的 AI 味""太丑了""不平不表意"反复改 10+ 轮；同一段开头改 10+ 轮（太戛然而止→没质感→排比→切入太快→举例弱智→突兀→AI味→很假）。形容词指令无效，**给句式模板 / 改写句 / 目标截图**才命中。
- **主导归因**：用户输入不清（审美无法用形容词传达）+ 模型能力
- **严重度**：中高
- **关键洞察**：用户从"给形容词"进化到"给句式模板"是本数据集最清晰的一条学习曲线

### T3. 平台限额 429 / 月度上限硬截断  ~16 份
- **频次**：mbp 13（全线）/ linux-1 2 / mac2 ~1
- **典型现象**：长会话或高频 subagent 撞 5h/周/月限额，硬截断任务。最重一例直接终止 yibao 25h 会话；高频短轮次的文风打磨是"额度黑洞"。
- **主导归因**：工具限制
- **严重度**：高 — 任务硬中断
- **反制**：跨会话交接单 / 仓库即上下文，断点续跑

### T4. AI 凭推断下结论 / 编造事实  ~14 份
- **频次**：mbp 8（yibao×4 / agora×2）/ linux-1 ~3 / mac2 ~3
- **典型现象**：未复现就给根因、编"看起来合理"的跑分描述、脑补产品功能。被用户"你瞎说的吧""你搞错了"当场证伪。
- **主导归因**：模型能力
- **严重度**：高 — 误导决策
- **反制**：事实门禁（agora research.md 14 项 [F] 锚点逐条核验）；systematic-debugging 先证据后修复

### T5. 过度工程 / 过度抽象被用户砍  ~14 份
- **频次**：linux-1 8（OpenVideo 系列）/ mbp 4（流程过重）/ mac2 ~2（概念重做 vs 提质）
- **典型现象**：AI 默认加间接层（factory / interface / 兼容壳 / 第二套 agent / 重流程），用户用"不需要兼容""狗屁""整个都错了"打回。yibao 把 SDD implementer+reviewer 双 agent 用在机械同步改动上，用户直接接管"你搞的太慢了"。
- **主导归因**：模型能力
- **严重度**：中

### T6. 端到端成品验证缺失 / 自测通过 ≠ 真机正确  ~15 份
- **频次**：mbp 7（yibao 签名特征）/ mac2 ~3（OpenMontage 每步绿但成品缺 Remotion card）/ linux-1 5（远程真机未验）
- **典型现象**：各阶段绿 ≠ 端到端对。feiga 90 测试全绿后仍发现传送带 bug；编译绿 / 测试绿只是第一道门。
- **主导归因**：流程缺失 + 工具限制
- **严重度**：高
- **反制**：真机验收门；校验器 + 反例测试防"永远绿灯"

### T7. 运行时 / 平台硬边界未先确认就动手  ~11 份
- **频次**：mac2 ~6（feica 微信不支持 DOM → 全黑屏推倒重来；biebeiaitidai 微信 4MB 主包超限；Cocos 运行时绑定白屏）/ linux-1 2（选型默认不读代码）/ mbp 3（依赖 / 包名 / 版本地狱）
- **典型现象**：没先钉死目标运行时 / 平台边界就写代码 → 推倒重来。
- **主导归因**：工具限制 + 流程缺失
- **严重度**：高 — 推倒重来
- **反制**：动手前先确认运行时边界（feica 教训：先钉"微信小游戏不支持 DOM"再选栈）

### T8. 长会话漂移 / 越界 / 风格不收敛  ~9 份
- **频次**：mac2 浓度最高（agora 9552min、biebeiaitidai 8943min、feiga multi-day 风格 flip-flop）/ mbp agora 20400min / linux-1 6 月长会话
- **典型现象**：超长会话里 AI 跑偏、越界替用户做决定（agora「跑内容而非搭链路」被怒斥）、风格来回横跳、议题堆积成大杂烩。
- **主导归因**：流程缺失 + 模型能力
- **严重度**：中
- **反制**：P0–P7 路线图 / 系统审计人为制造"收口时刻"；视觉 north-star 防风格漂移

### T9. AI 默认套通用范式不先问场景  ~8 份
- **频次**：linux-1 4（默认"即时交互导师"/ 给单推荐 / 漏斗优化 / 不验证问题真实性）/ mbp ~2（默认写方法论）/ mac2 ~2（套路蒙混硬约束）
- **典型现象**：AI 默认套通用范式，用户一句话纠正方向（"地铁被动收听""你不能控制用户""你偏离目标了吗"）。
- **主导归因**：模型能力
- **严重度**：中

### T10. 业务语义 / 领域知识 AI 不懂  ~7 份
- **频次**：linux-1 workrally（把正确的单位换算 `/10*100` 当 bug 删）/ mbp feiga（"甩锅"语义连改 3 版）/ mac2 feiga（"模拟真实项目管理"硬约束三度被套门控/冷却）
- **典型现象**：AI 查出技术根因但不懂业务语义 / 产品定位，甚至删掉正确代码。
- **主导归因**：模型能力
- **严重度**：中高 — 删正确代码
- **反制**：涉及单位口径 / 业务语义必须问人；数据语义写入项目记忆

### T11. 部署侧 / 常驻进程 AI 看不见  ~6 份
- **频次**：linux-1 2（nginx / HTTPS / MP 提审）/ mac2 ~3（launchd TCC/PATH、watcher 热重载失效）/ mbp ~1
- **主导归因**：工具限制
- **严重度**：中

### T12. 兼容层残留 / 不彻底清除  ~4 份
- **频次**：linux-1 3（OpenVideo 留兼容别名"以防万一"）/ 其他 ~1
- **典型现象**：AI 留兼容层，用户多次中断逼零残留；"没上线不需要兼容"→ 直接理想态更便宜。
- **主导归因**：模型能力
- **严重度**：低中

---

## 二、顺畅点主题聚类（"AI 一次做对"的促成条件）

### S1. 先测量再优化 / sim 驱动验证设计  ★跨三机最高频顺畅范式
- feiga 写 sim.ts 跑千局标定胜率梯度；yibao 建 eval harness 量化点击精度；agora 跑 dry-run 验证 prompt；mac2 biebeiaitidai 诊断日志取证。
- **促成条件**：用户"让 AI 写模拟器"的提问范式 + AI 自驱质量把关

### S2. systematic-debugging 先证据后修复  ~12 份
- linux-1 OpenLearn 06-18 为范本（用户贴日志/截图，AI 四阶段追根因，不猜）；mbp 5 次；mac2 诊断日志取证。

### S3. TDD 全程贯彻 + 回归门  ~20 份
- mbp 14 / linux-1 3 / mac2 3。每任务 RED→GREEN→全量回归；测试即回归门（feiga 12 测试如期挂掉顺势补穿越耗时回归）。

### S4. 截图即真理 / 真机验收门  ~16 份
- mac2 签名（biebeiaitidai 微信/web 实拍图当验收基准，390×844 基线）；mbp 真机截图验收 8；linux-1 4。
- **促成条件**：真机截图胜过盲猜；建立基线分辨率验收门

### S5. 跨会话交接单 / memory 续上下文  ~8 份
- yibao AI 给自己写交接词 → 下会话零往返开局；codex 靠 MEMORY.md 引用上一 rollout；"仓库即上下文，对话退化成放行信号"。

### S6. 闸门式极简协作（用户只说 ok / 继续）  ~5 份
- mbp 签名（019fae5e 16 轮 11 轮放行完成两子项目）；上下文全靠仓库 spec/plan/memory 自举。

### S7. 图像分析自检闭环  ~5 份（mbp）
- feiga 截图定位 removeAllChildren；agora 渲染卡片后自己 analyze 看效果；yibao 截图菜单栏不依赖用户描述。

### S8. 诚实认错 + 不伪造测试  ~5 份（linux-1）
- 无测试时明说并改用 build / type-check 验证，不编假测试；选型 / 单位错了直认。

### S9. 分阶段交付 + 干净合并 / 分支卫生  ~9 份
- yibao 每 Plan 独立分支 → 实现 → 冒烟 → `--no-ff` merge → push；精准 stage 排除 .env/产物。

### S10. 参考成熟 demo 复用 / 不兼容直接理想态  ~7 份
- mac2 biebeiaitidai 读 demo 扩散环复用、切图接入美术资产；linux-1 "没上线不需要兼容"→ 删旧实现只留新契约。

---

## 三、功能用法频次（56 份总）

| 功能 | 估算次数 | 备注 |
|------|---------|------|
| TDD / pytest / vitest | ~20 | 跨三机最普遍的工程实践 |
| 图像分析 / 截图验收 | ~22 | 与"AI 看不见 GUI"摩擦互为反面 |
| CLAUDE.md / 项目记忆 / MEMORY.md | ~18 | 仓库即上下文的基础设施 |
| plan mode / spec-first | ~15 | |
| systematic-debugging | ~12 | linux-1 OpenLearn 06-18 为范本 |
| subagent（Task / Explore / Monitor） | ~10 | mbp 集中；linux-1 曾嵌套派生撞 429 |
| web search / deep-research | ~11 | deep-research fan-out + 对抗核验 |
| 真机截图验收 | ~16 | mac2 / mbp 浓度最高 |
| git worktree / 分支隔离 | ~7 | |
| skills 流水线（brainstorming / writing-plans / SDD） | ~5 | |
| MCP（firecrawl / tavily / context7） | ~3 | 现场安装补内置搜索不足 |
| Playwright 浏览器抓取 | ~2 | 取证升级 fallback |
| plugin 现场安装 | ~3 | |
| **hooks** | **~0** | ⚠ 三机几乎零使用 |
| **slash command** | **~0** | ⚠ 三机几乎零使用 |
| **多会话并行** | **~0** | ⚠ 三机几乎零使用 |
| resume / continue | ~1 | |

**关键发现**：hooks / slash command / 多会话并行这三个"官方力推的高级功能"在 56 份真实会话里**几乎零使用**。工具能力与实际用法之间存在巨大 gap —— 这是系列差异化的重要素材（市面教程热衷讲这些功能，真实重度用户却几乎不用）。

---

## 四、三维交叉对比

### 维度 1：macOS（mbp + mac2）vs Linux（linux-1）

| | Linux（linux-1） | macOS（mbp + mac2） |
|---|---|---|
| 项目画像 | 重 Go 后端 / 系统架构（OpenVideo / workrally），20 份中 11 份 Go | Cocos 游戏视觉打磨 + 发布（mac2 biebeiaitidai）+ 全栈工具链（mbp yibao / agora / feiga） |
| 用户人格 | 资深架构师型（"狗屁""不需要兼容""整个都错了"），扮演"反过度工程刹车" | "视觉终审 + 截图即真理 + 给死线"型，逼二选一 |
| 头号摩擦 | 过度抽象被砍 + AI 看不见 UI（TUI/Cocos/前端三形态） | AI 看不见 GUI 盲改 + 4MB / 运行时边界 + 审美打磨 |
| 共有签名 | 均反复印证"AI 自测通过 ≠ 真机正确"，但 macOS 侧重 GUI 渲染，Linux 侧重远程部署 / 真机验证 |

### 维度 2：Claude Code vs Codex

| | Claude Code | Codex |
|---|---|---|
| 擅长 | subagent / plan mode / MCP / CLAUDE.md / 图像分析 / skills 流水线，适合复杂多步 + 视觉验收 | systematic-debugging / deep-research / 闸门式极简协作 / 仓库即上下文 |
| 独有摩擦 | subagent 连接中断（Connection closed mid-response）+ 限额 + AI 编造 | 沙箱硬边界（无网络 / GUI / 权限），生图七拐八弯降级到 SVG |
| 协作顶峰 | 多 subagent 并行调研 | "对话退化成放行信号"的极简协作（019fae5e） |
| 通用 | TDD / 截图验收跨工具通用 | |

### 维度 3：早期（6 月）vs 近期（7 月）

- **6 月**：探索问答 / 内容生产 / 架构重构为主，会话长（800–1600min），摩擦集中在"工具不可用"+"过度抽象"。
- **7 月**：转向工程开发 / 产品化（yibao / biebeiaitidai 发布），重流程（TDD / SDD / subagent）成主流，摩擦升级为"流程过重撞限额"+"AI 自测过但真机不过"。
- **演进拐点**：7 月后期出现"流程反思"——cc170359 同会话内重流程 vs 轻流程自然对照；019fae5e 达成"仓库即上下文、对话退化成放行信号"的极简协作。用户从"给形容词"进化到"给句式模板 / 截图"；AI 从"代码实现者"扩展到"产品战略伙伴"。
- **未演进项**：hooks / slash / 多会话并行始终未被采用 → 高级功能 adoption 长期停滞。

---

## 五、教学价值分布

- **评分**：5 分约占 60%+，4.5 / 4 分约 30%，4 分以下 ~0（样本为 ≥20KB 大会话，天然质量高）。
- **层级**：高级 ~55% > 进阶 ~35% > 初级 ~10%。
- **含义**：系列天然偏进阶 / 高级。初级篇不能直接从样本提取（新手会话未进深读队列），需从高级案例"反提取"基础协作范式。

---

## 六、分篇建议（数据驱动，待 proposal 正式确认）

> 切法原则：与市面"功能罗列 + 文档翻译 + 短期体验"差异化 —— 数据驱动、问题导向、边界意识。

### 初级篇：《让 AI 不踩坑的基础协作范式》
不讲功能罗列（市面已饱和），讲四个最高频且新手最易踩的摩擦反制：
1. **截图即真理 / 真机验收门**（反制 T1 AI 看不见 GUI）
2. **先问场景再给方案**（反制 T9 默认套通用范式）
3. **给约束 / 句式模板而非形容词**（反制 T2 审美打磨多轮）
4. **阶段性绿 ≠ 端到端对**（反制 T6 端到端验证缺失）
- 数据支撑：这 4 个主题在 56 份里累计出现 60+ 次，是新手最高频踩坑点。

### 进阶篇：《让 AI 可验证地工作》
讲跨三机最高频的顺畅范式（"用好"与"用对"的分水岭）：
1. **sim / 数据驱动验证设计**（S1）
2. **systematic-debugging 先证据后修复**（S2）
3. **TDD 回归门**（S3）
4. **跨会话交接单 / 仓库即上下文**（S5 + S6 闸门式协作）
- 数据支撑：这些是跨三机 / 跨工具最稳定的"一次做对"促成条件。

### 高级篇：《AI 能力的边界与反制》
讲高级摩擦及对应反制（每条都有"用户如何纠正 + 几轮收敛"的范本）：
1. **AI 看不见 GUI / 编造事实** → 图像分析自检 + 事实门禁（T1 + T4）
2. **业务语义 AI 不懂** → 涉及口径必须问人 + 数据语义入记忆（T10）
3. **长会话漂移 / 越界** → P0–P7 路线图收束 + 视觉 north-star（T8）
4. **过度工程** → "不兼容直接理想态" + 反过度抽象刹车（T5）
- 附加彩蛋：**hooks / slash / 多会话并行零使用** —— 真实重度用户 vs 官方力推功能的 gap（差异化爆点）。

### 系列递进逻辑
初级（别踩坑）→ 进阶（可验证）→ 高级（知边界）。三级都从"问题"切入而非"功能"切入，是本系列与市面教程的核心差异。

---

## 七、外部轨：市面教程竞品盘点（2026-07-31）

### 7.1 赛道总览

- **细分领域**：终端型 AI coding agent 的使用教程，核心对象是 Claude Code 与 Codex；内容从国内接入、安装、命令速查，延伸到 `CLAUDE.md` / `AGENTS.md`、Skills、MCP、Hooks、subagent / worktree、代码审查与并行工作流。
- **近半年热度趋势**：**上升**。本轮检索到的中文代表性内容高度集中在 2026-03 至 2026-07；官方文档也把上下文管理、可执行验证、计划模式、项目指令、独立审查与并行任务作为持续更新的核心主题。
- **头部内容供给量级**：**多（>30 篇）**。搜索结果中，知乎、掘金、CSDN、腾讯云、菜鸟教程、独立博客及视频平台均有从入门到“完全指南”的内容，且同类标题大量使用“2026 最新 / 保姆级 / 完整指南”。
- **空间判断**：安装、接入、功能罗列已是红海；但可公开核验的**长期真实会话样本、失败/返工链路、跨工具对照和量化验证**极少。这与内部轨的 56 份真实 digest 形成直接的、难复制的差异。

### 7.2 竞品内容盘点

> 选取原则：覆盖中文主流技术平台、项目式教程、Claude Code 与 Codex 两个工具，以及一篇有可见互动数据的代表性长文。页面未展示互动/评论时明确标为“不可见”，不把搜索摘要或作者自述伪装成读者共识。

| # | 标题 / 链接 | 切入角度 | 数据量级（页面可见） | 评论区 / 反馈 | 他们没做好的点 |
|---|---|---|---|---|---|
| 1 | [Claude Code 完整使用教程（2026最新版）](https://blog.csdn.net/sanchan/article/details/160063941)（CSDN，2026-04-12，6/6 更新） | 24 模块全功能导航：安装、命令、Memory、MCP、Skills、Hooks、Agent Teams、成本 | **1.4w 阅读 / 19 赞 / 30 收藏 / 0 评论** | 无可分析评论 | 功能覆盖极广，但没有连续项目样本、任务成功率、返工率、成本或真实失败链路。 |
| 2 | [Claude Code 2026 最新进阶玩法，附带 Skills 详解（实战篇）](https://juejin.cn/post/7638459369086205979)（掘金，2026-05-11） | Skills、multi-agent、worktree、Hooks、Memory、MCP | **1,229 阅读**；赞/藏/评未见 | 评论数据不可见 | 重点是“功能可做什么”，不是“重度真实用户实际用了什么、何时不该用”。 |
| 3 | [Claude Code 完全指南：从安装到高级 Agent 工作流](https://www.promptnet.cn/2026/06/16/claude-code-complete-guide/)（PromptNet，2026-06-16） | 安装 → Plan / Fast → Skills / MCP / subagent → Git / Hooks 的综合指南 | 单文互动不可见 | 评论区加载中，无法提取 | 有 25 文件、45 分钟的单次案例与排错清单，但没有可核验的长期样本或对照口径。 |
| 4 | [Claude Code 实战](https://www.runoob.com/claude-code/claude-code-todo.html)（菜鸟教程） | 从空目录用 Claude Code + DeepSeek 生成 Node/Express Todo API，再用 `curl` 验证 | 互动数据不可见（收藏浮层为 0） | 无可见评论 | 闭环清楚但案例过小：内存数据、手动 curl、无自动化测试/持久化/部署，也没有真实返工。 |
| 5 | [2 分钟，教你国内爽用 Claude Code + Codex！](https://www.codefather.cn/post/2064234894459990018)（编程导航，2026-06-09） | CC Switch 连接国内模型；重点解释 Codex Responses API 与 Chat Completions 的协议路由差异 | **8,211 阅读**；页面另列 18 / 8 / 47（标签不明）；**0 评论** | 暂无评论 | 解决“如何接入”，几乎不处理接入后怎么稳定协作、如何验证、如何控制返工。 |
| 6 | [Codex App 完全指南（2026）：安装、工作流与避坑手册](https://www.heyuan110.com/zh/posts/ai/2026-07-12-openai-codex-app-guide/)（2026-07-12） | App / CLI / 云端、独立 worktree、并行 Agent、diff 审查、额度与权限风险 | 互动数据不可见 | 本页无可见评论；文中二手转述 HN 对 Work/Codex 边界、worktree 杂物、Computer Use 权限的担忧 | 属于早期产品指南；作者也承认没有桌面 App 的数月生产项目样本。 |
| 7 | [Claude Code 实战最佳实践](https://cloud.tencent.com/developer/article/2643607)（腾讯云转载，2026-03-21） | 官方文档 + 团队经验 + 社区实践的二次整理 | 约 **1.8K 阅读**；另一互动值 0（页面标签不明） | 无可见评论 | 页面无完整正文和原文链接，难核验其“内部团队经验”；不能替代一手案例。 |
| 8 | [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)（Anthropic 官方）与 [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md) / [Code review](https://learn.chatgpt.com/docs/code-review)（OpenAI 官方） | 官方基线：上下文、计划、验证、项目指令、独立审查 | 官方文档，无互动指标 | 不适用 | 解决“工具应怎样使用”，不回答“一个真实使用者连续数月到底踩了哪些坑、哪些高级能力根本没用”。 |

### 7.3 内容供给结构与未满足需求

1. **供给最密的三类内容**：
   - 国内接入 / 安装 / 模型切换（尤其是“如何在国内用”）；
   - 功能罗列式完整指南（命令、`CLAUDE.md` / `AGENTS.md`、Skills、MCP、Hooks、subagent）；
   - 小项目演示（Todo API、单次 25 文件改造）。
2. **进阶内容的共同叙事**：把 Skills、MCP、Hooks、Agent Teams、worktree、并行 agent 当作“升级项”。官方也确实覆盖这些功能，但官方同时强调上下文管理、先探索再计划、以及必须给出可运行的验证。
3. **可验证的市场空白**：在本轮 7 篇非官方教程中，没有一篇提供与内部轨同级的长期会话样本（跨项目 / 跨机器 / 跨工具）、完整返工记录、成功与失败的统一口径，或“某功能实际采用率 vs 宣传热度”的数据。
4. **评论区信号的边界**：可抓取页面中，CSDN 和编程导航都显示 0 评论；其余多数页面未公开评论数据。因此本轮不能严谨地声称“读者 Top 3 高频诉求”。唯一可记录的外部反馈是 Codex App 指南转述的二手 HN 讨论：产品边界困惑、worktree 杂物、Computer Use 权限担忧；它可作为选题线索，不能当读者共识。
5. **我们的可写空隙**：不再解释“Hooks 是什么”，而是解释“真实重度用户为什么几乎没用 Hooks / slash command / 多会话并行；真正高频、最能减少返工的是哪些低调的协作门槛”。这一冲突由内部轨 56 份 digest 直接支持。

### 7.4 官方基线：外部结论与内部样本的交叉验证

- Anthropic 官方写明：**“Give Claude a check it can run: tests, a build, a screenshot to compare.”** 并强调没有可运行的检查时，模型只能以“看起来完成”为停止信号。
  - **内部验证**：T1（AI 看不见 GUI）和 T6（测试绿 ≠ 真机正确）合计约 38 次命中，说明“截图 / 真机验收门”不是锦上添花，而是最高频的反制。
- Anthropic 官方建议 **Explore → Plan → Implement → Commit**，同时限定“一句话能描述 diff 的小改动不必强上计划”。
  - **内部验证**：linux-1 的过度工程、mbp 的重流程撞 429，正好说明“每个任务都套 Plan / 多 agent”不是正确用法。
- OpenAI 官方说明 Codex 会在工作前读取 `AGENTS.md`，且越接近当前目录的指令优先级越高；`/review` 默认只报告 findings，不修改工作树，也不替代测试或 CI。
  - **内部验证**：跨会话交接 / 仓库即上下文（S5/S6）是顺畅高频项；同时 T6 证明“AI review 通过”不能替代端到端验证。

### 7.5 业界方法：从单次 Loop 到持久 Graph

| 方法 / 来源 | 核心机制 | 与内部案例的对应关系 |
|---|---|---|
| Anthropic Claude Code Best Practices | 管理上下文；Explore → Plan → Implement；给模型测试、构建、截图等可运行检查；小改动可跳过 Plan | 对应内部 TDD / sim / 截图验收正例，也解释了重流程用于小任务为何会变慢 |
| Google ADK Workflow Agents | 用预定义逻辑组织 Sequential、Parallel、Loop；Loop 运行到明确终止条件；模板工作流强调确定、可预测的控制流 | 对应“Loop 管局部收敛，Graph 管节点关系”；也说明并行和循环应由任务结构决定 |
| LangGraph Workflows and Agents | Workflow 是预定义路径；Agent 动态选过程与工具；官方示例覆盖 conditional routing、parallelization、orchestrator-worker、evaluator-optimizer | 对应根因重新路由、研究 fan-out、独立 reviewer 和人工确认门 |
| Claude Code Dynamic Workflows | 把大量 subagent 的循环、分支、重试、汇总写进可复用 JavaScript；中间结果存在脚本变量而非主上下文；适合大规模审计/迁移/交叉研究，不适合简单任务 | 与内部“机械任务套重流程撞 429”形成边界对照；高级能力的价值取决于任务规模和成本 |
| VeriMAP | 在规划阶段同时生成子任务依赖和每个子任务的 verification functions，先验证再把输出交给下游 | 为“Graph 节点内跑 Loop、未通过就局部修正”提供论文层方法依据 |
| Temporal Durable AI Agent | Workflow 管长生命周期状态与编排；LLM / API / 工具放进可重试 Activity；结果进入 Event History，故障后恢复；副作用前可加人工确认 | 对应跨会话/跨机器 handoff 和发布门禁；也给“长任务不能只靠长对话”提供工程参照 |

**综合判断**：业界方法不是一条“功能越多越高级”的梯子，而是一组可组合机制。短、明确、低风险任务用可执行验证闭环即可；任务一旦出现分支、并行、长等待、跨系统副作用或人工审批，才需要 Graph 与 durable execution。

### 7.6 自有资产审计：实践最后留下了什么

| 资产层 | 仓库实物 / 会话证据 | 状态与价值 |
|---|---|---|
| 仓库指令 | `CLAUDE.md`、`AGENTS.md`、`CODEBUDDY.md`、`brain/workflows.md`、`brain/conventions.md` | **实存**；统一不同 Agent 入口、上下文、边界和人工门禁 |
| Prompt / 契约 | `copilot/copilot-custom-prompts/`、`brain/pipeline/templates/`、`revision-contract.md`、文章 `assets/prompts/` | **实存**；把输入、输出、事实、承诺和验收条件结构化 |
| Skill | `brain/xiaohongshu/SKILL.md`、`brain/wechat/SKILL.md`、`.baoyu-skills/baoyu-article-illustrator/EXTEND.md` | 前两项为完整仓库 Skill；配图项为外部 Skill 的仓库扩展配置 |
| MCP / 外部工具 | firecrawl、tavily、context7、Playwright、图像分析 | 主要为**会话证据**；用于 discovery / verification，不能表述为当前全部仍已配置 |
| 自建执行器 | `run_research.py`、`run_proposal.py`、`run_outline.py`、`run_edit.py`、`run_challenge.py`、`watcher.py`、`agora.py` | **实存**；将 prompt、权限白名单、输出校验、重试、状态图和批注循环做成可执行系统 |
| 经验库 | `brain/pipeline/guides/anti-patterns.md`、research/writing/title guides、测试与截图基线 | **实存**；把一次人审/失败变成后续任务的检查规则 |
| 使用数据资产 | `session-lab`：raw → transcript → stats → digest → 聚类 | **实存于独立私有仓**；原始层不动、分析可重跑，形成“使用 → 复盘 → 方法 → 资产”的上层 Loop |

**资产库自身的反例**：多个文档仍引用当前不存在的 `brain/prompts/`；实际 prompt 分散在 Copilot 命令、runner 和文章 `assets/prompts/`。这说明“有资产”不等于“资产可发现、可维护”，高级篇应把统一索引、版本、适用条件和失效清理也纳入方法论。

### 7.7 事实清单（正文事实门禁基础）

| fact_id | 声明（一句话） | 数值 / 原文 | 来源 URL | 来源等级 | 核实状态 |
|---|---|---|---|---|---|
| F1 | Anthropic 将上下文窗口称为 Claude Code 最重要的资源。 | “The context window is the most important resource to manage.” | https://code.claude.com/docs/en/best-practices | 一级（官方） | verified |
| F2 | Anthropic 要求为任务提供可运行的验证，如测试、构建或截图。 | “Give Claude a check it can run: tests, a build, a screenshot to compare.” | https://code.claude.com/docs/en/best-practices | 一级（官方） | verified |
| F3 | Anthropic 推荐先探索、再计划、后编码；小到一句话可描述 diff 的任务可跳过计划。 | “Explore first, then plan, then code.” / “If you could describe the diff in one sentence, skip the plan.” | https://code.claude.com/docs/en/best-practices | 一级（官方） | verified |
| F4 | Codex 在执行工作前读取 `AGENTS.md`。 | “Codex reads `AGENTS.md` files before doing any work.” | https://learn.chatgpt.com/docs/agent-configuration/agents-md | 一级（官方） | verified |
| F5 | Codex `/review` 会报告问题但默认不改工作树，且不承诺运行测试或 CI。 | “Codex reports prioritized findings without changing your working tree.” | https://learn.chatgpt.com/docs/code-review | 一级（官方） | verified |
| F6 | CSDN 的《Claude Code 完整使用教程（2026最新版）》页面显示 1.4w 阅读、19 赞、30 收藏、0 评论。 | 1.4w / 19 / 30 / 0 | https://blog.csdn.net/sanchan/article/details/160063941 | 二级（平台页面） | verified |
| F7 | 编程导航的 Claude Code + Codex 国内接入教程页面显示 8,211 阅读、0 评论。 | 8,211 / 0 | https://www.codefather.cn/post/2064234894459990018 | 二级（平台页面） | verified |
| F8 | 掘金 Skills 进阶教程页面显示 1,229 阅读。 | 1,229 | https://juejin.cn/post/7638459369086205979 | 二级（平台页面） | verified |
| F9 | Google ADK 把顺序、并行和循环定义为三种确定性 Workflow Agent；Loop 持续执行到达到终止条件。 | “execute their sub-agents in Sequential, Parallel, or Loop fashion” | https://adk.dev/agents/workflow-agents/ | 一级（官方） | verified |
| F10 | LangGraph 将 Workflow 定义为预定路径、Agent 定义为动态过程，并提供条件路由、并行、orchestrator-worker、evaluator-optimizer 等官方模式。 | “Workflows have predetermined code paths. Agents are dynamic...” | https://docs.langchain.com/oss/python/langgraph/workflows-agents | 一级（官方） | verified |
| F11 | Claude Code Dynamic Workflows 适合大量 subagent、分支、重试与聚合，并明确不适用于简单工作流。 | “Do not use dynamic workflows when... your workflow is simple enough...” | https://code.claude.com/docs/en/dynamic-workflows | 一级（官方） | verified |
| F12 | VeriMAP 在规划阶段为子任务同时生成验证函数，失败时局部修正后才向下游传递。 | 23.4% relative gain on Locomo、6.2% on GAIA | https://arxiv.org/abs/2510.17109 | 一级（论文） | verified |
| F13 | Temporal 官方教程将多轮对话放入持久 Workflow，把 LLM/工具放入可重试 Activity，并将结果保存到 Event History。 | “orchestrate multi-turn conversations and ensure durability across failures” | https://learn.temporal.io/tutorials/ai/durable-ai-agent/ | 一级（官方） | verified |

---

## 八、research 结论：进入 proposal 前的输入

- **外部事实**：市面内容并不缺“完整指南”，缺的是可信的真实使用证据；评论数据公开度低，不能用虚假的“读者共识”替代调查。
- **内部事实**：真正决定协作质量的不是高级功能堆叠，而是可验证性、运行时边界、真实截图、业务语义和及时收束。
- **可成立的系列方向（尚不是 proposal）**：用“56 份真实 session 反驳 8 个流行误解”，把官方建议和真实失败证据并列。主线不是“教你开更多 Agent”，而是“让 Agent 变得可验证、可收束、可交接”。

## 九、待办与边界

- [x] **外部轨**：市面 Claude Code / Codex 教程竞品盘点完成，已与内部轨并入本文。
- [ ] **proposal**：系列总 proposal（3 篇核心论点 / 分工 / 递进逻辑）待工作流 3 产出；必须先经用户确认本 research 结论。
- [ ] **可匿名化案例候选**：每个内部主题已带 project 名 + 短例证；进正文时按 idea.md「工作项目只提炼模式，不引用业务细节」脱敏。
- [ ] 内部主题频次为 digest 级估算；如需精确，可补一个 `scripts/cluster.py` 从 digest 文本机械提取主题词频（rubric 改了可重跑）。
- [ ] 竞品互动指标是 2026-07-31 页面可见值，后续使用时需重查；无法抓取正文/评论的知乎文章不作为数据依据。
