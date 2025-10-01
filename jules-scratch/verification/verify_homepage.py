from playwright.sync_api import sync_playwright, Page, expect

def run(playwright):
    browser = playwright.chromium.launch(headless=True)
    context = browser.new_context()
    page = context.new_page()

    # 1. Arrange: Go to the application homepage.
    page.goto("http://127.0.0.1:8000")

    # 2. Assert: Check for the presence of the "Log in" link to ensure the page has loaded.
    login_link = page.get_by_role("link", name="Log in")
    expect(login_link).to_be_visible()

    # 3. Screenshot: Capture the final result for visual verification.
    page.screenshot(path="jules-scratch/verification/homepage.png")

    # ---------------------
    context.close()
    browser.close()

with sync_playwright() as playwright:
    run(playwright)