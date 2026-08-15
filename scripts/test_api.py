"""API 连通性测试"""
import os, sys
from openai import OpenAI

api_key = os.environ.get("DEEPSEEK_API_KEY")
if not api_key:
    print("❌ 错误：未找到 DEEPSEEK_API_KEY 环境变量")
    print("请先执行: source ~/.zshrc")
    sys.exit(1)

client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com/v1"
)

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[{"role": "user", "content": "你好，用一句话介绍你自己"}],
    max_tokens=100
)

print("✅ API 连通成功！")
print(f"回复: {response.choices[0].message.content}")
print(f"消耗 token: {response.usage.total_tokens}")
