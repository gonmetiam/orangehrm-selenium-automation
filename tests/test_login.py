import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage

# Published public demo values only.
USERNAME = "Admin"
PASSWORD = "admin123"


@pytest.fixture
def login(driver):
    page = LoginPage(driver)
    page.open()
    return page


def test_valid_login(login, driver):
    login.submit(USERNAME, PASSWORD)
    assert DashboardPage(driver).heading() == "Dashboard"


def test_invalid_credentials(login):
    login.submit(USERNAME, PASSWORD + "-invalid")
    assert login.error_message() == "Invalid credentials"


@pytest.mark.parametrize(
    "username,password,expected",
    [
        pytest.param("", PASSWORD, {"username": "Required"}, id="missing-username"),
        pytest.param(USERNAME, "", {"password": "Required"}, id="missing-password"),
        pytest.param("", "", {"username": "Required", "password": "Required"}, id="both-empty"),
    ],
)
def test_required_fields(login, username, password, expected):
    login.submit(username, password)
    assert login.validation_errors() == expected


def test_logout(login, driver):
    login.submit(USERNAME, PASSWORD)
    dashboard = DashboardPage(driver)
    assert dashboard.heading() == "Dashboard"
    dashboard.logout()
    assert login.is_displayed()
