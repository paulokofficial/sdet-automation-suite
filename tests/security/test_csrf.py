import requests
from tests.config import BASE_URL

def test_csrf_protection():
    """
    Test CSRF — API nie powinno akceptować POST bez tokena CSRF.
    """

    url = f"{BASE_URL}/login"

    r = requests.post(url, data={"email": "test@test.com", "password": "x"})

    assert r.status_code in [400, 403], \
        "❌ Brak ochrony przed CSRF! Serwer zaakceptował POST bez tokena."


