from tests.config import API_URL
from tests.api.api_client import SupabaseAPI
import uuid
import pytest


@pytest.mark.api
def test_delete_product():
    api = SupabaseAPI(api_url=API_URL)

    # Najpierw tworzymy produkt
    name = f"DeleteTest-{uuid.uuid4()}"
    ean = "5901234123457"
    expiry = "2035-01-01"

    create = api.add_product(name, ean, expiry)
    assert create.status_code in [200, 201], "❌ Could not create product"

    product_id = create.json()[0]["id"]

    # Usuwamy produkt
    delete = api.delete_product(product_id)

    assert delete.status_code in [200, 204], \
        f"❌ Delete failed: {delete.text}"

