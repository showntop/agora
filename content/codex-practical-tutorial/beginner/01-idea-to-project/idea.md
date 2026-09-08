---
title: "Agent 开发手记：从想法到项目，AI 时代“从零到一”的范式重构"
status: drafting
platform: wechat
column: "实战复盘"
target_date: null
tags: [AI产品, Codex, 产品判断, Cohunt, 做成]
heat_score: 8
series: codex-practical-tutorial
level: beginner
order: 1
primary_case: Cohunt
---

# 先决定 Cohunt 值不值得做成公开产品

## 一句话卖点

用 AI 写代码、收藏了一堆产品的人，一句话开工目录齐了，命令也能跑，仍然不敢交给别人。先写用户、不做什么、最大假设；打不中的先否。当天结果：做网站，不做登录和爬虫，用户不再自己标分栏。

## 共鸣入口

- 收藏了很多产品，还没决定自己做什么；
- 一句话交给 AI，目录很快齐了；
- 命令能跑，仍然不敢把链接发给别人。

## 核心问题

命令能跑之后，怎样先写下做不做，而不是让目录替你做决定？

## Aha

> CLI 能跑仍不能交，因为分类还在用户身上。否掉登录和爬虫，不是做小一点，是它们打不中「判断能不能被检查」。

## 本篇产物

- `docs/product/` 简报、原则、范围
- `docs/decisions/0001–0003`
- 读者可填的决定表：`assets/decision-sheet.md`

## 内容边界

不写冷启动范式、智力所有权、熵增。不把旧仓验尸当主线。不编公开网址。

## 下一篇转场

决定是继续。下一刀谈怎么做：任务怎么写、路怎么拆、型怎么选，把一句决定做成能打开的页面。
