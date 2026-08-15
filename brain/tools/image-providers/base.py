"""
图片生成 Provider 抽象基类

所有 provider 实现这个接口。上层（skill 或 CLI）只依赖这个接口，不依赖具体 provider。
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from pathlib import Path
from typing import Optional


@dataclass
class ImageRequest:
    """图片生成请求"""
    prompt: str                          # 完整 prompt 文本
    output_path: Path                    # 输出文件路径
    width: int = 1024
    height: int = 1024
    reference_images: list[Path] | None = None  # 参考图（可选）
    extra_params: dict | None = None            # provider 特有参数


class ImageProvider(ABC):
    """图片生成 Provider 基类"""

    @abstractmethod
    def generate(self, request: ImageRequest) -> Path:
        """生成图片，返回文件路径。失败时抛异常。"""
        ...

    @abstractmethod
    def name(self) -> str:
        """Provider 名称（用于日志）"""
        ...

    @abstractmethod
    def is_available(self) -> bool:
        """检查 provider 是否可用（API key 配置、依赖安装等）"""
        ...
