# PhishGuard — Django App Responsibilities

**Version:** 1.2  
**Date:** 9 December 2026  
**Status:** Consolidated and aligned with SRS v1.1

## 1. Overview

PhishGuard is a Django web application that provides account workflows and URL-based phishing classification. The Django project coordinates the web request lifecycle, while the `accounts`, `scanner` and `ml_engine` modules have distinct responsibilities.

This document describes the current implementation. It does not describe proposed modules as if they already exist.

## 2. Relevant project structure

```text
PhishGuard/
├── PhishGuard/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── asgi.py
│   └── wsgi.py
├── accounts/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── form.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
├── scanner/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── rate_limit.py
│   ├── services.py
│   ├── tests.py
│   ├── urls.py
│   ├── validation.py
│   └── views.py
├── ml_engine/
│   ├── feature_extractor.py
│   ├── predictor.py
│   └── model/
│       └── random_forest_v3_group.pkl
├── templates/
├── static/
├── tests/
├── docs/
├── manage.py
└── requirements.txt
```

This is a focused view of the relevant application modules, not a complete listing of every repository file.

## 3. Django project package — `PhishGuard/`

| File | Responsibility |
|---|---|
| `settings.py` | Django settings, installed applications, middleware, database and cache configuration |
| `urls.py` | Root URL routing for application modules |
| `views.py` | Project-level home/dashboard views |
| `asgi.py` | ASGI application entry point |
| `wsgi.py` | WSGI application entry point |

The project package configures and connects the Django applications. It does not contain the ML feature extraction implementation.

## 4. Accounts application — `accounts/`

The accounts app handles authentication and account-related workflows.

| File | Responsibility |
|---|---|
| `models.py` | Defines `CustomUser` |
| `form.py` | Registration and login forms |
| `views.py` | Registration, login, logout, profile and password-change workflows |
| `urls.py` | Account URL routes |
| `tests.py` | Account-related automated tests |
| `admin.py` | Django admin registration/configuration |

### Custom user model

`CustomUser` extends Django's `AbstractUser`. The default username field is removed and a unique email address is used as the login identifier.

### Account capabilities

- Register an account.
- Log in using email credentials.
- Log out using the session workflow.
- View and update profile information.
- Change the account password.

The current SRS does not define a separate application-level administrator user-management use case.

## 5. Scanner application — `scanner/`

The scanner app coordinates URL submission, validation, inference delegation and scan-history operations.

| File | Responsibility |
|---|---|
| `models.py` | Defines `ScanHistory` |
| `views.py` | Scanner page, scan API, history page and history API |
| `services.py` | Delegates URL prediction to the ML predictor |
| `validation.py` | Validates submitted URL syntax |
| `rate_limit.py` | Applies per-client-IP scan request limits |
| `urls.py` | Scanner and history URL routes |
| `tests.py` | Scanner validation and API tests |
| `admin.py` | Django admin registration/configuration |

### Scan workflow

1. The scan API accepts a POST request.
2. The view checks the request method and applies rate limiting.
3. URL validation runs before inference.
4. The view calls `scanner.services.scan_url()`.
5. The service delegates to `ml_engine.predictor.predict_url()`.
6. A successful result is saved only when the requester is authenticated.
7. The result is returned to the client.

Guest scans are allowed but are not persisted. Scan-history endpoints require authentication and filter records to the current user.

## 6. Machine-learning package — `ml_engine/`

| File / directory | Responsibility |
|---|---|
| `feature_extractor.py` | Extracts the 21 URL-based features expected by the current model |
| `predictor.py` | Coordinates feature extraction, model inference and prediction output |
| `model/random_forest_v3_group.pkl` | Current V3 Random Forest model artifact |

The predictor uses the feature schema and model metadata associated with the artifact. The feature order and model artifact must remain compatible.

Training and dataset-preparation scripts are development-time activities; they are not run for each incoming scan request.

## 7. Templates and static assets

| Directory | Responsibility |
|---|---|
| `templates/` | HTML templates rendered by Django views |
| `static/` | CSS, JavaScript and other static frontend resources |

The frontend sends scan requests to the backend and displays the returned result. It does not replace server-side URL validation or access control.

## 8. Testing resources

The repository contains Django tests in:

- `accounts/tests.py`
- `scanner/tests.py`

It also contains browser automation resources under `tests/automation/selenium/` and manual testing evidence under `tests/`.

The presence of a test file does not establish that its tests have passed. Record actual execution output separately.

## 9. Main module interaction

```mermaid
flowchart TD
    U[User] --> UI[Scanner interface]
    UI --> V[scanner.views]
    V --> M[Method check]
    M --> R[Rate limiter]
    R --> VAL[URL validation]
    VAL --> S[scanner.services]
    S --> P[ml_engine.predictor]
    P --> FE[Feature extractor]
    FE --> MODEL[Random Forest artifact]
    MODEL --> P
    P --> V
    V --> AUTH{Authenticated user?}
    AUTH -->|Yes| DB[(ScanHistory)]
    AUTH -->|No| RESP[Return result without persistence]
    DB --> RESP
    RESP --> UI
```

The diagram shows the scan request path. Account authentication is provided by Django and the `accounts` app.

## 10. URL routes

| Endpoint | Method | Access | Purpose |
|---|---|---|---|
| `/scanner/scan/` | GET | Public | Scanner page |
| `/scanner/scan_api/` | POST | Public, rate-limited | URL scanning API |
| `/scanner/history/` | GET | Authenticated | User's scan-history page |
| `/scanner/history/api/` | GET | Authenticated | User's scan-history data |
| `/accounts/register/` | GET, POST | Public | Registration |
| `/accounts/login/` | GET, POST | Public | Login |
| `/accounts/logout/` | POST | Authenticated | Logout |
| `/accounts/profile/` | GET, POST | Authenticated | Profile view/update |
| `/accounts/change-password/` | GET, POST | Authenticated | Password change |

## 11. Security and implementation boundaries

- URL validation occurs before model inference.
- The public scan API is limited to 10 requests per client IP per 60-second window.
- The configured Redis cache backend stores rate-limit counters; consistent enforcement across workers depends on shared Redis configuration and availability.
- Scan-history endpoints require authentication and return only the current user's records.
- Unexpected scan errors are logged server-side and generic errors are returned to clients.
- Submitted URLs are analyzed as strings; the application does not automatically visit or execute them.

## 12. Revision history

| Version | Date | Description |
|---|---|---|
| 1.0 | 17 November 2026 | Initial module-responsibility documentation |
| 1.1 | 9 December 2026 | Updated module names, routing, ML workflow and scanner behaviour |
| 1.2 | 9 December 2026 | Removed duplicated/stale sections and consolidated implementation-aligned responsibilities |

---
**End of document**
