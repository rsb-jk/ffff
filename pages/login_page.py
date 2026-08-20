from playwright.sync_api import Page, expect


class LoginPage:
    """登录页面对象：把登录页当成遥控器，每个按钮一个方法"""

    URL_PATH = "/login" # 类变量(该类的所有实例皆可共享)

    def __init__(self, page: Page):
        self.page = page
        # 定位器集中在类内部，页面改版只改这里
        self.username_input = page.get_by_placeholder("用户名")
        self.password_input = page.get_by_placeholder("密码")
        self.submit_button = page.get_by_role("button", name="登录")

    def goto(self):
        self.page.goto(self.URL_PATH)
        return self

    def fill_username(self, username: str):
        self.username_input.fill(username)
        return self

    def fill_password(self, password: str):
        self.password_input.fill(password)
        return self

    def submit(self):
        self.submit_button.click()

    def login(self, username: str, password: str):
        """一步到位的登录行为，供用例直接调用"""
        self.fill_username(username)
        self.fill_password(password)
        self.submit()

    def expect_error_message(self, text: str):
        """断言页面出现指定错误提示（Element Plus 的消息提示）"""
        expect(self.page.get_by_text(text)).to_be_visible()
