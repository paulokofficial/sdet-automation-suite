# tests/config.py

# === KONFIGURACJA FRONTEND ===
BASE_URL = "https://example.com"   # NIE łączymy z Twoją stroną

# === KONFIGURACJA SUPABASE (mock / test values) ===
API_URL = "https://example-supabase.io"
API_KEY = "TEST_ONLY_FAKE_API_KEY"

# === DANE TESTOWE DO LOGOWANIA ===
credentials = {
    "email": "test@example.com",
    "password": "Incorrect123!"
}

# === HEADERS DO API (bez prawdziwych kluczy!) ===
HEADERS = {
    "apikey": API_KEY,
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}
BUCKET = "sontix"         # NAZWA TWOJEGO BUCKETA W SUPABASE
TEST_FILE = "tablet-sontix.png"  # przykładowy plik do testów