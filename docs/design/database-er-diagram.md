
# PhishGuard — Database ER Diagram

**Version:** 1.1
**Status:** Ready for Review
**Date:** 9 December 2026

## 1. Database Overview

PhishGuard currently has two application-level database models:

1. `CustomUser` — manages registered user accounts.
2. `ScanHistory` — stores successful URL scan results for authenticated users.

The application does not have separate `Scan` or `Prediction` models. Prediction details are stored directly in `ScanHistory`.

## 2. Entity Relationship Diagram

```mermaid
erDiagram
    CUSTOM_USER ||--o{ SCAN_HISTORY : has

    CUSTOM_USER {
        bigint id PK
        string email UK
        string password
        string first_name
        string last_name
        boolean is_active
        boolean is_staff
        boolean is_superuser
        datetime last_login
        datetime date_joined
    }

    SCAN_HISTORY {
        bigint id PK
        bigint user_id FK
        string url
        string prediction
        float phishing_probability
        datetime scanned_at
    }
```

## 3. Entity Definitions

### 3.1 CustomUser

**Implementation:** `accounts/models.py`

The application uses a custom Django user model that extends `AbstractUser`.

The default `username` field is removed, and email is configured as the unique login identifier.

| Field        | Type          | Description                |
| ------------ | ------------- | -------------------------- |
| id           | BigAutoField  | Primary key                |
| email        | EmailField    | Unique email address       |
| password     | CharField     | Hashed user password       |
| first_name   | CharField     | User's first name          |
| last_name    | CharField     | User's last name           |
| is_active    | BooleanField  | Account active status      |
| is_staff     | BooleanField  | Staff access permission    |
| is_superuser | BooleanField  | Superuser permission       |
| last_login   | DateTimeField | Last login timestamp       |
| date_joined  | DateTimeField | Account creation timestamp |

Other inherited Django authentication fields and permission relationships are also provided by `AbstractUser`.

**Important configuration:**

- `username = None`
- `USERNAME_FIELD = 'email'`
- `email` has a unique constraint.

### 3.2 ScanHistory

**Implementation:** `scanner/models.py`

The `ScanHistory` model stores successful scan results belonging to authenticated users.

| Field                | Type          | Description                    |
| -------------------- | ------------- | ------------------------------ |
| id                   | BigAutoField  | Primary key                    |
| user                 | ForeignKey    | Reference to CustomUser        |
| url                  | URLField      | Submitted URL                  |
| prediction           | CharField     | Phishing or Legitimate         |
| phishing_probability | FloatField    | Predicted phishing probability |
| scanned_at           | DateTimeField | Scan creation timestamp        |

**Model configuration:**

- `user` references `settings.AUTH_USER_MODEL`.
- `on_delete=models.CASCADE`.
- `related_name='scan_history'`.
- Records are ordered by newest scan first.

## 4. Relationships and Cardinality

| Relationship              | Cardinality | Explanation                                                 |
| ------------------------- | ----------- | ----------------------------------------------------------- |
| CustomUser to ScanHistory | One-to-Many | One registered user can have multiple scan-history records. |
| ScanHistory to CustomUser | Many-to-One | Every scan-history record belongs to one user.              |

The `user` foreign key is required and does not allow NULL values.

## 5. Data Rules

1. Every registered user has a unique email address.
2. User passwords are handled through Django's password-hashing facilities.
3. Each scan-history record must be associated with a registered user.
4. A user can access only their own scan history.
5. Deleting a user cascades deletion to their associated scan-history records.
6. Guest scans are not persisted in the database.
7. Prediction and phishing probability are stored directly in the `ScanHistory` record.
8. The phishing probability represents the model's predicted probability for the phishing class.

## 6. Guest Scan and Data Persistence

Guest users can submit URLs and receive scan results. However, their scan results are not stored in `ScanHistory`.

For authenticated users, a successful scan is saved with the corresponding user reference.

Therefore, the database does not require a nullable user reference for guest scans.

## 7. Rate-Limiting Cache

The scanner also uses cache-based data for request throttling.

- The rate limiter tracks requests by client IP.
- The limit is 10 requests within 60 seconds.
- The development configuration uses Django's local-memory cache.
- Cache data is temporary and is not a relational database entity.
- A shared cache backend is required for consistent enforcement across multiple application workers.

For this reason, cache data is not included in the ER diagram.

## 8. Implementation References

| Component                    | Source File                             |
| ---------------------------- | --------------------------------------- |
| CustomUser model             | `accounts/models.py`                  |
| ScanHistory model            | `scanner/models.py`                   |
| CustomUser migration         | `accounts/migrations/0001_initial.py` |
| ScanHistory migration        | `scanner/migrations/0001_initial.py`  |
| Scan persistence logic       | `scanner/views.py`                    |
| Rate-limiting implementation | `scanner/rate_limit.py`               |

## 9. Revision History

| Version | Date             | Description                                                                                         |
| ------- | ---------------- | --------------------------------------------------------------------------------------------------- |
| 1.0     | 17 November 2026 | Initial ER diagram draft                                                                            |
| 1.1     | 9 December 2026  | Corrected entities, fields, relationships, and persistence rules according to actual implementation |

---

**End of Document**
