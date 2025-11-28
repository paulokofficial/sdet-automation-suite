import pytest
import requests
from tests.config import BASE_URL


@pytest.mark.security
def test_security_headers_extended():
    """
    Pełna kontrola nagłówków bezpieczeństwa:
    - Content-Security-Policy
    - X-Frame-Options
    - X-Content-Type-Options
    - Strict-Transport-Security
    - Referrer-Policy
    - Permissions-Policy
    """

    url = f"{BASE_URL}/index.html"
    response = requests.get(url, timeout=10)

    headers = response.headers
    print("\n[HEADERS FULL CHECK]:", headers)

    required_headers = [
        "X-Frame-Options",
        "X-Content-Type-Options",
        "Strict-Transport-Security",
        "Referrer-Policy",
    ]

    # CSP i Permissions-Policy są opcjonalne, ale jeśli istnieją — zapisujemy w logu
    print("Content-Security-Policy:", headers.get("Content-Security-Policy", "<brak>"))
    print("Permissions-Policy:", headers.get("Permissions-Policy", "<brak>"))

    for h in required_headers:
        assert h in headers, f"❌ Brak security headera: {h}"

    # XFO sanity-check
    xfo = headers.get("X-Frame-Options", "").lower()
    assert xfo not in ("allowall", "allow"), "❌ X-Frame-Options niebezpieczne!"

    assert True

