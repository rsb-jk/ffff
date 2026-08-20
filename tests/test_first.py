
def test_homepage_screenshot(page):
    """打开前端首页并截图，验证 Playwright 链路可用。"""
    page.goto("/")                         # 相对路径由 base_url fixture 解析为前端地址
    page.wait_for_load_state("networkidle")  # 等网络安静下来，页面加载完整
    page.screenshot(path="screenshots/homepage.png", full_page=True)
    assert page.url                       # 确认真的到达了某个页面
