from tests.config import API_URL
from tests.api.api_client import SupabaseAPI
import pytest


@pytest.mark.api
def test_get_products():
    api = SupabaseAPI(api_url=API_URL)

    response = api.get_products()

    assert response.status_code == 200, \
        f"❌ GET /products failed: {response.text}"

    assert isinstance(response.json(), list), "❌ Response is not a list"
