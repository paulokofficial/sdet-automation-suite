from tests.config import API_URL
import pytest
import requests
import os
import random

@pytest.mark.security
def test_api_fuzz():
    """
    FUZZ TEST:
    Wysyłamy losowe, niepoprawne payloady do API, aby sprawdzić,
    czy endpoint radzi sobie z nieoczekiwanymi danymi.
    
    Oczekiwane:
    - API NIE może zwrócić 200 z błędnym payloadem
    - API powinno zwrócić 400 / 401 / 404 / 422
    """

    url = f"{API_URL}/rest/v1/products"

    for _ in range(30):
        payload = {
            "name": os.urandom(8).hex(),
            "price": random.randint(-999999, 999999),
            "expiry": f"9999-{random.randint(10,99)}-{random.randint(10,99)}",
        }

        r = requests.post(url, json=payload, headers={"apikey": "invalid"})

        print(f"FUZZ → {r.status_code}")

        assert r.status_code in [400, 401, 403, 404, 422], \
            f"❌ API accepted invalid payload! STATUS={r.status_code}"


