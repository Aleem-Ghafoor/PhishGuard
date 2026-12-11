
# PhishGuard — Use Case Specifications

**Project:** PhishGuard
**Owner:** Member 2 — Requirements and Design
**Version:** 1.1
**Date:** 9 December 2026
**Status:** Updated against SRS v1.1

## 1. Purpose

This document provides detailed specifications for the use cases supported by the current PhishGuard implementation.

Each specification describes its actor, goal, trigger, preconditions, postconditions, main success scenario, alternative flows, business rules, related requirements, and implementation references.

## 2. Actors

| Actor           | Description                                                                                                      |
| --------------- | ---------------------------------------------------------------------------------------------------------------- |
| Guest           | An unauthenticated visitor who can register and scan URLs.                                                       |
| Registered User | An authenticated account holder who can scan URLs, manage profile information, and access personal scan history. |

**Administrator:** Dedicated application-level administrator user-management functionality is not included in the current implemented use cases.

## 3. Use Case Register

| ID    | Use Case                   | Primary Actor           |
| ----- | -------------------------- | ----------------------- |
| UC-01 | Register Account           | Guest                   |
| UC-02 | Login                      | Guest                   |
| UC-03 | Scan URL                   | Guest / Registered User |
| UC-04 | View Prediction Result     | Guest / Registered User |
| UC-05 | View Personal Scan History | Registered User         |
| UC-06 | Update Profile             | Registered User         |
| UC-07 | Change Password            | Registered User         |
| UC-08 | Logout                     | Registered User         |

---

## 4. Detailed Use Case Specifications

### UC-01 — Register Account

- **Primary actor:** Guest
- **Supporting actors:** Django authentication framework
- **Goal:** Create a new PhishGuard account.
- **Trigger:** Guest opens the registration page.
- **Preconditions:**
  - The guest can access the registration page.
  - The guest has valid registration information.
- **Postconditions:**
  - A new `CustomUser` account is created if registration succeeds.
  - The account is stored in the application database.

**Main success scenario:**

1. Guest opens `/accounts/register/`.
2. System displays the registration form.
3. Guest enters email, first name, last name, and password information.
4. Guest submits the registration form using POST.
5. System validates the submitted information.
6. The registration form checks email uniqueness.
7. System creates the new user account.
8. System completes the registration workflow.

**Alternative flows:**

- If the email address already exists, the form displays a validation error.
- If required information is missing or invalid, the form displays validation errors.

**Exception flows:**

- If account creation fails unexpectedly, the registration operation cannot complete.

**Business rules:**

- Email is the unique login identifier.
- The application uses the `CustomUser` model.
- Password handling uses Django's password framework.

**Related requirements:** FR-11

**Implementation references:**

- `accounts/models.py`
- `accounts/form.py`
- `accounts/views.py`
- `accounts/urls.py`

**Verification / test references:** Registration tests in `accounts/tests.py`; successful execution must be confirmed separately.

### UC-02 — Login

- **Primary actor:** Guest
- **Supporting actors:** Django authentication and session framework
- **Goal:** Authenticate an existing account.
- **Trigger:** Guest opens the login page.
- **Preconditions:**
  - The user has an existing account.
  - The user has valid login credentials.
- **Postconditions:**
  - A successful login establishes an authenticated session.

**Main success scenario:**

1. Guest opens `/accounts/login/`.
2. System displays the login form.
3. Guest enters email and password.
4. Guest submits the form.
5. System validates the submitted credentials.
6. Django authenticates the user.
7. System establishes the authenticated session.
8. System redirects the user to the dashboard.

**Alternative flows:**

- If credentials are incorrect, the login form displays an authentication error.
- If required credentials are missing, the form displays validation errors.

**Exception flows:**

- If authentication cannot be completed due to an unexpected failure, login does not succeed.

**Business rules:**

- Email is used as the login identifier.
- Authentication is handled through Django's authentication framework.

**Related requirements:** FR-12

**Implementation references:**

- `accounts/form.py`
- `accounts/views.py`
- `accounts/urls.py`

**Verification / test references:** Valid and invalid credential tests in `accounts/tests.py`; execution must be confirmed separately.

### UC-03 — Scan URL

- **Primary actors:** Guest, Registered User
- **Supporting actors:** URL validation module, ML predictor, Random Forest model
- **Goal:** Analyze a submitted URL and determine whether it is predicted to be phishing or legitimate.
- **Trigger:** User submits a URL through the scanner.
- **Preconditions:**
  - The scanner is accessible.
  - The user has a URL to analyze.
- **Postconditions:**
  - A successful scan result is returned.
  - Authenticated users' successful scans are stored in scan history.
  - Guest scans are not persisted.

**Main success scenario:**

1. User opens `/scanner/scan/`.
2. User enters a URL.
3. User submits the scan request.
4. System checks that the request uses POST.
5. The rate limiter checks the client's request count.
6. System validates the submitted URL.
7. Scanner view calls the scanner service.
8. Scanner service delegates prediction to the ML predictor.
9. Predictor extracts the required 21 URL features.
10. Random Forest model generates the phishing probability.
11. Predictor determines the classification using the saved threshold.
12. System prepares the scan result.
13. If the user is authenticated, the successful scan is stored in `ScanHistory`.
14. System returns the scan result.

**Alternative flows:**

- If the HTTP method is unsupported, the system returns HTTP 405
