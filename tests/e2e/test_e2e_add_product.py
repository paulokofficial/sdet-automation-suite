import time
import pytest
from playwright.sync_api import Page

from tests.ui.pages.login_page import LoginPage
from tests.ui.pages.dashboard_page import DashboardPage


@pytest.mark.e2e
def test_e2e_add_product(page: Page, base_url: str, credentials: dict):
    """
    Pełny test E2E:
    1. Login
    2. Wejście do dashboard
    3. Dodanie produktu
    4. Potwierdzenie że produkt jest widoczny w liście
    """

    # --- LOGIN ---
    login = LoginPage(page, base_url)
    login.open()
    login.login(credentials["email"], credentials["password"])
    login.assert_logged_in()

    dashboard = DashboardPage(page, base_url)

    # --- OPEN ADD PRODUCT ---
    dashboard.click_add_product()
    page.wait_for_selector("#manual-name", state="visible")

    # --- GENERATE PRODUCT DATA ---
    product_name = f"AUTO_PRODUCT_{int(time.time())}"
    ean = str(int(time.time()))[-12:]
    expiry = "2032-12-01"

    # --- FILL FORM ---
    page.fill("#manual-name", product_name)
    page.fill("#manual-code", ean)
    page.fill("#manual-date", expiry)

    # --- SAVE ---
    page.click("#save-manual-product")
    page.wait_for_timeout(1500)

    # --- ASSERT IN LIST ---
    page.wait_for_selector("#products-list")

    rows = page.locator("#products-list .product-row").all_text_contents()

    assert any(product_name in row for row in rows), \
        f"❌ Produkt {product_name} nie pojawił się na liście!"

