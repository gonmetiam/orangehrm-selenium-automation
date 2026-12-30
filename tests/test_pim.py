from uuid import uuid4

import pytest

from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage
from pages.pim_page import Employee, PimPage
from tests.test_login import PASSWORD, USERNAME


@pytest.fixture
def pim(driver):
    login = LoginPage(driver)
    login.open()
    login.submit(USERNAME, PASSWORD)
    assert DashboardPage(driver).heading() == "Dashboard"
    page = PimPage(driver)
    page.open_list()
    return page


@pytest.fixture
def add_form(pim):
    pim.open_add()
    return pim


@pytest.fixture
def created_employee(add_form):
    token = uuid4().hex
    employee = Employee("QA" + token[:8], "Synthetic" + token[8:16], "Test" + token[16:24])
    print(f"Synthetic employee for this case: {employee}")
    error = add_form.create(employee)
    if error:
        if any(term in error.lower() for term in ("permission", "disabled", "unauthorized", "forbidden")):
            pytest.skip(f"BLOCKED: demo refused employee creation ({error})")
        pytest.fail(f"Creation failed for {employee}: {error}")
    try:
        yield employee
    finally:
        add_form.delete_created(employee)


def test_tc_007_navigate_to_pim(pim):
    assert pim.list_heading() == "Employee Information"


def test_tc_008_open_add_employee(add_form):
    assert add_form.form_heading() == "Add Employee"


@pytest.mark.parametrize(
    "first,last,expected",
    [
        pytest.param("", "Synthetic", {"firstName": "Required"}, id="TC-009"),
        pytest.param("Synthetic", "", {"lastName": "Required"}, id="TC-010"),
        pytest.param("", "", {"firstName": "Required", "lastName": "Required"}, id="TC-011"),
    ],
)
def test_required_names(add_form, first, last, expected):
    add_form.submit_names(first, last)
    assert add_form.name_errors() == expected


def test_tc_012_create_employee(pim, created_employee):
    assert pim.personal_details() == created_employee


def test_tc_013_search_created_employee(pim, created_employee):
    pim.open_list()
    assert pim.search(created_employee.employee_id) == [created_employee]


def test_tc_014_search_unknown_id(pim):
    assert pim.search("ZZ" + uuid4().hex[:8]) == []
    assert pim.empty_message() == "No Records Found"
