# PhishGuard

## Software Requirements Specification (SRS)

**Version:** 1.2
**Date:** 11 December 2026
**Status:** Completed
**Project:** PhishGuard — ML-Based Phishing URL Detection System

---

## 1. Introduction

### 1.1 Purpose

PhishGuard is a web-based application that analyzes submitted URLs and predicts whether they are potentially phishing-related or legitimate using Machine Learning.

This document describes the system's functional requirements, non-functional requirements, interfaces, constraints, data requirements, security considerations, and current implementation behavior.

### 1.2 Scope

The current version of PhishGuard provides URL-based phishing classification through a Django web application.

The system allows guests and registered users to submit URLs for analysis. It validates submitted URLs, extracts URL-based features, and passes those features to a trained Machine Learning model.

The system returns a prediction and phishing probability. Registered users can access their personal scan history.

The current implementation includes:

- URL submission and validation.
- Machine Learning-based URL classification.
- Phishing probability reporting.
- User registration, login, and logout.
- Authenticated users' scan-history management.
- IP-based scan rate limiting.
- Error handling for invalid input and unexpected failures.

Guest scans are not persisted in the database. Only authenticated users' successful scans are saved.

The initial scanner analyzes URL strings only. It does not automatically visit, fetch, or execute submitted websites.

### 1.3 Target Users

| Actor           | Description                                                                            |
| --------------- | -------------------------------------------------------------------------------------- |
| Guest           | Can access the scanner and submit URLs without creating an account.                    |
| Registered User | Can scan URLs, manage account details, and view personal scan history.                 |
| Administrator   | No dedicated application-level user-management functionality is currently implemented. |

### 1.4 Definitions and Abbreviations

| Term                 | Definition                                                        |
| -------------------- | ----------------------------------------------------------------- |
| Phishing             | An attempt to deceive users into revealing sensitive information. |
| URL                  | Uniform Resource Locator.                                         |
| ML                   | Machine Learning.                                                 |
| Classification       | Assigning an input to a predefined category.                      |
| Feature Extraction   | Converting URL characteristics into numerical model inputs.       |
| Phishing Probability | The model's estimated probability for the phishing class.         |
| False Positive       | A legitimate URL classified as phishing.                          |
| False Negative       | A phishing URL classified as legitimate.                          |
| SRS                  | Software Requirements Specification.                              |
| API                  | Application Programming Interface.                                |

---

## 2. System Overview

PhishGuard consists of a Django web application, an account-management component, a scanner component, and a separate Machine Learning inference component.

### 2.1 High-Level Workflow

1. A guest or registered user submits a URL.
2. The application checks the HTTP request method.
3. The rate limiter checks the client's request count.
4. The application validates the submitted URL.
5. The scanner service delegates the URL to the prediction module.
6. The prediction module extracts the required URL features.
7. The trained model generates a phishing probability.
8. The prediction is compared against the threshold stored with the model artifact.
9. The application returns the prediction and probability.
10. If the user is authenticated, the successful scan is stored in the database.

### 2.2 Machine Learning Overview

The current inference pipeline uses a saved Random Forest model artifact:

`ml_engine/model/random_forest_v3_group.pkl`

The artifact contains:

- Trained model.
- Saved classification threshold.
- Expected feature-column schema.

The feature extractor generates 21 URL-based features. The predictor ensures that the extracted features follow the expected model feature order.

The model produces a probability for the phishing class. This probability is compared with the saved threshold to determine whether the URL is classified as Phishing or Legitimate.

The prediction is an automated estimate and does not guarantee that a website is safe or malicious.

---

## 3. Functional Requirements

### 3.1 URL Scanning

| ID    | Requirement                                                                                           |
| ----- | ----------------------------------------------------------------------------------------------------- |
| FR-01 | The system shall allow guests and authenticated users to submit URLs for analysis.                    |
| FR-02 | The system shall accept scan requests through the POST scan API endpoint.                             |
| FR-03 | The system shall validate submitted URLs before performing model inference.                           |
| FR-04 | The system shall accept only HTTP and HTTPS URL schemes for scanning.                                 |
| FR-05 | The system shall reject empty, malformed, or invalid URL inputs.                                      |
| FR-06 | The system shall extract the 21 URL features required by the current model artifact.                  |
| FR-07 | The system shall classify valid URLs using the saved Machine Learning model.                          |
| FR-08 | The system shall return either Phishing or Legitimate as the prediction label.                        |
| FR-09 | The system shall return the phishing probability with the prediction result.                          |
| FR-10 | The system shall compare the phishing probability against the threshold stored in the model artifact. |

### 3.2 User Account Management

| ID    | Requirement                                                                                            |
| ----- | ------------------------------------------------------------------------------------------------------ |
| FR-11 | The system shall allow guests to register using an email address, first name, last name, and password. |
| FR-12 | The system shall allow registered users to log in using their email address and password.              |
| FR-13 | The system shall allow authenticated users to log out through a POST request.                          |
| FR-14 | The system shall allow authenticated users to update their profile information.                        |
| FR-15 | The system shall allow authenticated users to change their passwords.                                  |

### 3.3 Scan History

| ID    | Requirement                                                                    |
| ----- | ------------------------------------------------------------------------------ |
| FR-16 | The system shall store successful scan records for authenticated users.        |
| FR-17 | Each stored scan record shall be associated with its authenticated user.       |
| FR-18 | The system shall allow authenticated users to retrieve their own scan history. |
| FR-19 | The system shall prevent users from retrieving another user's scan history.    |
| FR-20 | The system shall order scan-history records by scan timestamp, newest first.   |

### 3.4 Scanner Protection and Error Handling

| ID    | Requirement                                                                                                          |
| ----- | -------------------------------------------------------------------------------------------------------------------- |
| FR-21 | The system shall limit scan requests to 10 requests per client IP within a 60-second window.                         |
| FR-22 | The system shall return HTTP 429 when the scan request limit is exceeded.                                            |
| FR-23 | The system shall return an appropriate validation response for invalid URL submissions.                              |
| FR-24 | The system shall handle unexpected scanning or prediction failures without exposing internal implementation details. |
| FR-25 | The system shall log unexpected scan exceptions on the server side.                                                  |

---

## 4. Non-Functional Requirements

| ID     | Requirement                                                                                                                                                  |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| NFR-01 | The system should return scan results within 3 seconds under a defined test environment and workload. This is a performance target and requires measurement. |
| NFR-02 | Passwords shall be handled through Django's secure password-hashing facilities.                                                                              |
| NFR-03 | Authenticated users shall only access their own scan-history records.                                                                                        |
| NFR-04 | The application shall maintain separate modules for account management, scanning, validation, and Machine Learning inference.                                |
| NFR-05 | Invalid input and operational failures shall be handled without exposing sensitive internal details.                                                         |
| NFR-06 | The Machine Learning model should be evaluated using precision, recall, F1-score, and a confusion matrix.                                                    |
| NFR-07 | The application structure should support future model and feature improvements.                                                                              |
| NFR-08 | User-facing error responses shall not expose stack traces, secrets, or internal exception details.                                                           |
| NFR-09 | The system shall maintain the feature schema expected by the saved Machine Learning model.                                                                   |
| NFR-10 | The scan rate limiter should use a shared cache in multi-worker or multi-instance deployments.                                                               |

---

## 5. System Constraints

- Python is the primary programming language.
- Django is used as the web framework.
- Scikit-learn is used for Machine Learning inference.
- Pandas and NumPy are used for feature processing.
- Joblib is used to load the saved model artifact.
- SQLite is the current development database.
- The current model expects 21 URL-based features.
- The scanner accepts HTTP and HTTPS URLs.
- Submitted URLs are not automatically visited or executed.
- Scan-history records require an associated authenticated user.
- Guest scans are not stored in the current database implementation.
- The current rate limiter uses the configured Redis cache backend. Consistent multi-worker enforcement depends on shared Redis configuration and availability.
- A model prediction is an estimate and may produce false positives or false negatives.

---

## 6. Assumptions and Dependencies

### 6.1 Assumptions

- Users can access the application through a supported web browser.
- Users submit URLs for analysis.
- A suitable labeled dataset is available for model development.
- The trained model artifact is compatible with the feature extractor.
- Users understand that Machine Learning predictions are not guaranteed to be correct.
- Registered users provide valid account information during registration.

### 6.2 Dependencies

- Python runtime.
- Django framework.
- Scikit-learn.
- Pandas.
- NumPy.
- Joblib.
- SQLite database.
- Saved Machine Learning model artifact.
- Django authentication and session framework.

---

## 7. External Interface Requirements

### 7.1 User Interface

The application provides the following user-facing interfaces:

- Home page.
- URL scanning page.
- Scan result display.
- Registration page.
- Login page.
- User dashboard.
- Profile page.
- Password-change interface.
- Scan-history page.

### 7.2 Software Interfaces

| Component          | Responsibility                                                             |
| ------------------ | -------------------------------------------------------------------------- |
| Django Views       | Handle HTTP requests, coordinate validation, prediction, and persistence.  |
| Account Module     | Handle registration, login, logout, profile updates, and password changes. |
| Scanner Validation | Validate submitted URL input.                                              |
| Scanner Service    | Delegate URL prediction to the ML predictor.                               |
| Feature Extractor  | Generate the 21 required URL features.                                     |
| ML Predictor       | Load the model artifact and generate predictions.                          |
| Django ORM         | Store and retrieve user and scan-history records.                          |
| SQLite             | Provide the current development database.                                  |

### 7.3 API Interfaces

The following endpoints are part of the current implementation.

| Endpoint                       | Method    | Access                | Purpose                                 |
| ------------------------------ | --------- | --------------------- | --------------------------------------- |
| `/scanner/scan/`             | GET       | Public                | Display scanner page.                   |
| `/scanner/scan_api/`         | POST      | Public, rate-limited  | Validate and analyze a submitted URL.   |
| `/scanner/history/`          | GET       | Authenticated         | Display scan history page.              |
| `/scanner/history/api/`      | GET       | Authenticated         | Return the current user's scan history. |
| `/accounts/register/`        | GET, POST | Public                | Register a new account.                 |
| `/accounts/login/`           | GET, POST | Public                | Authenticate a user.                    |
| `/accounts/logout/`          | POST      | Authenticated session | Log out the current user.               |
| `/accounts/profile/`         | GET, POST | Authenticated         | View or update profile information.     |
| `/accounts/change-password/` | GET, POST | Authenticated         | Change account password.                |

### 7.4 Scan API Response Requirements

A successful scan returns a JSON response containing a success indicator and a result object.

The result includes:

- Submitted URL.
- Prediction label.
- Phishing probability.
- Model threshold.

The phishing probability is returned as a decimal value rounded to four decimal places.

The API uses the following relevant error responses:

| HTTP Status | Meaning                                    |
| ----------- | ------------------------------------------ |
| 400         | Invalid URL input.                         |
| 405         | Unsupported HTTP method.                   |
| 429         | Scan request limit exceeded.               |
| 500         | Unexpected scanning or prediction failure. |

---

## 8. Use Case Descriptions

| Use Case          | Actor                   | Description                               |
| ----------------- | ----------------------- | ----------------------------------------- |
| Register          | Guest                   | Create a new account.                     |
| Login             | Guest / Registered User | Authenticate with email and password.     |
| Scan URL          | Guest / Registered User | Submit a URL for analysis.                |
| View Result       | Guest / Registered User | View prediction and phishing probability. |
| View Scan History | Registered User         | View personal scan records.               |
| Update Profile    | Registered User         | Update account information.               |
| Change Password   | Registered User         | Change account password.                  |
| Logout            | Registered User         | End the authenticated session.            |

### 8.1 Use Case: Scan URL

**Primary Actors:** Guest, Registered User

**Preconditions:**

- The application is available.
- The actor has a URL to submit.
- The scan API is accessible.

**Main Flow:**

1. The actor opens the scanner page.
2. The actor enters a URL.
3. The actor submits the URL.
4. The system checks that the request uses POST.
5. The rate limiter checks the client's request count.
6. The system validates the submitted URL.
7. The scanner service delegates the URL to the predictor.
8. The predictor extracts the required URL features.
9. The model generates a phishing probability.
10. The probability is compared against the saved threshold.
11. The system returns the prediction and probability.
12. If the actor is authenticated, the system stores the successful scan in scan history.

**Alternative Flows:**

- If the request uses an unsupported method, the system returns HTTP 405.
- If the request limit is exceeded, the system returns HTTP 429.
- If the URL is empty or invalid, the system returns HTTP 400.
- If prediction fails, the system logs the exception and returns a generic HTTP 500 response.
- If the actor is a guest, the successful scan result is returned but is not stored in scan history.

**Postconditions:**

- A successful scan result is returned to the client.
- Authenticated users' successful scans are associated with their accounts.
- Guest scans are not persisted in the current implementation.
- Failed scans are not stored as successful prediction records.

### 8.2 Use Case: View Scan History

**Primary Actor:** Registered User

**Preconditions:**

- The user is authenticated.
- The user has access to the scan-history interface.

**Main Flow:**

1. The user opens the scan-history page.
2. The system checks authentication.
3. The system retrieves records associated with the current user.
4. The records are ordered by timestamp, newest first.
5. The system displays the user's scan history.

**Alternative Flow:**

- If the user is not authenticated, access is restricted through the login-required mechanism.

**Postcondition:**

- The user can access only records associated with their own account.

---

## 9. User Stories

| ID    | User Story                                                                                           |
| ----- | ---------------------------------------------------------------------------------------------------- |
| US-01 | As a guest, I want to scan a URL without registering so that I can quickly assess a suspicious link. |
| US-02 | As a user, I want to know whether a URL is predicted to be phishing or legitimate.                   |
| US-03 | As a user, I want to see the phishing probability alongside the prediction.                          |
| US-04 | As a registered user, I want to view my previous scans.                                              |
| US-05 | As a guest, I want to create an account to access personalized features.                             |
| US-06 | As a registered user, I want to update my profile information.                                       |
| US-07 | As a registered user, I want to change my password.                                                  |
| US-08 | As a user, I want clear feedback when a submitted URL cannot be analyzed.                            |

---

## 10. Acceptance Criteria

| ID    | Acceptance Criterion                                                                                                                  |
| ----- | ------------------------------------------------------------------------------------------------------------------------------------- |
| AC-01 | A guest or authenticated user can submit a URL through the scanner interface.                                                         |
| AC-02 | Requests using an unsupported HTTP method are rejected.                                                                               |
| AC-03 | Empty or malformed URLs produce an appropriate validation response.                                                                   |
| AC-04 | URLs without an HTTP or HTTPS scheme are rejected.                                                                                    |
| AC-05 | Valid URLs are passed to the prediction module.                                                                                       |
| AC-06 | Feature extraction produces the expected 21 model features.                                                                           |
| AC-07 | A successful inference returns a supported prediction label.                                                                          |
| AC-08 | The response includes the phishing probability and saved threshold.                                                                   |
| AC-09 | A successful authenticated-user scan is stored in scan history.                                                                       |
| AC-10 | A guest scan is not stored in the database.                                                                                           |
| AC-11 | Authenticated users can retrieve their own scan-history records.                                                                      |
| AC-12 | Users cannot retrieve another user's scan-history records.                                                                            |
| AC-13 | A user can register, log in, and log out.                                                                                             |
| AC-14 | Authenticated users can update their profile and change their password.                                                               |
| AC-15 | The eleventh scan request within a 60-second IP-based rate-limit window is rejected when the previous ten requests have been counted. |
| AC-16 | Unexpected prediction failures return a generic error response without exposing internal details.                                     |

---

## 11. Data Requirements

### 11.1 User Data

The application uses a custom Django user model named `CustomUser`, defined in:

`accounts/models.py`

It extends Django's `AbstractUser` model.

The model removes the username field and uses email as the unique login identifier.

Relevant fields include:

- User ID.
- Email.
- First name.
- Last name.
- Password hash.
- Last login.
- Account status and staff-related fields inherited from `AbstractUser`.
- Date joined.

The authentication configuration uses:

`AUTH_USER_MODEL = 'accounts.CustomUser'`

### 11.2 Scan History Data

The application uses a model named `ScanHistory`, defined in:

`scanner/models.py`

The model contains:

| Field                | Description                                                  |
| -------------------- | ------------------------------------------------------------ |
| id                   | Unique scan record identifier.                               |
| user                 | Required foreign key to the authenticated user.              |
| url                  | Submitted URL.                                               |
| prediction           | Predicted class, such as Phishing or Legitimate.             |
| phishing_probability | Model probability for the phishing class.                    |
| scanned_at           | Timestamp automatically assigned when the record is created. |

### 11.3 Data Relationships

- One `CustomUser` can have multiple `ScanHistory` records.
- Each `ScanHistory` record must belong to one `CustomUser`.
- Deleting a user cascades to that user's scan-history records.
- Guest scan results are not stored in the current database implementation.
- The current database design does not use separate `Scan` or `Prediction` tables.

### 11.4 Data Rules

- Each scan record shall have a unique identifier.
- Every stored scan record shall reference an existing user.
- Passwords shall not be stored in plain text.
- Scan-history queries shall be filtered by the authenticated user.
- The phishing probability shall represent the model's estimated probability for class 1.
- The prediction label shall be determined using the threshold stored in the model artifact.

---

## 12. Error Handling Requirements

- Empty URL input shall be rejected.
- Non-string or malformed URL input shall be rejected.
- URLs with unsupported schemes shall be rejected.
- URLs with missing hostnames shall be rejected.
- Invalid port values shall be rejected.
- Requests exceeding the configured scan limit shall receive HTTP 429.
- Unexpected prediction failures shall be logged on the server.
- Clients shall receive a generic error response for unexpected failures.
- Internal stack traces and sensitive exception details shall not be exposed in API responses.
- A failed scan shall not be represented as a successful prediction.

---

## 13. Security Requirements

- Django authentication shall be used for account functionality.
- Django password hashing shall be used.
- CSRF protection shall remain enabled for applicable requests.
- User input shall be validated before model inference.
- Scan-history access shall require authentication.
- Scan-history queries shall be restricted to the current user.
- The scan API shall enforce the configured IP-based rate limit.
- Secret keys and credentials shall not be committed to source control.
- Submitted URLs shall not be automatically fetched or executed.
- Production deployment shall use HTTPS and appropriate secure settings.

**Implementation note:** The current development configuration uses Redis (`django_redis.cache.RedisCache`) for rate-limit caching. Consistent counters across multiple application workers require them to use the same Redis instance and cache configuration.

---

## 14. Requirement Traceability

| Functional Requirement     | Acceptance Criteria |
| -------------------------- | ------------------- |
| FR-01, FR-02               | AC-01, AC-02        |
| FR-03, FR-04, FR-05        | AC-03, AC-04        |
| FR-06                      | AC-06               |
| FR-07, FR-08, FR-09, FR-10 | AC-05, AC-07, AC-08 |
| FR-11, FR-12, FR-13        | AC-13               |
| FR-14, FR-15               | AC-14               |
| FR-16, FR-17               | AC-09, AC-10        |
| FR-18, FR-19, FR-20        | AC-11, AC-12        |
| FR-21, FR-22               | AC-15               |
| FR-23, FR-24, FR-25        | AC-03, AC-16        |

---

## 15. Current Implementation Limitations

The following limitations describe the current implementation and should not be interpreted as completed features:

1. Guest scans are not saved in the database.
2. Multi-worker rate limiting depends on Redis availability and consistent shared-cache configuration.
3. No dedicated application-level administrator user-management workflow is implemented.
4. The current development settings are not sufficient for production deployment without additional security configuration.
5. A local sequential benchmark recorded 50 successful scan API requests, with all responses within 3 seconds (average 0.107 seconds; maximum 0.671 seconds; P95 0.127 seconds). This does not establish production or concurrent-load performance.
6. The model's accuracy and other evaluation metrics must be supported by actual evaluation results before being reported as achieved.
7. The current scanner analyzes URL characteristics and does not inspect website content.

---

## 16. Out of Scope

The following features are outside the scope of the current implementation:

- Browser extension.
- Native mobile application.
- Email phishing detection.
- Real-time network traffic monitoring.
- Automatic website blocking.
- Website content inspection.
- Enterprise security integrations.
- Distributed rate limiting.
- Dedicated application-level administrator user-management interface.

These features may be considered for future versions.

---

## 17. Future Enhancements

Potential future improvements include:

- Browser extension integration.
- Email phishing detection.
- Additional Machine Learning algorithms and model comparison.
- Integration with reputable URL threat-intelligence services.
- Detailed scan reports.
- API access for third-party applications.
- Shared caching for distributed rate limiting.
- Enhanced administrative functionality.
- Performance testing and model evaluation reporting.

---

## 18. Revision History

| Version | Date             | Description                                                                                                                                                                    |
| ------- | ---------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1.0     | 17 November 2026 | Initial SRS draft.                                                                                                                                                             |
| 1.1     | 9 December 2026  | Corrected requirements and data model to match the current implementation; clarified guest scan behavior, model score, API behavior, security, and implementation limitations. |
| 1.2     | 11 December 2026 | Aligned the performance limitation with the recorded local sequential benchmark and clarified that it is not production or concurrent-load evidence. |



## 19. Related Documentation

- [Use Case Diagram](use-case-diagram.md)
- [Use Case Specifications](use-case-specifications.md)
- [Class Diagram](../design/class-diagram.md)
- [Database ER Diagram](../design/database-er-diagram.md)
- [Activity Diagram](../design/activity-diagram.md)
- [Domain Model](../design/domain-model.md)



**End of Document**
