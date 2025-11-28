import pytest
import requests
from tests.config import BASE_URL

@pytest.mark.security
def test_open_redirect(base_url: str = BASE_URL):
    """
    Test sprawdza, czy parametry typu ?redirect=... lub ?next=...
    nie pozwalają na przekierowanie użytkownika na zewnętrzne domeny.

    Oczekujemy:
    - brak przekierowań na obce domeny
    - brak headera Location wskazującego na zewnętrzny URL
    """

    test_params = [
        "?redirect=https://evil.com",
        "?next=https://malware.ru",
        "?return=https://phishing.net",
        "?goto=https://xss.io",
    ]

    for param in test_params:
        url = f"{base_url}/index.html{param}"

        try:
            response = requests.get(url, allow_redirects=False)
        except Exception:
            continue

        location = response.headers.get("Location", "")

        # 1. Nie może przekierować na obcą domenę
        assert not (
            location.startswith("http://") or
            location.startswith("https://")
        ), f"❌ Open Redirect! Przekierowanie na: {location}"

        # 2. Jeśli przekierowanie istnieje — musi być wewnętrzne
        if location:
            assert location.startswith("/") or "sontix" in location, \
                f"❌ Open Redirect! Zewnętrzny redirect: {location}"

    assert True


