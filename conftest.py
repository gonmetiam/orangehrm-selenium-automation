import base64
import re
import warnings

import pytest
import pytest_html
from selenium import webdriver
from selenium.common.exceptions import WebDriverException


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--headless=new")
    options.add_argument("--window-size=1440,1000")
    browser = webdriver.Chrome(options=options)
    try:
        browser.set_page_load_timeout(45)
        yield browser
    finally:
        browser.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    report = (yield).get_result()
    browser = item.funcargs.get("driver")
    if not report.failed or browser is None or report.when == "teardown":
        return

    folder = item.config.rootpath / "reports" / "screenshots"
    name = re.sub(r"[^\w.-]", "_", item.nodeid)
    try:
        png = browser.get_screenshot_as_png()
        extras = getattr(report, "extras", [])
        extras.append(pytest_html.extras.png(base64.b64encode(png).decode("ascii")))
        report.extras = extras
        folder.mkdir(parents=True, exist_ok=True)
        (folder / f"{name}-{report.when}.png").write_bytes(png)
    except (OSError, WebDriverException) as exc:
        warnings.warn(f"Screenshot unavailable: {exc}", stacklevel=1)
