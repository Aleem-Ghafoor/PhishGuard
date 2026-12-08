# Requirements Traceability Matrix

**Project:** PhishGuard  
**Owner:** Member 2 — Requirements and Design  
**Status:** Working draft

## 1. Purpose
Connect each approved SRS requirement to its implementation location and verification evidence. This matrix is intended to expose requirements that are undocumented, partially implemented, or not yet tested.

## 2. Traceability register

> Reconcile requirement IDs and exact wording with `docs/SRS.md`. Do not invent IDs. Mark a test as executed only when a test run or CI result is available.

| Requirement ID | Requirement summary | Implementation module / symbol | Verification reference | Status | Notes / gap |
|---|---|---|---|---|---|
| To reconcile with SRS | URL submission and scanning | `scanner/views.py::scan_api`, `scanner/services.py::scan_url` | `scanner/tests.py` — confirm test name and execution | To verify | Confirm complete request-to-model path |
| To reconcile with SRS | URL input validation | `scanner/validation.py` | `scanner/tests.py` — validation tests | To verify | Map each rule to a test |
| To reconcile with SRS | Scan history access | `scanner/views.py::scan_history_api`, `scanner/models.py::ScanHistory` | `scanner/tests.py` — confirm test name and execution | To verify | Login-protected; filters by current user |
| To reconcile with SRS | Registration and authentication | `accounts/models.py`, `accounts/views.py`, `accounts/form.py` | `accounts/tests.py` | To verify | Confirm exact requirements and test coverage |
| To reconcile with SRS | Scan request throttling | `scanner/rate_limit.py`, `scanner/views.py::scan_api` | `scanner/tests.py` — rate-limit test | To verify | Implementation indicates 10 requests/IP/60 seconds |

## 3. Status definitions
- **Implemented:** Supporting behaviour exists in current code.
- **Partially implemented:** Some required behaviour exists, but acceptance conditions remain unmet.
- **Not implemented:** No supporting implementation has been identified.
- **Verified:** Implementation has been exercised by an identified, recorded test.
- **Not verified:** Implementation or test code exists, but execution evidence is unconfirmed.

## 4. Reconciliation rules
1. SRS is the source of requirement IDs and approved wording.
2. Implementation references must use current repository paths and symbols.
3. Test references must identify an actual test case; execution status is separate.
4. Mock-based tests do not prove live end-to-end ML inference.
5. Record mismatches as gaps rather than silently changing requirements.

## 5. Review record
| Date | Reviewer | Change / decision |
|---|---|---|
| 2026-12-09 | Member 2 | Initial register prepared; full SRS and test-name reconciliation pending |
