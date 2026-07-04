"""
统一配置加载 — 从 .env 文件读取 API Key 等敏感配置

查找顺序（优先级从高到低）:
1. 系统环境变量（已 export 的）
2. 项目根目录 .env 文件
3. ~/.agora/.env 文件

用法:
  from config import Config
  cfg = Config.load()
  gemini_key = cfg.gemini_api_key
"""

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional


def _find_project_root() -> Path:
    """向上查找项目根目录（包含 .env 或 .env.example 的目录）"""
    current = Path(__file__).resolve().parent
    for _ in range(5):
        if (current / ".env").exists() or (current / ".env.example").exists():
            return current
        if current.parent == current:
            break
        current = current.parent
    return Path.cwd()


def _load_dotenv() -> None:
    """手动加载 .env 文件（不依赖 python-dotenv 库）"""
    search_paths = [
        _find_project_root() / ".env",
        Path.home() / ".agora" / ".env",
    ]
    for path in search_paths:
        if not path.exists():
            continue
        for line in path.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, _, value = line.partition("=")
            key = key.strip()
            value = value.strip().strip('"').strip("'")
            # 只在环境变量未设置时写入（环境变量优先级最高）
            if key and key not in os.environ:
                os.environ[key] = value


@dataclass
class Config:
    """生图工具配置"""

    # Google Gemini
    gemini_api_key: str = ""
    gemini_model: str = "gemini-2.5-flash-image"
    gemini_base_url: str = ""

    # OpenAI DALL·E
    openai_api_key: str = ""
    openai_model: str = "dall-e-3"
    openai_base_url: str = ""

    # Replicate
    replicate_api_key: str = ""
    replicate_model: str = "black-forest-labs/flux-schnell"

    # 默认 provider
    default_provider: str = "google"

    @classmethod
    def load(cls, project_root: Optional[Path] = None) -> "Config":
        """加载配置。调用时自动加载 .env 文件。"""
        _load_dotenv()

        return cls(
            gemini_api_key=os.environ.get("GEMINI_API_KEY", ""),
            gemini_model=os.environ.get("GEMINI_MODEL", "gemini-2.5-flash-image"),
            gemini_base_url=os.environ.get("GEMINI_BASE_URL", ""),
            openai_api_key=os.environ.get("OPENAI_API_KEY", ""),
            openai_model=os.environ.get("OPENAI_MODEL", "dall-e-3"),
            openai_base_url=os.environ.get("OPENAI_BASE_URL", ""),
            replicate_api_key=os.environ.get("REPLICATE_API_KEY", ""),
            replicate_model=os.environ.get("REPLICATE_MODEL", "black-forest-labs/flux-schnell"),
            default_provider=os.environ.get("DEFAULT_IMAGE_PROVIDER", "google"),
        )

    def get_api_key(self, provider: str) -> str:
        """获取指定 provider 的 API Key"""
        mapping = {
            "google": self.gemini_api_key,
            "openai": self.openai_api_key,
            "replicate": self.replicate_api_key,
        }
        return mapping.get(provider, "")

    def get_base_url(self, provider: str) -> str:
        """获取指定 provider 的自定义 base URL（代理/中转）"""
        mapping = {
            "google": self.gemini_base_url,
            "openai": self.openai_base_url,
        }
        return mapping.get(provider, "")

    def get_model(self, provider: str) -> str:
        """获取指定 provider 的默认模型名"""
        mapping = {
            "google": self.gemini_model,
            "openai": self.openai_model,
            "replicate": self.replicate_model,
        }
        return mapping.get(provider, "")
