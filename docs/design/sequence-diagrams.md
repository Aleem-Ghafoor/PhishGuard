# Backend Sequence Diagrams

**Project:** PhishGuard  
**Owner:** Member 2 — Design  
**Status:** Working draft

## 1. URL scan request
The sequence below reflects the inspected scan API flow. Verify exact response keys and helper signatures against current source before approval.

```mermaid
sequenceDiagram
    actor Client
    participant View as scanner.views.scan_api
    participant Limit as scan_rate_limit
    participant Validation as scanner.validation
    participant Service as scanner.services.scan_url
    participant Predictor as ml_engine.predictor
    participant DB as Database

    Client->>View: POST scan request
    View->>Limit: Apply per-IP rate limit
    alt Rate limit exceeded
        Limit-->>Client: HTTP 429
    else Request allowed
        View->>Validation: Validate submitted URL
        alt Invalid URL
            Validation-->>View: Validation failure
            View-->>Client: Client error response
        else Valid URL
            View->>Service: scan_url(url)
            Service->>Predictor: predict_url(url)
            Predictor-->>Service: prediction result
            Service-->>View: prediction result
            opt Authenticated user
                View->>DB: Create ScanHistory record
                DB-->>View: Saved record
            end
            View-->>Client: Scan result response
        end
    end
```

## 2. Scan history retrieval
```mermaid
sequenceDiagram
    actor Client
    participant View as scanner.views.scan_history_api
    participant Auth as Django login_required
    participant DB as Database
    Client->>View: GET scan history
    View->>Auth: Check authentication
    alt Not authenticated
        Auth-->>Client: Authentication redirect / denial
    else Authenticated
        View->>DB: Filter ScanHistory by current user
        DB-->>View: User's scan records
        View-->>Client: History response
    end
```

## 3. Registration and login
This sequence is intentionally pending. Complete it after verifying `accounts/urls.py`, `accounts/views.py`, `accounts/form.py`, and the configured authentication backend. Do not assume the flow from framework defaults.

## 4. Verification checklist
- [ ] Confirm HTTP method and route for each endpoint.
- [ ] Confirm validation and error response behaviour.
- [ ] Confirm rate-limit decorator ordering.
- [ ] Confirm prediction exceptions and logging behaviour.
- [ ] Confirm persistence fields and authenticated-user condition.
- [ ] Confirm scan-history response shape and authentication behaviour.
- [ ] Add registration/login sequence after source inspection.
