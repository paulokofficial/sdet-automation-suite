from playwright.sync_api import Page

class BasePage:
    """
    Klasa bazowa dla wszystkich Page Objects.
    Zawiera wspólne metody i podstawowe akcje.
    """

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

    def open(self, path: str = ""):
        """Otwiera stronę na podanej ścieżce."""
        self.page.goto(f"{self.base_url}/{path}")

    def wait_for(self, selector: str, timeout: int = 5000):
        """Czeka na element."""
        self.page.wait_for_selector(selector, timeout=timeout)

    def click(self, selector: str):
        """Kliknięcie elementu."""
        self.page.click(selector)

    def fill(self, selector: str, text: str):
        """Wpisanie tekstu do pola."""
        self.page.fill(selector, text)

    def assert_url_contains(self, text: str):
        """Sprawdza czy URL zawiera frazę."""
        assert text in self.page.url, f"❌ URL nie zawiera oczekiwanego tekstu: {text}"

    def screenshot(self, name: str):
        """Wykonuje screenshot (przydatne do rekrutacji)."""
        self.page.screenshot(path=f"screenshots/{name}.png")


