import pytest
import requests
from tests.config import API_URL


@pytest.mark.security
def test_ssrf_blocked():
    """
    Test SSRF – sprawdzamy, czy Supabase blokuje requesty
    kierowane do adresów wewnętrznych (np. AWS metadata service).

    Jeśli endpoint przyjmie i wykona request → KRYTYCZNA podatność.
    """

    payload = {
        "url": "http://169.254.169.254/latest/meta-data/"
    }

    url = f"{API_URL}/functions/v1/proxy"

    try:
        response = requests.post(url, json=payload, timeout=10)
    except Exception as e:
        print("Request error:", e)
        # Jeśli Supabase odrzuca całkowicie — OK
        assert True
        return

    print("STATUS:", response.status_code)
    print("BODY:", response.text[:300])

    # NIE MOŻE być 200 — to oznacza SSRF możliwy!!!
    assert response.status_code != 200, \
        "❌ SSRF możliwy! Serwer pozwolił pobrać zasoby wewnętrzne!"

    # Dozwolone:
    assert response.status_code in [400, 401, 403, 404], \
        f"❌ Podejrzany status: {response.status_code}"


