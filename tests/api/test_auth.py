"""登录接口测试"""


class TestAuth:
    def test_login_success(self, http_client, test_credentials):
        """正确凭证登录 → 200"""
        resp = http_client.post(
            "/api/v1/auth/login",
            json=test_credentials,
        )
        assert resp.status_code == 200

    def test_login_wrong_password(self, http_client, test_credentials):
        """错误密码 → 422 或 401"""
        resp = http_client.post(
            "/api/v1/auth/login",
            json={
                "username": test_credentials["username"],
                "password": "WrongPassword!",
            },
        )
        assert resp.status_code in (401, 422)

    def test_login_no_credentials(self, http_client):
        """空凭证 → 401 或 422"""
        resp = http_client.post(
            "/api/v1/auth/login",
            json={"username": "", "password": ""},
        )
        assert resp.status_code in (401, 422)

    def test_login_missing_field(self, http_client):
        """缺少 password 字段 → 422"""
        resp = http_client.post(
            "/api/v1/auth/login",
            json={"username": "super"},
        )
        assert resp.status_code == 422