# Backend Class Design

**Project:** PhishGuard  
**Owner:** Member 2 — Design  
**Status:** Working draft

## 1. Scope
Record principal backend classes and responsibilities confirmed from the inspected source. This is not intended to imply that every Django function is a class.

## 2. Confirmed model classes
- `accounts.models.CustomUser`: custom authentication user model extending Django `AbstractUser`.
- `scanner.models.ScanHistory`: persistent record of an authenticated user's URL scan result.

## 3. Confirmed service boundary
- `scanner.services.scan_url(url)`: delegates URL prediction to `ml_engine.predictor.predict_url`.
- `ml_engine.predictor.predict_url(url)`: obtains a prediction using the configured model pipeline.
- `scanner.validation`: provides URL validation functions used by the scan request flow.

## 4. Class relationship view
```mermaid
classDiagram
    class AbstractUser
    class CustomUser
    class ScanHistory
    class ScanService {
        +scan_url(url)
    }
    class Predictor {
        +predict_url(url)
    }
    AbstractUser <|-- CustomUser
    CustomUser "1" --> "0..*" ScanHistory
    ScanService ..> Predictor : delegates prediction
    ScanService ..> URLValidation : validation is handled in request flow
```

## 5. Design notes
The scan API view currently coordinates request handling, validation, prediction invocation, persistence for authenticated users, and response construction. The service function is a thin delegation layer. Keep this distinction accurate when discussing separation of concerns.

## 6. Verification required
- Inspect full account forms and views.
- Inspect all functions in `scanner/validation.py` and `ml_engine/predictor.py`.
- Confirm exact class and function names before adding elements.
- Review migrations for model fields and constraints.
