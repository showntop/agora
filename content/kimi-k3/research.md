---
slug: kimi-k3
title: "Kimi K3 深度测评：该不该用，强在哪"
status: research
column: "工具测评"
created: 2026-07-17
related_idea: "kimi-k3"
---

# Kimi K3 深度测评 · Research

> 本文件由工作流 2 产出。只做事实盘点（模块 1-2 + 2.5 事实清单），不做策略判断（那是 proposal）。
> 信息源受限说明：联网工具（web_search/web_reader）配额耗尽至 2026-07-28，本文件事实主要来自 ① 官方博客（curl 直抓，一级）② 官方定价页（用户复制，一级）③ 一手实测（自测，一级）。第三方公众号测评因微信反爬未取得正文，URL 已留存待补。

---

## 模块 1：赛道总览

- **细分领域**：大模型测评 / 开源旗舰模型 / Agent 底座选型
- **热度趋势**：上升——K3 于 **2026-07-16 刚发布**（全新模型），正值关注度最高、深度测评最稀缺的窗口期
- **头部内容供给**：发布即有大量跑分搬运/通稿，但「选型决策 + 技术拆解双视角 + 一手实测横评」的深度内容基本空白
- **关键判断（这个赛道还有没有空间）**：**有，且是黄金窗口**。K3 是世界首个开源 3T 级模型、官方自认仍落后顶级专有模型——「该不该用」正被问得最多；而现有内容停在跑分罗列，缺真实场景实测和诚实定位。我们用「官方自评 + 一手横评」双证切入，差异化明确。

---

## 模块 2：竞品内容盘点

| # | 标题/来源（带链接） | 切入角度 | 数据量级 | 他们没做好的点 |
|---|---|---|---|---|
| 1 | [官方博客：Kimi K3: Open Frontier Intelligence](https://www.kimi.com/blog/kimi-k3) | 官方技术定位 + 自评 | 2.8T / MoE 16-of-896 / 1M context | 官方视角难免自夸；但「落后 Fable 5 / GPT 5.6 Sol」是少见的诚实表态 |
| 2 | 官方 benchmark 对比图（博客内 "Kimi K3 benchmark comparison"） | 跑分对比 | 图表（具体数字为图片，未提取） | 只有图无文字表，读者难直接引用 |
| 3 | 一手实测横评（本仓库 `test-cases.md`，K3 vs GPT-5.6 Sol） | 五维真实任务实测 | 5 case | —（这是我们的核心差异化素材） |
| 4 | [公众号测评 1](https://mp.weixin.qq.com/s?__biz=MzU0MDk3NTUxMA==&mid=2247497520&idx=1&sn=598a7b49e4ca796fad45baa1548e14eb) | （正文未取得·反爬） | — | 待补：待联网恢复或人工摘要标题/结论 |
| 5 | [公众号测评 2](https://mp.weixin.qq.com/s?__biz=MzIyMzA5NjEyMA==&mid=2647684392&idx=1&sn=a708ff725bfd9f1f2cab63fcdaa30bf7) | （正文未取得·反爬） | — | 同上 |

### 评论区未满足需求（基于赛道常识推测，待公众号内容补充校准）

- 「跑分这么高，实际用起来到底怎样」——体感 vs 跑分的差距
- 「该不该把生产 Agent 切到 K3」——选型决策（这正是我们要回答的）
- 「和国外顶级模型差多少」——诚实的横向对比（官方已承认落后，但读者要细节）

---

## 模块 2.5：事实清单（正文事实门禁的基础）

> 正文每个具体声明挂 `[F{id}]` 锚点引用此表。F1-F11、F17 为官方一级来源；F12-F16 为一手实测（一级）。

| fact_id | 声明（一句话） | 数值/原文 | 来源 URL | 来源等级 | 核实状态 |
|---|---|---|---|---|---|
| F1 | K3 于 2026-07-16 发布上线 | "Today, we are introducing Kimi K3"（July 16, 2026） | https://www.kimi.com/blog/kimi-k3 | 一级 | verified |
| F2 | K3 是 2.8T 参数、世界首个开源 3T 级模型 | "2.8T-parameter... the world's first open 3T-class model" | 同上 | 一级 | verified |
| F3 | MoE 架构，激活 16/896 experts | "activating 16 out of 896 experts... Stable LatentMoE" | 同上 | 一级 | verified |
| F4 | 新架构：Kimi Delta Attention + Attention Residuals | "Kimi Delta Attention (KDA) and Attention Residuals (AttnRes)" | 同上 | 一级 | verified |
| F5 | 上下文窗口 1M tokens | 1,048,576 tokens | 官方定价页 + 博客 | 一级 | verified |
| F6 | 原生视觉能力（多模态） | "native vision capabilities" | 博客 | 一级 | verified |
| F7 | 对比 K2 约 2.5× scaling efficiency | "approximate 2.5× improvement... compared to Kimi K2" | 博客 | 一级（官方自述） | verified |
| F8 | **官方自认仍落后 Claude Fable 5 和 GPT 5.6 Sol** | "its overall performance still trails the most powerful proprietary models, Claude Fable 5 and GPT 5.6 Sol... consistently outperforming other tested models" | 博客 | 一级 | verified |
| F9 | 完整权重 2026-07-27 开源，技术报告随后 | "full model weights will be released by July 27, 2026" | 博客 | 一级 | verified |
| F10 | 定价（每 1M tokens）：输入缓存命中 ¥2 / 未命中 ¥20 / 输出 ¥100 | ¥2 / ¥20 / ¥100 | platform.kimi.com 定价页（用户引自官方） | 一级 | verified |
| F11 | 默认 max thinking effort（推理模型） | "max thinking effort by default" | 博客 | 一级 | verified |
| F12 | 【实测】Case1 agentic 规划：K3 强（预算 8 项自洽 8000 + 六模块含应急 + 放票 38 张按到场率），但对照组 GPT-5.6 Sol 颗粒度更胜 | 自测 5-case 横评 | test-cases.md | 一级（自测） | verified |
| F13 | 【实测】Case3 抗忽悠：K3 双杀（识破虚构人物张三丰 + 虚构协议 Redlock-Plus），A 题靠 WebSearch 联网验证才识破 | 自测 | test-cases.md | 一级（自测） | verified |
| F14 | 【实测】Case4 指令遵循：纯 JSON 零废话，"摄影和徒步"正确拆成两项且每项 ≤4 字 | 自测 | test-cases.md | 一级（自测） | verified |
| F15 | 【实测】Case5 多步推理：答对（3 人 B/C/F，E 没来）+ 真用约束②（非减法蒙对） | 自测 | test-cases.md | 一级（自测） | verified |
| F16 | 【实测】Case2 代码：bug 定位/修正对，但测试用例未覆盖"可变类型当 key"边界，深度不足 | 自测 | test-cases.md | 一级（自测） | verified |
| F17 | 博客 benchmark 为对比图（无 HTML 表格），具体跑分数字待提取 | — | 博客 "Kimi K3 benchmark comparison" 图 | 一级（图） | unverified（数字待提取/配图阶段截图） |

**事实门禁自检**：共 17 条，一级来源 17/17（100%），unverified 仅 F17（数字在图中，待提取）。满足「≥5 条、一级 ≥50%」要求。

---

## 采集受限备忘（给后续环节）

- **benchmark 具体数字**：在官方博客图片里。配图阶段（WF7）可截该图作为文章配图；正文如需引用具体分数，待联网恢复（7-28）或从图中提取后补 F17。
- **第三方公众号测评**：2 篇 URL 已留存（#4/#5）。若 7-28 后需要补充竞品视角可读；当前以「官方自评 + 一手实测」为主要依据，足以支撑选型结论。
- **图灵奖年份争议**：实测 Case3 中 K3 与 GPT 给出的"真实图灵奖得主"互相不一致（K3 称 2025=Bennett&Brassard；GPT 称 2024=Barto&Sutton）——正文涉及此处时回避具体年份，只说「它识破了虚构」，不采信任何一方给的替代事实。
