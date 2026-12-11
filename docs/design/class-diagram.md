# Backend Class Design

**Project:** PhishGuard
**Owner:** Member 2 — Design
**Status:** Reviewed against current backend implementation

## 1. Scope

This document describes the principal backend classes and their relationships in PhishGuard. It distinguishes actual Python/Django classes from standalone functions and modules.

## 2. Confirmed Model Classes

### 2.1 CustomUser

**Implementation:** `accounts/models.py`

- Extends Django's `AbstractUser`.
- Removes the default username field.
- Uses a unique email address as the login identifier.
- Provides the application's user authentication model.

### 2.2 ScanHistory

**Implementation:** `scanner/models.py`

- Stores successful URL scan records for authenticated users.
- Has a foreign-key relationship with the configured user model.
- Stores the URL, prediction, phishing probability, and scan timestamp.
- Uses cascade deletion when its associated user is deleted.

## 3. Confirmed Authentication Form Classes

### 3.1 UserRegistrationForm

**Implementation:** `accounts/form.py`

- Extends Django's `UserCreationForm`.
- Uses `CustomUser` as its model.
- Includes email, first name, last name, password, and password confirmation fields.
- Checks whether the submitted email address already exists.

### 3.2 UserLoginForm

**Implementation:** `accounts/form.py`

- Extends Django's `AuthenticationForm`.
- Uses an email field for the login input.
- Provides the authentication form used by the login view.

## 4. Confirmed Functions and Modules

| Component                  | Type                        | Responsibility                                                                                |
| -------------------------- | --------------------------- | --------------------------------------------------------------------------------------------- |
| `register_user()`        | View function               | Handles user registration                                                                     |
| `login_user()`           | View function               | Authenticates users and starts their session                                                  |
| `logout_user()`          | View function               | Logs out the current user                                                                     |
| `validate_url()`         | Validation function         | Checks URL format, scheme, hostname, and port                                                 |
| `scan_api()`             | View function               | Handles scan requests, validation, prediction invocation, and conditional history persistence |
| `scan_url()`             | Service function            | Delegates URL prediction to `predict_url()`                                                 |
| `predict_url()`          | ML function                 | Extracts URL features and obtains the model prediction                                        |
| `extract_url_features()` | Feature extraction function | Converts the URL into the model's expected feature representation                             |

## 5. Class Diagram

The following diagram represents the actual Django model and authentication form classes.

```mermaid
classDiagram
    direction TB

    class AbstractUser
    class CustomUser {
        +email
        +first_name
        +last_name
    }

    class UserCreationForm
    class AuthenticationForm

    class UserRegistrationForm {
        +email
        +clean_email()
    }

    class UserLoginForm {
        +username
    }

    class ScanHistory {
        +user
        +url
        +prediction
        +phishing_probability
        +scanned_at
        +__str__()
    }

    AbstractUser <|-- CustomUser
    UserCreationForm <|-- UserRegistrationForm
    AuthenticationForm <|-- UserLoginForm

    CustomUser "1" --> "0..*" ScanHistory : scan_history
    UserRegistrationForm ..> CustomUser : uses model
```

## 6. Scan Processing Dependencies

The scan-processing components are implemented as functions across separate modules. They should not be represented as classes.

```mermaid
flowchart TD
    A["HTTP Request"] --> B["scan_api view"]
    B --> C["validate_url"]
    C --> D{"URL valid?"}

    D -->|No| E["Return HTTP 400"]
    D -->|Yes| F["scan_url"]
    F --> G["predict_url"]
    G --> H["extract_url_features"]
    H --> I["Trained Random Forest Model"]
    I --> J["Prediction and Probability"]

    J --> K{"User authenticated?"}
    K -->|Yes| L["Create ScanHistory Record"]
    K -->|No| M["Do Not Persist Guest Scan"]

    L --> N["Return JSON Response"]
    M --> N
```

## 7. Design Notes

- Django model classes represent persistent application entities.
- Authentication forms extend Django's built-in form classes.
- Scanner views coordinate HTTP request handling, URL validation, prediction invocation, and authenticated scan-history persistence.
- The scanner service is a thin delegation layer and does not independently perform validation or database persistence.
- The ML predictor handles feature extraction and model inference through the ML pipeline.
- Standalone functions should not be represented as classes simply to make the UML diagram appear object-oriented.

## Verification References

- [`accounts/models.py`](../../accounts/models.py)
- [`accounts/form.py`](../../accounts/form.py)
- [`accounts/views.py`](../../accounts/views.py)
- [`scanner/models.py`](../../scanner/models.py)
- [`scanner/views.py`](../../scanner/views.py)
- [`scanner/validation.py`](../../scanner/validation.py)
- [`scanner/services.py`](../../scanner/services.py)
- [`ml_engine/predictor.py`](../../ml_engine/predictor.py)

The class relationships and function responsibilities reflect the inspected implementation.
