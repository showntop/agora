# Agent 化生产系列迁移实施计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use `superpowers:executing-plans` to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将《一个人用 AI，把想法做成产品》从“用工具完成产品”的教程，升级为“一个人如何组织人和 Agent 的新生产系统”，新增独立的 00 导论，并重新校准 Cohunt、Agora、译宝九篇的课程职责。

**Architecture:** 保留现有三阶段与项目目录，不迁移 slug。根级总控文件定义生产方式、决策权和责任边界；新增 `00-agent-production-shift/` 独立承载导论的 idea、research 与 proposal；三级 README 与共享契约负责把“决策—执行—组织—治理”映射到“做成—复用—放权”；九篇 `idea.md` 只承担各自课程职责。第 1 篇现有 research 保留，proposal 与 outline 在新总纲确认后归档并重做。

**Tech Stack:** Markdown、YAML frontmatter、Obsidian 相对链接、`rg`/shell 一致性检查。

**Repository note:** 当前 Agora 工作区不是 Git 仓库，因此本计划不包含提交步骤；所有旧内容采用归档而非删除，确保可恢复。

---

## 文件结构与职责

### 新增

- `content/codex-practical-tutorial/00-agent-production-shift/idea.md`：导论的读者问题、核心论点、学习结果和内容边界。
- `content/codex-practical-tutorial/00-agent-production-shift/research.md`：软件工作时间、AI 辅助开发、组织协作与验证责任的一手研究。
- `content/codex-practical-tutorial/00-agent-production-shift/proposal.md`：00 导论的差异化角度、叙事结构与传播设计；状态先设为 `proposed`，等待用户确认。
- `content/codex-practical-tutorial/beginner/01-idea-to-project/archive/proposal-v2-product-task.md`：归档当前已确认但被新总纲取代的 proposal。
- `content/codex-practical-tutorial/beginner/01-idea-to-project/archive/outline-v1-product-task.md`：归档当前标题与大纲工作稿。

### 修改

- `content/codex-practical-tutorial/README.md`：公开系列承诺、00 导论入口、四种能力与十篇导航。
- `content/codex-practical-tutorial/series-brief.md`：新生产方式、人与 Agent 的分工、决策边界和阶段毕业标准。
- `content/codex-practical-tutorial/series-redesign.md`：升级为 V2 设计记录，保存此次决策理由与迁移边界。
- `content/codex-practical-tutorial/shared/article-contract.md`：增加每篇的决策权、Agent 责任、验证者和反馈回写要求。
- `content/codex-practical-tutorial/shared/case-map.md`：Cohunt=决策与首次交付，Agora=组织协作，译宝=治理与放权。
- `content/codex-practical-tutorial/shared/asset-map.md`：资产按决策、执行、组织、治理重新分组。
- `content/codex-practical-tutorial/{beginner,intermediate,advanced}/README.md`：重写三级教学契约。
- 九篇 `idea.md`：只更新课程职责、Aha、产物和转场；公开标题在各篇 proposal 阶段单独确认。
- `content/codex-practical-tutorial/beginner/01-idea-to-project/research.md`：增加新总纲下的研究问题和事实边界，不删除既有竞品与 Cohunt 证据。
- `content/codex-practical-tutorial/beginner/01-idea-to-project/idea.md`：从“先确定第一版”收紧为“怎样避免把错误想法高效做出来”。
- `content/codex-practical-tutorial/beginner/01-idea-to-project/revision-contract.md`：标记旧 proposal 覆盖关系已失效，等待 V3 proposal 后重建。

---

### Task 1: 重写系列总纲

**Files:**
- Modify: `content/codex-practical-tutorial/README.md`
- Modify: `content/codex-practical-tutorial/series-brief.md`
- Modify: `content/codex-practical-tutorial/series-redesign.md`

- [x] **Step 1: 在根 README 写入新的公共承诺**

使用以下核心句，不再以“完成一个产品”作为全部总纲：

```markdown
> 这套教程教的不是一个人怎样替代一家公司，而是一个人怎样借助桌面 Agent，获得过去只有组织才能提供的决策、执行、协作和持续改进能力。

执行越来越便宜，判断、组织和责任越来越重要。
```

README 必须展示四种跨阶段能力：

```text
决策：选择值得做的事，并设计低成本反馈
执行：把目标变成可检查的真实结果
组织：把分工、状态和经验写成可复用系统
治理：在权限、验证和恢复机制下有限放权
```

- [x] **Step 2: 在 README 新增 00 导论入口**

导航顺序固定为：

```text
00 导论：当执行力不再稀缺，一个人怎样重新组织生产
阶段一·做成：Cohunt
阶段二·复用：Agora
阶段三·放权：译宝
```

九篇变为十篇后，00 不计入三级课程编号，原 01—09 序号保持不变。

- [x] **Step 3: 重写 series-brief 的系列核心**

`series-brief.md` 必须明确：

```text
Vibe Coding：自然语言描述、生成和直觉反馈，是低门槛入口
桌面 Agent：能够读取状态、调用工具、执行多步任务并验证结果
Agent 化生产：人设计目标、分工、反馈和控制，Agent 在其中持续工作
```

同时写清：

- Agent 可以降低信息整理、生成、执行和检查成本；
- Agent 不拥有业务目标，也不承担方向错误的责任；
- “做正确的事”不是保证正确，而是使用证据、反证、小实验和停止条件降低错误成本；
- 新生产方式改变的是责任分配和协作接口，不是简单删除岗位。

- [x] **Step 4: 将 series-redesign 升级为 V2 决策记录**

保留 V1 的“工具不是品牌中心”和“做成—复用—放权”，新增本轮修正：

```markdown
## V2 修正

- V1 仍然过度围绕软件交付，没有充分解释组织协作与生产方式变化；
- V2 以个人可调度执行力扩大为起点，关注决策权、分工、状态、验证和责任；
- 时间占比只作为研究证据，不预设统一的需求/开发/测试比例；
- 00 承担系列世界观，01—09 只承担具体课程任务。
```

- [x] **Step 5: 验证总纲没有退回工具教程**

Run:

```bash
rg -n "功能大全|掌握 Codex|替代一家公司|执行越来越便宜|决策|组织|治理" \
  content/codex-practical-tutorial/README.md \
  content/codex-practical-tutorial/series-brief.md \
  content/codex-practical-tutorial/series-redesign.md
```

Expected:

- “掌握 Codex”只允许出现在否定或边界说明中；
- 三个文件都出现决策、组织与治理；
- 公共承诺不包含保证赚钱、保证正确决策或替代团队成员。

---

### Task 2: 新增 00 导论的标准内容链

**Files:**
- Create: `content/codex-practical-tutorial/00-agent-production-shift/idea.md`
- Create: `content/codex-practical-tutorial/00-agent-production-shift/research.md`
- Create: `content/codex-practical-tutorial/00-agent-production-shift/proposal.md`

- [x] **Step 1: 创建 00 idea**

Frontmatter 使用：

```yaml
---
title: "当执行力不再稀缺，一个人怎样重新组织生产"
status: research
platform: wechat
column: "行业思考"
tags: [桌面Agent, VibeCoding, 一人公司, 组织协作, 生产方式]
series: codex-practical-tutorial
level: introduction
order: 0
primary_case: cross-case
---
```

正文必须包含：

```markdown
## 核心问题
当桌面 Agent 大幅扩大个人执行能力后，需求、开发、测试、协作与管理应该怎样重新分工？

## Aha
执行越来越便宜，判断、组织和责任越来越重要。

## 学习结果
- 区分 Vibe Coding、桌面 Agent 与 Agent 化生产；
- 识别执行力提高后迁移到决策、验证和协调的新瓶颈；
- 理解“做成—复用—放权”为什么是责任递增，而不是功能递增；
- 找到自己应该从系列哪一阶段开始。
```

内容边界必须排除“AI 必然替代组织”“一人可以无条件承担所有岗位”“某一固定时间比例适用于所有团队”。

- [x] **Step 2: 建立 00 research 的事实框架**

至少纳入以下一级来源：

```markdown
- DORA 2025 State of AI-assisted Software Development：AI 是组织能力的放大器；
- DORA 2026 balancing AI tensions：生成节省的时间会转移到审核与验证，吞吐和不稳定性可能同时增加；
- Microsoft Time Warp：开发者实际工作分布因角色和组织而变化，编码不是全部工作；
- Microsoft Software Developers' Perceptions of Productivity：编码、测试和非正式协作之间频繁切换；
- METR 2025 experienced OSS developer RCT：特定真实代码库场景中，局部工具能力不等于端到端提效；
- METR 2026 update：后续实验存在选择偏差，不能把单次结果推广成长期定论。
```

每条事实必须包含 `fact_id`、声明、数值或原文要点、来源、来源等级、核实日期和使用边界。

- [x] **Step 3: 在 research 中建立论证而非数字拼盘**

论证链固定为：

```text
软件生产从来不只有编码
→ Agent 首先压缩局部执行成本
→ 局部加速不保证端到端交付改善
→ 瓶颈迁移到目标、上下文、验证和协调
→ 个体需要新的分工、状态、审批和反馈机制
→ 系列以决策、执行、组织、治理训练这种能力
```

必须加入最强反方：桌面 Agent 当前能力、可靠性和成本仍有明显边界，传统团队协作不会因为工具出现而整体消失。

- [x] **Step 4: 创建 00 proposal 并停在用户确认门**

Proposal 只保留一个核心论点：

```markdown
桌面 Agent 的意义不只是让个人写代码更快，而是扩大个人可调度的执行能力；执行成本下降后，产品竞争更依赖选择、组织、验证与责任设计。
```

提出三种叙事角度并推荐一种：

1. 生产力与协作结构变化；
2. 从 Vibe Coding 到 Agent 化生产；
3. 一人公司怎样获得组织能力。

推荐将 1 作为主论证、2 作为读者入口、3 作为长期价值。`status` 设为 `proposed`，不得直接进入大纲或正文。

- [x] **Step 5: 验证 00 内容链完整**

Run:

```bash
test -f content/codex-practical-tutorial/00-agent-production-shift/idea.md
test -f content/codex-practical-tutorial/00-agent-production-shift/research.md
test -f content/codex-practical-tutorial/00-agent-production-shift/proposal.md
rg -n "^status: research$|^status: proposed$|## 核心问题|## Aha|fact_id|最强反方" \
  content/codex-practical-tutorial/00-agent-production-shift
```

Expected: 三个文件存在；idea 为 `research`，proposal 为 `proposed`；research 有事实清单和最强反方。

---

### Task 3: 重写三级教学契约与共享地图

**Files:**
- Modify: `content/codex-practical-tutorial/beginner/README.md`
- Modify: `content/codex-practical-tutorial/intermediate/README.md`
- Modify: `content/codex-practical-tutorial/advanced/README.md`
- Modify: `content/codex-practical-tutorial/shared/article-contract.md`
- Modify: `content/codex-practical-tutorial/shared/case-map.md`
- Modify: `content/codex-practical-tutorial/shared/asset-map.md`

- [x] **Step 1: 将阶段一改为“做正确的事，并完成一次交付”**

阶段一必须区分：

```text
01 决策：用来源、反证和低成本实验避免高质量地做错方向
02 执行：用桌面 Agent 做出最小纵向产品闭环
03 验证：用测试、真实场景和交付证据判断是否真的完成
```

禁止写“AI 替用户判断商业机会一定正确”。

- [x] **Step 2: 将阶段二改为“把个人方法变成组织能力”**

Agora 的三个教学职责固定为：

```text
04 接管组织记忆：权威事实、当前状态和历史决策
05 编码协作方式：角色、输入输出、状态、门禁和质量检查
06 跨任务运行：交接、自动化、幂等、恢复和低打扰协作
```

明确传统会议、工单、评审和经验，在一人＋Agent 环境中分别由哪些资产承接。

- [x] **Step 3: 将阶段三改为“扩大执行权，同时保留责任”**

译宝的三个教学职责固定为：

```text
07 分工与循环：目标、状态、工具、观察、验证和停止
08 权限与接管：最小权限、确认门、用户让行和人工接管
09 评估与恢复：成功语义、Eval、持久状态、恢复和事故回写
```

- [x] **Step 4: 升级文章契约**

每篇除现有字段外，必须回答：

```markdown
- 决策权：本篇哪个决定只能由人承担？
- Agent 责任：Agent 可以独立完成到哪一步？
- 协作接口：状态和交接通过什么资产保存？
- 验证者：谁用什么证据判断结果？
- 反馈回写：失败怎样进入规则、测试、Skill 或工作流？
```

- [x] **Step 5: 重画案例和资产地图**

`case-map.md` 使用以下映射：

```text
Cohunt：决策质量＋首次产品交付
Agora：组织记忆＋可重复协作
译宝：执行权扩大＋治理和恢复
```

`asset-map.md` 使用以下四组：

```text
决策资产：来源、事实/推断/未知、反证、决策记录、停止条件
执行资产：范围、计划、代码、运行说明、验收清单
组织资产：状态图、规则、Skill、handoff、自动化和门禁
治理资产：权限、预算、接管、Eval、恢复和事故回写
```

- [x] **Step 6: 验证三阶段责任递增**

Run:

```bash
rg -n "决策权|Agent 责任|协作接口|验证者|反馈回写" \
  content/codex-practical-tutorial/shared/article-contract.md
rg -n "决策|执行|组织|治理|Cohunt|Agora|译宝" \
  content/codex-practical-tutorial/{beginner,intermediate,advanced}/README.md \
  content/codex-practical-tutorial/shared/{case-map,asset-map}.md
```

Expected: 五个新契约字段齐全；三个案例只承担各自主要矛盾；“高级”不由工具或 Agent 数量定义。

---

### Task 4: 重新校准九篇 idea，不抢跑公开标题

**Files:**
- Modify: `content/codex-practical-tutorial/beginner/01-idea-to-project/idea.md`
- Modify: `content/codex-practical-tutorial/beginner/02-build-cohunt/idea.md`
- Modify: `content/codex-practical-tutorial/beginner/03-verify-and-ship/idea.md`
- Modify: `content/codex-practical-tutorial/intermediate/04-take-over-agora/idea.md`
- Modify: `content/codex-practical-tutorial/intermediate/05-workflow-and-skills/idea.md`
- Modify: `content/codex-practical-tutorial/intermediate/06-tools-automation-handoff/idea.md`
- Modify: `content/codex-practical-tutorial/advanced/07-agent-architecture/idea.md`
- Modify: `content/codex-practical-tutorial/advanced/08-permissions-human-control/idea.md`
- Modify: `content/codex-practical-tutorial/advanced/09-evals-and-production/idea.md`

- [x] **Step 1: 为九篇增加五个责任字段**

每篇新增：

```markdown
## 决策权
## Agent 责任
## 协作接口
## 验证者
## 反馈回写
```

内容必须具体到本篇项目，不复制统一文章契约的定义。

- [x] **Step 2: 收紧 01—03**

内部课程职责使用：

```text
01 怎样避免把错误想法高效做出来
02 怎样让 Agent 做出能独立验证价值的最小产品
03 怎样用真实证据确认产品完成并可交付
```

01 的最终产物改为“带来源、反证、决策理由和低成本实验的机会判断包”；产品范围与验收文件只保留为决定继续后进入 02 的输入。

- [x] **Step 3: 收紧 04—06**

内部课程职责使用：

```text
04 怎样让 Agent 找到组织当前真正相信的事实
05 怎样把个人经验写成可重复协作机制
06 怎样让工作跨任务、跨会话继续，并在关键节点找人判断
```

- [x] **Step 4: 收紧 07—09**

内部课程职责使用：

```text
07 怎样设计人和 Agent 的分工、状态与行动循环
08 怎样扩大 Agent 权限，同时保留确认、让行和接管
09 怎样让失败可见、结果可信、状态可恢复、错误不重复
```

- [x] **Step 5: 暂不统一公开标题**

Frontmatter `title` 暂时保留当前标题或使用明确的内部工作标题；不要批量套用 `AI 做产品 01｜...`。每篇公开标题必须在对应 research/proposal 后单独确认，避免再次用课程标签掩盖内容不清。

- [x] **Step 6: 验证每篇只有一个核心问题**

Run:

```bash
for f in content/codex-practical-tutorial/{beginner,intermediate,advanced}/*/idea.md; do
  printf '%s\t' "$f"
  printf 'core=%s ' "$(rg -c '^## 核心问题$' "$f")"
  printf 'aha=%s ' "$(rg -c '^## Aha$' "$f")"
  printf 'decision=%s\n' "$(rg -c '^## 决策权$' "$f")"
done
```

Expected: 每篇 `core=1 aha=1 decision=1`。

---

### Task 5: 保留第 1 篇证据，归档失效方案

**Files:**
- Modify: `content/codex-practical-tutorial/beginner/01-idea-to-project/research.md`
- Move: `content/codex-practical-tutorial/beginner/01-idea-to-project/proposal.md` → `content/codex-practical-tutorial/beginner/01-idea-to-project/archive/proposal-v2-product-task.md`
- Move: `content/codex-practical-tutorial/beginner/01-idea-to-project/drafts/v1.md` → `content/codex-practical-tutorial/beginner/01-idea-to-project/archive/outline-v1-product-task.md`
- Modify: `content/codex-practical-tutorial/beginner/01-idea-to-project/revision-contract.md`

- [x] **Step 1: 在 research 增加 V3 研究问题**

保留 F1—F36，新增：

```markdown
## V3 研究问题：怎样避免把错误想法高效做出来

- AI 在产品机会判断中适合承担哪些信息处理工作；
- 哪些决策必须由人承担；
- 什么证据可以支持“继续验证”，什么证据仍不足以支持“值得做”；
- 怎样把一次判断变成低成本、可逆、带停止条件的实验；
- Cohunt 固定样本能验证方法的哪一段，不能证明什么。
```

补充事实时从 F37 继续，不重编号现有事实。

- [x] **Step 2: 创建 archive 并移动旧方案**

Run:

```bash
mkdir -p content/codex-practical-tutorial/beginner/01-idea-to-project/archive
mv content/codex-practical-tutorial/beginner/01-idea-to-project/proposal.md \
  content/codex-practical-tutorial/beginner/01-idea-to-project/archive/proposal-v2-product-task.md
mv content/codex-practical-tutorial/beginner/01-idea-to-project/drafts/v1.md \
  content/codex-practical-tutorial/beginner/01-idea-to-project/archive/outline-v1-product-task.md
```

Expected: 旧内容仍可读，根目录暂时没有 `proposal.md`，表示文章退回 research 阶段。

- [x] **Step 3: 更新 idea 与 revision contract 状态**

`idea.md` frontmatter 改回：

```yaml
status: research
```

`revision-contract.md` 增加：

```markdown
## V3 重启说明

V2 proposal 与 outline 已归档。它们解决的是“把想法定义成任务”，未能承接新总纲中的生产方式、决策质量和组织责任，因此不得作为 V3 正文依据。V3 只继承已核验事实与 Cohunt 项目证据。
```

- [x] **Step 4: 停在 01 的 research 门**

不要在同一批次生成新的 01 proposal。先完成 00 proposal 的用户确认，再决定 01 是紧接导论讲“决策质量”，还是将部分决策内容并入 00。

---

### Task 6: 全系列一致性检查与用户复核

**Files:**
- Verify all files under `content/codex-practical-tutorial/`

- [x] **Step 1: 检查导航和相对链接**

Run:

```bash
rg -n '\]\([^)]+' content/codex-practical-tutorial \
  --glob '*.md'
```

逐条确认新增的 00、三级 README、共享地图和九篇 idea 链接存在。

- [x] **Step 2: 检查十篇结构**

Run:

```bash
find content/codex-practical-tutorial -name idea.md | sort
```

Expected: 10 个 `idea.md`，包括 00 和原 01—09。

- [x] **Step 3: 检查禁止承诺**

Run:

```bash
rg -n "保证.*正确|替代.*公司|无人值守|完全自动|一定值得做|需求.*20%|开发.*50%|测试.*30%" \
  content/codex-practical-tutorial --glob '*.md'
```

Expected: 不应在主张中出现；如果出现在反例或边界中，必须有明确否定语境。

- [x] **Step 4: 检查阶段递进**

人工核对：

```text
00 解释生产力、协作和责任变化
01—03 选择并完成一次真实交付
04—06 把个人方法变成可重复组织能力
07—09 扩大 Agent 执行权并建立治理
```

- [ ] **Step 5: LOOP USER**

向用户交付：

1. 新系列总纲摘要；
2. 00 的 research 与 proposal；
3. 更新后的十篇职责表；
4. 第 1 篇旧方案归档说明；
5. 尚未决定的唯一问题：00 与 01 的决策内容边界。

等待用户确认 00 proposal 后，才能开始 00 大纲或第 1 篇 V3 proposal。
