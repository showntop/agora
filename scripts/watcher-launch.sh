#!/usr/bin/env bash
# Agora watcher 的 launchd 启动 wrapper。
#
# 作用：
# 1. cd 到仓库根（launchd 默认工作目录是 /，且含空格路径在某些 macOS 版本触发 EX_CONFIG）
# 2. 找到正确的 python3（feedparser 装的那个），跑 watcher.py
#
# 为什么用 wrapper 而不是 plist 直接调 python：
# 仓库可能在 ~/Documents 下（受 macOS TCC 保护），launchd 主进程打不开 Documents 里的
# 日志文件 → EX_CONFIG 78。用 /bin/bash 调本脚本、并给 /bin/bash 授权"完全磁盘访问"后，
# bash 能访问 Documents。日志本身放 ~/Library/Logs/agora/（无 TCC 限制）。
#
# 授权步骤（必做）：见 scripts/setup.sh 输出的提示，或 docs/Obsidian工作台自动化.md。
set -euo pipefail

# cd 到仓库根（脚本所在目录的上一级）—— 自动定位，不硬编码路径
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# 找 python3：优先仓库依赖装的那个。$PYTHON 由 setup.sh 通过环境变量传入；
# 没有就用 PATH 里的 python3（launchd plist 会把 miniconda/bin 加进 PATH）。
PYTHON="${PYTHON:-$(command -v python3 || true)}"
if [[ -z "$PYTHON" ]]; then
  echo "找不到 python3，请用 setup.sh 安装" >&2
  exit 1
fi

# 注入 .env 里的 ANTHROPIC_* 变量（claude -p 在 launchd 沙箱里读不到登录态，
# 用 API key + 自定义 base URL 走兼容端点如智谱 BigModel）。只导出 ANTHROPIC_ 开头的。
ENV_FILE="$ROOT/.env"
if [[ -f "$ENV_FILE" ]]; then
  while IFS='=' read -r key value; do
    # 跳过注释/空行；只导出 ANTHROPIC_ 开头
    [[ "$key" =~ ^[[:space:]]*# ]] && continue
    [[ -z "$key" ]] && continue
    if [[ "$key" == ANTHROPIC_* ]]; then
      # 去掉值两端引号
      value="${value#\"}"; value="${value%\"}"
      value="${value#\'}"; value="${value%\'}"
      export "$key=$value"
    fi
  done < "$ENV_FILE"
fi

# -u 看实时日志（无缓冲），launchd 会捕获 stdout/stderr 到 ~/Library/Logs/agora/
exec "$PYTHON" -u "$ROOT/scripts/watcher.py" --interval 60
