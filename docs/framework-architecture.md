# Framework architecture

The suite uses the Page Object Model. Tests describe the workflow and assert outcomes. Page objects hold Selenium locators, actions and waits. Pytest fixtures control browser lifetime and test data.

## Request flow

1. [pytest.ini](../pytest.ini) restricts default discovery to `tests/` and enables self-contained pytest-html output. The standalone [smoke test](../test_browser.py) manages its own Chrome session.
2. The function-scoped [driver fixture](../conftest.py) launches headless Chrome at 1440 × 1000 with a 45-second page load timeout. Each official case receives a new driver. The fixture calls quit in a finally block.
3. Test fixtures open the login page or sign in when required. The public demo credentials are defined in [test_login.py](../tests/test_login.py) and reused by PIM and navigation. TC-025 requests the protected URL directly from a fresh browser.
4. Page objects perform the UI actions. Tests compare visible messages, URLs, headings and field values with expected results.
5. The reporting hook attaches a base64 PNG and writes a local screenshot for setup or call failures when a browser is available. Teardown errors and failures before driver creation may have no screenshot.

## Page objects

| Component | Responsibility |
| --- | --- |
| [BasePage](../pages/base_page.py) | Shared visibility, clickability and input helpers with 20-second explicit waits |
| [LoginPage and ResetPasswordPage](../pages/login_page.py) | Login, validation, input type, reset heading and cancellation |
| [DashboardPage](../pages/dashboard_page.py) | Signed-in heading and logout menu |
| [NavigationPage](../pages/navigation_page.py) | Sidebar links, heading and path verification, menu filtering |
| [PimPage and Employee](../pages/pim_page.py) | Employee identity, form actions, result refresh and guarded deletion with 45-second PIM waits |

## Data lifecycle

The [PIM fixtures](../tests/test_pim.py) derive an employee ID and two synthetic names from a new UUID per creation. After the creation redirect, the fixture yields the identity to the test. Teardown searches by ID or reuses the filtered results. It requires exactly one row matching all three values before deletion and then waits for the empty result. Missing or ambiguous matches raise an error. A failure before the fixture reaches its cleanup block requires manual review.

## Artifact boundaries

Raw HTML, screenshots, Selenium metadata and local data stay outside Git. The [evidence directory](../evidence/README.md) contains a reviewed extract and an original screenshot. The pinned direct dependencies are listed in [requirements.txt](../requirements.txt).
