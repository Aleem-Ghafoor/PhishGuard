# PhishGuard — Scanner API Hardening

**Version:** 1.1
**Implementation reference:** PR #27 — `fix/scanner-hardening`
**Status:** Implementation-aligned documentation

## 1. Purpose

This document records the protections implemented around the public URL scanning API. The scanner remains available to guest and authenticated users. Rate limiting and input validation reduce misuse and reject malformed input before inference.

## 2. Protected request flow

```mermaid
flowchart TD
    A[POST /scanner/scan_api/] --> B{Allowed method?}
    B -->|No| C[Return HTTP 405]
    B -->|Yes| D[Check client-IP rate limit]
    D --> E{Limit exceeded?}
    E -->|Yes| F[Return HTTP 429]
    E -->|No| G[Validate URL]
    G --> H{Valid URL?}
    H -->|No| I[Return validation error]
    H -->|Yes| J[Run ML prediction]
    J --> K{Prediction successful?}
    K -->|No| L[Log exception and return generic error]
    K -->|Yes| M{Authenticated user?}
    M -->|Yes| N[Save ScanHistory]
    M -->|No| O[Do not persist guest result]
    N --> P[Return scan result]
    O --> P
```

## 3. Rate-limit policy

| Setting                 | Current value                                 |
| ----------------------- | --------------------------------------------- |
| Maximum requests        | 10                                            |
| Time window             | 60 seconds                                    |
| Key basis               | Client IP digest                              |
| Excess-request response | HTTP 429                                      |
| Cache framework         | Django cache                                  |
| Configured backend      | `Redis (django_redis.cache.RedisCache)`     |
| Redis database          | 1                                             |
| Redis address          | `redis://127.0.0.1:6379/1`                  |

The rate limiter is applied to the scan API. It is not part of the ML model and does not change the model's feature schema or prediction threshold.

### Deployment limitation

The current Django configuration uses Redis as the cache backend.
Multiple application workers can share rate-limit counters when they
connect to the same Redis instance and use the same cache configuration.

Shared rate-limiting behaviour depends on Redis availability.
If Redis is unavailable, the application cannot rely on the configured
shared cache for rate-limit enforcement.

If the application is behind a reverse proxy or load balancer,
configure trusted proxy/client-IP handling. Do not blindly trust
arbitrary client-supplied forwarded headers.

Production deployment and concurrent multi-instance load testing
should be performed in the target environment.

### 4. URL validation

The validator checks the submitted URL before the prediction service is called. The documented checks include:

- Input is a non-empty string.
- No whitespace is present in the URL.
- Scheme is HTTP or HTTPS.
- A hostname is present.
- Port syntax is numeric when supplied.
- Port value is within the valid range.
- Malformed and unsupported URL forms are rejected.

These checks validate URL syntax; they do not certify that the destination website is safe.

## 5. Error handling

Unexpected scan exceptions are logged server-side with diagnostic details. The client receives a generic error response rather than an internal stack trace or exception message.

The API also distinguishes common request failures such as unsupported HTTP methods, invalid input and exceeded rate limits.

## 6. Persistence and access control

- Guest users may submit scan requests.
- Guest scan results are not stored in the database.
- Successful authenticated scans are saved in `ScanHistory`.
- Scan-history page/API endpoints require authentication.
- History queries are filtered to the currently authenticated user.

The public scan endpoint does not make scan history public.

## 7. Tests and verification

PR #27 added tests for URL validation, scan API behaviour, rate limiting and generic error handling with server-side logging. The PR description recorded that these tests had not yet been executed locally at the time of that PR. Subsequent evidence is recorded in the current Django test report and GitHub Actions runs. The historical PR note is retained for accuracy.

Current recorded evidence:

- Django test report: `docs/quality/test-evidence/django-test-results.txt` (38 tests passed).
- GitHub Actions run [#23](https://github.com/Aleem-Ghafoor/PhishGuard/actions/runs/48836658396) and [#24](https://github.com/Aleem-Ghafoor/PhishGuard/actions/runs/48836668684): Django and Selenium suites passed.

Run the current tests before reporting a new pass:

```bash
python manage.py test scanner
```

A successful test run should be documented with the actual command output and execution date. Do not infer a passing result from the presence of tests.

## 8. Production readiness checklist

- [ ] Verify Redis availability and shared rate-limit counters across workers.
- [ ] Configure and verify trusted proxy/client-IP handling.
- [ ] Test rate limiting across workers and concurrent requests.
- [ ] Verify logging configuration and log access controls.
- [ ] Verify generic client errors do not expose internal details.
- [ ] Run scanner tests in the target environment.
- [ ] Perform an end-to-end scan with the real model artifact.
- [ ] Review rate-limit thresholds against expected traffic.

## 9. Related files

- [`scanner/views.py`](../../scanner/views.py)
- [`scanner/rate_limit.py`](../../scanner/rate_limit.py)
- [`scanner/validation.py`](../../scanner/validation.py)
- [`scanner/services.py`](../../scanner/services.py)
- [`scanner/tests.py`](../../scanner/tests.py)
- [`ml_engine/predictor.py`](../../ml_engine/predictor.py)
