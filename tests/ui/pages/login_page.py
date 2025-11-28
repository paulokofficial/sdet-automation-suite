from tests.ui.pages.base_page import BasePage

class LoginPage(BasePage):

    EMAIL_INPUT = "#email"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-btn"
    DASHBOARD_INDICATOR = "text=Dashboard"

    def open_login(self):
        self.open("login.html")

    def login(self, email: str, password: str):
        self.wait_for(self.EMAIL_INPUT)
        self.fill(self.EMAIL_INPUT, email)
        self.fill(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)

    def assert_logged_in(self):
        """Po zalogowaniu dashboard musi się pojawić."""
        self.page.wait_for_selector(self.DASHBOARD_INDICATOR, timeout=5000)

    def assert_login_failed(self):
        """Użytkownik nie powinien wyjść z login.html po złych danych."""
        if "login" not in self.page.url:
            raise AssertionError("❌ Login z niepoprawnymi danymi NIE powinien działać!")
