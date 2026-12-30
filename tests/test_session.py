import pytest

from pages.login_page import LoginPage, ResetPasswordPage


@pytest.fixture
def login_page(driver):
    page = LoginPage(driver)
    page.open()
    return page


def test_tc_022_password_masking(login_page):
    assert login_page.password_input_type("MaskSample42") == "password"


def test_tc_023_open_forgot_password(login_page, driver):
    login_page.open_forgot_password()
    assert ResetPasswordPage(driver).heading() == "Reset Password"
    assert "/auth/requestPasswordResetCode" in driver.current_url


def test_tc_024_cancel_reset(login_page, driver):
    login_page.open_forgot_password()
    reset = ResetPasswordPage(driver)
    assert reset.heading() == "Reset Password"
    reset.cancel()
    assert login_page.is_displayed()


def test_tc_025_logged_out_dashboard_access(driver):
    # Start with a fresh browser and request the dashboard before visiting login.
    driver.get(LoginPage.URL + "web/index.php/dashboard/index")
    assert LoginPage(driver).is_displayed()
