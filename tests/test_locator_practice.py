from playwright.sync_api import expect

def test_locator_practice(page):
    page.goto("/")  # 相对路径由 base_url fixture 解析为前端地址
    # 1) placeholder：输入框里的灰色占位文字
    username = page.get_by_placeholder("用户名")
    password = page.get_by_placeholder("密码")
    # 2) label：输入框关联的标签文字
    # 页面没有 <label>/aria-label，get_by_label 必然找不到元素，取消注释即可自行验证：
    # password_label = page.get_by_label("密码")
    # expect(password_label).to_be_visible()
    # 3) role：按元素身份 + 可见文字找按钮
    login_btn = page.get_by_role("button", name="登录", exact=True)
    # 4) CSS 选择器：最后手段，优先选稳定属性
    password_css = page.locator("input[type='password']")
    expect(username).to_be_visible()
    username.fill("super")
    expect(password).to_be_visible()
    password.fill("Super@2026")
    expect(login_btn).to_be_visible()
    login_btn.click()
    expect(password_css).to_be_visible()
