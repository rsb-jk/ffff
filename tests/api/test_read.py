"""读接口测试：health / dashboard / detection tasks"""


class TestHealth:
    def test_health_check(self, http_client):
        """/health 无需登录 → 200"""
        resp = http_client.get("/api/v1/health")
        assert resp.status_code == 200


class TestDashboard:
    def test_dashboard_stats(self, auth_client):
        """/dashboard/stats 需登录 → 200"""
        resp = auth_client.get("/api/v1/dashboard/stats")
        assert resp.status_code == 200


class TestDetectionTasks:
    def test_list_tasks_default(self, auth_client):
        """默认分页 → 200"""
        resp = auth_client.get("/api/v1/detection/tasks", params={"page": 1, "page_size": 10})
        assert resp.status_code == 200

    def test_list_tasks_pagination(self, auth_client):
        """分页参数正确 → 200"""
        resp = auth_client.get("/api/v1/detection/tasks", params={"page": 1, "page_size": 5})
        assert resp.status_code == 200