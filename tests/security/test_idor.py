import requests
from tests.config import BASE_URL

def test_idor_access_control():
    """
    Test IDOR – użytkownik nieautoryzowany NIE może pobierać cudzych danych.
    """

    target_user_id = 1
    url = f"{BASE_URL}/api/users/{target_user_id}"

    r = requests.get(url)

    assert r.status_code in [401, 403], \
        "❌ IDOR podatny! Można pobrać dane innego użytkownika bez logowania."
