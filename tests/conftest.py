"""课程测试仓库公共 fixture 层"""

import pytest

BASE_URL = "http://192.168.43.127:3000"   # 前端页面地址（UI 用例导航用）

@pytest.fixture(scope="session")
def base_url():
    """被测前端地址（pytest-playwright 用它解析 page.goto 的相对路径）"""
    return BASE_URL


@pytest.fixture
def test_user():
    """登录用例使用的测试账号（被测系统预置用户）"""
    return {"username": "super", "password": "Super@2026"}
