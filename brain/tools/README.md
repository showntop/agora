# brain.tools — Agora 工具层

> 本目录放可复用的技术工具实现。被 skill 层或 Agent 直接调用。

## image-providers/ — 图片生成 Provider

支持三家 AI 图片模型，统一接口：

| Provider | 模型 | 成本 | 质量 | 速度 |
|----------|------|------|------|------|
| `google` | Gemini 2.5 Flash Image (Nano Banana) | ~$0.02 | ⭐⭐⭐⭐ | ⚡最快 |
| `openai` | DALL·E 3 | ~$0.04 | ⭐⭐⭐⭐⭐ | 中等 |
| `replicate` | Flux Schnell | ~$0.003 | ⭐⭐⭐ | 快 |

### 文件结构

```
image-providers/
├── base.py              ← ImageProvider 抽象接口
├── config.py            ← .env 配置加载
├── google_gemini.py     ← Nano Banana
├── openai_dalle.py      ← DALL·E 3
├── replicate_flux.py    ← Flux
└── cli.py               ← 统一 CLI 入口
```

### 快速开始

```bash
# 1. 安装依赖
pip install google-genai     # Google Gemini
pip install openai           # OpenAI DALL·E
pip install replicate        # Replicate Flux

# 2. 配置 .env
cp .env.example .env
# 编辑 .env 填入真实 API Key（.gitignore 已保护 .env）

# 3. 生成图片
python -m brain.tools.image-providers.cli \
  --provider google \
  --prompt "A clean tech illustration of an AI agent loop cycle" \
  --output assets/cover.png \
  --width 1536 --height 1024
```

### 配置说明

所有敏感配置通过 `.env` 管理（从 `.env.example` 复制）：

```bash
# Google Gemini (Nano Banana) — 推荐
GEMINI_API_KEY=sk-xxx
GEMINI_MODEL=gemini-2.5-flash-image
# GEMINI_BASE_URL=    # 自定义端点/代理（可选）

# OpenAI DALL·E 3
OPENAI_API_KEY=sk-xxx
OPENAI_MODEL=dall-e-3
# OPENAI_BASE_URL=     # 自定义端点/代理（可选）

# Replicate Flux
REPLICATE_API_KEY=r8_xxx
REPLICATE_MODEL=black-forest-labs/flux-schnell

# 默认 provider
DEFAULT_IMAGE_PROVIDER=google
```

**加载顺序**（优先级从高到低）：
1. 系统环境变量（`export` 的）
2. 项目根目录 `.env`
3. `~/.agora/.env`

**自定义端点**：设置 `GEMINI_BASE_URL` 或 `OPENAI_BASE_URL` 来使用代理/中转。

### 调用方式

**CLI**：
```bash
python -m brain.tools.image-providers.cli \
  --provider google \
  --prompt-file prompts/01-cover.md \
  --output assets/01-cover.png \
  --width 1536 --height 1024
```

**Python**：
```python
from brain.tools.image-providers.google_gemini import GoogleGeminiProvider

provider = GoogleGeminiProvider.from_config()
provider.generate(ImageRequest(...))
```

**Skill 层**：baoyu-article-illustrator（已安装）通过 CLI 调用工具层。
