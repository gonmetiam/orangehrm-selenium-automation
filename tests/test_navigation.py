import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.navigation_page import NavigationPage
from tests.test_login import PASSWORD, USERNAME


@pytest.fixture
def navigation(driver):
    login = LoginPage(driver)
    login.open()
    login.submit(USERNAME, PASSWORD)
    assert DashboardPage(driver).heading() == "Dashboard"
    return NavigationPage(driver)


@pytest.mark.parametrize(
    "module",
    [
        pytest.param("Admin", id="TC-015-Admin"),
        pytest.param("Leave", id="TC-016-Leave"),
        pytest.param("Time", id="TC-017-Time"),
        pytest.param("Recruitment", id="TC-018-Recruitment"),
        pytest.param("Directory", id="TC-019-Directory"),
    ],
)
def test_open_module(navigation, module):
    assert navigation.navigate(module) == module
    assert navigation.module_path().startswith(f"/web/index.php/{module.lower()}/")


def test_tc_020_return_to_dashboard(navigation):
    assert navigation.navigate("Directory") == "Directory"
    assert navigation.navigate("Dashboard") == "Dashboard"
    assert navigation.module_path() == "/web/index.php/dashboard/index"


def test_tc_021_sidebar_search(navigation):
    assert {"Admin", "Directory"}.issubset(navigation.menu_items())
    assert navigation.search("Direc") == ["Directory"]
