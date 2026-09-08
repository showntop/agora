# 模型与工具选型

日期：2026-09-08

## 候选

| 方案 | 好处 | 代价 | 结果 |
|---|---|---|---|
| 浏览器直连模型 | 实现快 | 密钥进前端 | 否决 |
| 服务端 OpenAI-compatible | 可换国内/国际模型，密钥不离开服务器 | 要自备 Key | 采纳 |
| 只做规则分类，不调模型 | 测试稳 | 用户仍要自己标注，退回 CLI | 否决 |
| LangChain / 多 Agent | 看起来完整 | V1 一件事用不上 | 否决 |

## 采用

Next.js 服务端路由调用 OpenAI-compatible API。模型名由 `OPENAI_MODEL` 配置，默认 `gpt-4o-mini`，可换成 Groq、DeepSeek、智谱等兼容接口。

本地无 Key 时可用 `COHUNT_MOCK=1` 跑通界面和校验，不冒充真实分析。

## Prompt

当前：`prompts/analyze.v1.md`。输出必须是可被 Zod 校验的 JSON。后处理丢掉对不上编号的事实。
