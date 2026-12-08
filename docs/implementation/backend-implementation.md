# Backend Implementation Report

**Project:** PhishGuard  
**Owner:** Member 2 — Backend implementation contribution  
**Status:** Working draft

## 1. Scope
Describe backend implementation relevant to account management, URL scanning, scan-history persistence, validation, and prediction integration. Keep this report aligned with current source.

## 2. Application components
| Component | Responsibility | Source reference |
|---|---|---|
| Accounts | Custom user model and account workflows | `accounts/models.py`, `accounts/views.py`, `accounts/form.py` |
| Scanner | Scan request handling and scan-history endpoints | `scanner/views.py` |
| Validation | URL input checks | `scanner/validation.py` |
| Scan service | Delegates URL to prediction layer | `scanner/services.py` |
| Rate limiting | Restricts scan requests by client IP | `scanner/rate_limit.py` |
| ML integration | Feature extraction and prediction | `ml_engine/feature_extractor.py`, `ml_engine/predictor.py` |
| Persistence | Stores authenticated users' scan results | `scanner/models.py` |

## 3. Scan request processing
The inspected scan endpoint:
1. Accepts a POST request.
2. Applies the scan rate-limit decorator.
3. Validates the submitted URL.
4. Calls `scan_url(url)` in the scanner service.
5. The service delegates to `predict_url(url)`.
6. Saves a `ScanHistory` record when the requester is authenticated.
7. Returns the scan result.
8. Logs unexpected exceptions server-side and returns a generic server error.

## 4. Input validation
The validation module checks that input is a non-empty string, contains no whitespace, uses HTTP or HTTPS, has a hostname, and has valid port syntax and range.

## 5. Persistence
The current `ScanHistory` model stores the user relationship, URL, prediction, phishing probability, and timestamp. The scan-history API requires authentication and filters records for the current user.

## 6. Rate limiting
The current implementation is cache-based and configured for 10 scan requests per IP within a 60-second window. A shared cache is required for consistent enforcement across multiple application workers; local-memory cache is suitable only for development or single-process scenarios.

## 7. Error handling and logging
The scan view catches unexpected exceptions, logs them server-side, and returns a generic error response. Verify exact exception boundaries, logger configuration, and status codes before final submission.

## 8. Testing and limitations
- `accounts/tests.py` and `scanner/tests.py` contain automated tests.
- Some scanner tests mock the scan service or prediction function. These verify view/service behaviour but do not prove that the real model artifact loads and completes an end-to-end prediction.
- Record actual test execution results separately. Do not report a test as passed merely because a test function exists.
- Verify model artifact availability and compatibility in the target environment before claiming end-to-end ML functionality.

## 9. Evidence still required
- [ ] Confirm current dependency and runtime versions.
- [ ] Record exact endpoint routes and response contracts.
- [ ] Confirm database migrations match documented models.
- [ ] Run the relevant Django test suite and record command/output.
- [ ] Verify real model loading and an end-to-end scan in the target environment.
- [ ] Confirm production cache and logging configuration, if deployment is in scope.
