---
name: wechat
description: 公众号文章创作。覆盖从大纲到正文、迭代优化、配图、发布的完整流程。基于栏目驱动结构，不同栏目用不同语气和模板。配图使用 Agora 专属风格（角色卡 / 技术白板）。适用于实战复盘、Agent 拆解、工具测评、Prompt 工程、行业思考等栏目。
---

# 公众号文章创作

> 公众号是 Agora 的主阵地。工作流 1-7、9（选题 → research → 大纲+标题 → 正文 → 迭代优化 → 配图 → 发布）都在此 skill 范围内。
> 基础流水线（idea/research/draft 模板、写作方法论、标题方法论）在 `brain/pipeline/` 下，所有平台共用。本 skill 只定义公众号专属规则。

---

## 何时用

- 工作流 1-7、9（见 `brain/workflows.md`）
- 用户说「写文章」「起稿」「扩写」「配图」「发布」时
- 分发时生成公众号版（工作流 8 的公众号分支）

---

## 知识结构

```
brain/wechat/
├── SKILL.md              ← 本文件（入口 + 公众号专属规则）
├── character-card.md     ← 封面配图风格（角色卡 / 便签拼贴）
└── tech-whiteboard.md    ← 技术配图风格（手绘白板）

brain/pipeline/           ← 基础流水线（所有平台共用）
├── templates/            ← idea / draft / publish-checklist 模板
└── guides/               ← 写作方法论（禁词、句式、标题七要素、research 方法论）
```

---

## 栏目驱动

公众号内容按栏目组织，不同栏目有不同的语气定位和结构要求。每次起稿前读 `docs/内容策略.md` 确认栏目。

### 各栏目默认语气

| 栏目 | 正式度 | 温度 | 人称 |
|------|--------|------|------|
| 实战复盘 | 中 | 冷静 + 具体 | 第一人称「我」 |
| Agent 拆解 | 中偏高 | 冷静 + 具体 | 第一/三人称 |
| 工具测评 | 中偏高 | 冷静 | 第一人称「我测了」 |
| Prompt 工程 | 中 | 冷静 | 第一/二人称 |
| 行业思考 | 中 | 冷静 > 热烈 | 第一人称「我认为」 |

> 详细写作风格约束（禁词、句式、开头写法、自检流程）见 `brain/pipeline/guides/writing-style.md`。

---

## 标题

公众号标题 13-20 字，重冲突感 + 人物/事件驱动。标题生成流程见 `brain/pipeline/guides/title.md`（七要素 + 锚点规则 + 按栏目推荐公式）。

---

## 配图

配图使用 `baoyu-article-illustrator` skill + Agora 专属风格定义。调用前**必须**读对应的风格文件——风格文件包含完整 prompt 模板和信息密度要求。

| 图片用途 | 风格 | 定义文件 |
|---------|------|---------|
| 文章封面 | `character-card` | `brain/wechat/character-card.md` |
| 架构图/流程图/技术示意 | `tech-whiteboard` | `brain/wechat/tech-whiteboard.md` |

配图约束详见 `brain/conventions.md`「配图约束」章节。图片生成工具见 `brain/tools/image-providers/`。

---

## 发布检查

发布前过 `brain/pipeline/templates/publish-checklist.md` 的公众号检查项：
- 排版（段落间距、代码块、引用）
- 封面图（16:9，带标题文字）
- 摘要（120 字以内，有钩子）
- 文末 CTA
- 话题标签
- 定时/立即发布
