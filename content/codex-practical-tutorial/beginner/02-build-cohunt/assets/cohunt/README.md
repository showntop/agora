# Cohunt CLI 教学原型（已归档）

> 2026-09-08 起不再作为阶段一主交付。公开产品是同目录下的 Web V1：`../cohunt-web/`。本仓库只作「命令能跑 ≠ 别人能用」的对照。

# Cohunt 教学版

输入一个产品想法和一组固定摘录，输出一份需求卡：事实、推断、未知分开，带来源编号，文末给机会假设和七天验证计划。

系统提供判断材料，不宣布「值得做」。

本轮不做：实时采集、登录、网页、监控、导出。

源码在 `cohunt/`：读入想法和摘录、生成需求卡、命令行入口。MIT 许可，见 `LICENSE`。

## 怎么跑

需要 Python 3.9+。无第三方依赖。

```text
python -m cohunt idea.md samples/
```

空目录会失败：

```text
mkdir empty-samples
python -m cohunt idea.md empty-samples
# 缺少样本，无法判断
```

跑测试：

```text
python -m unittest discover -s tests
```

## 源码结构

```text
cohunt/                 Python 包
├── models.py           想法、摘录、需求卡
├── loader.py           读 idea.md 和 samples/
├── card.py             分栏、渲染需求卡
├── cli.py              命令行
└── __main__.py         python -m cohunt
tests/test_cohunt.py    空样本、S3 进未知、来源编号
```

## 摘录怎么写

`samples/` 下每个 `.md` 一份摘录，开头用三行元信息：

```text
编号：S1
来源：https://example.com/thread/1
分栏：事实
```

`分栏` 只能是 `事实`、`推断` 或 `未知`。教学版先把分栏做成可运行的结构；分类可以人标，也可以以后交给模型。

## 和完整愿景的关系

六个阶段（自我评估、发现、验证、判断、监控、扩展）仍是愿景。这个仓库只做一件事：给定想法和来源，能不能产出可检查的判断。
