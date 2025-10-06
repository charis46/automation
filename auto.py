from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    context = browser.new_context()
    page = browser.new_page()
    page.goto("https://testapp.idejongkok.com/")
    print(page.title())
    page.locator("//input[@id='email']").fill("charismuchammad99@gmail.com")
    page.locator("//input[@id='password']").fill("123456789")
    page.locator("//button[@type='submit']").click()
    welcome_element = page.locator('text=/Welcome, .*/')
    print(welcome_element.text_content())
    page.close()