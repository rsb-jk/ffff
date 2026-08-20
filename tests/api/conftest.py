"""API 测试公共 fixture 层"""

import os

import pytest
import httpx

API_BASE_URL = os.getenv("API_BASE_URL", "http://localhost:8888")
TEST_USERNAME = os.getenv("API_TEST_USER", "super")
TEST_PASSWORD = os.getenv("API_TEST_PASS", "Super@2026")


@pytest.fixture(scope="session")
def api_base_url():
    return API_BASE_URL


@pytest.fixture(scope="session")
def test_credentials():
    return {"username": TEST_USERNAME, "password": TEST_PASSWORD}


@pytest.fixture(scope="session")
def http_client(api_base_url):
    """带 Cookie 记忆的 httpx 客户端，模拟浏览器会话"""
    client = httpx.Client(base_url=api_base_url, timeout=httpx.Timeout(10))
    yield client
    client.close()


@pytest.fixture(scope="session")
def auth_client(http_client, test_credentials):
    """已登录的会话客户端，后续请求自动带 Cookie"""
    resp = http_client.post(
        "/api/v1/auth/login",
        json=test_credentials,
    )
    assert resp.status_code == 200, f"登录失败: {resp.status_code} {resp.text[:200]}"
    yield http_client