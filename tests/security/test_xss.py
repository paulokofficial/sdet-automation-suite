from playwright.sync_api import Page


def test_xss_input_sanitization(page: Page, base_url: str):
    payload = "<img src=x onerror=alert('XSS')>"

    page.goto(f"{base_url}/index.html")
    page.fill("#email", payload)
    page.click("#login-btn")
    page.wait_for_timeout(1500)

    html = page.content()

    assert "onerror" not in html, "❌ XSS DETECTED!"
    assert "alert(" not in html, "❌ XSS DETECTED!"



