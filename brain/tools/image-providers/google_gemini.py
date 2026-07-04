"""
Google Gemini — Nano Banana (Gemini 2.5 Flash Image)

性价比最高的 provider：~$0.02/张，速度快，质量好。
支持多轮编辑和参考图。

依赖：pip install google-genai
API Key：https://aistudio.google.com/apikey
"""

import base64
from pathlib import Path

from base import ImageProvider, ImageRequest


class GoogleGeminiProvider(ImageProvider):
    """Nano Banana — Google Gemini Flash Image"""

    def __init__(self, api_key: str, model: str = "gemini-2.5-flash-image",
                 base_url: str = ""):
        self.api_key = api_key
        self.model = model
        self.base_url = base_url

    @staticmethod
    def from_config():
        """从 .env 配置创建实例"""
        from config import Config
        cfg = Config.load()
        if not cfg.gemini_api_key:
            raise ValueError("GEMINI_API_KEY 未配置，请检查 .env 文件")
        return GoogleGeminiProvider(
            api_key=cfg.gemini_api_key,
            model=cfg.gemini_model,
            base_url=cfg.gemini_base_url,
        )

    def name(self) -> str:
        return f"Google Gemini ({self.model})"

    def is_available(self) -> bool:
        try:
            from google import genai  # noqa: F401
            return bool(self.api_key)
        except ImportError:
            return False

    def generate(self, request: ImageRequest) -> Path:
        from google import genai

        client_kwargs = {"api_key": self.api_key}
        if self.base_url:
            from google.genai.client import _ClientConfig
            client_kwargs["client_config"] = _ClientConfig(
                base_url=self.base_url
            )

        client = genai.Client(**client_kwargs)

        # 尺寸嵌入 prompt
        sized_prompt = (
            f"{request.prompt} "
            f"Image dimensions: {request.width}x{request.height} pixels."
        )

        # 构建输入：如果有参考图，附加到 prompt
        contents = sized_prompt
        if request.reference_images:
            from google.genai import types
            image_parts = []
            for ref_path in request.reference_images:
                ref_bytes = Path(ref_path).read_bytes()
                image_parts.append(types.Part.from_bytes(
                    data=ref_bytes, mime_type="image/png"
                ))
            contents = [sized_prompt] + image_parts

        response = client.models.generate_content(
            model=self.model,
            contents=contents,
            config={"response_modalities": ["Text", "Image"]},
        )

        # 解析响应，保存第一张图片
        for part in response.candidates[0].content.parts:
            if hasattr(part, "inline_data") and part.inline_data:
                data = part.inline_data.data
                image_bytes = base64.b64decode(data) if isinstance(data, str) else data
                request.output_path.parent.mkdir(parents=True, exist_ok=True)
                request.output_path.write_bytes(image_bytes)
                return request.output_path

        raise RuntimeError("Gemini 未返回图片数据")
