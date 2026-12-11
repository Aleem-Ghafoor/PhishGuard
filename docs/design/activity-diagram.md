# URL Scanning Activity Diagram

**Project:** PhishGuard
**Owner:** Member 2 — Design
**Status:** Reviewed against current backend implementation

## 1. Purpose

This activity diagram represents the URL scanning workflow implemented in PhishGuard. It covers HTTP method validation, rate limiting, URL validation, machine-learning prediction, conditional scan-history persistence, and error handling.

## 2. URL Scanning Activity Diagram

```mermaid
flowchart TD
    A([Start]) --> B[User submits URL]
    B --> C{HTTP method is POST?}

    C -->|No| D[Return HTTP 405]
    D --> Z([End])

    C -->|Yes| E[Apply IP-based rate limit]
    E --> F{Rate limit exceeded?}

    F -->|Yes| G[Return HTTP 429]
    G --> Z

    F -->|No| H[Extract URL from request]
    H --> I[Validate URL]

    I --> J{URL valid?}

    J -->|No| K[Return HTTP 400]
    K --> Z

    J -->|Yes| L[Clean URL]
    L --> M[Call scan_url]
    M --> N[Call predict_url]
    N --> O[Extract 21 URL features]
    O --> P[Run Random Forest model]
    P --> Q[Generate prediction and probability]

    Q --> R{Authenticated user?}

    R -->|Yes| S[Create ScanHistory record]
    R -->|No| T[Skip history persistence]

    S --> U[Build JSON response]
    T --> U

    U --> V[Return HTTP 200]
    V --> Z

    M -.->|Unexpected exception| W[Log exception]
    S -.->|Database exception| W
    W --> X[Return generic HTTP 500 error]
    X --> Z
```

## 3. Activity Descriptions

| Activity             | Description                                           |
| -------------------- | ----------------------------------------------------- |
| Submit URL           | User submits a URL through the scanning interface     |
| HTTP method check    | The scan API accepts POST requests only               |
| Rate limiting        | Checks the number of requests from the client IP      |
| URL validation       | Checks URL format, scheme, hostname, and port         |
| Feature extraction   | Extracts the 21 features required by the ML model     |
| Model prediction     | Random Forest model predicts phishing or legitimate   |
| Authentication check | Determines whether the current user is authenticated  |
| History persistence  | Saves successful scan results for authenticated users |
| JSON response        | Returns the scan result to the client                 |

## 4. Implementation Notes

- The scan API uses the `require_POST` decorator.
- The rate limiter allows 10 requests per client IP within a 60-second window.
- Rate limiting is implemented using Django's cache framework.
- URL validation occurs before invoking the prediction service.
- The feature extractor generates 21 features for model inference.
- The trained Random Forest model returns a prediction and phishing probability.
- Successful scan records are saved only for authenticated users.
- Guest scans are not persisted.
- Unexpected exceptions during prediction or scan-history persistence are logged using `logger.exception()`.
- Unexpected errors return a generic JSON response with HTTP 500.

## 5. HTTP Response Summary

| Condition                                | HTTP Status               |
| ---------------------------------------- | ------------------------- |
| Successful scan                          | 200 OK                    |
| Invalid HTTP method                      | 405 Method Not Allowed    |
| Invalid URL                              | 400 Bad Request           |
| Rate limit exceeded                      | 429 Too Many Requests     |
| Unexpected scanning or persistence error | 500 Internal Server Error |

## Verification References

- [`scanner/views.py`](../../scanner/views.py)
- [`scanner/validation.py`](../../scanner/validation.py)
- [`scanner/rate_limit.py`](../../scanner/rate_limit.py)
- [`scanner/services.py`](../../scanner/services.py)
- [`ml_engine/predictor.py`](../../ml_engine/predictor.py)
- [`scanner/models.py`](../../scanner/models.py)

The diagram represents the current scan API implementation rather than a proposed future workflow.
