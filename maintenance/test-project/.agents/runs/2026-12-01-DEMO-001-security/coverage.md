# Coverage: 2026-12-01-DEMO-001-security

**Tool:** coverage.py 7.6, `coverage run -m pytest tests/security` then `coverage report -m`
**Commit:** 4f1c2a7

## Coverage grid

| Area | Authorization | Input and escaping | Secrets |
| --- | --- | --- | --- |
| `src/tasklog/app.py` `add` | Not tested | Thin: `test_add_rejects_empty_title` | Tested: `test_no_secret_in_errors` |
| `src/tasklog/app.py` `close` | Not tested | Not tested | Tested: `test_no_secret_in_errors` |

## Regression inputs

None.
