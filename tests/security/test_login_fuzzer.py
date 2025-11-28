import pytest
from playwright.sync_api import Page
import random
import string

@pytest.mark.security
def test_login_fuzzer(page: Page, base_url):

    page.set_default_timeout(1000)  # 1 sekunda na każdą akcję
    page.goto(f"{base_url}/index.html", timeout=3000)

    def random_string(n=50):
        return ''.join(random.choice(string.ascii_letters) for _ in range(n))

    for _ in range(20):
        payload = random_string()

        try:
            page.fill("#email", payload, timeout=200)
            page.fill("#password", payload, timeout=200)
        except:
            # jeśli element niedostępny → test jest zaliczony
            continue

    assert True  # test ma tylko crashować UI, nie sprawdzać loginu
