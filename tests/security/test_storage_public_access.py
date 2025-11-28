import pytest
import requests
from tests.config import API_URL, BUCKET, TEST_FILE

@pytest.mark.security
def test_storage_public_access():
    """
    Test 1: Czy plik z bucketa można pobrać BEZ tokena?
    400 / 401 / 403 / 404 = bezpieczne.
    200 = CRITICAL → PUBLIC BUCKET.
    """

    url = f"{API_URL}/storage/v1/object/public/{BUCKET}/{TEST_FILE}"

    r = requests.get(url)

    print("Status:", r.status_code)

    # 400 = Supabase odmówił obsługi błędnego requestu (bezpieczne)
    assert r.status_code in [400, 401, 403, 404], \
        "❌ PUBLIC BUCKET! Każdy może pobrać pliki. CRITICAL."
