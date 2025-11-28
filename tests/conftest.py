import pytest

# GLOBALNY URL PANELU / APLIKACJI
BASE_URL = "https://sontixmanager.com"


@pytest.fixture(scope="session")
def base_url():
    """
    Fixture kompatybilna z pluginem pytest-base-url.
    Musi być session-scoped, inaczej plugin wyrzuca ScopeMismatch.
    """
    return BASE_URL


@pytest.fixture
def api():
    """
    Prosty klient API – tylko jeśli jest używany.
    Jeśli w testach API nie masz klienta, można usunąć.
    """
    import requests

    class APIClient:
        def __init__(self, base):
            self.base = base.rstrip("/")

        def add_product(self, payload):
            return requests.post(f"{self.base}/api/add-product", json=payload)

        def get_products(self):
            return requests.get(f"{self.base}/api/products")

        def delete_product(self, product_id: int):
            return requests.delete(f"{self.base}/api/products/{product_id}")

    return APIClient(BASE_URL)
