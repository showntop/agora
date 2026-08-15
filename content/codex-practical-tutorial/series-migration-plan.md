# AI 产品实战系列定位迁移 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 将现有 Codex 初中高阶教程迁移为“一个人用 AI，把想法做成产品”的“做成—复用—放权”系列，同时保留 Codex 作为第一季主实操工具。

**Architecture:** 以 `series-redesign.md` 为唯一设计依据；先统一根级承诺，再改写三级教学契约，随后更新九篇 idea 和共享案例/文章契约，最后做全局一致性与链接检查。保留现有目录、slug、research 和 proposal，避免定位迁移与事实重写同时发生。

**Tech Stack:** Markdown、YAML frontmatter、Obsidian 相对链接、`rg`/shell 只读校验。

---

### Task 1: 统一系列总控定位

**Files:**
- Modify: `content/codex-practical-tutorial/README.md`
- Modify: `content/codex-practical-tutorial/series-brief.md`

- [x] **Step 1: 更新根 README**

将公共名称改为《一个人用 AI，把想法做成产品》，使用“做成—复用—放权”组织三级导航和九篇目录，明确 Codex 是第一季主工具而不是品牌中心。

- [x] **Step 2: 更新 series brief**

写入受众、主承诺、AI/人的角色升级、三级转场、工具位置、OPC 承诺边界和每篇必须交付真实证据与可复用资产的规则。

- [x] **Step 3: 检查总控矛盾**

Run: `rg -n 'Codex 实战进阶教程|掌握 Codex|功能大全' content/codex-practical-tutorial/README.md content/codex-practical-tutorial/series-brief.md`

Expected: 仅在“不写功能大全”等否定性边界中出现；不得作为系列主承诺。

### Task 2: 重写三级教学契约

**Files:**
- Modify: `content/codex-practical-tutorial/beginner/README.md`
- Modify: `content/codex-practical-tutorial/intermediate/README.md`
- Modify: `content/codex-practical-tutorial/advanced/README.md`

- [x] **Step 1: 阶段一改为“做成”**

包含共鸣入口、核心认知、三篇分工、阶段产物、毕业标准和进入“复用”的转场问题。

- [x] **Step 2: 阶段二改为“复用”**

把 Agora 定位为一人团队的研究、内容、分发、审校与复盘经营流程；包含项目接管、能力封装、跨会话持续运行和进入“放权”的转场问题。

- [x] **Step 3: 阶段三改为“放权”**

围绕 Agent Loop、工具/状态、权限/接管、Eval/恢复，明确高级来自责任与风险而非组件数量。

- [x] **Step 4: 检查阶段递进**

Run: `rg -n '完成一次|稳定重复|规则内自主|毕业标准|进入下一阶段' content/codex-practical-tutorial/{beginner,intermediate,advanced}/README.md`

Expected: 三个 README 均包含对应阶段承诺、毕业标准和转场。

### Task 3: 更新阶段一三篇 idea

**Files:**
- Modify: `content/codex-practical-tutorial/beginner/01-idea-to-project/idea.md`
- Modify: `content/codex-practical-tutorial/beginner/02-build-cohunt/idea.md`
- Modify: `content/codex-practical-tutorial/beginner/03-verify-and-ship/idea.md`

- [x] **Step 1: 更新第 01 篇**

标题以产品结果为主；加入共鸣、核心问题、Aha、学习目标、产物、三层读法和进入实现篇的转场。

- [x] **Step 2: 更新第 02 篇**

围绕最小纵向闭环，解释 MVP 不是缩小版完整系统；保留证据、反证和未知项。

- [x] **Step 3: 更新第 03 篇**

围绕“代码生成、测试通过、产品可用”的区别，加入交付证据、复盘资产和进入工作流阶段的转场。

### Task 4: 更新阶段二三篇 idea

**Files:**
- Modify: `content/codex-practical-tutorial/intermediate/04-take-over-agora/idea.md`
- Modify: `content/codex-practical-tutorial/intermediate/05-workflow-and-skills/idea.md`
- Modify: `content/codex-practical-tutorial/intermediate/06-tools-automation-handoff/idea.md`

- [x] **Step 1: 更新第 04 篇**

突出“知道什么才算当前事实”，让 AI 接手已有项目。

- [x] **Step 2: 更新第 05 篇**

以“把经验编译成可复用能力”为主线，区分 Prompt、模板、项目规则、Skill、脚本和工具。

- [x] **Step 3: 更新第 06 篇**

以跨会话状态、低打扰自动化、人工门禁、幂等和局部恢复为主线。

### Task 5: 更新阶段三三篇 idea

**Files:**
- Modify: `content/codex-practical-tutorial/advanced/07-agent-architecture/idea.md`
- Modify: `content/codex-practical-tutorial/advanced/08-permissions-human-control/idea.md`
- Modify: `content/codex-practical-tutorial/advanced/09-evals-and-production/idea.md`

- [x] **Step 1: 更新第 07 篇**

解释 Agent 系统由状态、循环和工具契约构成；多 Agent 只作为决策，不作为高级象征。

- [x] **Step 2: 更新第 08 篇**

围绕“把人的控制写进系统”，覆盖权限、确认、让行、接管、预算和诚实收尾。

- [x] **Step 3: 更新第 09 篇**

围绕长期可靠，覆盖状态、Eval、真机验收、失败分类、恢复和事故回写。

### Task 6: 更新共享约束

**Files:**
- Modify: `content/codex-practical-tutorial/shared/case-map.md`
- Create: `content/codex-practical-tutorial/shared/article-contract.md`

- [x] **Step 1: 更新案例职责**

将 Cohunt、Agora、译宝分别绑定到“做成、复用、放权”，补充每个案例不承担的内容。

- [x] **Step 2: 创建文章契约**

固定“真实问题 → 原始输入 → 第一次行动 → 分歧/失败 → 解决动作 → 产物 → 证据 → 资产 → 迁移”的结构，并规定主线/跟做/深挖三层读法。

### Task 7: 全局一致性验证

**Files:**
- Verify: `content/codex-practical-tutorial/**/*.md`

- [x] **Step 1: 检查 frontmatter**

Run: `for f in content/codex-practical-tutorial/{beginner,intermediate,advanced}/*/idea.md; do rg -q '^status:' "$f" && rg -q '^series:' "$f" && rg -q '^order:' "$f" && rg -q '^primary_case:' "$f"; done`

Expected: exit 0。

- [x] **Step 2: 检查九篇教学字段**

Run: `for f in content/codex-practical-tutorial/{beginner,intermediate,advanced}/*/idea.md; do rg -q '^## 共鸣入口' "$f" && rg -q '^## 核心问题' "$f" && rg -q '^## Aha' "$f" && rg -q '^## 学习目标' "$f" && rg -q '^## 本篇产物' "$f" && rg -q '^## 下一篇转场' "$f"; done`

Expected: exit 0。

- [x] **Step 3: 检查链接和遗留表述**

Run: `rg -n '\]\([^)]*\.md\)' content/codex-practical-tutorial/{README.md,series-brief.md,beginner/README.md,intermediate/README.md,advanced/README.md,shared/*.md}`

Expected: 列出的相对 Markdown 链接对应真实文件。

Run: `rg -n '初阶：|中阶：|高阶：|Codex 实战进阶教程' content/codex-practical-tutorial/{README.md,series-brief.md,beginner/README.md,intermediate/README.md,advanced/README.md}`

Expected: 旧阶段名称和旧总标题不再承担公开导航作用。

- [x] **Step 4: 对照设计验收**

逐条核对 `series-redesign.md` 第 11 节的八项迁移验收标准；发现矛盾立即在对应文件修正。
