# PhishGuard — Use Case Diagram

**Project:** PhishGuard
**Owner:** Member 2 — Requirements and Design
**Version:** 1.1
**Date:** 9 December 2026
**Status:** Updated against SRS v1.1

## 1. Purpose

This document describes the actors and use cases supported by the current PhishGuard implementation.

It represents the permissions and interactions of guests and registered users with the application.

## 2. Actors

### 2.1 Guest

A guest is a user who accesses PhishGuard without creating or logging into an account.

A guest can:

- Access the scanner page.
- Submit URLs for phishing analysis.
- View scan predictions and phishing probabilities.
- Register a new account.

Guest scans are not stored in the database.

### 2.2 Registered User

A registered user is an authenticated user of PhishGuard.

A registered user can:

- Submit URLs for phishing analysis.
- View scan predictions and phishing probabilities.
- View personal scan history.
- Update profile information.
- Change their password.
- Log out.

Registered users' successful scans are stored and associated with their accounts.

### 2.3 Administrator

The current implementation does not provide a dedicated application-level administrator user-management workflow.

Therefore, administrator user-management functionality is not represented as an implemented use case in this diagram.

## 3. Use Case Diagram

The following diagram represents the current application functionality.

```mermaid
flowchart LR
    Guest(["Guest"])
    User(["Registered User"])

    subgraph System["PhishGuard System"]
        Register(["Register Account"])
        Login(["Login"])
        Scan(["Scan URL"])
        Result(["View Prediction Result"])
        History(["View Own Scan History"])
        Profile(["Update Profile"])
        Password(["Change Password"])
        Logout(["Logout"])
    end

    Guest --- Register
    Guest --- Scan
    Guest --- Result

    User --- Login
    User --- Scan
    User --- Result
    User --- History
    User --- Profile
    User --- Password
    User --- Logout
```

## 4. Use Case Summary

| Use Case               | Actor                   | Description                                               |
| ---------------------- | ----------------------- | --------------------------------------------------------- |
| Register Account       | Guest                   | Create a new account using email and personal information |
| Login                  | Guest / Registered User | Authenticate using email and password                     |
| Scan URL               | Guest / Registered User | Submit a URL for phishing analysis                        |
| View Prediction Result | Guest / Registered User | View prediction label and phishing probability            |
| View Own Scan History  | Registered User         | Retrieve personal scan records                            |
| Update Profile         | Registered User         | Update account profile information                        |
| Change Password        | Registered User         | Change account password                                   |
| Logout                 | Registered User         | End the authenticated session                             |

## 5. Important Use Case Rules

### 5.1 URL Scanning

- Both guests and registered users can scan URLs.
- The scan endpoint accepts POST requests.
- The system validates URLs before model inference.
- Only HTTP and HTTPS schemes are accepted.
- The scan API applies a limit of 10 requests per client IP within 60 seconds.
- Requests exceeding the configured limit receive HTTP 429.
- Unexpected scanning failures are logged and return a generic HTTP 500 response.

### 5.2 Scan History

- Scan history requires authentication.
- Users can retrieve only their own scan records.
- Successful scans are saved only for authenticated users.
- Guest scans are not persisted in the current implementation.
- Scan-history records are ordered newest first.

### 5.3 Account Management

- Guests can register using email, first name, last name, and password.
- Registered users authenticate using email and password.
- Profile updates and password changes require authentication.
- Logout is performed through a POST request.

## 6. Use Case Relationships

| Relationship                             | Description                                           |
| ---------------------------------------- | ----------------------------------------------------- |
| Guest → Register Account                | Guest can create an account                           |
| Guest → Scan URL                        | Guest can submit URLs without authentication          |
| Registered User → Scan URL              | Authenticated user can submit URLs                    |
| Registered User → View Own Scan History | Authenticated user can retrieve personal scan records |
| Registered User → Update Profile        | Authenticated user can update profile details         |
| Registered User → Change Password       | Authenticated user can change their password          |
| Registered User → Logout                | Authenticated user can end their session              |

## 7. Implementation References

The documented use cases were checked against:

- `accounts/models.py`
- `accounts/form.py`
- `accounts/views.py`
- `accounts/urls.py`
- `scanner/views.py`
- `scanner/urls.py`
- `scanner/validation.py`
- `scanner/rate_limit.py`
- `scanner/models.py`

## 8. Scope Limitations

The following functionality is not represented as an implemented use case:

- Dedicated administrator user-management workflow.
- Guest scan-history persistence.
- Automatic website inspection or execution.
- Browser extension functionality.
- Email phishing detection.

These features may be considered for future versions.

## 9. References

- [Software Requirements Specification](SRS.md)
- [Use Case Specifications](use-case-specifications.md)

**End of Document**
