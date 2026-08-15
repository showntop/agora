"""
OpenAI DALL·E 3

质量最高的 provider：~$0.04/张，适合需要极致质量的场景。

依赖：pip install openai
API Key：https://platform.openai.com/api-keys
"""

import base64
from pathlib import Path

from base import ImageProvider, ImageRequest


class OpenAIDalleProvider(ImageProvider):
    """DALL·E 3"""

    def __init__(self, api_key: str, model: str = "dall-e-3",
                 base_url: str = ""):
        self.api_key = api_key
        self.model = model
        self.base_url = base_url

    @staticmethod
    def from_config():
        """从 .env 配置创建实例"""
        from config import Config
        cfg = Config.load()
        if not cfg.openai_api_key:
            raise ValueError("OPENAI_API_KEY 未配置，请检查 .env 文件")
        return OpenAIDalleProvider(
            api_key=cfg.openai_api_key,
            model=cfg.openai_model,
            base_url=cfg.openai_base_url,
        )

    def name(self) -> str:
        return f"OpenAI ({self.model})"

    def is_available(self) -> bool:
        try:
            from openai import OpenAI  # noqa: F401
            return bool(self.api_key)
        except ImportError:
            return False

    def generate(self, request: ImageRequest) -> Path:
        from openai import OpenAI

        client_kwargs = {"api_key": self.api_key}
        if self.base_url:
            client_kwargs["base_url"] = self.base_url

        client = OpenAI(**client_kwargs)

        # DALL·E 3 支持的尺寸
        size_str = self._normalize_size(request.width, request.height)

        response = client.images.generate(
            model=self.model,
            prompt=request.prompt,
            size=size_str,
            quality="standard",
            n=1,
            response_format="b64_json",
        )

        image_bytes = base64.b64decode(response.data[0].b64_json)
        request.output_path.parent.mkdir(parents=True, exist_ok=True)
        request.output_path.write_bytes(image_bytes)
        return request.output_path

    def _normalize_size(self, width: int, height: int) -> str:
        """DALL·E 3 只支持 1024x1024, 1792x1024, 1024x1792"""
        if width == height:
            return "1024x1024"
        elif width > height:
            return "1792x1024"
        else:
            return "1024x1792"
