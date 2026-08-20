"""Mock HTTP server for CI testing - 模拟所有 API 接口响应"""

import json
import asyncio
from http.server import HTTPServer, BaseHTTPRequestHandler


class MockHandler(BaseHTTPRequestHandler):
    """Mock 请求处理器"""

    def _send_json(self, status_code: int, data: dict):
        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def _read_body(self) -> dict:
        content_length = int(self.headers.get("Content-Length", 0))
        if content_length > 0:
            body = self.rfile.read(content_length)
            return json.loads(body)
        return {}

    def do_GET(self):
        if self.path == "/api/v1/health":
            self._send_json(200, {"status": "ok"})
        elif self.path == "/api/v1/dashboard/stats":
            self._send_json(200, {
                "code": 200,
                "data": {
                    "total_tasks": 156,
                    "completed": 98,
                    "in_progress": 42,
                    "failed": 16,
                }
            })
        elif self.path.startswith("/api/v1/detection/tasks"):
            self._send_json(200, {
                "code": 200,
                "data": {
                    "items": [
                        {"id": 1, "name": "task_001", "status": "completed"},
                        {"id": 2, "name": "task_002", "status": "in_progress"},
                        {"id": 3, "name": "task_003", "status": "pending"},
                    ],
                    "total": 50,
                    "page": 1,
                    "page_size": 10,
                }
            })
        else:
            self._send_json(404, {"code": 404, "message": "Not Found"})

    def do_POST(self):
        if self.path == "/api/v1/auth/login":
            body = self._read_body()
            username = body.get("username", "")
            password = body.get("password", "")

            if not username or not password:
                self._send_json(422, {
                    "code": 422,
                    "message": "请求参数验证失败",
                    "detail": ["body: Input should be a valid dictionary or object to extract fields from"]
                })
            elif username == "super" and password == "Super@2026":
                self._send_json(200, {
                    "code": 200,
                    "message": "登录成功",
                    "data": {
                        "token_type": "bearer",
                        "access_token": "mock_token_12345",
                        "user": {
                            "id": 1,
                            "username": "super",
                            "roles": ["super_admin"],
                        }
                    }
                })
            else:
                self._send_json(401, {
                    "code": 401,
                    "message": "用户名或密码错误",
                })
        else:
            self._send_json(404, {"code": 404, "message": "Not Found"})


def run_server(host="127.0.0.1", port=8888):
    server = HTTPServer((host, port), MockHandler)
    print(f"Mock server running at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    run_server()