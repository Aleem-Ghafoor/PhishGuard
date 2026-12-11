
# PhishGuard

## Personal Work Log

**Contributor:** Aleem Ahmad
**GitHub:** [Aleem-Ghafoor](https://github.com/Aleem-Ghafoor)
**Project:** PhishGuard — AI-Based Phishing URL Detection
**Work Period:** 16 November – 11 December 2026
**Total Estimated Effort:** Approximately 68 hours *(retrospective estimate; not timer-recorded)*

---

### About My Contribution

Throughout the PhishGuard project, I contributed to research and planning, Django backend development, scanner and machine-learning integration, software testing, and Software Engineering documentation. My work covered several stages of the Software Development Life Cycle (SDLC), from initial design through implementation, verification, and documentation.

> **Time-estimate note:** The hours below are approximate retrospective estimates provided for this work log. They are not extracted from time-tracking records and should not be presented as exact logged hours.

### My Work Journey

**01 — Research & Planning***16–17 November 2026 · Estimated effort: 5 hours*

- Contributed to initial system-design documentation.
- Worked on dataset-selection research.
- Helped establish the project's initial technical direction.

**Evidence:** [PRs #1–6](https://github.com/Aleem-Ghafoor/PhishGuard/pulls?q=is%3Apr+%231)

**02 — Django Development***17–23 November 2026 · Estimated effort: 18 hours*

- Configured the Django project.
- Developed the responsive homepage and base layout.
- Worked on authentication and account functionality.
- Implemented the user-profile interface and account settings.
- Contributed to the Django backend foundation.

**Evidence:** [PRs #12–13](https://github.com/Aleem-Ghafoor/PhishGuard/pulls?q=is%3Apr+%2312)

**03 — Scanner & ML Integration***24–27 November 2026 · Estimated effort: 12 hours*

- Integrated the existing machine-learning prediction service with the URL scanner.
- Implemented URL validation.
- Connected scan results with scan-history storage.
- Integrated scan history with dashboard statistics.
- Improved scanner security through request rate limiting and error handling.

**Evidence:** [PR #25 — Scanner and ML integration](https://github.com/Aleem-Ghafoor/PhishGuard/pull/25) · [PR #27 — Scanner hardening](https://github.com/Aleem-Ghafoor/PhishGuard/pull/27)

**04 — Software Testing***29 November – 1 December 2026 · Estimated effort: 10 hours*

- Prepared scanner test cases TC-06 to TC-10.
- Applied Decision Table Testing and Error Guessing.
- Documented manual test results and screenshots.
- Implemented Selenium automation for TC-06, TC-08 and TC-09.
- Submitted test-execution evidence.

**Evidence:** [PR #29](https://github.com/Aleem-Ghafoor/PhishGuard/pull/29) · [PR #30](https://github.com/Aleem-Ghafoor/PhishGuard/pull/30)

**05 — Software Engineering Documentation***8–9 December 2026 · Estimated effort: 18 hours*

- Prepared and organized the Software Requirements Specification (SRS).
- Created use-case specifications and requirements-traceability documentation.
- Worked on domain, class, sequence and activity diagrams.
- Documented system architecture and Django app responsibilities.
- Prepared ML-pipeline and backend-implementation documentation.
- Added design-principles, peer-review and personal-work-log documents.
- Organized the related documentation and diagram assets.

**Evidence:** [PR #34 — Software Engineering documentation](https://github.com/Aleem-Ghafoor/PhishGuard/pull/34)

**06 — Documentation Review & Consistency Updates***10–11 December 2026 · Estimated effort: 5 hours*

- Reviewed and refined the existing project documentation for consistency with the implementation.
- Corrected documentation references and links where needed.
- Updated scanner-hardening documentation to describe Redis as the cache/rate-limit backend while retaining SQLite as the application database.
- Clarified deployment-related limitations and the reverse-proxy trusted-header warning.
- Refined sequence-diagram and requirements-traceability documentation, including the evidence wording for NFR-10.
- Rechecked the documentation changes associated with the open documentation pull request.

**Evidence:** [PR #34 — current documentation pull request](https://github.com/Aleem-Ghafoor/PhishGuard/pull/34)

---

### GitHub Contributions

| Pull Request                                                                | Contribution                                                 |
| --------------------------------------------------------------------------- | ------------------------------------------------------------ |
| [#1–6](https://github.com/Aleem-Ghafoor/PhishGuard/pulls?q=is%3Apr+%231)    | Initial design, research and Django foundation               |
| [#12–13](https://github.com/Aleem-Ghafoor/PhishGuard/pulls?q=is%3Apr+%2312) | Profile and backend development                              |
| [#25](https://github.com/Aleem-Ghafoor/PhishGuard/pull/25)                   | Scanner and ML integration                                   |
| [#27](https://github.com/Aleem-Ghafoor/PhishGuard/pull/27)                   | Scanner hardening                                            |
| [#29–30](https://github.com/Aleem-Ghafoor/PhishGuard/pulls?q=is%3Apr+%2329) | Testing and Selenium automation                              |
| [#34](https://github.com/Aleem-Ghafoor/PhishGuard/pull/34)                   | Software Engineering documentation and follow-up refinements |

**Pull request status checked on 11 December 2026:** PRs #1–6, #12–13, #25, #27 and #29–30 are recorded as merged in the original work log. PR #34 is **still open and not merged** at the time of this update; it is awaiting review. Its status should be checked again before final project submission.

---

### Skills & Technologies Used

- **Backend:** Python, Django
- **Frontend:** HTML, CSS, JavaScript
- **Machine Learning:** Integration of the existing Random Forest prediction service
- **Testing:** Selenium WebDriver, Django testing, manual test-case execution
- **Version Control:** Git and GitHub, branches and pull requests
- **Documentation:** SRS, use-case specifications, requirements traceability, UML diagrams, architecture and implementation documentation

---

### Challenges & How I Addressed Them

- **Connecting the scanner to the ML service:** Worked on integrating the existing prediction service with URL scanning and connecting scan outcomes to history and dashboard data.
- **Scanner reliability and request handling:** Added URL validation and worked on rate limiting and error handling; the related implementation is documented in the scanner and hardening pull requests.
- **Keeping tests and evidence organized:** Prepared manual test cases and used Selenium automation for selected scanner scenarios, recording the corresponding execution evidence.
- **Keeping documentation aligned with implementation:** Reviewed links, terminology and technical descriptions. In particular, clarified the distinction between the SQLite application database and Redis cache/rate-limiting backend, and retained deployment caveats rather than claiming production verification.

### Final Reflection

My contribution to PhishGuard covered multiple stages of the SDLC. I gained practical experience in Django backend development, integrating an existing machine-learning model, improving scanner request handling, preparing and executing automated tests, collaborating through GitHub pull requests, and producing formal Software Engineering documentation.

One important lesson was that implementation and documentation must remain consistent. A design or requirement should be traceable to the relevant implementation and test evidence, while limitations must be stated honestly. The project helped me understand how individual components, testing activities, team reviews and documentation come together to support a maintainable software application.
