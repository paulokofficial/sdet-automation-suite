from tests.config import API_URL
import requests


class SupabaseAPI:
    """
    Prosty klient API używany w testach backendu.
    """

    def __init__(self, api_url: str = API_URL, api_key: str = None):
        self.base_url = api_url.rstrip("/")
        self.api_key = api_key

    def _headers(self):
        headers = {
            "Content-Type": "application/json"
        }
        if self.api_key:
            headers["apikey"] = self.api_key
            headers["Authorization"] = f"Bearer {self.api_key}"
        return headers

    # -------------------------------
    # PRODUCTS
    # -------------------------------

    def add_product(self, name: str, ean: str, expiry: str):
        url = f"{self.base_url}/rest/v1/products"
        payload = {
            "name": name,
            "ean": ean,
            "expiry": expiry
        }
        return requests.post(url, json=payload, headers=self._headers())

    def delete_product(self, product_id: int):
        url = f"{self.base_url}/rest/v1/products?id=eq.{product_id}"
        return requests.delete(url, headers=self._headers())

    def get_products(self):
        url = f"{self.base_url}/rest/v1/products?select=*"
        return requests.get(url, headers=self._headers())
