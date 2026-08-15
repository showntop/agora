# Agora Article Revision Gates Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add four lightweight revision gates and a three-pass review sequence so Agora opinion articles carry challenge, research, proposal, and reader promises into the final draft.

**Architecture:** Keep the existing content lifecycle unchanged. Add one reusable revision-contract template, embed gate checks into the existing workflows, extend the style guide with discourse-level AI patterns, record the real WorkBuddy examples in the anti-pattern library, and preserve the case-specific retrospective beside the article.

**Tech Stack:** Markdown process documentation, existing Agora content conventions, shell-based structural verification with `rg` and `sed`.

---

## File map

- Create `brain/pipeline/templates/revision-contract.md`: reusable artifact for argument, research, proposal coverage, rewrite inheritance, promise closure, and review status.
- Modify `brain/workflows.md`: place the four gates in workflows 1.5, 2, 4, 5, and 6; replace mixed review dimensions with three ordered passes.
- Modify `brain/pipeline/guides/writing-style.md`: add discourse-level AI patterns and relax two rules that overproduce formulaic prose.
- Modify `brain/pipeline/guides/anti-patterns.md`: add WorkBuddy-backed examples that production and edit agents can reuse.
- Create `content/workbuddy-ai-native/retrospective.md`: preserve the case evidence, what worked, and what Agora changed.
- Verify against `docs/superpowers/specs/2026-07-30-article-revision-gates-design.md` and the existing workflow headings.

> This workspace has no `.git` directory. Commit steps are intentionally omitted; verification is file-based.

### Task 1: Create the revision-contract template

**Files:**
- Create: `brain/pipeline/templates/revision-contract.md`

- [ ] **Step 1: Create the template with applicability and completion rules**

Use this exact structure:

```markdown
---
title: "{{title}} · Revision Contract"
slug: "{{slug}}"
type: revision-contract
created: {{date}}
applies_to: "观点/行业思考/重构型长文"
---

# {{title}} · Revision Contract

> 用于观点类、行业思考类长文，以及已有 V1 需要结构重写的文章。纯教程、通知和机械分发不强制使用。

## 1. 论点契约

| 字段 | 内容 |
|---|---|
| 核心主张 |  |
| 为什么重要 |  |
| 最强反方 |  |
| 可观察标准 |  |
| 禁止写死 |  |
| 最终承诺 |  |

## 2. Research 缺口

| 缺口 | 需要什么证据 | 处理结果 | 状态 |
|---|---|---|---|
|  | 一级来源/真实案例/边界案例 | 纳入正文/从范围删除 | open/closed |

> 进入 proposal 前，所有缺口必须为 `closed`。不能用“来源待整理”“发布前核实”代替 research。

## 3. Proposal 覆盖

| Proposal 承诺 | 保留/删除 | 所在章节 | 证据或场景 |
|---|---|---|---|
|  |  |  |  |

## 4. 原稿遗产（重写时填写）

| 分类 | 内容 |
|---|---|
| 必须保留 |  |
| 需要修正 |  |
| 应当删除 |  |
| 必须新增 |  |

## 5. 文章承诺回收

| 在哪里提出 | 读者等待什么 | 在哪里回答 | 是否具体 |
|---|---|---|---|
|  |  |  | yes/no |

> “具体”至少满足一项：可观察机制、决策标准或真实使用场景。未来推演要标明假设。

## 6. 三轮审校

- [ ] 论证轮：定义、因果、反方、边界案例、证据
- [ ] 结构轮：视角、案例出场、转场、章节因果、承诺回收
- [ ] 表达轮：病句、节奏、篇章级 AI 味、第一人称真实性
```

- [ ] **Step 2: Verify the template contains all six sections**

Run:

```bash
rg -n '^## [1-6]\.' brain/pipeline/templates/revision-contract.md
```

Expected: six lines, numbered 1 through 6.

### Task 2: Add gates to the content workflows

**Files:**
- Modify: `brain/workflows.md:38-199`

- [ ] **Step 1: Add the argument-contract output to workflow 1.5**

After the existing `challenge.md` output at line 63, add:

```markdown
**观点类附加门禁：论点契约**
- 从 `brain/pipeline/templates/revision-contract.md` 创建 `content/{slug}/revision-contract.md`
- 填写：核心主张 / 为什么重要 / 最强反方 / 可观察标准 / 禁止写死 / 最终承诺
- challenge 里已经识别的问题必须写入契约，不能只留在对抗记录里
- **LOOP USER**：用户确认论点契约后，才进入 research
```

- [ ] **Step 2: Add research-gap closure to workflow 2**

After research creation and before the user loop, add:

```markdown
5.5 **观点类 Research 缺口清零**：读取 `challenge.md` 和 `revision-contract.md`，逐项关闭 research 缺口
   - 每个正反例产品至少有一个一级来源
   - 事实、作者判断、未来推演分开记录
   - 缺口只能标为“纳入正文”或“从文章范围删除”
   - 存在 `open` 缺口时，不进入 proposal，不生成完整正文
```

Renumber the following workflow steps without changing their meaning.

- [ ] **Step 3: Make proposal reject placeholder research**

Before workflow 3 creates `proposal.md`, add:

```markdown
0. 检查 `research.md` 和 revision contract：不得出现“来源待整理”“发布前再核实”作为关键论据的替代；观点类文章存在未关闭缺口时，退回工作流 2
```

- [ ] **Step 4: Add proposal coverage before outline approval**

In workflow 4, after generating the candidate outlines, add:

```markdown
5.5 **Proposal 覆盖表**：在 `revision-contract.md` 记录每个 proposal 承诺是保留还是删除；保留项写明章节和证据/场景，删除项写明原因
```

Before the second user confirmation, add:

```markdown
7.5 **重写已有草稿时做原稿遗产盘点**：列出必须保留 / 需要修正 / 应当删除 / 必须新增，禁止推倒后凭记忆重建
```

- [ ] **Step 5: Make workflow 5 read the revision contract**

Add immediately after “读取草稿文件”:

```markdown
1.5 观点类文章读取 `revision-contract.md`；每章写作前确认本章承接的 proposal 项、证据和文章承诺
```

- [ ] **Step 6: Replace mixed review dimensions with three ordered passes**

Replace the current “优化维度” and “每轮聚焦 1-2 个维度” with:

```markdown
**三轮审校（顺序执行，不混做）**：

1. **论证轮**：定义是否偷换；相关概念是否被写成必然因果；最强反方是否公平；是否承认光谱和边界案例；产品价值、产品分类和作者偏好是否混淆；事实是否有来源
2. **结构轮**：开头视角是否符合文章尺度；背景是否服务核心矛盾；案例出现前是否解释“为什么是它”；转场是否先给背景再给感受；proposal 是否覆盖；标题和开头的承诺是否在结尾具体回收
3. **表达轮**：章节标题、禁词、长短节奏、对称判句密度、抽象标签、情绪强度、动机揣测、第一人称真实性、SEO 与 CTA

**执行规则**：
- 每轮先给问题清单，再修改；用户确认后才能进入下一轮
- 结构轮结束前，填完 `revision-contract.md` 的“文章承诺回收”表
- 表达轮运行 `run_edit.py`，输出独立 `edit-report.md`
- 用户满意后，status 改为 `review`
```

- [ ] **Step 7: Verify all gate terms appear in the intended workflows**

Run:

```bash
rg -n '论点契约|Research 缺口清零|Proposal 覆盖表|原稿遗产盘点|三轮审校|文章承诺回收' brain/workflows.md
```

Expected: every term appears at least once, with three-pass review inside workflow 6.

### Task 3: Add discourse-level AI writing rules

**Files:**
- Modify: `brain/pipeline/guides/writing-style.md:35-192`

- [ ] **Step 1: Add a section after the sentence-template blacklist**

Insert:

```markdown
### 篇章级 AI 味（禁词扫描抓不到）

| 信号 | 问题 | 检查方式 |
|---|---|---|
| 强行因果 | 把相关概念写成必然演进 | 每个“所以/意味着”能否被反例推翻 |
| 动机揣测 | 用“不是做不到，是不敢”代替约束分析 | 是否有当事方证据；没有就改写现实约束 |
| 硬二分 | 把光谱写成真/伪、先进/落后 | 增加边界案例，说明判定维度 |
| 金句过密 | 连续用对称判句代替论证 | 一章最多保留一个关键判句 |
| 硬转场 | 突然点名案例 | 先回答为什么此时讲它、为什么是它 |
| 倒序过渡 | 先说感受，后补背景 | 调整为背景 → 接触原因 → 使用 → 感受 |
| 承诺落空 | 标题问终态，结尾只给原则 | 建立文章承诺回收表 |
| 重写失忆 | 修逻辑时删掉原稿有效资产 | 重写前做原稿遗产盘点 |
```

- [ ] **Step 2: Relax the universal “you in first three sentences” rule**

Replace:

```markdown
**规则**：文章前三句必须出现一次"你"……
```

with:

```markdown
**规则**：场景型、痛点型开头优先尽早出现具体的“你”；行业演进和事实型开头不强制。叙事主语要与文章尺度一致，不能为了套“你”把行业问题缩成虚假的个人代入。
```

- [ ] **Step 3: Limit the forced negative judgment pattern**

Replace the last rule in “否定式判句收束论点” with:

```markdown
**规则**：核心论点可以用一次“A 不是 B，A 是 C”帮助记忆，但不是每章必写。一章最多一个对称判句；没有充分论证时，不用金句制造确定感。
```

- [ ] **Step 4: Add two checks to self-review**

Append to the self-check list:

```markdown
4. **反例测试**：核心因果能否被一个常见反例推翻？能 → 补边界或收窄结论。
5. **承诺测试**：标题和开头提出的问题，结尾是否给出机制、标准或场景？没有 → 补答案。
```

- [ ] **Step 5: Verify the old universal rules are gone**

Run:

```bash
rg -n '篇章级 AI 味|行业演进和事实型开头不强制|一章最多一个对称判句|反例测试|承诺测试' brain/pipeline/guides/writing-style.md
rg -n '文章前三句必须出现一次|每个核心论点至少出现一次' brain/pipeline/guides/writing-style.md
```

Expected: first command finds all five new rules; second command returns no matches.

### Task 4: Record the WorkBuddy anti-patterns

**Files:**
- Modify: `brain/pipeline/guides/anti-patterns.md`

- [ ] **Step 1: Add AP-003 for forced causal chains and hard binaries**

Append:

```markdown
## AP-003 · 相关性写成必然链 = 观点看似锋利，实际站不住

**反面写法**：“Agent 成为主语，所以 GUI 不再需要；对话骨架才是 native。”

**违反什么**：把任务主导权、界面形态和 AI native 三个相关但不同的判断压成一条必然因果。

**怎么改**：拆开内核与交互。先判断谁维持任务状态、决定路径、处理异常和证明结果，再讨论界面承担操作还是审核。

**真实案例**：`content/workbuddy-ai-native/drafts/v1.md`“界面是谁的”；V2 改为“界面没有错”。

**通用信号**：一句话里连续出现“如果 X，那么 Y，所以 Z 才是真正的……”时，主动找一个 X 成立但 Y 不成立的边界案例。
```

- [ ] **Step 2: Add AP-004 for unsupported motive attribution**

Append:

```markdown
## AP-004 · “不是做不到，是不敢” = 用动机替代分析

**反面写法**：“大多数产品仍是 GUI 骨架，不是做不到，是不敢。”

**违反什么**：没有产品团队的一手证据，却替对方解释动机；句子有传播力，但缺少可信度。

**怎么改**：分析可观察约束：能力发现、自然语言表达成本、权限、合规、信任和商业分发，再说明这些选择的代价。

**真实案例**：`content/workbuddy-ai-native/drafts/v1.md`“为什么大多数产品做反了”；V2 改为“为什么又长回去了”。

**通用信号**：出现“不是 X，是不敢/不愿/没想明白”时，先问是否有当事方证据；没有就写约束，不写动机。
```

- [ ] **Step 3: Add AP-005 for hard transitions and promise drop-off**

Append:

```markdown
## AP-005 · 案例硬切与结尾欠账 = 局部都顺，全文仍断

**反面写法**：行业背景后直接写“WorkBuddy 是我观察这件事比较久的一个样本”；标题追问下一代产品，结尾只写责任分工原则。

**违反什么**：案例缺少出场理由；标题和开头建立的读者期待没有被具体回答。

**怎么改**：案例按“行业变化 → 为什么有代表性 → 为什么开始使用 → 使用感受”出现；结尾至少给出机制、判断标准或真实场景。

**真实案例**：`content/workbuddy-ai-native/drafts/v2.md` 多轮修改后增加国内后 Claw 产品化过渡，以及“下一代 AI 产品可能会是什么样”。

**通用信号**：删掉案例名称后，前后两段是否还能自然连接？标题里的问号能否指向一个明确章节？任一答案为否，就有结构欠账。
```

- [ ] **Step 4: Verify every new anti-pattern points to the real article**

Run:

```bash
rg -n 'AP-003|AP-004|AP-005|content/workbuddy-ai-native' brain/pipeline/guides/anti-patterns.md
```

Expected: three new AP headings and at least three WorkBuddy path references.

### Task 5: Write the case retrospective

**Files:**
- Create: `content/workbuddy-ai-native/retrospective.md`

- [ ] **Step 1: Create the retrospective**

Use these sections and conclusions:

```markdown
---
title: "workbuddy-ai-native · 创作复盘"
type: retrospective
created: 2026-07-30
scope: "idea/challenge/proposal/V1/V2；不含发布后操作"
---

# workbuddy-ai-native · 创作复盘

## 结论

这次返工的主要原因不是句子质量，而是 challenge、research、proposal 和 draft 之间缺少可核对的传递门禁。前一步发现了问题，后一步没有被强制执行。

## 主要踩坑

1. Challenge 已识别硬二分、价值与定义混淆、research 缺口，V1 仍重复这些问题。
2. Research 明确“待整理”，完整正文却先生成，导致案例和引语依赖抽象判断。
3. Proposal 承诺六维框架、反方和下一代形态，但没有覆盖表说明保留或删除。
4. V2 修正逻辑时一度丢失 V1 的行业演进和最终形态追问，后续多轮补回。
5. 论证、结构和表达混在同一轮，用户不得不逐句指出开头尺度、案例出场和结尾欠账。
6. 禁词扫描抓不到强行因果、动机揣测、硬转场和承诺落空。

## 有效经验

- 先理解反方为什么合理，再讨论代价，文章才有冷静感。
- 抽象定义要还原成可观察责任：谁维持状态、决定下一步、处理异常、证明结果。
- 行业演进必须推导核心矛盾，不能只是产品编年史。
- 案例出场前要解释为什么是它，以及作者为什么会实际使用。
- 标题和开头提出的终局问题，结尾必须用机制或场景回答。
- 重写前要列“保留、修正、删除、新增”，避免修正时失忆。

## 固化到 Agora

- 论点契约
- Research 缺口清零
- Proposal 覆盖与原稿遗产盘点
- 文章承诺回收
- 论证、结构、表达三轮审校
- 篇章级 AI 味与真实反例库
```

- [ ] **Step 2: Verify the retrospective excludes post-publication operations**

Run:

```bash
rg -n '不含发布后操作|主要踩坑|有效经验|固化到 Agora' content/workbuddy-ai-native/retrospective.md
rg -n '\.bak|发布状态|平台链接|图片清理' content/workbuddy-ai-native/retrospective.md
```

Expected: first command finds all four markers; second command returns no matches.

### Task 6: Run cross-file verification

**Files:**
- Verify: `brain/pipeline/templates/revision-contract.md`
- Verify: `brain/workflows.md`
- Verify: `brain/pipeline/guides/writing-style.md`
- Verify: `brain/pipeline/guides/anti-patterns.md`
- Verify: `content/workbuddy-ai-native/retrospective.md`

- [ ] **Step 1: Check spec coverage**

Run:

```bash
rg -n '论点契约|Research 缺口|Proposal 覆盖|原稿遗产|文章承诺|三轮审校' \
  brain/pipeline/templates/revision-contract.md \
  brain/workflows.md \
  content/workbuddy-ai-native/retrospective.md
```

Expected: every gate appears in the template and workflow; the retrospective names the changes.

- [ ] **Step 2: Check discourse-level rules and examples**

Run:

```bash
rg -n '强行因果|动机揣测|硬二分|硬转场|承诺落空|重写失忆' \
  brain/pipeline/guides/writing-style.md \
  brain/pipeline/guides/anti-patterns.md
```

Expected: every signal appears in at least one guide, with AP-003 through AP-005 in the anti-pattern library.

- [ ] **Step 3: Check for placeholders and accidental scope expansion**

Run:

```bash
rg -n 'T[B]D|TO[D]O|待[补]|以后处理' \
  brain/pipeline/templates/revision-contract.md \
  content/workbuddy-ai-native/retrospective.md
rg -n '发布状态|platform_url|\.bak|fact-check.*v1' \
  content/workbuddy-ai-native/retrospective.md \
  brain/pipeline/templates/revision-contract.md
```

Expected: both commands return no matches.

- [ ] **Step 4: Re-read modified workflow sections**

Run:

```bash
sed -n '38,210p' brain/workflows.md
```

Expected: lifecycle states remain unchanged; gates are embedded in existing steps; workflow 6 clearly requires argument → structure → expression order.

- [ ] **Step 5: Report implementation evidence**

Report:

- files created and modified;
- verification command results;
- any deliberate deviations from the design;
- reminder that rules should be reevaluated after two or three industry-thinking articles.
