import pytest
import requests
from urllib.parse import urlencode
from tests.config import BASE_URL


@pytest.mark.security
@pytest.mark.parametrize("payload", [
    "<script>alert('XSS')</script>",
    "' OR '1'='1",
    "\" OR \"1\"=\"1",
    "<img src=x onerror=alert(1)>",
])
def test_reflected_xss_sqli_in_query(payload):
    """
    Test sprawdza, czy payload XSS/SQLi nie jest zwracany
    bezpośrednio w HTML — prosty reflected-XSS checker.
    """

    params = {"q": payload}
    url = f"{BASE_URL}/index.html?{urlencode(params)}"

    resp = requests.get(url, timeout=10)

    # Strona musi się zwrócić normalnie
    assert resp.status_code in (200, 304)

    body = resp.text

    # Payload nie może być odzwierciedlony w odpowiedzi
    assert payload not in body, "❌ Payload XSS został zwrócony w HTML!"


