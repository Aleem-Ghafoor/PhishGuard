# PhishGuard — Peer Review Report

## 1. Review Overview

**Project:** PhishGuard
**Reviewer:** Aleem Ahmad (`Aleem-Ghafoor`)
**Review Type:** GitHub Pull Request Reviews
**Total Pull Requests Reviewed:** 5
**Total Review Submissions:** 8

This document records the peer-review activities performed by the reviewer on the PhishGuard project. It summarizes review decisions, technical feedback, identified concerns, and follow-up observations.

## 2. Review Activity Summary

| Pull Request    | Review Submissions | Review Outcomes                                        |
| --------------- | -----------------: | ------------------------------------------------------ |
| PR #7           |                  1 | Approved                                               |
| PR #11          |                  3 | Commented, Changes Requested, Commented                |
| PR #24          |                  2 | Changes Requested, Approved                            |
| PR #26          |                  1 | Changes Requested                                      |
| PR #33          |                  1 | Approved                                               |
| **Total** |        **8** | **3 Approved, 2 Changes Requested, 3 Commented** |

*Note: These totals represent review submissions, not the final approval status of all pull requests.*

## 3. Detailed Review Records

### PR #7 — Dataset Analysis

**Review Status:** Approved

Reviewed the dataset-analysis contribution submitted by another team member.

The review resulted in approval of the submitted changes.

[View Review](https://github.com/Aleem-Ghafoor/PhishGuard/pull/7#pullrequestreview-6005079385)

### PR #11 — ML Model and Feature Engineering

**Review Status:** Commented / Changes Requested

The review focused on the machine-learning implementation and model reliability.

Key concerns raised:

- Investigate the mismatch between the prediction threshold and documented threshold.
- Verify HTTPS-related feature importance and source-column validation.
- Provide evidence of model artifact provenance.
- Verify Git LFS configuration and model loading from a fresh clone.

Follow-up comments acknowledged investigation of these concerns. However, this report does not claim that every concern was fully resolved.

![1796964774725](image/peer-review/1796964774725.png)

[View Review 1](https://github.com/Aleem-Ghafoor/PhishGuard/pull/11#pullrequestreview-6028477619)

[View Review 2](https://github.com/Aleem-Ghafoor/PhishGuard/pull/11#pullrequestreview-6028754362)

[View Review 3](https://github.com/Aleem-Ghafoor/PhishGuard/pull/11#pullrequestreview-6029073412)

### PR #24 — Scanner Validation and Testing

**Review Status:** Changes Requested, followed by Approval

The review examined scanner input validation, error handling, prediction testing, and documentation.

Issues and suggestions included:

- Improve input validation.
- Handle malformed inputs safely.
- Improve prediction test failure handling.
- Document the predictor and its 21-feature structure.
- Verify application-level and integration testing.

A follow-up review approved the changes. The review also noted that successful GitHub Actions execution and complete Django integration/application test evidence were not yet demonstrated.

![1796964832237](image/peer-review/1796964832237.png)

[View Initial Review](https://github.com/Aleem-Ghafoor/PhishGuard/pull/24#pullrequestreview-6033180893)

[View Follow-up Review](https://github.com/Aleem-Ghafoor/PhishGuard/pull/24#pullrequestreview-6033265433)

### PR #26 — ML Documentation and Reproducibility

**Review Status:** Changes Requested

The review focused on improving the completeness and reproducibility of machine-learning documentation.

Requested improvements:

- Document all 21 extracted features.
- Move the final report into `docs/ml/final/`.
- Include the random seed.
- Document Random Forest hyperparameters.
- Include Python and library versions.
- Identify the dataset and provide its checksum.

These were review recommendations. Their final implementation should be verified before marking them resolved.

![1796964880417](image/peer-review/1796964880417.png)

[View Review](https://github.com/Aleem-Ghafoor/PhishGuard/pull/26#pullrequestreview-6066057304)

### PR #33 — Architecture and Feature Extractor Tests

**Review Status:** Approved

The review covered:

- Architecture refactoring.
- Feature extractor tests.
- Service prediction delegation testing.
- `.gitignore` updates.

The submitted changes received approval.

![1796964932416](image/peer-review/1796964932416.png)

[View Review](https://github.com/Aleem-Ghafoor/PhishGuard/pull/33#pullrequestreview-6212840337)

## 4. Review Approach

The reviews focused on the following software quality areas:

1. **Correctness:** Checking whether implemented functionality behaves as expected.
2. **Validation:** Ensuring invalid or malformed inputs are handled appropriately.
3. **Testing:** Reviewing unit tests and prediction-related test cases.
4. **Documentation:** Checking whether technical details are sufficiently documented.
5. **Reproducibility:** Reviewing model configuration, dataset information, and artifact handling.
6. **Maintainability:** Evaluating architecture, code organization, and project structure.

## 5. Review Activity Conclusion

A total of eight review submissions were made across five pull requests.

Three submissions resulted in approval, two requested changes, and three provided comments.

These reviews contributed to improving the project's code quality, testing practices, documentation, model reproducibility, and maintainability.

Some recommendations require separate implementation verification before they can be considered fully resolved.

## 7. Review Evidence

All review records are available through the following GitHub pull requests:

- [PR #7](https://github.com/Aleem-Ghafoor/PhishGuard/pull/7)
- [PR #11](https://github.com/Aleem-Ghafoor/PhishGuard/pull/11)
- [PR #24](https://github.com/Aleem-Ghafoor/PhishGuard/pull/24)
- [PR #26](https://github.com/Aleem-Ghafoor/PhishGuard/pull/26)
- [PR #33](https://github.com/Aleem-Ghafoor/PhishGuard/pull/33)

---

**Document Status:** Completed — Review activity documented.
