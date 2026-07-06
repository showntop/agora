#!/usr/bin/env bash
# Agora 一键安装 / 卸载脚本。
#
# 用法：
#   bash scripts/setup.sh             # 安装 watcher 常驻 + 自检
#   bash scripts/setup.sh --uninstall # 卸载
#
# 做的事：
#   1. 检测 python3 / claude / 依赖（feedparser pyyaml requests），缺啥装啥
#   2. 用真实路径生成 ~/Library/LaunchAgents/com.agora.watcher.plist
#      （含 PATH 环境变量——解决 launchd 默认 PATH 找不到 claude 的坑）
#   3. launchctl load（会触发 macOS 授权弹窗，你点同意）
#   4. 跑自检：watcher 能扫 + claude headless 能调起
#
# 这个脚本本身不做任何需要 root 的操作；launchctl load 在某些 macOS 版本会弹授权。
set -euo pipefail

# ─── 颜色 ───
GREEN=$'\033[32m'; YELLOW=$'\033[33m'; RED=$'\033[31m'; BLUE=$'\033[34m'; NC=$'\033[0m'
ok()    { echo "${GREEN}✓${NC} $1"; }
warn()  { echo "${YELLOW}⚠${NC}  $1"; }
err()   { echo "${RED}✗${NC} $1"; }
step()  { echo "${BLUE}▶${NC} $1"; }

# ─── 定位仓库根（脚本可能在 scripts/ 下，也可能被别处调用）───
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [ -f "$SCRIPT_DIR/watcher.py" ]; then
  ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
else
  err "找不到 watcher.py，请在仓库内运行。当前: $SCRIPT_DIR"
  exit 1
fi
LABEL="com.agora.watcher"
PLIST="$HOME/Library/LaunchAgents/${LABEL}.plist"

echo "${BLUE}════════════════════════════════════════════${NC}"
echo "${BLUE}  Agora 自动化安装器${NC}"
echo "${BLUE}════════════════════════════════════════════${NC}"
echo "仓库根: $ROOT"
echo ""

# ─── 卸载分支 ───
if [[ "${1:-}" == "--uninstall" ]]; then
  step "卸载 watcher"
  if launchctl list "$LABEL" &>/dev/null; then
    launchctl unload "$PLIST" 2>/dev/null || true
    ok "已停止 watcher"
  else
    warn "watcher 未在运行"
  fi
  rm -f "$PLIST"
  ok "已删除 $PLIST"
  echo ""
  echo "卸载完成。仓库内容（content/, scripts/）未动，随时可重装。"
  exit 0
fi

# ─── 1. 检测 python3 ───
step "检测 Python3"
PYTHON="$(command -v python3 || true)"
if [[ -z "$PYTHON" ]]; then
  err "找不到 python3。请先安装 Python 3。"
  exit 1
fi
ok "Python: $PYTHON"

# ─── 2. 检测依赖，缺啥装啥 ───
step "检测 Python 依赖"
MISSING=()
for pkg in feedparser yaml requests; do
  if ! "$PYTHON" -c "import $pkg" 2>/dev/null; then
    MISSING+=("$pkg")
  fi
done
if [[ ${#MISSING[@]} -gt 0 ]]; then
  echo "  缺失: ${MISSING[*]}"
  echo "  pip3 install ${MISSING[*]} （yaml 的包名是 pyyaml）"
  PY_PKGS=()
  for m in "${MISSING[@]}"; do [[ "$m" == "yaml" ]] && PY_PKGS+=("pyyaml") || PY_PKGS+=("$m"); done
  if ! "$PYTHON" -m pip install "${PY_PKGS[@]}"; then
    err "pip install 失败。请手动跑: $PYTHON -m pip install ${PY_PKGS[*]}"
    exit 1
  fi
  ok "依赖安装完成"
else
  ok "依赖齐全（feedparser / pyyaml / requests）"
fi

# ─── 3. 检测 claude CLI ───
step "检测 Claude Code CLI"
CLAUDE="$(command -v claude || true)"
if [[ -z "$CLAUDE" ]]; then
  err "找不到 claude CLI。自动 research/大纲/改写需要它。"
  echo "  安装: https://docs.claude.com/en/docs/claude-code/setup"
  echo "  watcher 仍可装，但自动环节会失败（手动环节不受影响）。"
  CLAUDE=""
else
  ok "Claude: $CLAUDE"
fi

# ─── 4. 确认仓库关键文件 ───
step "检测仓库结构"
for f in scripts/watcher.py scripts/agora.py topic_sources.yml content/_inbox; do
  [[ -e "$ROOT/$f" ]] || { err "缺少 $f，确认在 Agora 仓库根运行"; exit 1; }
done
ok "仓库结构正确"

# ─── 5. 生成 plist（用真实路径，带 PATH）───
step "生成 launchd 配置"
mkdir -p "$HOME/Library/LaunchAgents"
mkdir -p "$HOME/Library/Logs/agora"

# 构造 PATH：claude 目录 + python 目录 + 系统默认
CLAUDE_DIR="$(dirname "$CLAUDE" 2>/dev/null || echo "/usr/local/bin")"
PYTHON_DIR="$(dirname "$PYTHON")"
LOG_PATH="$HOME/Library/Logs/agora/watcher.log"   # 日志放这里，不放仓库——仓库若在 Documents 下会被 TCC 挡住 launchd 打开
LAUNCH_SH="$ROOT/scripts/watcher-launch.sh"

# plist 用 /bin/bash 调 watcher-launch.sh（不直接调 python）：
#   1. 含空格路径 + 直接 python 在某些 macOS 触发 EX_CONFIG
#   2. 仓库在 Documents 下时，launchd 主进程打不开 Documents 里的日志 → 78
#      用 bash + 授权 /bin/bash 完全磁盘访问解决
#   3. 日志放 ~/Library/Logs/agora/（无 TCC）
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
    <key>Label</key><string>${LABEL}</string>
    <key>ProgramArguments</key>
    <array>
        <string>/bin/bash</string>
        <string>${LAUNCH_SH}</string>
    </array>
    <key>EnvironmentVariables</key>
    <dict>
        <key>PATH</key><string>${CLAUDE_DIR}:${PYTHON_DIR}:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin</string>
        <key>HOME</key><string>${HOME}</string>
        <key>PYTHON</key><string>${PYTHON}</string>
    </dict>
    <key>KeepAlive</key>
    <dict><key>SuccessfulExit</key><false/></dict>
    <key>ThrottleInterval</key><integer>10</integer>
    <key>StandardOutPath</key><string>${LOG_PATH}</string>
    <key>StandardErrorPath</key><string>${LOG_PATH}</string>
    <key>RunAtLoad</key><true/>
</dict>
</plist>
EOF
ok "生成 $PLIST"
echo "  日志：$LOG_PATH"

# ─── 6. 卸载旧实例（如有）再 load ───
step "加载 watcher"
launchctl bootout "gui/$(id -u)/$LABEL" 2>/dev/null || true
sleep 1
if launchctl bootstrap "gui/$(id -u)" "$PLIST" 2>/dev/null; then
  ok "watcher 已加载（开机自启、崩溃自重启）"
else
  err "launchctl bootstrap 失败。手动跑：launchctl bootstrap gui/$(id -u) \"$PLIST\""
  exit 1
fi

# ─── 7. 自检 ───
echo ""
step "自检（约 10 秒）"
sleep 3

# watcher 进程在跑？
STATE="$(launchctl print "gui/$(id -u)/$LABEL" 2>/dev/null | grep -E "^ *state" | head -1)"
EXIT_CODE="$(launchctl print "gui/$(id -u)/$LABEL" 2>/dev/null | grep -E "last exit code" | head -1)"
if echo "$STATE" | grep -q "running"; then
  ok "watcher 进程在运行"
else
  warn "watcher 未在 running。状态：$STATE ；$EXIT_CODE"
  if echo "$EXIT_CODE" | grep -q "78"; then
    echo "  ${RED}exit 78 = launchd 打不开日志/工作目录（TCC 保护）${NC}"
    echo "  修复：系统设置 → 隐私与安全性 → 完全磁盘访问 → 加 /bin/bash（Cmd+Shift+G 输 /bin/ 选 bash）"
    echo "  然后重跑本脚本。"
  fi
fi

sleep 3
if [[ -f "$LOG_PATH" ]]; then
  LAST=$(tail -1 "$LOG_PATH" 2>/dev/null || echo "")
  if [[ -n "$LAST" ]]; then
    ok "watcher 日志正常："
    echo "    $LAST"
  fi
fi

# claude headless 可调？（如果装了）
if [[ -n "$CLAUDE" ]]; then
  echo ""
  echo "  测试 claude headless（最多等 30s）..."
  if "$PYTHON" -c "
import subprocess, sys
try:
    r = subprocess.run(['claude', '-p', '回复 OK', '--allowedTools', ''], capture_output=True, text=True, timeout=30)
    sys.exit(0 if r.returncode == 0 else 1)
except Exception:
    sys.exit(1)
" 2>/dev/null; then
    ok "claude headless 可用，自动环节就绪"
  else
    warn "claude headless 探测失败。watcher 仍会跑，但自动环节（research/大纲/改写）会失败。"
  fi
fi

# ─── 完成 ───
echo ""
echo "${GREEN}════════════════════════════════════════════${NC}"
echo "${GREEN}  安装完成${NC}"
echo "${GREEN}════════════════════════════════════════════${NC}"
echo ""
if echo "$EXIT_CODE" | grep -q "78"; then
  echo "${RED}⚠️ watcher 因 TCC 保护起不来。必做这一步：${NC}"
  echo "  系统设置 → 隐私与安全性 → 完全磁盘访问 → + → Cmd+Shift+G 输 /bin/ → 选 bash"
  echo "  然后重跑：bash \"$ROOT/scripts/setup.sh\""
  echo ""
else
  echo "watcher 在后台每 60 秒扫一次。用法："
  echo "  1. Obsidian → content/Home.md（首页，开机自动打开）"
  echo "  2. review 选题 → 改 frontmatter 的 status → 保存"
  echo "  3. 60 秒内 watcher 自动推进，Mac 弹通知"
fi
echo ""
echo "常用命令："
echo "  看日志:     tail -f \"$LOG_PATH\""
echo "  看状态:     launchctl print gui/$(id -u)/$LABEL | grep state"
echo "  手动扫一次: $PYTHON \"$ROOT/scripts/watcher.py\" --once"
echo "  卸载:       bash \"$ROOT/scripts/setup.sh\" --uninstall"
