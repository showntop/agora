---
name: cohunt-build
description: Implements or changes the Cohunt Web V1 product without expanding scope. Use when editing the Next.js app, prompts, evals, or docs in this repository.
---

# Cohunt 开发

## Instructions

1. Read `docs/product/scope.md` and `docs/product/principles.md` before adding a feature.
2. V1 does not get accounts, payments, crawlers, or a database.
3. Treat prompts as source. Change `prompts/analyze.v1.md` and `prompts/CHANGELOG.md` together.
4. After changing classification rules, add or update a case in `evals/`.
5. Keep secrets in `.env.local`. Never log API keys.
6. If the requested work is outside scope, stop and ask.

## Examples

Allowed: fix source-chip highlighting, add an eval case, tighten rate limits.  
Not allowed: add login, Stripe, or a crawl worker because it would look more complete.
