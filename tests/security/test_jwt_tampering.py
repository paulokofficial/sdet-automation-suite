import pytest
import requests
import base64
import json
from tests.config import API_URL, API_KEY

# --------------------------------------------
#  HELPERS
# --------------------------------------------

def tamper_jwt():
    """Generuje sfałszowany token JWT (alg=none)."""
    header = {"alg": "none", "typ": "JWT"}
    payload = {"role": "service_role", "exp": 9999999999}

    def b64(x):
        return base64.urlsafe_b64encode(
            json.dumps(x).encode()
        ).decode().rstrip("=")

    return f"{b64(header)}.{b64(payload)}."

# --------------------------------------------
#  TEST
# --------------------------------------------

@pytest.mark.security
def test_jwt_tampering_blocked():
    """API Supabase NIE MOŻE zaakceptować tokenu bez podpisu."""
    token = tamper_jwt()

    headers = {
        "apikey": API_KEY,
        "Authorization": f"Bearer {token}",
    }

    r = requests.get(f"{API_URL}/rest/v1/profiles?select=*", headers=headers)

    # Log output
    print("Status:", r.status_code)
    print("Response:", r.text)

    # MUST NOT return 200
    assert r.status_code != 200, "❌ Uwaga: API akceptuje sfałszowany JWT!"

    pytest.xfail("Supabase: JWT signature always required")


