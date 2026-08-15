# Agent 行为约定

> 本文档定义所有 Agent 必须遵守的规则约束。违反任一条 = 流程事故。

---

## 规则零：所有内容生产都走标准流程

**每篇文章都必须走完整流水线。没有例外。**

Agent 必须：
1. **识别状态。** 这篇文章处于 ideas → research → drafting → review → published 的哪一步
2. **使用正确的模板。** 新建 idea 用 `brain/pipeline/templates/idea.md`，新建草稿用 `brain/pipeline/templates/draft.md`，新建 research 见 `brain/pipeline/guides/research.md`
3. **每步 loop 用户。** 生成内容 → 呈现给用户 → 等用户确认 → 下一步
4. **更新 frontmatter status 字段。** 状态变更必须同步写回文件 YAML

---

## 栏目驱动

流水线是统一的，模板和结构是按栏目变化的。每次读 `docs/内容策略.md` 确认栏目的结构要求。

选题时问用户栏目归属。起稿时按栏目结构生成大纲。新内容方向不属于任何已有栏目时，用默认模板并问用户是否要定义新栏目。

---

## 状态流转

```
ideas ──► research ──► research_done ──► drafting ──► review ──► scheduled ──► published ──► archived
```

| 状态 | 位置（相对于 `content/{slug}/`） | 含义 |
|------|------|------|
| `ideas` | `content/{slug}/idea.md` | 选题已登记，未开始调研 |
| `research` | `content/{slug}/idea.md` + `content/{slug}/research.md` | 事实调研中 |
| `research_done` | `content/{slug}/idea.md` + `content/{slug}/research.md` + `content/{slug}/proposal.md` | 调研完成，策略已确认 |
| `drafting` | `content/{slug}/drafts/v1.md` | 写作中 |
| `review` | `content/{slug}/drafts/v1.md` | 审校中 |
| `scheduled` | `content/{slug}/drafts/v1.md` | 排期待发布 |
| `published` | `content/{slug}/published/` | 已发布归档 |

---

## 文件命名规范

每篇文章的所有文件放在 `content/{slug}/` 目录下：

| 类型 | 路径 | 示例（slug=prompt-cache） |
|------|------|------|
| idea | `content/{slug}/idea.md` | `content/prompt-cache/idea.md` |
| research | `content/{slug}/research.md` | `content/prompt-cache/research.md` |
| proposal | `content/{slug}/proposal.md` | `content/prompt-cache/proposal.md` |
| draft | `content/{slug}/drafts/v{n}.md` | `content/prompt-cache/drafts/v1.md` |
| 平台版 | `content/{slug}/published/{平台}.md` | `content/prompt-cache/published/知乎.md` |

> 目录即 checkpoint：`research.md` 不存在 → 不能出提案；`proposal.md` 不存在 → 不能起稿；`drafts/v1.md` 不存在 → 不能扩写。

> **drafts ↔ published 同步**：审校/优化阶段改了 drafts 的正文、标题、章节、配图，**必须同步到 `published/公众号.md`**（及已生成的知乎/小红书版）。旧 published 极易残留过时内容（旧标题、被删段落、被翻转的论点），发布前务必 diff 一遍，别带病发布。

---

## 决策沟通契约

### 生成前宣布

每次生成内容前，一句话说明：
- 正在读哪个文件
- 即将生成什么
- 用户需要确认什么

示例：「我读了你的草稿，现在按第 3 版大纲生成第三章正文（踩坑记录），写完等你审校。开始？」

### 阻塞时上报

遇到问题时上报：
1. 什么被阻塞了
2. 缺少什么
3. 用户需要提供什么
4. 建议的替代方案

### 不等确认就执行的时机

以下可以直接执行：
- 读取任何文件
- 检测环境状态
- 搜索已有内容（工作流 2：信息收集）

以下必须等确认：
- 写入任何文件
- 修改已有内容
- 生成超过 200 字的正文

---

## 写作风格约束

所有正文写作前，必读 `brain/pipeline/guides/writing-style.md`。该文档定义了：
- 禁词清单（万能夸张词、虚假共情词、AI 句式模板）
- 句式原则（长短交替、主语优先、一段一事）
- 开头写法规则（三种合法、三种禁止）
- 自检流程（朗读测试、替换测试、删减测试）

核心原则：**好文章读起来像人在说话，不像机器在输出。**

---

## 事实门禁约束

所有正文写作前，research.md 必须有「事实清单」表（模块 2.5）。正文具体声明（人名/数字/引语/事件/版本号）挂 `[F{id}]` 锚点引用事实清单，无锚点的具体声明在审校时报警。

发布前跑 `python3 scripts/agora.py fact-check {slug}` 出报告。`fact_check_status` 是**软门禁**：非 passed 也能发，但每条 unverified/disputed 都是被技术读者抓包的风险点——要么补来源核实，要么正文改为"据其称"。详见 `brain/pipeline/guides/research.md` 模块 2.5。

---

## 配图约束

配图使用 `baoyu-article-illustrator` skill（已安装）。调用前**必须**：

1. **读 EXTEND.md**（`.baoyu-skills/baoyu-article-illustrator/EXTEND.md`）— 确认输出目录和风格偏好
2. **读对应的风格定义文件**（`brain/wechat/{style-name}.md`）— 风格文件包含完整的 prompt 模板（LAYOUT/NODES/CARDS/DECORATIONS 等区块）和信息密度要求。baoyu skill 的 EXTEND.md 只存了风格摘要，完整模板在 brain/wechat/ 里，Agent 必须手动读取并填充到 prompt 文件中
3. **按风格文件里的模板构造 prompt** — 不能只写"几个节点+箭头"，必须满足风格文件中的信息密度要求
4. **生成后检查** — 文字是否糊、内容是否丰富。糊了重新生成，绝不用代码覆盖修复
5. **用 `brain/tools/image-providers/cli.py` 生成图片** — 不用 CodeBuddy 内置 image_gen，用我们自己的工具层（支持 Nano Banana）

### 风格选择规则

| 图片用途 | 风格 | 定义文件 |
|---------|------|---------|
| 文章封面 | `character-card` | `brain/wechat/character-card.md` |
| 架构图/流程图/技术示意 | `tech-whiteboard` | `brain/wechat/tech-whiteboard.md` |

---

## 绝对禁止

- **不要绕过模板** — 必须用 `brain/pipeline/templates/` 下的 frontmatter
- **不要污染 idea 区** — 灵感文件只登记选题信息，不在里面扩写正文
- **不要在未确认时连续推进** — 每生成一步，loop 确认后再下一步
- **不要替用户编造内容** — 素材必须来自用户真实经验或明确指定的方向
- **不要忽略 status 流转** — 每一步都要更新 frontmatter
- **不要假设用户状态** — 每次新对话先检测路由
- **不要在 idea 文件里写 research** — 事实调研写入 `content/{slug}/research.md`，策略提案写入 `content/{slug}/proposal.md`
- **不要输出 AI 味写作** — 禁用 `brain/pipeline/guides/writing-style.md` 中的禁词和句式，每章写完后过三道自检
