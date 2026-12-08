# Design Principles and Patterns

**Project:** PhishGuard  
**Owner:** Member 2 — Design  
**Status:** Evidence-based assessment in progress

## 1. Assessment approach
Record only principles and patterns supported by the implementation. A framework feature or thin wrapper must not automatically be described as a design pattern. Each claim requires a concrete code reference and explanation.

## 2. Initial evidence register
| Principle / pattern | Evidence to inspect | Current assessment |
|---|---|---|
| Separation of concerns | `accounts/`, `scanner/`, `ml_engine/` module boundaries | Present at module level; inspect individual responsibilities |
| Reuse through service boundary | `scanner/services.py::scan_url` | Thin delegation to predictor identified; do not overstate as a complex service layer |
| Encapsulation of model data | `accounts/models.py`, `scanner/models.py` | Django models encapsulate persistent data and ORM behaviour |
| Input validation | `scanner/validation.py` | Dedicated validation module exists; map rules and tests |
| Defensive error handling | `scanner/views.py` | Unexpected scan exceptions are logged and generic server error returned; inspect other paths |

## 3. Pattern claims
No named GoF pattern is approved yet. Add a named pattern only when the code demonstrates its defining structure and the implementation reference is recorded.

## 4. Evidence required for each final claim
- Principle or pattern name.
- Relevant file and symbol.
- What the code does.
- Why it matches the principle or pattern.
- Benefits and trade-offs observed.
- Limitations or deviations.

## 5. Review checklist
- [ ] Inspect account and scanner responsibilities.
- [ ] Inspect view-to-service and service-to-predictor dependencies.
- [ ] Inspect model relationships and ORM usage.
- [ ] Identify duplicated logic before claiming reuse.
- [ ] Remove unsupported pattern names from the final report.
