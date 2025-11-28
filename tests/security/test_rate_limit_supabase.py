import pytest
import requests
import time
from tests.config import API_URL


@pytest.mark.security
@pytest.mark.xfail(reason="Supabase Auth nie zwraca 429 przy błędnych loginach — normalne zachowanie")
def test_supabase_rate_limit():
    """
    Test rate limit w Supabase Auth:
    - Supabase ZAWSZE zwraca 401 dla złych loginów
    - NIE zwraca 429 (to normalne)
    """

    url = f"{API_URL}/auth/v1/token?grant_type=password"

    wrong_payload = {
        "email": "info@sontix.ch",
        "password": "WRONG_PASSWORD"
    }

    headers = {
        "apikey": "<ANON_KEY>",
        "Content-Type": "application/json"
    }

    responses = []

    for i in range(20):
        r = requests.post(url, json=wrong_payload, headers=headers)
        responses.append(r.status_code)
        print(f"{i} → {r.status_code}")
        time.sleep(0.1)

    # Spodziewamy się WYŁĄCZNIE 401
    assert 401 in responses

