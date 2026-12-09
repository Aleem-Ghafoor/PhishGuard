
# Requirements Traceability Matrix

**Project:** PhishGuard
**Owner:** Member 2 — Requirements and Design
**Version:** 1.1
**Date:** 9 December 2026
**Status:** Updated against SRS v1.1 and inspected implementation

## 1. Purpose

This document establishes traceability between the functional and non-functional requirements defined in the PhishGuard Software Requirements Specification (SRS), their implementation locations, and available verification evidence.

The matrix identifies implemented functionality, existing test coverage, unverified requirements, and implementation gaps.

## 2. Traceability Status Definitions

| Status                | Meaning                                                                                 |
| --------------------- | --------------------------------------------------------------------------------------- |
| Implemented           | Supporting implementation exists in the inspected source code.                          |
| Partially Implemented | Some required behaviour exists, but complete requirement fulfilment is not established. |
| Not Implemented       | No supporting implementation has been identified.                                       |
| Verified              | The requirement has supporting test evidence from an executed test run.                 |
| Not Verified          | Implementation or test code exists, but successful execution evidence is unavailable.   |

**Important:** Implementation status and test-verification status are separate. A requirement can be implemented but not verified.

## 3. Functional Requirements Traceability

### 3.1 URL Scanning — FR-01 to FR-10

| Requirement ID | Requirement Summary                                        | Implementation Reference                                       | Verification Reference                                                                       | Status                                    |
| -------------- | ---------------------------------------------------------- | -------------------------------------------------------------- | -------------------------------------------------------------------------------------------- | ----------------------------------------- |
| FR-01          | Guests and authenticated users can submit URLs.            | `scanner/views.py::scan_api`                                 | `scanner/tests.py::test_scan_api_returns_model_result`                                     | Implemented; test execution not confirmed |
| FR-02          | Scan requests use the POST API endpoint.                   | `scanner/urls.py`, `scanner/views.py::scan_api`            | Dedicated method-rejection test not identified                                               | Implemented; Not Verified                 |
| FR-03          | URLs are validated before inference.                       | `scanner/validation.py::validate_url`                        | `scanner/tests.py::URLValidationTests`                                                     | Implemented; test execution not confirmed |
| FR-04          | Only HTTP and HTTPS schemes are accepted.                  | `scanner/validation.py::validate_url`                        | `test_accepts_http_and_https_urls`, `test_rejects_non_http_scheme`                       | Implemented; test execution not confirmed |
| FR-05          | Empty, malformed, or invalid URLs are rejected.            | `scanner/validation.py::validate_url`                        | Empty input, missing hostname, invalid port, and malformed URL tests in `scanner/tests.py` | Implemented; test execution not confirmed |
| FR-06          | The system extracts 21 URL features.                       | `ml_engine/feature_extractor.py`, `ml_engine/predictor.py` | Feature extractor test module; execution evidence not confirmed                              | Implemented; Not Verified                 |
| FR-07          | Valid URLs are classified using the saved ML model.        | `ml_engine/predictor.py`                                     | `scanner/tests.py::test_scan_api_returns_model_result` mocks the prediction function       | Implemented; live inference Not Verified  |
| FR-08          | The system returns Phishing or Legitimate.                 | `ml_engine/predictor.py`, `scanner/views.py`               | `scanner/tests.py::test_scan_api_returns_model_result`                                     | Implemented; test execution not confirmed |
| FR-09          | The system returns phishing probability.                   | `ml_engine/predictor.py`, `scanner/views.py`               | `scanner/tests.py::test_scan_api_returns_model_result`                                     | Implemented; test execution not confirmed |
| FR-10          | Probability is compared against the saved model threshold. | `ml_engine/predictor.py`                                     | Direct threshold-specific test not identified                                                | Implemented; Not Verified                 |

### 3.2 User Account Management — FR-11 to FR-15

| Requirement ID | Requirement Summary                                                  | Implementation Reference                                                         | Verification Reference                                                        | Status                                    |
| -------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- | ----------------------------------------- |
| FR-11          | Users can register using email, first name, last name, and password. | `accounts/form.py::UserRegistrationForm`, `accounts/views.py::register_user` | `accounts/tests.py` registration tests                                      | Implemented; test execution not confirmed |
| FR-12          | Users can log in using email and password.                           | `accounts/form.py::UserLoginForm`, `accounts/views.py::login_user`           | `test_login_with_valid_credentials`, `test_login_with_incorrect_password` | Implemented; test execution not confirmed |
| FR-13          | Authenticated users can log out through POST.                        | `accounts/views.py::logout_user`                                               | `test_logout_with_post_request`                                             | Implemented; test execution not confirmed |
| FR-14          | Authenticated users can update profile information.                  | `accounts/views.py::profile_view`                                              | `test_profile_update_with_valid_data`                                       | Implemented; test execution not confirmed |
| FR-15          | Authenticated users can change their passwords.                      | `accounts/views.py::change_password_view`                                      | Dedicated password-change test not identified                                 | Implemented; Not Verified                 |

### 3.3 Scan History — FR-16 to FR-20

| Requirement ID | Requirement Summary                                  | Implementation Reference                                           | Verification Reference                               | Status                    |
| -------------- | ---------------------------------------------------- | ------------------------------------------------------------------ | ---------------------------------------------------- | ------------------------- |
| FR-16          | Successful authenticated-user scans are stored.      | `scanner/views.py::scan_api`, `scanner/models.py::ScanHistory` | Dedicated persistence test not identified            | Implemented; Not Verified |
| FR-17          | Each stored scan belongs to its authenticated user.  | `scanner/models.py::ScanHistory`                                 | Dedicated ownership relationship test not identified | Implemented; Not Verified |
| FR-18          | Authenticated users can retrieve their scan history. | `scanner/views.py::scan_history_api`                             | Dedicated history retrieval test not identified      | Implemented; Not Verified |
| FR-19          | Users cannot retrieve another user's scan history.   | `scanner/views.py::scan_history_api` filters by `request.user` | Dedicated cross-user access test not identified      | Implemented; Not Verified |
| FR-20          | Scan history is ordered newest first.                | `scanner/models.py::ScanHistory.Meta.ordering`                   | Dedicated ordering test not identified               | Implemented; Not Verified |

### 3.4 Scanner Protection and Error Handling — FR-21 to FR-25

| Requirement ID | Requirement Summary                                           | Implementation Reference                                  | Verification Reference                                             | Status                                    |
| -------------- | ------------------------------------------------------------- | --------------------------------------------------------- | ------------------------------------------------------------------ | ----------------------------------------- |
| FR-21          | Limit requests to 10 per client IP within 60 seconds.         | `scanner/rate_limit.py`                                 | `test_scan_api_limits_requests_per_client`                       | Implemented; test execution not confirmed |
| FR-22          | Return HTTP 429 when the limit is exceeded.                   | `scanner/rate_limit.py::scan_rate_limit`                | `test_scan_api_limits_requests_per_client`                       | Implemented; test execution not confirmed |
| FR-23          | Return validation errors for invalid URLs.                    | `scanner/views.py::scan_api`, `scanner/validation.py` | `scanner/tests.py::URLValidationTests`                           | Implemented; test execution not confirmed |
| FR-24          | Handle unexpected failures without exposing internal details. | `scanner/views.py::scan_api`                            | `test_scan_api_logs_internal_errors_and_returns_generic_message` | Implemented; test execution not confirmed |
| FR-25          | Log unexpected scan exceptions on the server.                 | `scanner/views.py::logger.exception`                    | `test_scan_api_logs_internal_errors_and_returns_generic_message` | Implemented; test execution not confirmed |

## 4. Non-Functional Requirements Traceability

| Requirement ID | Requirement Summary                                            | Implementation Reference / Evidence                 | Status       |
| -------------- | -------------------------------------------------------------- | --------------------------------------------------- | ------------ |
| NFR-01         | Return scan results within 3 seconds under a defined workload. | No performance benchmark or measurement identified. | Not Verified |
| NFR-02         | Use Django                                                     |                                                     |              |
