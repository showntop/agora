# Obsidian × Claude Code 协作架构

> 让 Obsidian 成为你的工作台，Claude Code 成为后台引擎。你在 Obsidian 里看、点、确认，Claude 在后台跑活。
>
> 本文是**实操架构**：读完能照着配。基于 2026-07 真实插件调研，不是设想。
> 配套：[[docs/选题自动化]]（选题发现）、[[Home]]（工作台首页）。

---

## 一、设计目标与协作模型

```
你在 Obsidian 里                      后台引擎
─────────────────                  ─────────────────
看进度（Dataview 看板）
读文件 / 改文件                      cron 定时跑（discover 抓信号）
点按钮 / 快捷键  ──────┐            ┌────→  claude -p headless
  ↓                   ↓            ↓       （research/大纲/改写）
Shell commands 插件 → 调脚本/CLI → 产出写回 content/
Agent Client 插件  → 侧边栏直接对话指挥        ↓
                                        Obsidian 自动刷新 + 通知你
```

**核心原则**：Obsidian 是只读+触发入口（看 + 点），重活全在后台脚本和 claude -p。Obsidian 不跑长任务（会卡 UI）。

---

## 二、关键决策：用现成插件，不自写

2026-07 调研结论：**两个现成插件覆盖 90% 需求，自写插件降级为可选。**

| 能力 | 现成方案 | 状态 |
|------|---------|------|
| Obsidian 内调任意脚本/命令 | [Shell commands](https://github.com/Taitava/obsidian-shellcommands)（Taitava） | 成熟、活跃维护 |
| Obsidian 内嵌 Claude Code CLI | [Agent Client](https://forum.obsidian.md/t/new-plugin-agent-client-bring-claude-code-codex-gemini-cli-inside-obsidian/108448) | 基于 Agent Client Protocol，支持 Claude Code/Codex/Gemini |
| 备选：Claude 嵌入侧边栏 | Claudian / [jnealey/obsidian-claude-code](https://github.com/jnealey-godaddy/obsidian-claude-code) | 同类，可比较后选 |

**为什么先不自写**：你还没跑完一次完整内容流程（llmack 只到 proposal），痛点没暴露。先装现成的、跑顺流程、发现具体不够用的点，再决定自写哪一块——那时需求清晰，不返工。

**自写插件的触发条件**（满足任一才值得）：
1. Agent Client 不懂你的 `brain/` 工作流约定（不会自动按 SOP 走）
2. 你需要侧边栏可视化状态机（当前在 idea/research/proposal 哪个阶段、下一步）
3. Shell commands 的按钮/快捷键不够，需要深度 UI 集成（如内嵌在笔记里的进度条）

> 我的判断：阶段 1+2 跑下来，前两个条件大概率会触发——那时再写一个**薄插件**（只做"状态机可视化 + SOP 感知"），而不是大而全。先验证。

---

## 三、安装与配置（阶段 1+2）

### 前置：启用已有的 QuickAdd + Templater

你装了没启用。Obsidian 设置 → 第三方插件，启用：
- `quickadd`（宏、捕获模板）
- `templater-obsidian`（动态模板）

### 安装两个新插件

社区插件市场搜索安装：
1. **Shell commands**（作者 Taitava）
2. **Agent Client**（若市场找不到，从其 GitHub release 手装）

### Shell commands：绑定的命令清单

装好后，设置 → Shell commands，新建以下命令（每个都可绑快捷键 / 加到命令面板 / 用 `obsidian://` URI 触发）：

| 命令名 | Shell 命令 | 用途 | 触发方式 |
|--------|-----------|------|---------|
| `agora-discover` | `cd "{{vault_path}}" && python3 scripts/agora.py discover --fetch` | 抓今日信号 | 看板按钮 / 每日事件 |
| `agora-verify` | `cd "{{vault_path}}" && python3 scripts/agora.py discover --verify` | 测 RSS 死链 | 手动 |
| `agora-promote-1` | `cd "{{vault_path}}" && python3 scripts/promote.py --latest --n 1` | 选候选 1 | 看板按钮 |
| `agora-promote-2` | `... --n 2` | 选候选 2 | 看板按钮 |
| `agora-research-{{slug}}` | `cd "{{vault_path}}" && python3 scripts/run_research.py {{slug}}` | 自动跑 research | idea 确认后 |
| `agora-weekly-report` | `cd "{{vault_path}}" && python3 scripts/agora.py weekly-report` | 生成周报 | 每周六 |

> Shell commands 插件支持 `{{vault_path}}`、`{{file_name}}` 等变量。`agora-promote-N` 也可做成单一命令带参数，但分开更易绑按钮。
> Windows 路径分隔符不同，本架构假设 macOS。

### Agent Client：把 Claude Code 嵌进侧边栏

装好后，侧边栏会出现 Claude Code 对话框。配置：
- **工作目录** = 你的 vault 根目录（`/Users/denny/Documents/Obsidian Vault/agora`）
- Claude Code 会把 vault 当工作区，能直接读 `content/`、写文件、跑命令

这样你可以**在 Obsidian 内**直接对 Claude 说"基于 proposal.md 出大纲"——不用切到外部终端。它读你 vault 里的 `brain/` SOP，比纯 headless 更贴合。

---

## 四、状态机 × 工作流映射

Obsidian 里你看到的状态（frontmatter `status` 字段）→ 对应动作：

| 当前状态 | 你在 Obsidian 做什么 | 触发的后台动作 | 下一状态 |
|---------|---------------------|---------------|---------|
| （cron 抓完） | 看候选看板 | — | ideas（候选池） |
| ideas | 点 `agora-promote-N` | promote.py 生成 idea.md | proposed→research |
| research | 点 `agora-research-{slug}` 或跟侧边栏 Claude 说 | run_research.py（claude -p） | research→proposed |
| proposed | 读 proposal，侧边栏跟 Claude 改 | （判断环节，留人） | proposed→confirmed |
| confirmed | 跟侧边栏 Claude 说"出大纲" | claude 生成 3 版大纲，你选 | confirmed→drafting |
| drafting | （正文，留人写） | — | drafting→review |
| review | 跟侧边栏 Claude 说"改写多平台" | claude -p 自动改写 | review→scheduled |
| scheduled | 确认发布 | （发布确认点，留人） | scheduled→published |

> 状态值严格用 `scripts/agora.py` 的 `KNOWN_STATUSES`，不另造。

---

## 五、自动环节分级 + 护栏（核心）

你选了 3 个环节自动跑。每个都要加护栏，否则 headless 质量失控：

| 环节 | 自动跑 | 护栏（不达标就拦） |
|------|--------|-------------------|
| **research 信息收集** | ✅ 全自动（claude -p） | ① `agora.py lint` 通过 ② 竞品盘点 ≥ 5 条 ③ 有"未满足需求"段。不达标自动重跑 1 次，仍不达标→通知你 |
| **大纲生成** | 🟡 半自动 | 自动生成 **3 版**，但**必须你选 1 版**才进 drafting（不能完全后台跑到正文） |
| **多平台改写** | ✅ 全自动 | 改写后跑 `agora.py lint` + 字数/格式校验（公众号 2000+、小红书拆 ≥ 3 卡） |

**禁止自动的**（必须你在场）：
- proposal 的策略判断（方向偏了全盘错）
- 正文写作（你的声音/观点）
- 发布（你的 RULES：发布确认点保留）

### claude -p 调用护栏（三层）

```bash
# research 自动化的安全调用模板
claude -p "$(cat <<EOF
你在 Agora 系统。按 brain/workflows.md 工作流2 执行，只做事实盘点。
目标：content/{slug}/idea.md
约束：只动 content/{slug}/ 下文件。不做 proposal 判断。
产出：research.md（模块1+2），并把 idea.md status 改 research。
EOF
)" \
  --allowedTools "Read,Write,Edit,WebSearch"   # 不给 Bash，防危险命令
```

1. **工具白名单**：research 只给 `Read,Write,Edit,WebSearch`，不给 `Bash`
2. **目录锁定**：system prompt 写死"只动 content/{slug}/"
3. **action 白名单**：守护脚本只认预定义 action，未知即拒
4. **idempotent**：目标文件存在则跳过（promote.py 已实现）

---

## 六、阶段实施清单

### 阶段 0（当前）—— 跑通内容流程
- [x] 路 1 轻量约定（文件改 + 对话"推进"）
- [ ] **先把 llmack 跑完**：大纲 → 正文 → 改写。暴露真实摩擦点

### 阶段 1 —— Obsidian 内指挥（现成插件）
- [ ] 启用 QuickAdd + Templater
- [ ] 装 Shell commands + Agent Client
- [ ] 配 §3 的命令绑定
- [ ] 看板加按钮（QuickAdd 调 Shell commands）
- [ ] 验证：Obsidian 内点按钮触发抓取/晋升/侧边栏指挥

### 阶段 2 —— 自动环节串成流水线
- [ ] 写 `scripts/run_research.py`（封装 §5 的 claude -p + 护栏）
- [ ] 写 `scripts/run_rewrite.py`（多平台改写 + 校验）
- [ ] 选型：用 launchd 守护脚本 **还是** n8n 编排
  - launchd：轻量、零依赖、mac 原生；但逻辑写在 Python 里
  - n8n：可视化、易调；但要 self-host（VPS $85-175/月 或本机 Docker）
- [ ] 端到端：点"选 N"→ 自动 research → 通知 → 你 review → 出大纲

### 阶段 3（仅当 1+2 不够）—— 自写薄插件
- [ ] 明确痛点（状态机可视化？SOP 感知？UI 集成？）
- [ ] 写 TypeScript 插件，只补现成插件缺的那一块
- [ ] 不做大而全，避免维护负担

---

## 七、为什么是这个顺序（理由）

1. **内容流程未验证前不碰插件 UI**——你的 SOP 可能还要调（比如发现 proposal 该拆、或大纲该并到 proposal），过早做 UI 会返工
2. **现成插件先于自写**——Shell commands + Agent Client 是成熟方案，1 小时配置 vs 1-2 周开发，且后者基于前者验证后才该动
3. **自动环节分级而非全自动**——你的判断（proposal/正文/发布）不可代劳，自动只做体力活；这是 `docs/自动化全景图.md` 4 决策点的落地

---

## 八、风险（诚实告知）

1. **Agent Client 成熟度**：相对新插件（基于 Agent Client Protocol），可能不稳定。**缓解**：先小范围试，不行退回 Shell commands 调 `claude -p`。
2. **headless 质量失控**：claude -p 跑歪了你不在场。**缓解**：§5 护栏 + research 自动只做事实盘点（判断留人）。
3. **token 不可见**：headless 消耗在后台。**缓解**：每个自动环节记 log（耗时、产出大小），周报里复盘。
4. **claude 登录态**：headless 依赖本地 claude CLI 已登录。换机器要重 `claude login`。
5. **n8n 成本**（若选）：self-host 本机 Docker 免费，但 Mac 不常开则要 VPS。

---

## 九、决策记录（2026-07-05）

| 项 | 决定 |
|----|------|
| 自写插件 | **暂不**。先用现成插件验证流程 |
| 插件组合 | Agent Client + Shell commands |
| 自动环节 | research 信息收集 / 大纲生成（半自动）/ 多平台改写 |
| 留人环节 | proposal 判断 / 正文 / 发布 |
| 编排引擎 | 待定（launchd vs n8n），阶段 2 决 |
| 下一步 | 先跑完 llmack 内容流程，再装插件 |

## 来源

- [Shell commands 插件文档](https://publish.obsidian.md/shellcommands/Index)
- [Agent Client 插件公告](https://forum.obsidian.md/t/new-plugin-agent-client-bring-claude-code-codex-gemini-cli-inside-obsidian/108448)
- [Claude Code headless 模式](https://code.claude.com/docs/en/headless)
- [Claudian / Obsidian+Claude 知识管理方案](https://www.buildmvpfast.com/blog/obsidian-claude-ai-knowledge-management-system-2026)
- [n8n self-host 成本分析](https://builts.ai/blog/n8n-review-small-business/)
