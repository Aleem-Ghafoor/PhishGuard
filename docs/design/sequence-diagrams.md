# Backend Sequence Diagrams

**Project:** PhishGuard
**Owner:** Member 2 — Design
**Status:** Reviewed against current backend implementation

## 1. URL Scan Request

This sequence describes how a guest or registered user submits a URL for phishing detection.

```mermaid
sequenceDiagram
    actor Client
    participant View as scanner.views.scan_api
    participant Limit as scan_rate_limit
    participant Validation as validate_url
    participant Service as scan_url
    participant Predictor as predict_url
    participant Extractor as extract_url_features
    participant Model as Random Forest Model
    participant DB as ScanHistory

    Client->>View: POST /scanner/scan_api/
    View->>View: Check HTTP method

    alt Invalid HTTP method
        View-->>Client: HTTP 405 Method Not Allowed
    else POST request
        View->>Limit: Apply per-IP rate limit

        alt Rate limit exceeded
            Limit-->>Client: HTTP 429 Too Many Requests
        else Request allowed
            View->>Validation: validate_url(url)

            alt Invalid URL
                Validation-->>View: Validation failure
                View-->>Client: HTTP 400 Bad Request
            else Valid URL
                Validation-->>View: URL is valid
                View->>Service: scan_url(cleaned_url)
                Service->>Predictor: predict_url(url)
                Predictor->>Extractor: extract_url_features(url)
                Extractor-->>Predictor: 21 URL features
                Predictor->>Model: predict_proba(features)
                Model-->>Predictor: Phishing probability
                Predictor-->>Service: Prediction result
                Service-->>View: Prediction result

                opt Authenticated user
                    View->>DB: Create ScanHistory record
                    DB-->>View: Record saved
                end

                View-->>Client: HTTP 200 Scan result JSON
            end
        end
    end
```

## 2. Scan History Retrieval

Only authenticated users can access their scan history.

```mermaid
sequenceDiagram
    actor Client
    participant View as scan_history_api
    participant Auth as Django login_required
    participant DB as ScanHistory

    Client->>View: GET /scanner/history/api/
    View->>Auth: Check authentication

    alt Not authenticated
        Auth-->>Client: Redirect to login
    else Authenticated
        Auth-->>View: Authentication successful
        View->>DB: Filter records by request.user
        DB-->>View: Return user's scan records
        View->>View: Format scan history JSON
        View-->>Client: HTTP 200 History response
    end
```

## 3. User Registration

The registration process uses `UserRegistrationForm` and the `CustomUser` model.

```mermaid
sequenceDiagram
    actor User
    participant View as register_user
    participant Form as UserRegistrationForm
    participant DB as CustomUser

    User->>View: GET /accounts/register/
    View->>Form: Create empty registration form
    Form-->>View: Registration form
    View-->>User: Display registration page

    User->>View: POST registration data
    View->>Form: Validate submitted data
    Form->>DB: Check email uniqueness
    DB-->>Form: Email availability

    alt Invalid form or duplicate email
        Form-->>View: Validation errors
        View-->>User: Display registration form with errors
    else Valid form
        Form->>DB: Save new CustomUser
        DB-->>Form: User created
        Form-->>View: Registration successful
        View-->>User: Redirect to login
    end
```

## 4. User Login

The login process uses `UserLoginForm`, Django authentication, and session login.

```mermaid
sequenceDiagram
    actor User
    participant View as login_user
    participant Form as UserLoginForm
    participant Auth as Django Authentication
    participant Session as Django Session

    User->>View: GET /accounts/login/
    View->>Form: Create empty login form
    Form-->>View: Login form
    View-->>User: Display login page

    User->>View: POST email and password
    View->>Form: Validate credentials
    Form->>Auth: Authenticate user

    alt Invalid credentials
        Auth-->>Form: Authentication failed
        Form-->>View: Form errors
        View-->>User: Display login form with errors
    else Valid credentials
        Auth-->>Form: Authenticated user
        Form-->>View: Return user
        View->>Session: login(request, user)
        Session-->>View: Session established
        View-->>User: Redirect to dashboard
    end
```

## 5. User Logout

The logout view only performs logout when the request method is POST.

```mermaid
sequenceDiagram
    actor User
    participant View as logout_user
    participant Auth as Django Authentication

    User->>View: POST /accounts/logout/
    View->>Auth: logout(request)
    Auth-->>View: Session logged out
    View-->>User: Redirect to home

    Note over User,View: A non-POST request redirects to home without logging out.
```

## 6. Error Handling During Scanning

Unexpected exceptions during prediction or scan-history persistence are handled by the scan API.

```mermaid
sequenceDiagram
    actor Client
    participant View as scan_api
    participant Service as scan_url
    participant Logger as Django Logger

    Client->>View: Submit valid URL
    View->>Service: scan_url(url)

    alt Prediction or persistence exception
        Service-->>View: Raise exception
        View->>Logger: logger.exception()
        Logger-->>View: Exception logged
        View-->>Client: HTTP 500 Generic JSON error
    else Successful scan
        Service-->>View: Prediction result
        View-->>Client: HTTP 200 Success JSON
    end
```

## 7. Verification References

The sequences were checked against the following implementation files:

- `PhishGuard/urls.py`
- `accounts/urls.py`
- `accounts/views.py`
- `accounts/form.py`
- `scanner/urls.py`
- `scanner/views.py`
- `scanner/validation.py`
- `scanner/rate_limit.py`
- `scanner/services.py`
- `ml_engine/predictor.py`

## 8. Implementation Notes

- The scan API accepts POST requests only.
- The rate limiter allows 10 requests per client IP within a 60-second window.
- URL validation occurs before prediction.
- The ML predictor uses 21 URL features and the configured trained model.
- Successful scan records are saved only for authenticated users.
- Scan history is restricted to the currently authenticated user.
- Registration creates a `CustomUser` account but does not automatically log the user in.
- Successful login redirects to the dashboard.
- Successful logout redirects to the home pag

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
