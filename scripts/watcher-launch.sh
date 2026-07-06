#!/usr/bin/env bash
# Agora watcher 的 launchd 启动 wrapper。
#
# 为什么需要它：仓库在 ~/Documents 下，macOS TCC 隐私保护阻止 launchd 守护进程
# 直接访问 Documents。需要给"完全磁盘访问"权限——但授权对象必须是一个明确的可执行
# 文件，所以用这个 wrapper。授权这个文件后，它 cd 进仓库再跑 watcher.py。
#
# 授权步骤（必做，否则 watcher 起不来）：
#   系统设置 → 隐私与安全性 → 完全磁盘访问 → 点 + → 选这个文件：
#     /Users/denny/Documents/Obsidian Vault/agora/scripts/watcher-launch.sh
#   （如果加不上 .sh，把"终端"或 /bin/bash 加进去也行）
#
# 这个脚本本身不做事，只是确保工作目录正确后启动 watcher。
set -euo pipefail

# cd 到仓库根（脚本所在目录的上一级）
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

# 用 miniconda 的 python（feedparser 装在这）。带 -u 看实时日志。
exec /Users/denny/miniconda3/bin/python3 -u "$ROOT/scripts/watcher.py" --interval 60
