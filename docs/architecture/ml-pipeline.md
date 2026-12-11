# PhishGuard — Machine Learning Pipeline

**Version:** 1.1  
**Status:** Updated to reflect the V3 runtime implementation  
**Reference:** SRS v1.1

## 1. Purpose and scope

PhishGuard classifies submitted URL strings as **Legitimate** or **Phishing** using URL-derived features and a trained Random Forest model. This document distinguishes the model-development workflow from the prediction workflow used by the Django application.

The current scanner analyzes the submitted URL string. It does not automatically visit, fetch, or execute the submitted website.

## 2. Runtime prediction pipeline

```mermaid
flowchart TD
    A[Submitted URL] --> B[Scanner API]
    B --> C[HTTP method and rate-limit checks]
    C --> D[URL validation]
    D --> E[scanner.services.scan_url]
    E --> F[ml_engine.predictor.predict_url]
    F --> G[Extract 21 URL features]
    G --> H[Arrange features in expected schema order]
    H --> I[Load/use V3 Random Forest artifact]
    I --> J[Calculate phishing probability]
    J --> K[Compare probability with saved threshold]
    K --> L[Return label and probability]
    L --> M{Authenticated user?}
    M -->|Yes| N[Save successful result in ScanHistory]
    M -->|No| O[Do not persist guest scan]
    N --> P[Return API response]
    O --> P
```

## 3. Runtime components

| Component | Responsibility | Implementation reference |
|---|---|---|
| Scanner view | Handles the HTTP request, method restriction, rate limiting, validation, response and conditional persistence | `scanner/views.py` |
| URL validator | Rejects malformed or unsupported URL input before inference | `scanner/validation.py` |
| Scanner service | Delegates the URL to the prediction module | `scanner/services.py::scan_url` |
| Feature extractor | Extracts the 21 URL-based features expected by the current model | `ml_engine/feature_extractor.py` |
| Predictor | Loads/uses the model artifact, checks feature compatibility and returns the prediction result | `ml_engine/predictor.py` |
| Model artifact | Trained Random Forest model used for inference | `ml_engine/model/random_forest_v3_group.pkl` |
| Scan history | Stores successful scan results for authenticated users | `scanner/models.py::ScanHistory` |

The scanner service is a thin delegation boundary. Request validation and scan-history persistence are handled by the scanner view, not by a separate complex service layer.

## 4. Model and feature contract

The current V3 inference contract uses:

- **Model family:** Random Forest classifier.
- **Feature count:** 21 URL-derived features.
- **Model artifact:** `ml_engine/model/random_forest_v3_group.pkl`.
- **Decision rule:** The phishing probability is compared with the threshold stored with the model artifact. The current V3 training configuration uses a threshold of `0.5`; runtime code should continue to read the saved metadata rather than silently hard-code a different value.
- **Output:** Classification label and phishing probability.

The feature names, ordering, and model metadata must remain compatible. Changing feature extraction without retraining or validating the artifact can produce invalid predictions.

## 5. Model-development workflow

```mermaid
flowchart TD
    A[Approved labeled URL data] --> B[Inspect data and labels]
    B --> C[Clean and deduplicate]
    C --> D[Validate classes and labels]
    D --> E[Extract URL features]
    E --> F[Create leakage-aware data split]
    F --> G[Train candidate classifiers]
    G --> H[Evaluate on held-out data]
    H --> I{Acceptance criteria met?}
    I -->|No| J[Review data, features or model]
    J --> G
    I -->|Yes| K[Save model and metadata]
    K --> L[Validate runtime compatibility]
    L --> M[Integrate with Django predictor]
```

Training and evaluation scripts are development-time tools. They are not executed for every incoming scan request.

## 6. Evaluation and quality controls

Model evaluation should consider more than accuracy. Record class balance, confusion matrix, precision, recall, F1-score and ROC-AUC where applicable. False negatives deserve particular attention because a phishing URL classified as legitimate may expose a user to risk.

The V3 work uses a group-aware data split to reduce leakage between related URL groups. Evaluation figures should be copied only from the corresponding V3 report and must not be mixed with results from earlier model versions.

## 7. Scanner controls are separate from model behaviour

The scanner API applies a per-client-IP limit of 10 requests per 60-second window. URL validation and rate limiting are request controls around the model; they are not model features and do not change the model's 21-feature schema.

The configured Django cache backend is Redis (`django_redis.cache.RedisCache`). Rate-limit counters are shared through Redis when application workers use the same Redis instance and cache configuration.

## 8. Limitations and verification

- The application classifies URL strings; it does not crawl or execute submitted websites.
- Guest scan results are not stored. Successful authenticated scans are stored in `ScanHistory`.
- A test that mocks the prediction service does not prove that the real model artifact loads successfully.
- End-to-end inference must be verified in the target environment before claiming deployment readiness.
- Training-data reproducibility depends on the availability of the required source and processed datasets.

## 9. Related files

- `ml_engine/feature_extractor.py`
- `ml_engine/predictor.py`
- `ml_engine/model/random_forest_v3_group.pkl`
- `scanner/views.py`
- `scanner/services.py`
- `scanner/validation.py`
- `scanner/models.py`
- `docs/requirements/SRS.md`
