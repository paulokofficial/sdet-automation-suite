# SDET Automation Portfolio – Sontix Smart Scanner
![CI](https://github.com/paulokofficial/sdet-automation-suite/actions/workflows/run-tests.yml/badge.svg)


This repository is my personal **SDET / QA Automation portfolio project**, built around a real web application (Sontix Smart Scanner).  
It demonstrates how I design, structure and organize a complete automation framework covering:

- **UI tests** (Playwright + Python)
- **API tests** (Requests)
- **Security testing** inspired by **OWASP Top 10**
- **End-to-End flows**
- **Modular PyTest fixtures**
- **Allure reports**
- **CI-ready structure**

The purpose of this repository is to show how I approach automation as a professional SDET—from clean code structure to maintainable, scalable architecture.

> 📝 Note  
> All tests in this repository are provided **for viewing purposes only**.  
> They are intentionally not executed automatically.  
> You can open the files, explore the code, and see my approach,  
> but running the full suite is optional.

---

## 🚀 Tech stack

- **Python 3.10+**
- **PyTest**
- **Playwright** (UI automation)
- **Requests** (API automation)
- **Allure** (test reporting)
- **OWASP-based security test suite**
- **JSON config per environment**
- **Modular Page Object Model**
- **GitHub-ready project structure**

---

## 📂 Project structure

Below is a simplified version of the folder layout:

```text
sdet-automation-suite/
│
├── tests/
│ ├── api/ # API tests (CRUD, validation, negative scenarios)
│ │ ├── client.py
│ │ ├── test_api_add_product.py
│ │ ├── test_api_delete_product.py
│ │ ├── test_api_get_products.py
│ │ └── test_basic_api.py
│ │
│ ├── ui/ # Playwright UI tests + Page Objects
│ │ ├── pages/
│ │ │ ├── base_page.py
│ │ │ ├── login_page.py
│ │ │ └── dashboard_page.py
│ │ └── test_login_and_basic_flow.py
│ │
│ ├── e2e/ # Full end-to-end flows
│ │ └── test_e2e_add_product.py
│ │
│ ├── performance/ # Performance / load / response time checks
│ │ ├── test_perf_api.py
│ │ └── test_perf_login.py
│ │
│ ├── security/ # OWASP-based security suite
│ │ ├── test_bruteforce.py
│ │ ├── test_cookies.py
│ │ ├── test_cors.py
│ │ ├── test_cors_policy.py
│ │ ├── test_csrf.py
│ │ ├── test_dir_traversal.py
│ │ ├── test_idor.py
│ │ ├── test_jwt_tampering.py
│ │ ├── test_login_fuzzer.py
│ │ ├── test_open_redirect.py
│ │ ├── test_rate_limit.py
│ │ ├── test_rate_limit_supabase.py
│ │ ├── test_reflected_payloads.py
│ │ ├── test_security_headers.py
│ │ ├── test_security_headers_full.py
│ │ ├── test_sql_injection.py
│ │ ├── test_ssrf.py
│ │ ├── test_storage_delete_blocked.py
│ │ ├── test_storage_public_access.py
│ │ └── test_storage_upload_blocked.py
│ │
│ ├── conftest.py # Global fixtures (UI, API, base_url)
│ └── config.py # API_URL, creds, endpoints
│
├── config/
│ ├── env.dev.json
│ └── env.prod.json
│
├── reports/
│ └── allure/ # (optional) example Allure results
│
├── requirements.txt
└── README.md


---

# 🔐 Security & Vulnerability Coverage (OWASP Top 10)

This project includes real-world security checks such as:

- SQL Injection (`" OR "1"="1`)
- XSS (reflected & stored payloads)
- CSRF detection
- CORS misconfiguration detection
- Directory traversal (`../../etc/passwd`)
- Open redirect
- Bruteforce / rate limit testing
- JWT tampering tests  
- SSRF
- Public bucket access checks (Supabase-like)
- Upload/delete without token checks
- Cookie security flags (HttpOnly, Secure)

These tests simulate real security audit behaviours used in pentesting-oriented QA teams.

---

# 🧪 Test Categories

### **UI Automation (Playwright)**
- Login
- Dashboard interactions
- Adding products
- Validating UI flows end-to-end

### **API Testing**
- POST/PUT/GET/DELETE
- Validation & negative tests
- Data structure verification
- Error handling

### **E2E Scenarios**
- Combined UI + backend checks
- Realistic flows from login → product → verification

### **Performance Tests**
- Response time assertions
- Basic rate limit behavior

### **Security Tests**
- 20+ OWASP-style tests  
- Focus on API hardening and secure configuration

---

# 📊 Allure Reports

Generate reports:

```bash
pytest --alluredir=reports/allure
#allure serve reports/allure
Or run any individual test:
#pytest tests/security/test_sql_injection.py -v

🎯 Purpose

This repository was created as:

✔️ A professional portfolio for SDET / QA Automation roles
✔️ A demonstration of strong testing architecture
✔️ A realistic example of UI + API + Security automation
✔️ A codebase that recruiters and engineers can browse without running anything
📬 Contact
Author: Pawel K.
Project: Sontix Automation Framework
