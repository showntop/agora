---
title: "Agent 开发手记：第一版走通了，下一轮改什么"
status: drafting
platform: wechat
column: "实战复盘"
target_date: null
tags: [AI产品, Codex, 迭代, Cohunt, 做成]
heat_score: 8
series: codex-practical-tutorial
level: beginner
order: 3
primary_case: Cohunt
---

# 第一版走通了，下一轮改什么

## 一句话卖点

本机能走完之后，下一轮不是加功能。把缺口写回测试、Prompt 和范围，再走同一条路。当天：四条写回；公开网址、真人试用、真实模型空着。

## 共鸣入口

- 走通之后不知道下一刀砍哪里，手伸向加功能；
- 事故留在聊天记录里，下一会话又犯；
- 没有真实用户，以为体验没法挖。

## 核心问题

第一版交出来之后，工程怎么转一圈，体验从哪来，空着的格子怎么接？

## Aha

> 迭代不是加功能。是把上一轮露出来的缺口，写回测试、Prompt 和范围，再走同一条路。

## 本篇产物

- 四条写回：空请求文案、无来源单测、诱导结论 eval、范围 Skill
- 仍空着的格子：公开网址、真人试用、真实模型
- 验收脚本：`docs/test/acceptance.md`

## 内容边界

不编公开网址。不编用户访谈。不把阶段二的组织复用、阶段三的放权提前写进这篇。空格空着。

## 下一篇转场

阶段一还差公开地址和真人试用。补上之后，才有资格问：下一次还要重新解释一遍吗？
