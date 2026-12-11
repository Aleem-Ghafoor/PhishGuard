
# PhishGuard — System Architecture

## Overview

PhishGuard is a Django web application with a separate machine-learning inference module. The scanner accepts URL strings, validates them, extracts URL-based features, and uses a trained Random Forest model to classify URLs. It does not automatically visit or execute submitted URLs.

## High-Level Architecture

```mermaid
flowchart TD
    U[Guest / Registered User] --> UI[Django Web Interface]
    UI --> V[Scanner Views]
    V --> VAL[URL Validation]
    VAL --> S[Scanner Service]
    S --> P[ML Predictor]
    P --> FE[URL Feature Extractor]
    FE --> M[(Trained Random Forest Model)]
    M --> P
    P --> S
    S --> V
    V -->|Authenticated successful scan| H[(ScanHistory)]
    AUTH[Accounts and Authentication] --> CU[(CustomUser)]
    CU --> H
    V --> UI
    H --> DB[(SQLite Database)]
    CU --> DB
```

## Component Responsibilities

| Component                                              | Responsibility                                                                                                                                   |
| ------------------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| Django web interface                                   | Accept URL input and display scan results                                                                                                        |
| Scanner views (`scanner/views.py`)                   | Handle scan HTTP requests and responses, invoke URL validation and the scanner service, and save successful scan history for authenticated users |
| URL validation (`scanner/validation.py`)             | Validate the submitted URL format and allowed schemes before inference                                                                           |
| Scanner service (`scanner/services.py`)              | Provide a thin delegation layer that calls the ML prediction function                                                                            |
| ML predictor (`ml_engine/predictor.py`)              | Load the trained model artifact, obtain the extracted features, and return the classification result and phishing probability                    |
| Feature extractor (`ml_engine/feature_extractor.py`) | Convert a URL string into the 21-feature representation expected by the trained model                                                            |
| Trained model                                          | Perform phishing/legitimate classification using the extracted feature vector                                                                    |
| Accounts                                               | Support registration, login, logout, and authentication through the custom user model                                                            |
| CustomUser model                                       | Store application user accounts                                                                                                                  |
| ScanHistory model                                      | Store successful scan records for authenticated users                                                                                            |
| SQLite database                                        | Persist application user accounts and authenticated users' scan-history records                                                                  |

## Request Flow

1. A guest or registered user submits a URL through the Django web interface or scan API.
2. The scanner view handles the HTTP request. The scan API requires a POST request and applies the configured rate limit.
3. The view validates the submitted URL using the URL validation module.
4. The view calls the scanner service, which delegates prediction to the ML inference module.
5. The feature extractor converts the URL into the 21 features expected by the trained model.
6. The predictor uses the trained Random Forest model to produce a phishing/legitimate prediction and phishing probability.
7. The scanner view returns the result to the client.
8. If the request is successful and the user is authenticated, the view saves the scan in `ScanHistory`. Guest scans are not persisted.

## Data Model

The application defines two database models:

- `CustomUser`: the custom Django user model used for authentication.
- `ScanHistory`: stores a scan's user, URL, prediction, phishing probability, and scan timestamp.

Each `ScanHistory` record belongs to one `CustomUser`. A user can have multiple scan-history records. There are no separate application-level `Scan` or `Prediction` models.

The rate limiter uses Django's cache framework; its counters are transient cache data, not relational database entities.

## Engineering Constraints

- Keep machine-learning inference logic outside Django views.
- Keep the feature schema and feature ordering consistent between model training and inference.
- Do not fetch or execute user-submitted URLs in the current implementation.
- Restrict scan-history access to the authenticated owner of each record.
- Persist scan history only for authenticated users; guest scans are not stored.
- Do not treat a model probability as a guarantee that a URL is safe or malicious.

## Scanner Request Protection (PR #27)

The public scan API uses a per-client-IP rate limiter. The configured policy allows 10 requests within a 60-second window and returns HTTP 429 when the limit is exceeded. The limiter stores counters through Django's cache framework.

The configured cache backend is Redis (`django_redis.cache.RedisCache`). Shared counters can support consistent rate limiting across workers when they use the same Redis instance and cache configuration. URL validation is performed before model inference. Unexpected scan exceptions are logged by the scanner view, and the API returns a generic JSON error response.
