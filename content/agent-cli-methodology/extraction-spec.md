# 提取与分析规范（session-lab）

> 本规范是 `agent-cli-methodology` 系列的 research 内部轨基础设施。评审通过后才开始写脚本。
> 状态：**待用户评审** · 2026-07-31

## 0. 设计原则

1. **原始层永不动**：所有分析都是可重跑的派生物，换 rubric / 换切法随时重来
2. **有损压缩放在最后**：先机械提取（无损）→ 再统计 → 最后才 AI 深读（有损但可重跑）
3. **全量深读不抽样**：小会话只走统计层，大会话全部深读，抽样是质量杀手
4. **机器标签贯穿始终**：任何一条数据都能回答「哪台机器、哪个工具、哪个项目」

## 1. 仓库结构

私有 git 仓 `session-lab/`（建议位置 `~/Work/session-lab`，**不放 Obsidian vault 内**，原始数据 ~90MB 且持续增长），3 台机器都 clone：

```
session-lab/
├── README.md
├── machines.yml                  # 机器登记：别名 / OS / 角色 / 数据路径
├── scripts/
│   ├── sync.sh                   # 各机器运行：采集 → raw/{machine}/，commit & push
│   ├── extract.py                # 解析 JSONL → out/transcripts/ + out/index.jsonl
│   └── stats.py                  # 聚合统计 → out/stats.md
├── raw/                          # 原始层：只追加，永不修改
│   └── {machine}/
│       ├── claude/projects/      # ~/.claude/projects 全量（含 subagent 目录）
│       ├── claude/config/        # settings.json、CLAUDE.md 等
│       ├── codex/sessions/       # ~/.codex/sessions 全量
│       └── codex/config/         # config.toml、AGENTS.md、memories/、history.jsonl
└── out/                          # 派生层：可删可重跑
    ├── transcripts/{machine}/{tool}/{date}-{session_id前8位}.md
    ├── index.jsonl               # 每 session 一行元数据
    ├── stats.md                  # 统计层产出
    └── digests/{machine}/{tool}/{date}-{session_id前8位}.md  # 深读层产出
```

## 2. sync.sh 规范（每台机器跑）

**采集清单**：

| 来源 | 内容 | 说明 |
|------|------|------|
| `~/.claude/projects/` | 全部 jsonl | 含 subagent 子目录，保留（extract 阶段再过滤） |
| `~/.claude/` 根配置 | `settings.json`、`CLAUDE.md` | 配置演进史 = 高级篇素材 |
| `~/.codex/sessions/` | 全部 rollout jsonl | |
| `~/.codex/` 根配置 | `config.toml`、`AGENTS.md`、`history.jsonl`、`memories/` | |

**排除**：`~/.codex/` 下的 `plugins/`（vendor 依赖）、`cache/`、`sqlite/`、`browser/`、`computer-use/`、`worktrees/`、`node_repl/`、`shell_snapshots/`、`tmp/`、`log/`、`attachments/`、`pets/`、`visualizations/` 等运行态目录。

**行为**：`rsync -a` 增量拷贝 → `git add -A && git commit -m "sync {machine} $(date +%F)" && git push`。jsonl 是 append-only，增量成本低。由各机器手动跑或加 cron，后续可议。

**machines.yml**（需用户填写）：

```yaml
machines:
  - alias: mbp          # 本机，待确认
    os: macos
    role: 个人主力
    claude_dir: ~/.claude
    codex_dir: ~/.codex
  - alias: mac-2        # 待确认
    os: macos
  - alias: linux-1      # 待确认：Linux 机器上是否两个工具都装了？
    os: linux
```

## 3. extract.py 规范（主力机跑）

### Claude Code JSONL 解析规则

- 保留：`type=user` 的用户正文（跳过 tool_result）、`type=assistant` 的 text 块（跳过 tool_use / thinking）、`queue-operation enqueue`（任务初始 prompt）
- 过滤：`isSidechain=true`（subagent 子会话，打标不入主分析）
- 元数据：`sessionId`、`cwd`（→项目名）、`gitBranch`、`model`、`version`、起止时间戳

### Codex rollout JSONL 解析规则

- 保留：`session_meta`（`session_id`、`cwd`、`originator`、`cli_version`、`thread_source`）、`response_item` 中 `type=message` 的 user（input_text）/ assistant（output_text）
- 过滤：`thread_source=subagent` 的线程（如 guardian 安全审查线程）、developer/instructions 消息
- 关联：`parent_thread_id` 存在时记录父子关系

### 产出

**transcript md**（每 session 一个文件）：

```markdown
---
machine: mbp
tool: claude-code | codex
session_id: ...
project: agora
started: 2026-07-15T15:37
duration_min: 142
user_msgs: 37
assistant_msgs: 51
---
## [15:37] 用户
...
## [15:42] AI
...
```

**index.jsonl** 每行字段：`machine, tool, session_id, parent_session_id, started_at, ended_at, duration_min, project, model_or_cli, user_msgs, assistant_msgs, text_bytes, source_file`

**深浅分层阈值**：`text_bytes < 20KB` → 只进统计层；≥ 20KB → 进深读队列。

## 4. stats.py 统计维度（第 1 层产出）

- 规模：按 机器 × 工具 × 周 的 session 数、总轮次、总文本量
- 项目分布：top project by 会话数/文本量
- 时间画像：小时段分布、会话时长分布、单会话轮次分布
- 工具演进：model / cli_version 时间线（用法随版本的变化）
- **摩擦信号词频**（粗筛，用于深读优先级排序）：用户消息中「不对 / 重来 / 错了 / 停 / 别这样 / 你没听懂 / 算了」等纠正类表达的出现频次与分布

## 5. 深读 rubric（第 2 层，subagent 分批执行）

每个大会话产出一份 digest，**固定八节，不许自由发挥**：

1. **基本信息**：transcript 链接、机器/工具/项目/时长
2. **任务与结局**：任务类型（bugfix / feature / refactor / 运维 / 内容生产 / 探索问答）；结局（完成 / 部分 / 放弃）+ 判定证据
3. **prompt 模式**：用户怎么下指令——长度、结构、是否给上下文/约束/示例、单发还是迭代
4. **顺畅点**：AI 一次做对的事 + 促成条件（什么输入/配置/流程让它顺）
5. **摩擦点**：逐条列——现象 / 归因（用户输入不清 | 工具限制 | 模型能力 | 流程缺失）/ 用户如何纠正 / 几轮才收敛
6. **功能用法清单**：本会话出现的功能（plan mode、subagent、hooks、MCP、CLAUDE.md、权限配置、slash command、多会话并行、resume/continue…），标注用得对不对
7. **教学价值**：评分 1-5 / 适合层级（初 | 进 | 高）/ 可匿名化案例候选（具体瞬间，隐去业务细节）
8. **一句话总结**

执行方式：主力机上 subagent 分批读 transcript（每批 5-8 个），digest 写回 `out/digests/`。rubric 改了可以随时重跑。

## 6. 聚合层（第 3 层）

- 全部 digest 的摩擦点/顺畅点聚类 → 按频次 × 严重度排序
- 交叉对比：macOS vs Linux、Claude Code vs Codex、早期 vs 近期（用法是否进化）
- 产出 → `content/agent-cli-methodology/research.md` 的内部轨模块 + **分篇建议**（数据驱动决定初级/进阶/高级各讲什么）
- 并行外部轨：市面教程竞品盘点（工作流 2 标准动作）

## 7. 待用户确认项

1. 三台机器别名 + Linux 机器上 Claude Code / Codex 各是否安装 → 填 `machines.yml`
2. 仓库位置：`~/Work/session-lab` 是否合适
3. 深浅分层阈值 20KB 是否认可（首跑后看分布可调）
