# URL Scanning Activity Diagram

**Project:** PhishGuard  
**Owner:** Member 2 — Design  
**Status:** Working draft

## 1. Workflow
The activity below represents the inspected scan request path at a logical level. Confirm exact branches and response codes against `scanner/views.py`, `scanner/validation.py`, and `scanner/rate_limit.py`.

```mermaid
flowchart TD
    A([Start]) --> B[Client submits URL scan request]
    B --> C{Rate limit available?}
    C -- No --> D[Return rate-limit response]
    D --> Z([End])
    C -- Yes --> E[Validate URL input]
    E --> F{URL valid?}
    F -- No --> G[Return validation error]
    G --> Z
    F -- Yes --> H[Invoke scan service]
    H --> I[Run prediction pipeline]
    I --> J{Prediction completed?}
    J -- No --> K[Log server-side exception]
    K --> L[Return generic server error]
    L --> Z
    J -- Yes --> M{User authenticated?}
    M -- Yes --> N[Persist ScanHistory]
    M -- No --> O[Skip history persistence]
    N --> P[Build scan response]
    O --> P
    P --> Q[Return result]
    Q --> Z
```

## 2. Implementation notes
- Rate limiting is cache-based and configured for 10 scan requests per IP within a 60-second window.
- URL validation occurs before invoking the prediction service.
- The current scan view saves history only for authenticated users.
- The scan view catches unexpected exceptions, logs them server-side, and returns a generic server error response.

## 3. Verification
- [ ] Confirm all decision branches against current view code.
- [ ] Confirm validation error handling and status codes.
- [ ] Confirm persistence failure handling.
- [ ] Confirm response construction and status codes.
