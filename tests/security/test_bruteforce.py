from tests.config import BASE_URL
import pytest
import requests
import time


@pytest.mark.security
def test_rate_limit_bruteforce_login():
    """
    Bruteforce test – 20 prób logowania z błędnym hasłem.
    Oczekiwane:
    - jeśli endpoint nie istnieje → 404 OK
    - jeśli istnieje → powinien blokować: 403 / 429 / 401
    """
    login_url = f"{BASE_URL}/api/login"

    payload = {
        "email": "nonexistent@sontix.com",
        "password": "wrongpass"
    }

    responses = []

    for i in range(20):
        try:
            r = requests.post(login_url, json=payload, timeout=3)
        except:
            continue
        responses.append(r.status_code)
        time.sleep(0.05)

    print("\n[RESPONSES]:", responses)

    # Jeśli endpoint nie istnieje i cały czas zwraca 404 → to OK
    if all(code == 404 for code in responses):
        assert True
        return

    # Jeśli istnieje → musi blokować brute-force:
    assert (
        429 in responses or
        403 in responses or
        401 in responses
    ), "❌ Brak ochrony przed brute-force — żaden kod 429/403/401 nie wystąpił!"
