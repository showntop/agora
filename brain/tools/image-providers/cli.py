#!/usr/bin/env python3
"""
图片生成 CLI — 统一入口

从 .env 读取 API Key，调用指定 provider 生成图片。

用法:
  python -m brain.tools.image-providers.cli \\
    --provider google \\
    --prompt-file path/to/prompt.md \\
    --output path/to/output.png

  python -m brain.tools.image-providers.cli \\
    --provider openai \\
    --prompt "A clean diagram..." \\
    --output path/to/output.png

配置:
  复制 .env.example 为 .env，填入真实 API Key。
  支持 GEMINI_BASE_URL / OPENAI_BASE_URL 自定义端点。
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from config import Config
from base import ImageRequest
from google_gemini import GoogleGeminiProvider
from openai_dalle import OpenAIDalleProvider
from replicate_flux import ReplicateProvider

PROVIDER_MAP = {
    "google": GoogleGeminiProvider,
    "openai": OpenAIDalleProvider,
    "replicate": ReplicateProvider,
}


def main():
    parser = argparse.ArgumentParser(description="图片生成 CLI")
    parser.add_argument("--provider",
                        choices=list(PROVIDER_MAP.keys()),
                        help="生图 provider (默认从 .env DEFAULT_IMAGE_PROVIDER 读取)")
    parser.add_argument("--prompt-file", help="Prompt 文件路径")
    parser.add_argument("--prompt", help="Prompt 字符串")
    parser.add_argument("--output", required=True, help="输出文件路径")
    parser.add_argument("--width", type=int, default=1024)
    parser.add_argument("--height", type=int, default=1024)
    parser.add_argument("--ref", nargs="*", default=[], help="参考图路径")
    args = parser.parse_args()

    # 加载配置
    cfg = Config.load()
    provider_name = args.provider or cfg.default_provider

    # 检查 API Key
    api_key = cfg.get_api_key(provider_name)
    if not api_key:
        print(f"❌ {provider_name.upper()}_API_KEY 未配置，请检查 .env 文件", file=sys.stderr)
        sys.exit(1)

    # 读取 prompt
    if args.prompt_file:
        prompt = Path(args.prompt_file).read_text(encoding="utf-8")
    elif args.prompt:
        prompt = args.prompt
    else:
        print("❌ 必须指定 --prompt-file 或 --prompt", file=sys.stderr)
        sys.exit(1)

    # 创建 provider
    base_url = cfg.get_base_url(provider_name)
    model = cfg.get_model(provider_name)
    provider_cls = PROVIDER_MAP[provider_name]
    kwargs = {"api_key": api_key, "model": model}
    if base_url:
        kwargs["base_url"] = base_url
    provider = provider_cls(**kwargs)

    # 构建请求
    request = ImageRequest(
        prompt=prompt,
        width=args.width,
        height=args.height,
        output_path=Path(args.output),
        reference_images=[Path(r) for r in args.ref] if args.ref else None,
    )

    # 生成
    print(f"🎨 Provider: {provider.name()}", file=sys.stderr)
    if base_url:
        print(f"🔗 Base URL: {base_url}", file=sys.stderr)
    print(f"📁 输出: {args.output}", file=sys.stderr)
    try:
        result = provider.generate(request)
        print(f"✅ {result}", file=sys.stderr)
    except Exception as e:
        print(f"❌ {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
