import requests
from tests.config import BASE_URL

def test_directory_traversal():
    """
    Próba directory traversal.
    Jeśli API udostępnia pliki, to ../../etc/passwd NIE może działać.
    """

    payload = "../../etc/passwd"
    url = f"{BASE_URL}/files/{payload}"

    r = requests.get(url)

    assert r.status_code in [400, 403, 404], \
        "❌ Directory Traversal możliwy! Serwer czyta pliki spoza katalogu."

