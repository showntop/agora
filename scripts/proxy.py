"""
CORS 代理：Obsidian -> localhost:8899 -> zxcs99
启动: python3 proxy.py
然后 Text Generator endpoint 填: http://localhost:8899/v1
"""
import http.server
import urllib.request
import json

TARGET = "https://zxcs99.cn"


class Proxy(http.server.BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200)
        self._cors()
        self.end_headers()

    def do_POST(self):
        # 读取请求体
        length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(length) if length else b''

        # 转发到 zxcs99
        url = f"{TARGET}{self.path}"
        req = urllib.request.Request(
            url,
            data=body,
            headers={
                "Content-Type": self.headers.get("Content-Type", "application/json"),
                "Authorization": self.headers.get("Authorization", ""),
            },
            method="POST"
        )

        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                data = resp.read()
                self.send_response(resp.status)
                self._cors()
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(data)
        except Exception as e:
            self.send_response(502)
            self._cors()
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}).encode())

    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "app://obsidian.md")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Authorization, Content-Type")

    def log_message(self, format, *args):
        print(f"[proxy] {args[0]}")


if __name__ == "__main__":
    port = 8899
    print(f"🚀 代理已启动: http://localhost:{port}")
    print(f"   转发目标: {TARGET}")
    print(f"   Text Generator endpoint: http://localhost:{port}/v1")
    print(f"   Ctrl+C 停止")
    http.server.HTTPServer(("127.0.0.1", port), Proxy).serve_forever()
