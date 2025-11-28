from tests.config import API_URL
from tests.api.api_client import SupabaseAPI
import uuid
import pytest


@pytest.mark.api
def test_add_product():
    api = SupabaseAPI(api_url=API_URL)

    unique_name = f"TestProduct-{uuid.uuid4()}"
    ean = "5901234123457"
    expiry = "2030-12-31"

    response = api.add_product(unique_name, ean, expiry)

    assert response.status_code in [200, 201], \
        f"❌ Add product failed: {response.text}"



