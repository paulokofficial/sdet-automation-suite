import pytest
import requests
from tests.config import BASE_URL


@pytest.mark.security
def test_sql_injection_protection():
    """
    Testuje odporność API / GET endpointów na klasyczne payloady SQL Injection.
    Oczekujemy:
    - brak błędów 500
    - brak zwrócenia danych
    - brak dziwnych odpowiedzi serwera
    """

    payloads = [
        "' OR '1'='1",
        "\" OR \"1\"=\"1",
        "'; DROP TABLE products; --",
        "1 OR 1=1",
        "' OR TRUE --",
        "'; SELECT * FROM users; --"
    ]

    for inj in payloads:
        url = f"{BASE_URL}/index.html?q={inj}"

        response = requests.get(url, timeout=10)

        print(f"\n[SQLi TEST] Payload: {inj}")
        print("Status:", response.status_code)
        print("Length:", len(response.text))

        # Nie może być 500 — to oznacza podatność!
        assert response.status_code in [200, 304, 400, 403], \
            "❌ Server error (500) → podatność SQL Injection!"

        # Payload nie może być literalnie widoczny w HTML
        assert inj not in response.text, \
            "❌ Reflected SQL Injection — wartość zwrócona w HTML!"


