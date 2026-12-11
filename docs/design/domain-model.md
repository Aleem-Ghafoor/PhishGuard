# Domain Model

**Project:** PhishGuard
**Owner:** Member 2 — Design
**Status:** Reviewed against current Django model definitions

## 1. Purpose

This document describes the persistent domain entities implemented in PhishGuard's Django model layer. It focuses on the actual database models and their relationships rather than introducing conceptual entities that do not exist in the implementation.

## 2. Identified Entities

### 2.1 CustomUser

**Implementation:** `accounts/models.py`

`CustomUser` is the application's custom authentication model. It extends Django's built-in `AbstractUser` model.

**Implemented characteristics:**

- Inherits standard user fields and authentication functionality from `AbstractUser`.
- Removes the default `username` field.
- Uses a unique email address as the login identifier.
- Sets `USERNAME_FIELD = 'email'`.
- Defines `first_name` and `last_name` as required fields through `REQUIRED_FIELDS`.

**Key configuration:**

| Attribute           | Behaviour                          |
| ------------------- | ---------------------------------- |
| `username`        | Removed (`None`)                 |
| `email`           | Email field with unique constraint |
| `USERNAME_FIELD`  | `email`                          |
| `REQUIRED_FIELDS` | `first_name`, `last_name`      |
| Parent model        | Django `AbstractUser`            |

### 2.2 ScanHistory

**Implementation:** `scanner/models.py`

`ScanHistory` stores successful scan records associated with authenticated users.

| Attribute                | Type / Behaviour                                       |
| ------------------------ | ------------------------------------------------------ |
| `user`                 | Foreign key to `settings.AUTH_USER_MODEL`            |
| `url`                  | `URLField`, maximum length 2048                      |
| `prediction`           | `CharField`, maximum length 20                       |
| `phishing_probability` | `FloatField`                                         |
| `scanned_at`           | `DateTimeField`, automatically populated on creation |

**Additional model behaviour:**

- The user relationship uses `on_delete=models.CASCADE`.
- The foreign key uses `related_name='scan_history'`.
- Records are ordered by `-scanned_at`, so newest scans appear first.
- The plural display name is `Scan Histories`.
- The string representation contains the URL and prediction.

## 3. Relationships

- One `CustomUser` can have multiple `ScanHistory` records.
- Each `ScanHistory` record belongs to exactly one user.
- Deleting a user also deletes their associated scan-history records because the relationship uses cascade deletion.
- Guest scans are not persisted in the `ScanHistory` model.



## 4. Mermaid Class Diagram

```mermaid
classDiagram
    class AbstractUser {
        +authentication fields
        +first_name
        +last_name
    }

    class CustomUser {
        -username = None
        +email
        +USERNAME_FIELD = email
        +REQUIRED_FIELDS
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
    CustomUser "1" --> "0..*" ScanHistory
```

## 5. Explicit Exclusions

The inspected Django model definitions identify only two application-level models:

- `CustomUser`
- `ScanHistory`

There are no separate application-level `Scan` or `Prediction` database models in the inspected implementation. Prediction information is stored as fields within `ScanHistory`.

The rate-limiting counters use Django's cache framework and are not represented as relational database entities in this domain model.

## 6. Verification Notes

The entity definitions and relationships in this document have been checked against:

- `accounts/models.py`
- `scanner/models.py`

The field types, relationship behaviour, record ordering, and model configuration described above reflect those model definitions.

Database migration consistency should be checked separately before treating the database schema as fully verified.
