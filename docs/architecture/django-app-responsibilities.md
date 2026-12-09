# PhishGuard — Project Structure and Module Responsibilities

**Version:** 1.1
**Status:** Ready for Review
**Last Updated:** 9 December 2026

## 1. Overview

PhishGuard is a Django-based phishing URL detection application integrated with a machine learning engine. The project is organized into separate modules for web application functionality, account management, URL scanning, machine learning, dataset preparation, frontend assets, and software testing.

This document describes the responsibilities of the existing project modules and how they interact.

## 2. Actual Project Structure

```text
PhishGuard/
│
├── .github/
│
├── PhishGuard/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── asgi.py
│   └── wsgi.py
│
├── accounts/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── form.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── scanner/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── rate_limit.py
│   ├── services.py
│   ├── tests.py
│   ├── urls.py
│   ├── validation.py
│   └── views.py
│
├── datasets/
│   └── raw/
│       ├── data_set_inspection.py
│       ├── processed/
│       │   ├── test_features.csv
│       │   ├── train_features.csv
│       │   └── url_features.csv
│       ├── scripts/
│       │   ├── data_cleaning.py
│       │   ├── data_inspection.py
│       │   ├── feature_extraction.py
│       │   └── preprocessing.py
│       └── versions/
│           ├── url_features.csv
│           ├── url_features_v2.csv
│           └── url_features_v3.csv
│
├── ml_engine/
│   ├── model/
│   │   ├── random_forest.pkl
│   │   └── random_forest_v3_group.pkl
│   ├── notebooks/
│   │   └── PhishGuard_ML_Experiments.ipynb
│   ├── results/
│   │   ├── group_phase2/
│   │   └── phase2/
│   ├── create_group_split.py
│   ├── evaluation.py
│   ├── feature_extractor.py
│   ├── predictor.py
│   ├── test_prediction_cases.py
│   ├── train.py
│   ├── train_comparison.py
│   ├── train_final_v3.py
│   ├── train_group_comparison.py
│   └── train_comparison.py
│
├── templates/
│   ├── accounts/
│   │   ├── login.html
│   │   ├── profile.html
│   │   └── register.html
│   ├── dashboard/
│   │   ├── dashboard.html
│   │   ├── header.html
│   │   └── sidebar.html
│   ├── scanner/
│   │   ├── history.html
│   │   └── scan.html
│   ├── base.html
│   └── home.html
│
├── static/
│   ├── accounts/
│   │   ├── css/
│   │   └── js/
│   ├── dashboard/
│   │   ├── css/
│   │   └── js/
│   ├── home/
│   │   ├── css/
│   │   └── js/
│   └── scanner/
│       ├── css/
│       └── js/
│
├── tests/
│   ├── automation/
│   │   └── selenium/
│   │       ├── helpers/
│   │       ├── logs/
│   │       ├── screenshots/
│   │       ├── browser.js
│   │       ├── scanner.test.js
│   │       ├── package.json
│   │       ├── package-lock.json
│   │       └── README.md
│   │
│   └── manual/
│       └── scanner/
│           ├── evidence/
│           └── test-data/
│
├── docs/
├── reports/
├── Final Report/
├── manage.py
├── requirements.txt
├── README.md
└── DATASET_DOCUMENTATION.md
```

## 3. Module Responsibilities

### 3.1 Django Project — `PhishGuard/`

Responsible for the main Django application configuration.

| File            | Responsibility                                                                  |
| --------------- | ------------------------------------------------------------------------------- |
| `settings.py` | Installed applications, middleware, database, authentication and other settings |
| `urls.py`     | Root URL routing                                                                |
| `views.py`    | Home and dashboard-related views                                                |
| `asgi.py`     | ASGI application entry point                                                    |
| `wsgi.py`     | WSGI application entry point                                                    |

### 3.2 Accounts Application — `accounts/`

Responsible for user registration, authentication and account management.

| File            | Responsibility                                                     |
| --------------- | ------------------------------------------------------------------ |
| `models.py`   | Defines the CustomUser model                                       |
| `form.py`     | Registration and login forms                                       |
| `views.py`    | Registration, login, logout, profile and password-change workflows |
| `urls.py`     | Account-related URL routes                                         |
| `tests.py`    | Account functionality and validation tests                         |
| `migrations/` | Database schema migrations                                         |

The application uses Django's custom user model with email as the unique login identifier.

### 3.3 Scanner Application — `scanner/`

Responsible for accepting URLs, validating input, coordinating scans and maintaining scan history.

| File              | Responsibility                                                       |
| ----------------- | -------------------------------------------------------------------- |
| `views.py`      | Handles scan pages, API requests and scan-history requests           |
| `validation.py` | Validates URL format, scheme, hostname and port                      |
| `rate_limit.py` | Applies per-IP scan request limits                                   |
| `services.py`   | Delegates URL prediction to the ML predictor                         |
| `models.py`     | Defines the ScanHistory model                                        |
| `urls.py`       | Defines scanner URL routes                                           |
| `tests.py`      | Tests URL validation, API behavior, rate limiting and error handling |

The `ScanHistory` model stores the user, submitted URL, prediction, phishing probability and scan timestamp.

Guest scans are not persisted in scan history. Successful scans are stored for authenticated users.

### 3.4 Dataset Preparation — `datasets/`

Responsible for dataset inspection, cleaning, preprocessing and feature preparation.

| Component                         | Responsibility                                |
| --------------------------------- | --------------------------------------------- |
| `data_set_inspection.py`        | Dataset inspection                            |
| `scripts/data_cleaning.py`      | Dataset cleaning                              |
| `scripts/data_inspection.py`    | Data analysis and inspection                  |
| `scripts/feature_extraction.py` | Feature extraction during dataset preparation |
| `scripts/preprocessing.py`      | Dataset preprocessing                         |
| `processed/`                    | Processed feature datasets                    |
| `versions/`                     | Different versions of feature datasets        |

These scripts support the machine learning development and training workflow. They are not automatically executed for every URL scan request.

### 3.5 Machine Learning Engine — `ml_engine/`

Responsible for model development, evaluation, feature extraction and prediction.

| File / Directory              | Responsibility                                             |
| ----------------------------- | ---------------------------------------------------------- |
| `feature_extractor.py`      | Extracts URL-based features for prediction                 |
| `predictor.py`              | Loads the trained artifact and predicts URL classification |
| `train.py`                  | Model training workflow                                    |
| `train_comparison.py`       | Model comparison                                           |
| `train_final_v3.py`         | Final V3 model training                                    |
| `train_group_comparison.py` | Group-based model comparison                               |
| `create_group_split.py`     | Creates group-based dataset splits                         |
| `evaluation.py`             | Model evaluation                                           |
| `test_prediction_cases.py`  | Prediction test cases                                      |
| `notebooks/`                | Machine learning experiments                               |
| `model/`                    | Saved model artifacts                                      |
| `results/`                  | Evaluation and comparison results                          |

The current prediction workflow uses the `random_forest_v3_group.pkl` model artifact.

The artifact contains the trained model, threshold and expected feature schema. The predictor extracts the URL features, arranges them according to the expected schema and calculates the phishing probability before determining the classification.

### 3.6 Templates — `templates/`

Contains the HTML templates used by the web application.

| Directory      | Responsibility                        |
| -------------- | ------------------------------------- |
| `accounts/`  | Registration, login and profile pages |
| `dashboard/` | Dashboard, header and sidebar         |
| `scanner/`   | URL scanning and scan history pages   |
| `base.html`  | Shared base layout                    |
| `home.html`  | Home page                             |

### 3.7 Static Assets — `static/`

Contains frontend CSS and JavaScript files.

| Directory      | Responsibility                               |
| -------------- | -------------------------------------------- |
| `accounts/`  | Account page styling and scripts             |
| `dashboard/` | Dashboard styling, charts and data scripts   |
| `home/`      | Home page styling and scripts                |
| `scanner/`   | Scanner and history page styling and scripts |

### 3.8 Testing — `tests/`

The project contains separate automated and manual testing resources.

**Django application tests**

- `accounts/tests.py`
- `scanner/tests.py`

**Selenium automation**

- `browser.js`: Browser setup and helper functionality
- `scanner.test.js`: Scanner browser automation tests
- `helpers/`: Reusable test helpers
- `screenshots/`: Test execution screenshots
- `logs/`: Automation logs
- `package.json`: Node.js test dependencies and scripts

**Manual testing**

- `tests/manual/scanner/evidence/`: Screenshots and evidence organized by test case
- `tests/manual/scanner/test-data/`: Manual scanner test data

### 3.9 Documentation and Reports

| Directory / File             | Responsibility                                               |
| ---------------------------- | ------------------------------------------------------------ |
| `docs/`                    | Requirements, architecture, design and project documentation |
| `reports/`                 | Project reports and related outputs                          |
| `Final Report/`            | Final project report materials                               |
| `README.md`                | Project overview and setup instructions                      |
| `DATASET_DOCUMENTATION.md` | Dataset documentation                                        |

## 4. Module Communication

The following diagram describes the main application-level interaction during a URL scan.

```mermaid
flowchart TD
    U[User] --> UI[Scanner Interface]
    UI --> V[scanner.views]
    V --> M[HTTP Method Check]
    M --> R[Rate Limiter]
    R --> VAL[URL Validation]
    VAL --> S[scanner.services]
    S --> P[ml_engine.predictor]
    P --> FE[Feature Extractor]
    FE --> MODEL[Saved Random Forest Model]
    MODEL --> P
    P --> V
    V --> AUTH{Authenticated User?}
    AUTH -->|Yes| DB[(ScanHistory Database)]
    AUTH -->|No| RESP[Return Scan Result]
    DB --> RESP
    RESP --> UI
```

**Important implementation detail:** The scan API view performs request handling, validation and conditional history persistence. The service layer is a thin delegation layer that calls the ML predictor. Feature extraction takes place within the prediction workflow.

## 5. Machine Learning Development and Runtime Separation

The project has two distinct machine learning workflows.

**Development and training workflow**

1. Dataset inspection.
2. Dataset cleaning.
3. Preprocessing.
4. Feature extraction.
5. Dataset splitting.
6. Model training and comparison.
7. Model evaluation.
8. Saving model artifacts.

These activities are supported by `datasets/` and the training/evaluation scripts in `ml_engine/`.

**Runtime prediction workflow**

1. User submits a URL.
2. Scanner view validates the request.
3. Scanner service calls the predictor.
4. Predictor extracts URL features.
5. The saved model calculates phishing probability.
6. The predictor applies the saved threshold.
7. The result is returned to the scanner view.
8. Successful results are stored for authenticated users.

Training scripts are not part of the normal request-time prediction workflow.

## 6. Scanner Hardening

The scanner includes the following protections:

- URL validation for HTTP and HTTPS schemes, hostname and port syntax.
- Scan API rate limiting of 10 requests per IP within 60 seconds.
- Generic error responses for unexpected scan failures.
- Logging of unexpected scan exceptions.
- Login protection for scan-history access.
- User-specific filtering of scan-history records.

The rate limiter uses Django's configured local-memory cache. This is suitable for local or single-process use, but does not provide a shared counter across multiple workers or application instances.

The HTTP method check is applied before the rate limiter in the scan API decorator execution order.

## 7. Engineering Principles

- Keep machine learning inference separate from Django request handling.
- Keep dataset preparation and model training separate from runtime prediction.
- Use Django ORM for database operations.
- Keep account and scanner responsibilities in their respective applications.
- Enforce user ownership when retrieving scan history.
- Keep feature definitions and model artifacts compatible.
- Maintain automated and manual testing resources separately.
- Avoid committing secrets, virtual environments and local development files.
- Do not claim a test has passed unless its execution result has been verified.

## 8. Scope and Limitations

This document describes the repository structure and responsibilities of the modules present in the inspected project branch.

It does not imply that every training script, report or test has been executed successfully. Production deployment configuration and multi-worker rate limiting are outside the currently documented implementatio

# PhishGuard — Project Structure and Module Responsibilities

**Version:** 1.1
**Status:** Ready for Review
**Last Updated:** 9 December 2026

## 1. Overview

PhishGuard is a Django-based phishing URL detection application integrated with a machine learning engine. The project is organized into separate modules for web application functionality, account management, URL scanning, machine learning, dataset preparation, frontend assets, and software testing.

This document describes the responsibilities of the existing project modules and how they interact.

## 2. Actual Project Structure

```text
PhishGuard/
│
├── .github/
│
├── PhishGuard/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── asgi.py
│   └── wsgi.py
│
├── accounts/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── form.py
│   ├── models.py
│   ├── tests.py
│   ├── urls.py
│   └── views.py
│
├── scanner/
│   ├── migrations/
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── rate_limit.py
│   ├── services.py
│   ├── tests.py
│   ├── urls.py
│   ├── validation.py
│   └── views.py
│
├── datasets/
│   └── raw/
│       ├── data_set_inspection.py
│       ├── processed/
│       │   ├── test_features.csv
│       │   ├── train_features.csv
│       │   └── url_features.csv
│       ├── scripts/
│       │   ├── data_cleaning.py
│       │   ├── data_inspection.py
│       │   ├── feature_extraction.py
│       │   └── preprocessing.py
│       └── versions/
│           ├── url_features.csv
│           ├── url_features_v2.csv
│           └── url_features_v3.csv
│
├── ml_engine/
│   ├── model/
│   │   ├── random_forest.pkl
│   │   └── random_forest_v3_group.pkl
│   ├── notebooks/
│   │   └── PhishGuard_ML_Experiments.ipynb
│   ├── results/
│   │   ├── group_phase2/
│   │   └── phase2/
│   ├── create_group_split.py
│   ├── evaluation.py
│   ├── feature_extractor.py
│   ├── predictor.py
│   ├── test_prediction_cases.py
│   ├── train.py
│   ├── train_comparison.py
│   ├── train_final_v3.py
│   ├── train_group_comparison.py
│   └── train_comparison.py
│
├── templates/
│   ├── accounts/
│   │   ├── login.html
│   │   ├── profile.html
│   │   └── register.html
│   ├── dashboard/
│   │   ├── dashboard.html
│   │   ├── header.html
│   │   └── sidebar.html
│   ├── scanner/
│   │   ├── history.html
│   │   └── scan.html
│   ├── base.html
│   └── home.html
│
├── static/
│   ├── accounts/
│   │   ├── css/
│   │   └── js/
│   ├── dashboard/
│   │   ├── css/
│   │   └── js/
│   ├── home/
│   │   ├── css/
│   │   └── js/
│   └── scanner/
│       ├── css/
│       └── js/
│
├── tests/
│   ├── automation/
│   │   └── selenium/
│   │       ├── helpers/
│   │       ├── logs/
│   │       ├── screenshots/
│   │       ├── browser.js
│   │       ├── scanner.test.js
│   │       ├── package.json
│   │       ├── package-lock.json
│   │       └── README.md
│   │
│   └── manual/
│       └── scanner/
│           ├── evidence/
│           └── test-data/
│
├── docs/
├── reports/
├── Final Report/
├── manage.py
├── requirements.txt
├── README.md
└── DATASET_DOCUMENTATION.md
```

## 3. Module Responsibilities

### 3.1 Django Project — `PhishGuard/`

Responsible for the main Django application configuration.

| File            | Responsibility                                                                  |
| --------------- | ------------------------------------------------------------------------------- |
| `settings.py` | Installed applications, middleware, database, authentication and other settings |
| `urls.py`     | Root URL routing                                                                |
| `views.py`    | Home and dashboard-related views                                                |
| `asgi.py`     | ASGI application entry point                                                    |
| `wsgi.py`     | WSGI application entry point                                                    |

### 3.2 Accounts Application — `accounts/`

Responsible for user registration, authentication and account management.

| File            | Responsibility                                                     |
| --------------- | ------------------------------------------------------------------ |
| `models.py`   | Defines the CustomUser model                                       |
| `form.py`     | Registration and login forms                                       |
| `views.py`    | Registration, login, logout, profile and password-change workflows |
| `urls.py`     | Account-related URL routes                                         |
| `tests.py`    | Account functionality and validation tests                         |
| `migrations/` | Database schema migrations                                         |

The application uses Django's custom user model with email as the unique login identifier.

### 3.3 Scanner Application — `scanner/`

Responsible for accepting URLs, validating input, coordinating scans and maintaining scan history.

| File              | Responsibility                                                       |
| ----------------- | -------------------------------------------------------------------- |
| `views.py`      | Handles scan pages, API requests and scan-history requests           |
| `validation.py` | Validates URL format, scheme, hostname and port                      |
| `rate_limit.py` | Applies per-IP scan request limits                                   |
| `services.py`   | Delegates URL prediction to the ML predictor                         |
| `models.py`     | Defines the ScanHistory model                                        |
| `urls.py`       | Defines scanner URL routes                                           |
| `tests.py`      | Tests URL validation, API behavior, rate limiting and error handling |

The `ScanHistory` model stores the user, submitted URL, prediction, phishing probability and scan timestamp.

Guest scans are not persisted in scan history. Successful scans are stored for authenticated users.

### 3.4 Dataset Preparation — `datasets/`

Responsible for dataset inspection, cleaning, preprocessing and feature preparation.

| Component                         | Responsibility                                |
| --------------------------------- | --------------------------------------------- |
| `data_set_inspection.py`        | Dataset inspection                            |
| `scripts/data_cleaning.py`      | Dataset cleaning                              |
| `scripts/data_inspection.py`    | Data analysis and inspection                  |
| `scripts/feature_extraction.py` | Feature extraction during dataset preparation |
| `scripts/preprocessing.py`      | Dataset preprocessing                         |
| `processed/`                    | Processed feature datasets                    |
| `versions/`                     | Different versions of feature datasets        |

These scripts support the machine learning development and training workflow. They are not automatically executed for every URL scan request.

### 3.5 Machine Learning Engine — `ml_engine/`

Responsible for model development, evaluation, feature extraction and prediction.

| File / Directory              | Responsibility                                             |
| ----------------------------- | ---------------------------------------------------------- |
| `feature_extractor.py`      | Extracts URL-based features for prediction                 |
| `predictor.py`              | Loads the trained artifact and predicts URL classification |
| `train.py`                  | Model training workflow                                    |
| `train_comparison.py`       | Model comparison                                           |
| `train_final_v3.py`         | Final V3 model training                                    |
| `train_group_comparison.py` | Group-based model comparison                               |
| `create_group_split.py`     | Creates group-based dataset splits                         |
| `evaluation.py`             | Model evaluation                                           |
| `test_prediction_cases.py`  | Prediction test cases                                      |
| `notebooks/`                | Machine learning experiments                               |
| `model/`                    | Saved model artifacts                                      |
| `results/`                  | Evaluation and comparison results                          |

The current prediction workflow uses the `random_forest_v3_group.pkl` model artifact.

The artifact contains the trained model, threshold and expected feature schema. The predictor extracts the URL features, arranges them according to the expected schema and calculates the phishing probability before determining the classification.

### 3.6 Templates — `templates/`

Contains the HTML templates used by the web application.

| Directory      | Responsibility                        |
| -------------- | ------------------------------------- |
| `accounts/`  | Registration, login and profile pages |
| `dashboard/` | Dashboard, header and sidebar         |
| `scanner/`   | URL scanning and scan history pages   |
| `base.html`  | Shared base layout                    |
| `home.html`  | Home page                             |

### 3.7 Static Assets — `static/`

Contains frontend CSS and JavaScript files.

| Directory      | Responsibility                               |
| -------------- | -------------------------------------------- |
| `accounts/`  | Account page styling and scripts             |
| `dashboard/` | Dashboard styling, charts and data scripts   |
| `home/`      | Home page styling and scripts                |
| `scanner/`   | Scanner and history page styling and scripts |

### 3.8 Testing — `tests/`

The project contains separate automated and manual testing resources.

**Django application tests**

- `accounts/tests.py`
- `scanner/tests.py`

**Selenium automation**

- `browser.js`: Browser setup and helper functionality
- `scanner.test.js`: Scanner browser automation tests
- `helpers/`: Reusable test helpers
- `screenshots/`: Test execution screenshots
- `logs/`: Automation logs
- `package.json`: Node.js test dependencies and scripts

**Manual testing**

- `tests/manual/scanner/evidence/`: Screenshots and evidence organized by test case
- `tests/manual/scanner/test-data/`: Manual scanner test data

### 3.9 Documentation and Reports

| Directory / File             | Responsibility                                               |
| ---------------------------- | ------------------------------------------------------------ |
| `docs/`                    | Requirements, architecture, design and project documentation |
| `reports/`                 | Project reports and related outputs                          |
| `Final Report/`            | Final project report materials                               |
| `README.md`                | Project overview and setup instructions                      |
| `DATASET_DOCUMENTATION.md` | Dataset documentation                                        |

## 4. Module Communication

The following diagram describes the main application-level interaction during a URL scan.

```mermaid
flowchart TD
    U[User] --> UI[Scanner Interface]
    UI --> V[scanner.views]
    V --> M[HTTP Method Check]
    M --> R[Rate Limiter]
    R --> VAL[URL Validation]
    VAL --> S[scanner.services]
    S --> P[ml_engine.predictor]
    P --> FE[Feature Extractor]
    FE --> MODEL[Saved Random Forest Model]
    MODEL --> P
    P --> V
    V --> AUTH{Authenticated User?}
    AUTH -->|Yes| DB[(ScanHistory Database)]
    AUTH -->|No| RESP[Return Scan Result]
    DB --> RESP
    RESP --> UI
```

**Important implementation detail:** The scan API view performs request handling, validation and conditional history persistence. The service layer is a thin delegation layer that calls the ML predictor. Feature extraction takes place within the prediction workflow.

## 5. Machine Learning Development and Runtime Separation

The project has two distinct machine learning workflows.

**Development and training workflow**

1. Dataset inspection.
2. Dataset cleaning.
3. Preprocessing.
4. Feature extraction.
5. Dataset splitting.
6. Model training and comparison.
7. Model evaluation.
8. Saving model artifacts.

These activities are supported by `datasets/` and the training/evaluation scripts in `ml_engine/`.

**Runtime prediction workflow**

1. User submits a URL.
2. Scanner view validates the request.
3. Scanner service calls the predictor.
4. Predictor extracts URL features.
5. The saved model calculates phishing probability.
6. The predictor applies the saved threshold.
7. The result is returned to the scanner view.
8. Successful results are stored for authenticated users.

Training scripts are not part of the normal request-time prediction workflow.

## 6. Scanner Hardening

The scanner includes the following protections:

- URL validation for HTTP and HTTPS schemes, hostname and port syntax.
- Scan API rate limiting of 10 requests per IP within 60 seconds.
- Generic error responses for unexpected scan failures.
- Logging of unexpected scan exceptions.
- Login protection for scan-history access.
- User-specific filtering of scan-history records.

The rate limiter uses Django's configured local-memory cache. This is suitable for local or single-process use, but does not provide a shared counter across multiple workers or application instances.

The HTTP method check is applied before the rate limiter in the scan API decorator execution order.

## 7. Engineering Principles

- Keep machine learning inference separate from Django request handling.
- Keep dataset preparation and model training separate from runtime prediction.
- Use Django ORM for database operations.
- Keep account and scanner responsibilities in their respective applications.
- Enforce user ownership when retrieving scan history.
- Keep feature definitions and model artifacts compatible.
- Maintain automated and manual testing resources separately.
- Avoid committing secrets, virtual environments and local development files.
- Do not claim a test has passed unless its execution result has been verified.

## 8. Scope and Limitations

This document describes the repository structure and responsibilities of the modules present in the inspected project branch.

It does not imply that every training script, report or test has been executed successfully. Production deployment configuration and multi-worker rate limiting are outside the currently documented implementatio

# PhishGuard — Django App Responsibilities

**Version:** 1.1
**Date:** 9 December 2026
**Status:** Ready for Review

## 1. Project Structure

The following structure represents the relevant implemented modules of PhishGuard.

```text
PhishGuard/
│
├── PhishGuard/
│   ├── settings.py
│   ├── urls.py
│   ├── views.py
│   ├── asgi.py
│   └── wsgi.py
│
├── accounts/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── form.py
│   ├── views.py
│   ├── urls.py
│   └── tests.py
│
├── scanner/
│   ├── migrations/
│   ├── templates/
│   ├── models.py
│   ├── services.py
│   ├── validation.py
│   ├── rate_limit.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
├── ml_engine/
│   ├── __init__.py
│   ├── feature_extractor.py
│   ├── predictor.py
│   └── model/
│       └── random_forest_v3_group.pkl
│
├── templates/
├── static/
├── docs/
├── manage.py
└── requirements.txt
```

## 2. Module Responsibilities

| Module          | Responsibility                                                               |
| --------------- | ---------------------------------------------------------------------------- |
| `PhishGuard/` | Main Django configuration, root URL routing, home page and dashboard views   |
| `accounts/`   | User registration, login, logout, profile updates and password changes       |
| `scanner/`    | URL scanning workflow, validation, rate limiting and scan-history management |
| `ml_engine/`  | URL feature extraction and machine-learning inference                        |
| `templates/`  | HTML templates used by the application                                       |
| `static/`     | CSS, JavaScript and static assets                                            |
| `docs/`       | Software requirements, architecture and design documentation                 |

## 3. Accounts App Responsibilities

The `accounts` app handles user authentication and account-related operations.

### Main Components

| File                   | Responsibility                                                       |
| ---------------------- | -------------------------------------------------------------------- |
| `accounts/models.py` | Defines the CustomUser model                                         |
| `accounts/form.py`   | Registration and login forms                                         |
| `accounts/views.py`  | Registration, authentication, logout, profile and password workflows |
| `accounts/urls.py`   | Account-related URL routing                                          |
| `accounts/tests.py`  | Tests account functionality                                          |

### Implemented Features

- User registration using email and password.
- Login using email credentials.
- Logout through POST requests.
- Profile information updates.
- Password changes using Django's PasswordChangeForm.
- Login protection for profile and password-change operations.

The application uses `CustomUser`, which extends Django's `AbstractUser`. The default username field is removed and email is used as the unique login identifier.

## 4. Scanner App Responsibilities

The `scanner` app coordinates URL submission, validation, prediction and scan-history operations.

### Main Components

| File                      | Responsibility                                                    |
| ------------------------- | ----------------------------------------------------------------- |
| `scanner/models.py`     | Defines the ScanHistory model                                     |
| `scanner/views.py`      | Handles scanner pages, API requests and scan persistence          |
| `scanner/services.py`   | Delegates URL prediction to the ML predictor                      |
| `scanner/validation.py` | Validates submitted URL syntax                                    |
| `scanner/rate_limit.py` | Enforces per-IP scan request limits                               |
| `scanner/urls.py`       | Defines scanner and history endpoints                             |
| `scanner/tests.py`      | Tests validation, API behaviour, rate limiting and error handling |

### Implemented Features

- URL submission through the scanner page.
- HTTP/HTTPS URL validation.
- Scan API request-method validation.
- Rate limiting of 10 requests per IP within 60 seconds.
- Prediction through the ML service.
- Saving successful scans for authenticated users.
- Retrieving a user's own scan history.
- Generic error responses and server-side exception logging.

Guest scans are not saved in the database.

## 5. ML Engine Responsibilities

The `ml_engine` package handles URL feature extraction and machine-learning inference independently of Django HTTP request handling.

| File                               | Responsibility                                                                      |
| ---------------------------------- | ----------------------------------------------------------------------------------- |
| `ml_engine/feature_extractor.py` | Extracts 21 URL-based features                                                      |
| `ml_engine/predictor.py`         | Loads the model artifact, validates feature compatibility and generates predictions |
| `ml_engine/model/`               | Contains the trained model artifact                                                 |

### Prediction Workflow

1. The predictor receives a URL.
2. The feature extractor generates 21 URL features.
3. Features are arranged according to the model's expected feature order.
4. The Random Forest model generates class probabilities.
5. The phishing probability is compared against the threshold saved in the model artifact.
6. The predictor returns the classification and phishing probability.

The current model artifact is:

`ml_engine/model/random_forest_v3_group.pkl`

## 6. Module Communication

The following diagram represents the implemented scan workflow.

```mermaid
flowchart TD
    U[User] --> V[Scanner View]
    V --> M[POST Method Check]
    M --> R[Rate Limiter]
    R --> VAL[URL Validation]
    VAL --> S[Scanner Service]
    S --> P[ML Predictor]
    P --> FE[Feature Extractor]
    FE --> F[21 URL Features]
    F --> P
    P --> MODEL[Random Forest Model]
    MODEL --> P
    P --> S
    S --> V
    V --> AUTH{Authenticated User?}
    AUTH -->|Yes| DB[(ScanHistory)]
    AUTH -->|No| RESP[Return Scan Result]
    DB --> RESP
    RESP --> U
```

### Communication Explanation

- The scanner view receives the request.
- The HTTP method is checked before rate limiting.
- URL validation takes place in `scanner/validation.py`.
- The scanner service delegates prediction to `ml_engine/predictor.py`.
- The predictor uses the feature extractor and trained model.
- The scanner view saves the successful result only when the user is authenticated.
- The API returns the result to the client.

The scanner service is a thin delegation layer. Validation and scan-history persistence are handled by the scanner view, not by the service.

## 7. URL Routing

### Root URL Configuration

The root URL configuration is defined in `PhishGuard/urls.py`.

| URL             | Responsibility              |
| --------------- | --------------------------- |
| `/`           | Home page                   |
| `/dashboard/` | User dashboard              |
| `/accounts/`  | Account-related routes      |
| `/scanner/`   | Scanner-related routes      |
| `/admin/`     | Django administration route |

### Accounts Endpoints

| Endpoint                       | Method    | Function                 |
| ------------------------------ | --------- | ------------------------ |
| `/accounts/register/`        | GET, POST | User registration        |
| `/accounts/login/`           | GET, POST | User login               |
| `/accounts/logout/`          | POST      | User logout              |
| `/accounts/profile/`         | GET, POST | Profile view and update  |
| `/accounts/change-password/` | GET, POST | Password change workflow |

### Scanner Endpoints

| Endpoint                  | Method | Function          |
| ------------------------- | ------ | ----------------- |
| `/scanner/scan/`        | GET    | Scanner page      |
| `/scanner/scan_api/`    | POST   | URL scanning API  |
| `/scanner/history/`     | GET    | Scan history page |
| `/scanner/history/api/` | GET    | Scan history API  |

## 8. Engineering Rules

- Keep ML inference separate from Django views.
- Use Django ORM for database operations.
- Keep URL validation in `scanner/validation.py`.
- Keep rate-limiting logic in `scanner/rate_limit.py`.
- Enforce authentication and ownership checks for scan-history access.
- Save scan results only for authenticated users.
- Keep the model artifact and expected feature schema compatible.
- Do not expose internal exception details to users.
- Do not commit secrets, virtual environments or local development databases.
- Use a shared cache backend when deploying multiple application workers or instances.

## 9. Scanner Hardening

The scanner includes additional protections:

- Per-IP throttling: 10 requests per 60-second window.
- URL validation before model inference.
- HTTP/HTTPS scheme and hostname checks.
- Port syntax and range validation.
- HTTP method enforcement for the scan API.
- Server-side logging for unexpected scan failures.
- Generic error responses for unexpected failures.

The development configuration uses Django Local Memory Cache. It does not provide a shared request counter across multiple workers or application instances.

## 10. Revision History

| Version | Date             | Description                                                                                                    |
| ------- | ---------------- | -------------------------------------------------------------------------------------------------------------- |
| 1.0     | 17 November 2026 | Initial Django app responsibilities documentation                                                              |
| 1.1     | 9 December 2026  | Corrected module names, responsibilities, project structure, ML workflow, URL routing and scanner architecture |

---

**End of Documen**

# PhishGuard — Django App Responsibilities

## Proposed Project Structure

```text
PhishGuard/
├── PhishGuard/                 # Django project configuration package
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── accounts/                   # Authentication and account workflows
│   ├── migrations/
│   ├── templates/
│   ├── forms.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
├── scanner/                    # URL scanning and scan history
│   ├── migrations/
│   ├── models.py
│   ├── services.py
│   ├── validators.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
├── ml_engine/                  # Python package for ML inference
│   ├── __init__.py
│   ├── feature_extractor.py
│   ├── predictor.py
│   └── model/
├── templates/
├── static/
├── docs/
├── manage.py
├── requirements.txt
└── .gitignore
```

## Module Responsibilities

| Module          | Responsibility                                                                |
| --------------- | ----------------------------------------------------------------------------- |
| `PhishGuard/` | Django settings, root URLs, ASGI, and WSGI configuration                      |
| `accounts/`   | Registration, login, logout, and account-related forms/views                  |
| `scanner/`    | URL submission, scan workflow, scan/prediction models, and scan history       |
| `ml_engine/`  | URL feature extraction and ML inference, independent of HTTP request handling |
| `templates/`  | HTML templates                                                                |
| `static/`     | CSS, JavaScript, and static images                                            |
| `docs/`       | Requirements and design documentation                                         |

## Module Communication

```mermaid
flowchart TD
    U[User] --> V[scanner views]
    V --> S[scanner service]
    S --> VAL[URL validator]
    S --> FE[ml_engine feature extractor]
    FE --> P[ml_engine predictor]
    P --> MODEL[Saved model]
    P --> S
    S --> DB[(Django ORM / Database)]
    A[accounts app] --> AUTH[Django authentication]
```

## Engineering Rules

- Keep ML code separate from Django views.
- Keep orchestration and business logic in service functions.
- Use Django ORM for database access.
- Enforce ownership checks when retrieving scan history.
- Add tests for validation, feature extraction, prediction, and scan workflows.
- Do not commit virtual environments, secrets, local databases, or generated model files unless the repository's model-artifact policy explicitly requires them.
- Keep model artifacts and feature definitions versioned together so inference remains compatible with training.

## 7. Scanner hardening modules (PR #27)

- `scanner/rate_limit.py`: per-client-IP scan throttling (10 requests per 60 seconds).
- `scanner/validation.py`: validates URL input, HTTP/HTTPS scheme, hostname, and port syntax/range.
- `scanner/views.py`: applies rate limiting to the public scan API and logs unexpected scan failures while returning a generic error response.
- `scanner/tests.py`: contains validation, scan API, rate-limit, and error-logging tests. PR #27 notes that these tests still need to be executed locally.

The rate limiter uses Django's configured cache. The local-memory backend is not a shared counter across multiple application workers or instances.
