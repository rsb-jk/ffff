
from pages.login_page import LoginPage


def test_login_success_with_pom(page, test_user):
    login_page = LoginPage(page).goto()
    login_page.login(test_user["username"], test_user["password"])
    # 断言留在用例里：登录后离开登录页
    page.wait_for_url("**/chat**")
    assert "/login" not in page.url
