# OrangeHRM — UI Test Automation

**Gon Metiam** · Python · Selenium WebDriver · Pytest · pytest-html

This portfolio tests the [OrangeHRM public demo](https://opensource-demo.orangehrmlive.com/) through Chrome. It covers sign-in, employee management, module navigation and logged-out access.

**Final regression — 25 passed in 7m 21s (100%).** The initial module runs produced 23 passes and two timeouts (92%). Both cases passed on targeted retest. Their root cause remains unconfirmed.

[Execution summary](docs/test-execution-summary.md) · [Case catalogue](docs/test-cases.md) · [CSV](docs/test-cases.csv) · [Evidence](evidence/README.md)

## Coverage

| Cases | Test module | Scope |
| --- | --- | --- |
| TC-001–006 | [Authentication](tests/test_login.py) | Valid and invalid credentials, required fields, logout |
| TC-007–014 | [PIM](tests/test_pim.py) | Employee form, validation, creation and search |
| TC-015–021 | [Navigation](tests/test_navigation.py) | Five modules, Dashboard return and menu filtering |
| TC-022–025 | [Session](tests/test_session.py) | Masking, reset page, cancellation and protected route |

The [test plan](docs/test-plan.md) defines the scope and data rules. The [framework architecture](docs/framework-architecture.md) explains the page objects, fixtures and reporting.

## Install on Windows

Use Command Prompt in the project root with Chrome, internet access and Python 3.14 installed. The recorded environment used Python 3.14.6. For a fresh checkout run

```cmd
py -3.14 -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
```

For an existing environment, activate it with `.venv\Scripts\activate`. Selenium Manager resolves ChromeDriver and may need network access on first use.

## Run the tests

Check collection without replacing any report, then run the full suite sequentially. Use a fresh output filename to retain older runs.

```cmd
python -m pytest --collect-only -q -o addopts=
python -m pytest -v -rs --tb=short --html=reports\latest-regression.html
start "" reports\latest-regression.html
```

**Shared demo data.** TC-012 and TC-013 each create a synthetic employee and attempt deletion after verifying a unique match. Inspect cleanup errors before rerunning. Use only the demo account. No reset request is sent.

Run individual groups or repeat the two navigation checks with separate reports.

```cmd
python -m pytest tests\test_login.py -v --html=reports\latest-login.html
python -m pytest tests\test_pim.py -v -rs --html=reports\latest-pim.html
python -m pytest tests\test_navigation.py tests\test_session.py -v --html=reports\latest-navigation-session.html
python -m pytest tests\test_navigation.py -k "TC-016 or tc_020" -v --html=reports\latest-retest.html
```

The environment smoke test is separate from the 25 official cases.

```cmd
python -m pytest test_browser.py -v --html=reports\latest-smoke.html
```

## Interpreting the results

The [findings](docs/findings-and-observations.md) distinguish browser observations from confirmed causes. The [retest report](docs/retest-report.md) records the follow-up. Results describe specific runs on a shared service using headless Chrome. Availability, page changes and other demo users can affect later runs.

Pytest writes self-contained HTML and failure screenshots under `reports/`. Keep raw reports local because they can contain paths, logs, screenshots and demo data. Only reviewed extracts and a selected screenshot appear in `evidence/`.
