# Contributing

改功能前先读 `docs/product/scope.md`。V1 不加账号、支付、爬虫或数据库。

改分类规则时同时改 `prompts/analyze.v1.md`、`lib/analysis/prompt.ts` 和 `evals/cases.md`。

```bash
npm test
npm run eval
npm run build
```
