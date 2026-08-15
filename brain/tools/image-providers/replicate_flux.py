"""
Replicate — Flux 等开源模型

最便宜的 provider：~$0.003/张，适合批量生成。
支持任意尺寸，模型可切换。

依赖：pip install replicate
API Key：https://replicate.com/account/api-tokens
"""

import urllib.request
from pathlib import Path

from base import ImageProvider, ImageRequest


class ReplicateProvider(ImageProvider):
    """Replicate — Flux Schnell 等"""

    def __init__(self, api_key: str, model: str = "black-forest-labs/flux-schnell"):
        self.api_key = api_key
        self.model = model

    @staticmethod
    def from_config():
        """从 .env 配置创建实例"""
        from config import Config
        cfg = Config.load()
        if not cfg.replicate_api_key:
            raise ValueError("REPLICATE_API_KEY 未配置，请检查 .env 文件")
        return ReplicateProvider(
            api_key=cfg.replicate_api_key,
            model=cfg.replicate_model,
        )

    def name(self) -> str:
        return f"Replicate ({self.model})"

    def is_available(self) -> bool:
        try:
            import replicate  # noqa: F401
            return bool(self.api_key)
        except ImportError:
            return False

    def generate(self, request: ImageRequest) -> Path:
        import replicate

        output = replicate.run(
            self.model,
            input={
                "prompt": request.prompt,
                "width": request.width,
                "height": request.height,
                "num_outputs": 1,
            },
        )

        # replicate 返回 URL 列表
        image_url = output[0] if isinstance(output, list) else output
        request.output_path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(image_url, request.output_path)
        return request.output_path
