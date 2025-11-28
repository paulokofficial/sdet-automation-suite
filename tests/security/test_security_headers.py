import pytest
import requests
from tests.config import BASE_URL


@pytest.mark.security
def test_basic_security_headers():
    """
    Sprawdza podstawowe nagłówki bezpieczeństwa:
    - X-Frame-Options
    - X-Content-Type-Options
    - X-XSS-Protection (opcjonalny, ale sprawdzamy)
    - Referrer-Policy
    """

    url = f"{BASE_URL}/index.html"
    response = requests.get(url)

    headers = response.headers
    print("\nHEADERS:", headers)

    # Nie może być XFO: ALLOWALL
    xfo = headers.get("X-Frame-Options", "")
    assert xfo.lower() not in ("allowall", "allow"), "❌ Niebezpieczne X-Frame-Options!"

    # X-Content-Type-Options
    xcto = headers.get("X-Content-Type-Options", "")
    assert xcto in ("", "nosniff"), f"❌ X-Content-Type-Options niepoprawne: {xcto}"

    # X-XSS-Protection — nie wymagamy, ale logujemy
    xss_prot = headers.get("X-XSS-Protection", "")
    print("XSS Protection:", xss_prot)

    # Referrer-Policy jest mile widziana
    ref_pol = headers.get("Referrer-Policy", "")
    print("Referrer-Policy:", ref_pol)

    assert True  # test informacyjny

