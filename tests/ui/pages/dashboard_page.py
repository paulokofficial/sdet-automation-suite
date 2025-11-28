from tests.ui.pages.base_page import BasePage

class DashboardPage(BasePage):

    HEADER = "h1"
    ADD_PRODUCT_BTN = "#add-product"

    def assert_dashboard_loaded(self):
        """Sprawdza, czy dashboard się załadował."""
        self.wait_for(self.HEADER)
        assert "Dashboard" in self.page.inner_text(self.HEADER), \
            "❌ Dashboard header not found."

    def click_add_product(self):
        self.click(self.ADD_PRODUCT_BTN)


