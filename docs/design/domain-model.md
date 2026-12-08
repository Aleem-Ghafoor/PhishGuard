# Domain Model

**Project:** PhishGuard  
**Owner:** Member 2 — Design  
**Status:** Working draft; based on inspected model definitions

## 1. Purpose
Describe persistent domain entities identified in the current Django model layer. Do not add conceptual entities without corresponding implemented models.

## 2. Identified entities

### CustomUser
**Implementation:** `accounts/models.py`
- Extends Django `AbstractUser`.
- Removes the username field.
- Uses a unique email address as the login identifier.
- Sets `USERNAME_FIELD = "email"`.
- Declares first name and last name as required fields.

### ScanHistory
**Implementation:** `scanner/models.py`

| Attribute | Type / behaviour |
|---|---|
| `user` | Foreign key to `settings.AUTH_USER_MODEL`; cascade deletion; related name `scan_history` |
| `url` | URL field, maximum length 2048 |
| `prediction` | Character field, maximum length 20 |
| `phishing_probability` | Float field |
| `scanned_at` | Automatically populated creation timestamp |

## 3. Relationships
- One `CustomUser` can be associated with multiple `ScanHistory` records.
- Each `ScanHistory` record belongs to one user.
- Deleting a user cascades to related scan-history records.

## 4. Mermaid class view
```mermaid
classDiagram
    class AbstractUser
    class CustomUser {
        email
        first_name
        last_name
    }
    class ScanHistory {
        url
        prediction
        phishing_probability
        scanned_at
    }
    AbstractUser <|-- CustomUser
    CustomUser "1" --> "0..*" ScanHistory : scan_history
```

## 5. Explicit exclusions
The inspected model definitions identify `CustomUser` and `ScanHistory`. Do not model separate `Scan` or `Prediction` database tables unless corresponding models and migrations are found.

## 6. Verification required
- Compare this description with current migrations.
- Confirm whether additional models have been added.
- Confirm nullability, defaults, indexes, and ordering from complete model definitions and migrations before finalizing the ER diagram.
