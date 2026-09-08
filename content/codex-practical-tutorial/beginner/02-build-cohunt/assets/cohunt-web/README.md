# Cohunt

把产品想法和原始材料，收成一份能检查的判断。系统分类事实、推断和未知，不宣布值不值得做。

这是《一个人用 AI，把想法做成产品》阶段一的公开 V1。CLI 教学原型已归档在 `../cohunt/`。

## 本地运行

需要 Node 20+。真实分析需要 OpenAI-compatible 密钥。

```bash
cp .env.example .env.local
# 填 OPENAI_API_KEY；可改 OPENAI_BASE_URL 和 OPENAI_MODEL
npm install
npm run dev
```

打开 `http://localhost:3000`。只想看界面、不调模型：

```bash
COHUNT_MOCK=1 npm run dev
```

## 测试

```bash
npm test
npm run build
```

Eval 用例见 `evals/cases.md`。有密钥时再记 `evals/results/`。

## 范围

做：粘贴想法和材料、示例、来源追溯、复制导出、证据不足与失败态。  
不做：账号、支付、爬虫、数据库、替用户下商业结论。

原则和决策在 `docs/`。
