import requests
from tests.config import BASE_URL

def test_cors_headers():
    """
    Sprawdza, czy CORS zwraca prawidłowy dopuszczony origin.
    """

    headers = {"Origin": "http://example.com"}
    r = requests.get(BASE_URL, headers=headers)

    # Serwer może zwrócić brak nagłówka lub dopuszczony origin — OK.
    allowed = r.headers.get("Access-Control-Allow-Origin")

    assert allowed in [None, "http://example.com"], \
        f"❌ CORS zwrócił niedozwolony origin: {allowed}"
