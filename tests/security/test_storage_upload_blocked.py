import pytest
import requests
import uuid
from tests.config import API_URL, BUCKET

@pytest.mark.security
def test_storage_upload_without_token():
    """
    Test 2: Czy można WRZUCIĆ plik bez tokena?
    400 / 401 / 403 / 404 = bezpieczne.
    200 = CRITICAL → Upload bez autoryzacji.
    """

    random_name = f"attack-{uuid.uuid4()}.txt"
    url = f"{API_URL}/storage/v1/object/{BUCKET}/{random_name}"

    fake_file = b"THIS IS A PWNED FILE"

    headers = {
        "Content-Type": "text/plain"
    }

    r = requests.post(url, data=fake_file, headers=headers)

    print("UPLOAD STATUS:", r.status_code)

    assert r.status_code in [400, 401, 403, 404], \
        "❌ UPLOAD POSSIBLE WITHOUT TOKEN! SEV: CRITICAL"
