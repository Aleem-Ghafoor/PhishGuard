# PhishGuard Scanner Selenium Tests

This suite automates the scanner cases TC-06, TC-08 and TC-09 using Selenium WebDriver with JavaScript.

## Prerequisites

- PhishGuard Django application running locally.
- Node.js and npm installed.
- Google Chrome or Chromium installed.
- A test account, or permission to create a test account in the local database.

Selenium Manager (included with Selenium 4) attempts to locate or obtain the compatible browser driver automatically.

## Install

From this directory:

```bash
npm install
```

## Run

Start Django in a separate terminal, then run:

```bash
TEST_PASSWORD='Use-A-Strong-Test-Password' npm test
```

By default, the suite uses `http://127.0.0.1:8000`, creates a unique test email, registers it, logs in, and then runs the scanner tests.

To use an existing test account:

```bash
BASE_URL='http://127.0.0.1:8000' \
TEST_EMAIL='your-test-account@example.com' \
TEST_PASSWORD='your-test-password' \
npm test
```

Optional environment variables:

- `BASE_URL`: local application base URL.
- `TEST_EMAIL`: existing test account email. If omitted, a unique email is generated for registration.
- `TEST_PASSWORD`: required test password.
- `TEST_FIRST_NAME`, `TEST_LAST_NAME`: registration name values.
- `HEADLESS=false`: show the Chrome browser window.

## Automated cases

| ID | Scenario | Automated verification |
|---|---|---|
| TC-06 | Valid HTTPS URL | Scan result title and numeric probability appear |
| TC-08 | Unsupported FTP scheme | Scanner displays the unsupported-scheme validation message |
| TC-09 | URL containing whitespace | Browser or application rejects the malformed URL |

## Evidence

- Screenshots are written to `screenshots/`.
- Execution logs are written to `logs/selenium.log`.

## Important notes

- Use only a local or explicitly authorized PhishGuard deployment.
- Use dummy test credentials only. Do not commit passwords, cookies or tokens.
- The scanner view in the inspected branch does not currently have Django's `login_required` decorator. This suite still performs registration and login as the requested test journey, but the team should confirm the intended access-control requirement with the application owner.
- The test suite has been authored against the selectors in the current branch. Run it locally and record the actual Node.js, Chrome and driver versions in the assignment report.
