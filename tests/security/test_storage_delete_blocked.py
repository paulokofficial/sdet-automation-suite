import pytest
import requests
from tests.config import API_URL, BUCKET

@pytest.mark.security
def test_storage_delete_without_token():
    """
    Test 3: Czy można usunąć plik bez tokena?
    400 / 401 / 403 / 404 = bezpieczne.
    200 = CRITICAL → bucket podatny na delete.
    """

    url = f"{API_URL}/storage/v1/object/{BUCKET}/tablet-sontix.png"
    r = requests.delete(url)

    print("DELETE STATUS:", r.status_code)

    assert r.status_code in [400, 401, 403, 404], \
        "❌ DELETE bez autoryzacji! Cały bucket podatny!"
