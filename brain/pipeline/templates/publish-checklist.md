---
title: "发布检查清单"
type: checklist
---

# 发布检查清单

## 🔴 事实门禁（所有平台发布前先看 · 软门禁，提示不阻塞）

> 跑 `python3 scripts/agora.py fact-check {slug}` 出报告。重点看：
- [ ] 正文引用的事实无 `unverified` / `disputed`（红标项已核实，或正文改为"据其称"）
- [ ] research.md 事实清单一级来源占比 ≥ 50%
- [ ] 正文具体声明（人名/数字/引语/事件）都挂了 `[F{id}]` 锚点

> 软门禁：`fact_check_status ≠ passed` 也能发，但每条 ⚠️ 都是被技术读者抓包的风险点。

## 📊 数据回填（发布后 24-72h 内填，周六 ritual 统一跑）

> 发布后把平台数据回填到 `published/{平台}.md` 的 frontmatter。命令：
> `python3 scripts/agora.py sync-metrics {slug} {平台} --views N --likes N --comments N --favorites N --shares N --followers-delta N`

- [ ] `platform_url`（真实发布链接）
- [ ] `views` / `likes` / `comments` / `favorites` / `shares` / `followers_delta`
- [ ] status 推进到 `measured`（sync-metrics 自动设置）

> 这些字段是 weekly-report 爆款归因和 topic-scoring 权重校准的输入——不回填，数据闭环就断。

## 公众号
- [ ] 排版检查（段落间距、代码块、引用）
- [ ] 封面图（16:9，带标题文字）
- [ ] 摘要（120 字以内，有钩子）
- [ ] 文末 CTA（关注/加微信/资料领取）
- [ ] 话题标签
- [ ] 原文链接（知乎/网站）
- [ ] 定时发布 or 立即发布

## 知乎
- [ ] 选择合适的提问插入
- [ ] 开头引导关注公众号
- [ ] 话题标签（≤5 个）
- [ ] 代码块格式检查

## 小红书
- [ ] 拆成 3-5 张卡片
- [ ] 每张卡片有吸睛标题
- [ ] 正文 emoji + 数字 + 短句
- [ ] 评论区置顶引导
- [ ] 话题标签（≤10 个）
