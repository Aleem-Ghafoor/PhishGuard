
# Requirements Traceability Matrix

**Project:** PhishGuard
**Owner:** Member 2 — Requirements and Design
**Version:** 1.3
**Date:** 11 December 2026
**Status:** Updated against SRS v1.1 and available implementation and test evidence

## 1. Purpose

This document establishes traceability between the functional and non-functional requirements defined in the PhishGuard Software Requirements Specification (SRS), their implementation locations, and available verification evidence.

The matrix identifies implemented functionality, existing test coverage, verified requirements, and implementation gaps.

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

| Requirement ID | Requirement Summary                                                                          | Implementation Reference / Evidence                                                                                                                                                   | Status   |
| -------------- | -------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| FR-01          | Guests and authenticated users can submit URLs for scanning.                                 | `scanner/views.py::scan_api`, `scanner/tests.py::test_scan_api_returns_model_result` — scan API response test passed; prediction is mocked.                                      | Verified |
| FR-02          | Scan requests are accepted through the POST scan API endpoint.                               | `scanner/urls.py`, `scanner/views.py::scan_api`, `scanner/tests.py::ScanHistoryAPITests::test_scan_api_rejects_get_request` — GET request rejected with HTTP 405; test passed. | Verified |
| FR-03          | Submitted URLs are validated before model inference.                                         | `scanner/validation.py::validate_url`, `scanner/tests.py::URLValidationTests` — URL validation tests passed.                                                                     | Verified |
| FR-04          | Only HTTP and HTTPS URL schemes are accepted.                                                | `scanner/validation.py::validate_url` — tests for accepting HTTP/HTTPS and rejecting unsupported schemes passed.                                                                   | Verified |
| FR-05          | Empty, malformed, or invalid URLs are rejected.                                              | `scanner/validation.py::validate_url`, `scanner/tests.py::URLValidationTests` — invalid input cases tested.                                                                      | Verified |
| FR-06          | The system extracts the 21 URL features required by the current model.                       | `ml_engine/feature_extractor.py`, `ml_engine/test_feature_extractor.py` — 3 feature-extractor tests passed.                                                                      | Verified |
| FR-07          | Valid URLs are classified using the saved Machine Learning model.                            | `ml_engine/predictor.py`, `ml_engine/feature_extractor.py`, `scanner/services.py` — actual saved model successfully generated a prediction for a valid URL.                    | Verified |
| FR-08          | The system returns either Phishing or Legitimate as the prediction label.                    | `ml_engine/predictor.py`, `scanner/views.py`, `scanner/tests.py::test_scan_api_returns_model_result` — prediction label response tested.                                       | Verified |
| FR-09          | The system returns phishing probability with the prediction result.                          | `ml_engine/predictor.py`, `scanner/views.py`, `scanner/tests.py::test_scan_api_returns_model_result` — probability response tested.                                            | Verified |
| FR-10          | The system compares phishing probability against the threshold stored in the model artifact. | `ml_engine/predictor.py`, `ml_engine/test_predictor.py` — 3 threshold tests passed, covering above, below, and equal-to-threshold behaviour.                                     | Verified |

### 3.2 User Account Management — FR-11 to FR-15

| Requirement ID | Requirement Summary                                                  | Implementation and Verification Evidence                                                                                                                                                                            | Status   |
| -------------- | -------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------- |
| FR-11          | Users can register using email, first name, last name, and password. | `accounts/form.py::UserRegistrationForm`, `accounts/views.py::register_user`, `accounts/tests.py::AuthenticationTests::test_registration_with_valid_data` — registration test passed.                        | Verified |
| FR-12          | Users can log in using email and password.                           | `accounts/form.py::UserLoginForm`, `accounts/views.py::login_user`, `accounts/tests.py::AuthenticationTests::test_login_with_valid_credentials`, `test_login_with_incorrect_password` — both tests passed. | Verified |
| FR-13          | Authenticated users can log out through a POST request.              | `accounts/views.py::logout_user`, `accounts/tests.py::AuthenticationTests::test_logout_with_post_request` — test passed.                                                                                       | Verified |
| FR-14          | Authenticated users can update their profile.                        | `accounts/views.py::profile_view`, `accounts/tests.py::AuthenticationTests::test_profile_update_with_valid_data` — test passed.                                                                                | Verified |
| FR-15          | Authenticated users can change their passwords.                      | `accounts/views.py::change_password_view`, `accounts/tests.py::AuthenticationTests::test_password_change_with_valid_data`, `test_password_change_with_incorrect_old_password` — both tests passed.           | Verified |

### 3.3 Scan History — FR-16 to FR-20

| Requirement ID | Requirement Summary                                                          | Implementation and Verification Evidence                                                        | Status   |
| -------------- | ---------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------- | -------- |
| FR-16          | Successful scans of authenticated users are stored in scan history.          | `scanner/views.py::scan_api`, `scanner/models.py::ScanHistory` — scan history test passed. | Verified |
| FR-17          | Each stored scan is associated with the authenticated user who submitted it. | `scanner/models.py::ScanHistory` — user ownership test passed.                               | Verified |
| FR-18          | Authenticated users can retrieve their scan history.                         | `scanner/views.py::scan_history_api` — scan history retrieval test passed.                   | Verified |
| FR-19          | Users cannot retrieve another user's scan history.                           | `scanner/views.py::scan_history_api` — user-specific history access test passed.             | Verified |
| FR-20          | Scan history is displayed in newest-first order.                             | `scanner/models.py::ScanHistory.Meta.ordering` — history ordering test passed.               | Verified |

### 3.4 Scanner Protection and Error Handling — FR-21 to FR-25

| Requirement ID | Requirement Summary                                           | Implementation Reference                                  | Verification Reference                                                                                        | Status   |
| -------------- | ------------------------------------------------------------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------- | -------- |
| FR-21          | Limit requests to 10 per client IP within 60 seconds.         | `scanner/rate_limit.py`                                 | `scanner.tests.ScanAPITests.test_scan_api_limits_requests_per_client` — test passed.                       | Verified |
| FR-22          | Return HTTP 429 when the request limit is exceeded.           | `scanner/rate_limit.py::scan_rate_limit`                | `scanner.tests.ScanAPITests.test_scan_api_limits_requests_per_client` — test passed.                       | Verified |
| FR-23          | Return validation errors for invalid URLs.                    | `scanner/views.py::scan_api`, `scanner/validation.py` | `scanner.tests.ScanAPITests.test_scan_api_returns_400_for_invalid_url` — test passed; HTTP 400 returned.   | Verified |
| FR-24          | Handle unexpected failures without exposing internal details. | `scanner/views.py::scan_api`                            | `scanner.tests.ScanAPITests.test_scan_api_logs_internal_errors_and_returns_generic_message` — test passed. | Verified |
| FR-25          | Log unexpected scan exceptions on the server.                 | `scanner/views.py::logger.exception`                    | `scanner.tests.ScanAPITests.test_scan_api_logs_internal_errors_and_returns_generic_message` — test passed. | Verified |

## 4. Non-Functional Requirements Traceability

| Requirement ID | Requirement Summary                                                                            | Implementation Reference / Evidence                                                                                                                                                                                             | Status      |
| -------------- | ---------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------- |
| NFR-01         | Return scan results within 3 seconds under a defined test environment and workload.            | `scripts/nfr01_benchmark.py`, `docs/quality/test-evidence/NFR-01-performance-benchmark.txt` — local sequential benchmark: 50 successful requests; average 0.107s, maximum 0.671s, P95 0.127s; all responses within 3 seconds. This does not establish production or concurrent-load performance.                          | Verified    |
| NFR-02         | Handle passwords through Django's secure password-hashing facilities.                          | `accounts/models.py::CustomUser` inherits Django's `AbstractUser`; Django authentication and password-hashing facilities are used.                                                                                          | Implemented |
| NFR-03         | Ensure authenticated users can only access their own scan-history records.                     | `scanner/views.py::scan_history_api`, `scanner/tests.py::ScanHistoryAPITests` — user-specific history tests passed.                                                                                                        | Verified    |
| NFR-04         | Maintain separate modules for account management, scanning, validation, and ML inference.      | `accounts/`, `scanner/`, `scanner/validation.py`, `ml_engine/` — separate module structure.                                                                                                                            | Implemented |
| NFR-05         | Handle invalid input and operational failures without exposing sensitive internal details.     | `scanner/validation.py`, `scanner/views.py::scan_api` — invalid-input and error-handling tests passed.                                                                                                                     | Verified    |
| NFR-06         | Evaluate the ML model using precision, recall, F1-score, and a confusion matrix.               | `ml_engine/evaluation.py`, `ml_engine/results/group_phase2/group_classification_reports.json`, `Final Report/ML_V3_FINAL_REPORT.md` — evaluation metrics and confusion matrix documented.                                | Verified    |
| NFR-07         | Support future model and feature improvements through the application structure.               | `ml_engine/feature_extractor.py`, `ml_engine/predictor.py`, `scanner/services.py` — additional URL features were introduced with model retraining, and the trained model was replaced without modifying the scanner API. | Implemented |
| NFR-08         | Prevent user-facing errors from exposing stack traces, secrets, or internal exception details. | `scanner/views.py::scan_api`, `scanner/tests.py::ScanAPITests::test_scan_api_logs_internal_errors_and_returns_generic_message` — test passed.                                                                              | Verified    |
| NFR-09         | Maintain the feature schema expected by the saved ML model.                                    | `ml_engine/feature_extractor.py`, `ml_engine/predictor.py` — schema validation and feature ordering; 3 feature-extractor tests passed.                                                                                     | Verified    |
| NFR-10         | Use a shared cache for rate limiting in multi-worker or multi-instance deployments.            | `scanner/rate_limit.py`, `PhishGuard/settings.py` — Redis shared cache configured; two Django server processes tested. First 10 requests returned HTTP 200 and subsequent requests returned HTTP 429 across both workers.  | Verified    |

## 5. CI and Test-Run Evidence

The recorded GitHub Actions runs below completed successfully on the documentation branch:

- [CI run #23](https://github.com/Aleem-Ghafoor/PhishGuard/actions/runs/48836658396) — 38 Django tests (16 Accounts and 22 Scanner) and Selenium browser tests TC-06, TC-08, and TC-09 passed.
- [CI run #24](https://github.com/Aleem-Ghafoor/PhishGuard/actions/runs/48836668684) — the same workflow and test suites passed on the pull-request update.

The scanner API test that mocks `scan_url` verifies the API response contract, not saved-model inference by itself. The separate Selenium TC-06 scan and the recorded real-model check are the evidence for the practical scan path. These CI runs do not constitute production load testing.

## 6. Verification Summary

| Requirement Category                           | Total Requirements |     Verified | Implemented |
| ---------------------------------------------- | -----------------: | -----------: | ----------: |
| Functional Requirements (FR-01 to FR-25)       |                 25 |           25 |           0 |
| Non-Functional Requirements (NFR-01 to NFR-10) |                 10 |            7 |           3 |
| **Total**                                |       **35** | **32** | **3** |

**Note:** "Implemented" means supporting implementation has been identified, but the requirement does not yet have the same level of executed test evidence as a Verified requirement. Verification status reflects the evidence recorded in this matrix.

## 7. Conclusion

The Requirements Traceability Matrix maps all 25 functional requirements and 10 non-functional requirements to their implementation references and available verification evidence.

The recorded test results confirm verification of the functional requirements from FR-01 to FR-25. The non-functional requirements NFR-01, NFR-03, NFR-05, NFR-06, NFR-08, NFR-09, and NFR-10 have supporting verification evidence. NFR-02, NFR-04, and NFR-07 have supporting implementation references and are currently classified as Implemented.

This matrix provides traceability between the PhishGuard SRS, implementation, and available testing evidence.
