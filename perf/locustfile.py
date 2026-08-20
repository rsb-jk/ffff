
import os

from locust import HttpUser, between, task

BASE_URL = os.getenv("TARGET_URL", "http://localhost:8888")
TEST_USERNAME = os.getenv("PERF_USER", "super")
TEST_PASSWORD = os.getenv("PERF_PASS", "Super@2026")


class VisAgentReadUser(HttpUser):
    """基准读场景虚拟用户：模拟登录后的常规浏览行为"""

    host = BASE_URL
    wait_time = between(1, 3)  # 每次动作后随机歇 1~3 秒，模拟真人节奏

    def on_start(self):
        """进门准备：登录拿会话凭证；失败立即停止该用户，避免脏数据污染统计"""
        resp = self.client.post(
            "/api/v1/auth/login",
            json={"username": TEST_USERNAME, "password": TEST_PASSWORD},
            name="/auth/login(会话)",
        )
        if resp.status_code != 200:
            raise RuntimeError(f"压测账号登录失败: {resp.status_code} {resp.text[:100]}")

    @task(3)
    def query_detection_tasks(self):
        self.client.get("/api/v1/detection/tasks?page=1&page_size=10",
                        name="/detection/tasks(列表)")

    @task(2)
    def query_dashboard_stats(self):
        self.client.get("/api/v1/dashboard/stats", name="/dashboard/stats")

    @task(1)
    def health_check(self):
        self.client.get("/api/v1/health", name="/health")


class LoginStressUser(HttpUser):
    """登录接口并发场景：专门观察登录接口的承压与限流（429）"""

    host = BASE_URL
    wait_time = between(2, 4)

    @task
    def login(self):
        self.client.post(
            "/api/v1/auth/login",
            json={"username": TEST_USERNAME, "password": TEST_PASSWORD},
            name="/auth/login(并发)",
        )
