# scripts · 说明

> 本仓库已改为**纯 Obsidian 插件方案**（Copilot 自主 Agent + QuickAdd + Templater + Dataview），日常内容生产不需要在电脑上跑任何脚本，Mac/手机端通用。
>
> 核心流程命令见 [[使用教程]]。

## 现存脚本（仅辅助，非主流程）

| 脚本 | 用途 | 是否需要 |
|------|------|---------|
| `proxy.py` | CORS 代理：Obsidian 插件 → 自定义中转 `zxcs99.cn`，给 Text Generator 用 | 仅当用 Text Generator 走中转时启动，否则可忽略 |
| `test_api.py` | DeepSeek API 连通性测试 | 排查问题时用 |

> 📌 **配图工具已迁移到 `brain/tools/image-providers/`**（工具层），配图业务逻辑由 `baoyu-article-illustrator` skill（已安装）负责。详见 `brain/tools/README.md`。
