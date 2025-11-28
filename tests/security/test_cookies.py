import requests
from tests.config import BASE_URL

def test_secure_cookie_flags():
    """
    Test bezpieczeństwa plików cookie — muszą mieć flagi:
    - HttpOnly
    - Secure
    - SameSite
    """

    r = requests.get(BASE_URL)

    cookies = r.cookies

    for cookie in cookies:
        assert cookie.has_nonstandard_attr("HttpOnly") or cookie._rest.get("HttpOnly"), \
            "❌ Cookie bez HttpOnly!"
        assert cookie.secure, "❌ Cookie bez Secure!"
        assert cookie._rest.get("SameSite") is not None, "❌ Cookie bez SameSite!"



