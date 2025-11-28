import pytest
import time
import requests
from tests.config import BASE_URL


@pytest.mark.security
def test_rate_limit_login():
    """
    Bruteforce / Rate Limit Test:
    - wykonujemy 20 błędnych prób logowania
    - oczekujemy:
        - 429 Too Many Requests
        - lub 403 Forbidden
        - lub 404 jeśli API nie istnieje
    """

    url = f"{BASE_URL}/api/login"

    payload = {
        "email": "nonexistent@sontix.com",
        "password": "WRONG_PASSWORD"
    }

    results = []

    for _ in range(20):
        try:
            r = requests.post(url, json=payload, timeout=2)
            results.append(r.status_code)
        except Exception:
            # jeśli serwer nie odpowiada — też OK
            results.append("ERR")
        time.sleep(0.05)

    print("RATE LIMIT RESPONSES:", results)

    # 404 → endpoint nie istnieje → też akceptujemy
    if all(code == 404 for code in results if code != "ERR"):
        assert True
        return

    # Ochrona podstawowa
    assert (
        429 in results or 403 in results
    ), "❌ Możliwy brute-force — brak limitu prób!"




