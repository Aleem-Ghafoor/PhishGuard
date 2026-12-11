# PhishGuard — Design Principles and Patterns

**Version:** 1.1  
**Status:** Evidence-based design assessment  
**Scope:** Existing implementation only

## 1. Assessment approach

This document records design principles that can be connected to concrete implementation files. A framework feature or a small wrapper is not automatically a named design pattern. No GoF pattern is claimed unless its defining structure is demonstrated in the code.

## 2. Principles evidenced in the implementation

| Principle | Implementation evidence | How it is applied | Boundary or limitation |
|---|---|---|---|
| Separation of concerns | `accounts/`, `scanner/`, `ml_engine/` | Account workflows, scan request handling and ML inference are organized into separate modules | The scanner view still coordinates several request-level steps |
| Model/inference separation | `scanner/services.py`, `ml_engine/predictor.py` | The scanner service delegates prediction to the ML predictor | `scan_url()` is a thin delegation function, not a large business-logic layer |
| Encapsulation of persistent data | `accounts/models.py`, `scanner/models.py` | Django models define user and scan-history data and their ORM behaviour | Only `CustomUser` and `ScanHistory` are application-level models described by the current SRS |
| Input validation | `scanner/validation.py` | URL syntax and supported scheme are checked before prediction | Validation does not establish that a website is safe or trustworthy |
| Defensive error handling | `scanner/views.py` | Unexpected scan failures are logged server-side and a generic error is returned to the client | Verify exception boundaries and logger configuration in the deployed environment |
| Least-privilege access to history | `scanner/views.py` | History endpoints require authentication and filter records for the current user | This protection applies to history access; public scanning remains intentional |
| Reuse of framework services | Django authentication, forms, ORM and cache framework | Existing Django facilities are used for common web-application concerns | Framework use alone is not evidence of a custom design pattern |

## 3. Module boundaries

```mermaid
flowchart LR
    A[accounts app] --> D[Django application]
    S[scanner app] --> D
    S --> P[ML predictor]
    P --> F[Feature extractor]
    P --> M[Random Forest artifact]
    S --> H[(ScanHistory)]
    A --> U[(CustomUser)]
```

The scanner handles request orchestration and delegates prediction. The ML package is responsible for feature extraction and model inference. Account management is kept in its own Django app.

## 4. Pattern assessment

No named Gang of Four pattern is asserted in this document. In particular:

- `scanner.services.scan_url()` is a thin delegation boundary; it should not be described as a sophisticated Service Layer pattern without further evidence.
- Django's ORM, authentication framework and forms are framework facilities. Their use does not by itself prove that the application implements a custom Repository, Factory, Strategy or Observer pattern.
- Add a named pattern only after identifying its participating classes/functions and showing how their structure matches the pattern.

## 5. Design trade-offs and limitations

- Separating ML inference from HTTP handling makes the prediction component easier to inspect independently, but the scanner view remains responsible for validation, persistence and response construction.
- Per-IP throttling protects the public scan endpoint. Shared rate-limit counters depend on the configured Redis backend being available and consistently configured across workers.
- Saving only authenticated users' successful scans avoids retaining guest history, but guest users cannot retrieve previous scans.
- The current URL-only analysis avoids automatically contacting submitted sites, but it cannot inspect page content, redirects or runtime behaviour.

## 6. Review checklist

- [ ] Confirm references still match the current source tree.
- [ ] Inspect account and scanner view responsibilities after code changes.
- [ ] Verify history ownership checks remain in place.
- [ ] Verify model feature schema and artifact compatibility.
- [ ] Add named patterns only when their implementation is demonstrated.
- [ ] Revisit this assessment after substantial architectural changes.

## 7. Related files

- `accounts/models.py`
- `accounts/views.py`
- `scanner/models.py`
- `scanner/views.py`
- `scanner/services.py`
- `scanner/validation.py`
- `scanner/rate_limit.py`
- `ml_engine/feature_extractor.py`
- `ml_engine/predictor.py`
