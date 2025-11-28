import requests
from tests.config import BASE_URL

def test_cors_policy():
    """
    Test sprawdza, czy API zwraca poprawne nagłówki CORS.
    Minimalne wymagania: brak Access-Control-Allow-Origin: *
    """

    r = requests.get(f"{BASE_URL}/", headers={"Origin": "http://evil.com"})

    # Serwer nie powinien dopuszczać dowolnych domen
    assert r.headers.get("Access-Control-Allow-Origin") != "*", \
        "❌ Serwer dopuszcza wszystkich (CORS *)."
