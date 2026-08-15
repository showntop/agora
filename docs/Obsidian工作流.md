# Obsidian 工作流设计

> Obsidian 作为整个项目的**内容中枢 + 知识库 + CRM**，所有信息在这里汇聚和流转。

---

## 一、仓库结构设计

```
agora/
├── 00_总览.md                 ← 项目总纲
├── 10_内容策略.md             ← 选题与栏目
├── 20_Obsidian工作流.md       ← 本文件
├── 30_Agent自动化.md          ← Agent 嵌入方案
├── 40_获客与变现.md           ← 商业闭环
├── 50_执行路线图.md           ← 6个月计划
│
├── content/                   ← 内容工厂
│   ├── ideas/                 ← 灵感碎片（快速捕捉）
│   ├── drafts/                ← 写作中的草稿
│   ├── published/             ← 已发布归档
│   └── templates/             ← 文章模板
│
├── brain/                     ← 知识沉淀
│   ├── cases/                 ← 项目案例库
│   ├── tools/                 ← 工具测评笔记
│   └── prompts/               ← Prompt 模板库
│
├── leads/                     ← 线索管理
│   ├── contacts/              ← 联系人
│   └── pipeline/              ← 销售管道
│
├── analytics/                 ← 数据看板
│   └── 每周复盘/              ← 按周存档
│
└── assets/                    ← 图片/附件
```

---

## 二、内容生产流水线

### 状态流转
```
Ideas → Drafting → Review → Scheduled → Published → Archived
  ↓        ↓         ↓         ↓           ↓           ↓
灵感捕捉  写作中   审校中   排期待发   已发布      归档复盘
```

### 每篇文章用到的模板
- **灵感捕捉模板**：标题、一句话核心、热度评估
- **文章草稿模板**：元数据 + 大纲 + 正文 + TO-DO
- **发布检查清单**：排版、SEO、CTA、多平台适配

### Obsidian 核心插件推荐

| 插件 | 用途 |
|------|------|
| **Dataview** | 自动汇总选题看板、发布统计 |
| **Templater** | 一键插入文章模板 |
| **Calendar** | 内容日历视图 |
| **Kanban** | 内容管线看板 |
| **QuickAdd** | 快速捕捉灵感/添加线索 |
| **Git** | 版本控制 + 多设备同步 |

---

## 三、内容日历实现（Dataview）

在 `content/` 目录中，每篇草稿用 frontmatter 标记：

```yaml
---
title: "用 Agent 自动生成周报"
status: drafting       # ideas/drafting/review/scheduled/published
platform: wechat       # wechat/zhihu/xiaohongshu
column: 实战复盘        # 所属栏目
target_date: 2026-06-29
tags: [agent, automation, prompt]
heat_score: 8          # 1-10 选题热度
---
```

然后用 Dataview 查询做内容看板：

```dataview
TABLE title, status, target_date, platform
FROM "content/drafts"
WHERE status != "published"
SORT target_date ASC
```

---

## 四、线索管理流程

```
用户接触内容
  ↓
添加微信/公众号留言/私信
  ↓
记入 leads/contacts/  （用 QuickAdd 快速录入）
  ↓
打标签：意向程度 / 需求方向 / 来源渠道
  ↓
定期用 Dataview 回顾未跟进线索
```

联系人模板 frontmatter：
```yaml
---
name: "张三"
source: "知乎私信"       # 来源渠道
intent: "高"             # 高/中/低
needs: ["Agent 开发", "企业内训"]
contacted: false
date: 2026-06-24
---
```

---

## 五、每周复盘模板

每周六执行，存入 `analytics/每周复盘/`：

```markdown
# 周复盘 - 2026年第X周

## 发布情况
- 公众号：X篇，阅读量X，新增关注X
- 知乎：X篇，阅读量X，新增关注X
- 小红书：X条，曝光X，新增关注X

## 线索情况
- 新增线索：X条
- 有效对话：X条
- 转化：X个

## Agent 使用
- 本周用到 Agent 的环节：
- 节省时间估算：
- 待优化点：

## 下周计划
- 选题：[[xxx]]
- 其他：
```

---

## 六、与 Agent 的协作点

| 环节 | Obsidian 中的动作 | Agent 的介入 |
|------|------------------|-------------|
| 灵感捕捉 | QuickAdd 创建 idea 笔记 | Agent 推送热点选题 |
| 大纲生成 | 打开草稿模板 | Agent 读取标题生成 3 版大纲 |
| 初稿写作 | 在大纲下扩充 | Agent 按大纲逐段生成 + 人工修改 |
| 多平台改写 | 完成公众号版 | Agent 生成知乎/小红书版 |
| 发布排期 | 更新 frontmatter | Agent 按排期提醒 |
| 数据复盘 | 录入数据 | Agent 抓取各平台数据生成周报 |

> Agent 详细方案见 [[Agent自动化]]，日常流程见 [[使用教程]]
