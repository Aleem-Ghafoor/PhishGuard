# Use Case Specifications

**Project:** PhishGuard  
**Owner:** Member 2 — Requirements and Design  
**Status:** Working draft

## 1. Scope
Expand the actors and use cases represented in `docs/use-case-diagram.md`. Verify each specification against current routes, permissions, forms, and views before approval.

## 2. Actors
| Actor | Description | Verification required |
|---|---|---|
| Guest | Unauthenticated visitor using public functionality subject to application rules | Confirm current page and API behaviour |
| Registered user | Authenticated account holder | Confirm registration, login, profile, scan, and history permissions |
| Administrator | Privileged user responsible for administrative operations | Confirm actual capabilities before documenting them |

## 3. Use case register
| ID | Use case | Primary actor | Status |
|---|---|---|---|
| UC-01 | Register account | Guest | Verify against account routes and form |
| UC-02 | Log in | Guest | Verify against account routes and view |
| UC-03 | Scan URL | Guest / Registered user | Implementation identified; specification to verify |
| UC-04 | View scan result | Guest / Registered user | Verify response contract |
| UC-05 | View personal scan history | Registered user | Login-protected endpoint/view identified |
| UC-06 | Log out | Registered user | Verify against account routes |
| UC-07 | Manage users | Administrator | Confirm actual implemented capability |

## 4. Specification template
### UC-XX — [Use case name]
- **Primary actor:**
- **Supporting actors:**
- **Goal:**
- **Trigger:**
- **Preconditions:**
- **Postconditions:**
- **Main success scenario:**
  1.
  2.
  3.
- **Alternate flows:**
- **Exception flows:**
- **Business rules:**
- **Related requirements:**
- **Implementation references:**
- **Verification / test references:**

## 5. Known implementation constraints
- Scan API accepts POST requests and applies scan rate limiting.
- URL validation occurs before prediction.
- Scan history is persisted for authenticated users; anonymous scans are not currently saved by the inspected scan view.
- Scan-history API requires login and filters records for the current user.

## 6. Open verification items
- Confirm exact URL patterns and names for account use cases.
- Confirm whether administrator user management is implemented in this application or only through Django Admin.
- Confirm scan response fields and error responses.
- Map each retained use case to SRS requirement IDs and tests.
