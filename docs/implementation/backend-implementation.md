# PhishGuard — Backend Implementation Report

**Version:** 1.1  
**Status:** Implementation-aligned documentation  
**Reference:** SRS v1.1

## 1. Scope

This report describes the existing Django backend for account management, URL scanning, URL validation, ML inference integration, scan-history persistence, rate limiting and error handling. It documents current behaviour and does not claim that unexecuted tests have passed.

## 2. Backend components

| Component | Responsibility | Source |
|---|---|---|
| Django project | Settings and root URL routing | `PhishGuard/settings.py`, `PhishGuard/urls.py` |
| Accounts | Registration, login, logout, profile and password change | `accounts/views.py`, `accounts/form.py`, `accounts/models.py` |
| Scanner | Scanner page, scan API, history page and history API | `scanner/views.py`, `scanner/urls.py` |
| URL validation | Validates submitted URL syntax and scheme | `scanner/validation.py` |
| Scan service | Delegates a URL to the predictor | `scanner/services.py` |
| Rate limiter | Limits scan API requests by client IP | `scanner/rate_limit.py` |
| ML inference | Extracts features and predicts phishing probability | `ml_engine/feature_extractor.py`, `ml_engine/predictor.py` |
| Persistence | Stores authenticated users' successful scan results | `scanner/models.py` |

## 3. URL scan request flow

The public scan API follows this sequence:

1. The client submits a POST request to `/scanner/scan_api/`.
2. The view enforces the allowed HTTP method.
3. The rate-limit decorator checks the client-IP request counter.
4. The submitted URL is validated.
5. The view calls `scan_url(url)` in `scanner/services.py`.
6. The service delegates to `predict_url(url)` in the ML predictor.
7. The predictor extracts the expected 21 URL features and obtains a model prediction.
8. The view saves a successful result only if the requester is authenticated.
9. The API returns the prediction label and phishing probability.
10. Unexpected failures are logged server-side and a generic error is returned.

Guest users may scan URLs, but their scan results are not persisted.

## 4. URL validation

The validation module checks that the submitted value is a non-empty string, contains no whitespace, uses HTTP or HTTPS, has a hostname, and has valid port syntax and range. Validation occurs before ML inference.

Validation is syntactic. It does not establish that a URL is benign, nor does the current scanner automatically fetch or execute the submitted website.

## 5. Database persistence

The current application-level database models are:

### `CustomUser`

- Defined in `accounts/models.py`.
- Extends Django's `AbstractUser`.
- Removes the default username field.
- Uses a unique email address as the login identifier.

### `ScanHistory`

- Defined in `scanner/models.py`.
- Stores the user relationship, submitted URL, prediction label, phishing probability and scan timestamp.
- Is associated with the authenticated user who performed the scan.

The current design does not define separate `Scan` or `Prediction` models. Prediction data is stored directly in `ScanHistory`.

## 6. Account and history access

The account application provides registration, login, logout, profile update and password-change workflows. Scan-history page/API access requires authentication and returns records belonging to the current user.

The scan API itself is intentionally public. Do not confuse public scan access with access to a user's private history.

## 7. Endpoint summary

| Endpoint | Method | Access | Purpose |
|---|---|---|---|
| `/scanner/scan/` | GET | Public | Scanner page |
| `/scanner/scan_api/` | POST | Public, rate-limited | Submit URL for prediction |
| `/scanner/history/` | GET | Authenticated | Current user's history page |
| `/scanner/history/api/` | GET | Authenticated | Current user's history data |
| `/accounts/register/` | GET, POST | Public | Register an account |
| `/accounts/login/` | GET, POST | Public | Authenticate a user |
| `/accounts/logout/` | POST | Authenticated | End the session |
| `/accounts/profile/` | GET, POST | Authenticated | View/update profile |
| `/accounts/change-password/` | GET, POST | Authenticated | Change account password |

## 8. Rate limiting

The scan API is limited to 10 requests per client IP within a 60-second window. The implementation uses Django's cache framework with the configured Redis backend (`django_redis.cache.RedisCache`). Consistent enforcement across multiple workers depends on all workers using the same Redis instance and cache configuration.

When deployed behind a proxy or load balancer, trusted client-IP handling must be configured carefully. Arbitrary forwarded headers must not be trusted.

## 9. Error handling and logging

The scanner logs unexpected scan failures server-side and returns a generic error response rather than exposing internal exception details. Expected validation, method and rate-limit failures use their corresponding client-facing error responses.

Exact exception boundaries, logging configuration and deployment behaviour should be verified in the target environment.

## 10. Testing and verification status

The repository contains Django tests in `accounts/tests.py` and `scanner/tests.py`. The existence of a test function is not evidence that it has passed.

Some scanner tests mock the service or prediction function. Such tests can verify request handling and delegation, but they do not prove that the real model artifact loads and completes an end-to-end inference.

Before recording a final verification result:

```bash
python manage.py check
python manage.py test accounts scanner
```

Also verify a real scan using the configured model artifact in the intended environment. Record the actual command output and date; do not add assumed pass counts.

## 11. Known implementation boundaries

- Guest scans are not stored.
- History is restricted to the authenticated owner.
- The scanner analyzes URL strings and does not automatically visit submitted websites.
- Multi-worker rate limiting depends on Redis availability and shared cache configuration.
- Production deployment and end-to-end verification must be assessed separately.

## 12. Related documentation

- `docs/requirements/SRS.md`
- `docs/requirements/requirements-traceability-matrix.md`
- `docs/design/database-er-diagram.md`
- `docs/architecture/ml-pipeline.md`
- `docs/implementation/scanner-hardening.md`
