---
version: 1

watermark:
  enabled: false
  content: ""
  position: bottom-right

# 默认风格：技术插图用手绘白板风
preferred_style:
  name: agora-tech-whiteboard
  description: "手绘白板风技术架构图，马卡龙柔色圆角节点，中英双语标签。详见 brain/styles/agora-tech-whiteboard.md"

language: zh

# 输出到文章目录下的 assets/（自包含，drafts/ 和 published/ 下引用路径统一为 ../assets/）
default_output_dir: same-dir

preferred_image_backend: agora-cli

generation_batch_size: 4

custom_styles:
  - name: agora-tech-whiteboard
    description: "手绘白板风技术架构图。圆角矩形节点 + 马卡龙柔色填充 + 中英双语标签 + 实线/虚线箭头 + 虚线分区框。大量留白，像精心整理的工程白板照片。"
    color_palette:
      primary: ["#4A90D9", "#B19CD9", "#F4A6B8", "#7FC8A9"]
      background: "#FFFFFF"
      accents: ["#F5D76E", "#5B7C99"]
    visual_elements: "圆角矩形节点、马卡龙柔色填充、中英双语标签、实线箭头(主链路)+虚线箭头(反馈)、浅灰虚线分区框带层名标注、简洁线性图标、大量留白"
    typography: "清晰中文无衬线 + 英文小字注释"
    best_for: "Agent 架构图、多 Agent 流程、技术演进时间线、系统 pipeline"

  - name: agora-character-card
    description: "角色卡/便签拼贴风封面。中心拟人化主视觉 + 四周胶带贴住的圆角卡片/便签 + 暖色手账感 + 红色手绘箭头标重点。"
    color_palette:
      primary: ["#3D3228", "#E8553A", "#D4A24E"]
      background: "#FAF6F0"
      accents: ["#F5E6A8", "#8FBC8F"]
    visual_elements: "中心拟人角色主视觉、四周胶带贴住的圆角照片/便签卡片、手写感标签、红色手绘箭头、星标评分、生活化图标点缀、轻微旋转的手账拼贴布局"
    typography: "手写感中文标题 + 标签"
    best_for: "文章封面、概念拟人化、有故事感的话题"
---

# Agora 配图偏好

## 风格选择规则

| 图片用途 | 用哪个风格 |
|---------|-----------|
| 文章封面 | `agora-character-card`（角色卡拼贴风） |
| 架构图/流程图/技术示意 | `agora-tech-whiteboard`（手绘白板风） |

风格完整定义见 `brain/styles/`。

## 输出目录

所有配图输出到 `content/assets/{topic-slug}/`，markdown 引用路径为相对文章的 `../assets/{topic-slug}/NN-xxx.png`。

## 后端

使用 `agora-cli`：`python -m brain.tools.image-providers.cli`，默认 provider 为 Nano Banana。
