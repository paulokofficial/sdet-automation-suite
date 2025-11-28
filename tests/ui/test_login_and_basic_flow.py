import pytest
from tests.ui.pages.login_page import LoginPage
from tests.ui.pages.dashboard_page import DashboardPage

@pytest.mark.ui
def test_login_and_basic_flow(page, base_url, credentials):
    """
    Pełny test e2e:
    1. Wejście na login.html
    2. Logowanie poprawnymi danymi
    3. Sprawdzenie dashboardu
    4. Przejście do dodawania produktu
    """

    login = LoginPage(page, base_url)
    dashboard = DashboardPage(page, base_url)

    # 1. Otwórz login page
    login.open_login()

    # 2. Logowanie
    login.login(credentials["email"], credentials["password"])

    # 3. Musimy być na dashboardzie
    login.assert_logged_in()
    dashboard.assert_dashboard_loaded()

    # 4. Klikamy "dodaj produkt"
    dashboard.click_add_product()

    page.wait_for_timeout(500)  # mała pauza dla stabilności



