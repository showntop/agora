---
title: "为什么我放弃 LangChain，自己用 Go 撸了 llmack"
status: proposed
platform: wechat
column: "Agent 实战复盘"
target_date: 2026-07-12
tags: [LangChain, llmack, Go, LLM框架, 一人公司, 架构决策, 抽象债]
heat_score: 9
source: "_inbox/candidates-2026-07-05.md#候选2"
---

# 为什么我放弃 LangChain，自己用 Go 撸了 llmack

## 一句话卖点

用我自己的 `llmack`（Go 实现的 LLM 全栈框架，集成多模型路由、缓存、工程化能力）对标 Octomind 那篇"Why we no longer use LangChain"——讲清楚一人公司 / 独立开发者场景下，重型 LLM 框架的抽象债到底在哪、什么时候该用现成框架、什么时候自己造轮子更划算。

## 热度评估
- **搜索量**："LangChain 替代""LangChain 太重""LLM 框架选型"在中文技术圈持续有讨论热度；Octomind 原文 HN 480 分并被广泛引用。
- **竞品覆盖**：中文圈大量"LangChain 入门""LangChain vs LlamaIndex"的横向对比文，但**几乎没有人用自己的框架代码、从工程化取舍角度写**——大多是概念科普或翻译。
- **我的独特视角**：我有 `showntop/llmack`（★19，Go）这个真实项目作为佐证——不是空谈"LangChain 好不好"，而是"我在造轮子时做了哪些和 LangChain 相反的设计决策、为什么"。独家素材，全网只有我能写。

## 差异化切入点（待 proposal 阶段精化）
- **冲突点**：LangChain 的"万物皆抽象"（Chain/Agent/Tool/Memory 层层封装）vs 一人公司场景需要的"薄、可控、可调试"。
- **去 buzzword 后剩什么**：LLM 应用框架在"开发效率"和"运行时可控性/成本"之间的取舍清单。
- **读者能一句话转述**："独立开发者选 LLM 框架前，先看这篇取舍清单。"
