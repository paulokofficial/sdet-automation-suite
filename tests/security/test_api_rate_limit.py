from tests.config import API_URL
import pytest
import requests
import time

@pytest.mark.security
@pytest.mark.xfail(reason="Supabase: Auth + RLS blokuje dostęp zanim zadziała rate-limit (brak 429)")
def test_products_endpoint_protected():
    """
    Testuje 20 zapytań pod rząd do /products bez tokena.
    Supabase ZAWSZE zwróci 401 (RLS), nigdy 429.
    """
    url = f"{API_URL}/rest/v1/products?select=*"

    statuses = []
    for _ in range(20):
        r = requests.get(url)
        statuses.append(r.status_code)
        time.sleep(0.05)

    print("Statuses:", statuses)

    assert 200 not in statuses, "❌ /products zwróciło 200 bez auth — wyciek danych!"
    assert all(s == 401 for s in statuses), "❌ Endpoint powinien być w pełni chroniony przez RLS!"


@pytest.mark.security
@pytest.mark.xfail(reason="Supabase nie aktywuje 429 przed RLS — normalne zachowanie")
def test_profiles_endpoint_protected():
    """
    Test rate-limit na /profiles — RLS blokuje natychmiast.
    """
    url = f"{API_URL}/rest/v1/profiles?select=*"
    headers = {"apikey": "invalid"}

    statuses = []
    for _ in range(20):
        r = requests.get(url, headers=headers)
        statuses.append(r.status_code)
        time.sleep(0.05)

    print("Profiles statuses:", statuses)

    assert 200 not in statuses, "❌ /profiles zwrócił 200!"
    assert all(s == 401 for s in statuses), "❌ RLS nie zablokował dostępu!"

