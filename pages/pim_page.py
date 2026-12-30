from typing import NamedTuple

from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage


class Employee(NamedTuple):
    employee_id: str
    first: str
    last: str


class PimPage(BasePage):
    MENU = (By.CSS_SELECTOR, "aside a[href*='/pim/']")
    ADD = (By.LINK_TEXT, "Add Employee")
    FIRST = (By.NAME, "firstName")
    LAST = (By.NAME, "lastName")
    ID = (By.XPATH, "//label[normalize-space()='Employee Id' or normalize-space()='Employee ID']/../..//input")
    SUBMIT = (By.CSS_SELECTOR, "form button[type='submit']")
    ROWS = (By.CSS_SELECTOR, ".oxd-table-body [role='row']")
    EMPTY = (By.XPATH, "//span[normalize-space()='No Records Found']")
    LOADING = (By.CSS_SELECTOR, ".oxd-form-loader, .oxd-loading-spinner")
    ERROR = (By.CSS_SELECTOR, ".oxd-toast--error, .oxd-input-field-error-message")

    def __init__(self, driver):
        super().__init__(driver)
        # The public demo can take over 20 seconds to populate PIM forms.
        self.wait = WebDriverWait(driver, 45)

    def list_heading(self):
        return self.visible((By.CSS_SELECTOR, ".oxd-table-filter-title")).text

    def open_add(self):
        self.click(self.ADD)
        self.visible(self.FIRST)
        self.visible(self.LAST)
        self.wait.until(EC.invisibility_of_element_located(self.LOADING))

    def form_heading(self):
        return self.visible((By.CSS_SELECTOR, ".orangehrm-card-container h6")).text

    def submit_names(self, first, last):
        self.fill(self.FIRST, first)
        self.fill(self.LAST, last)
        self.click(self.SUBMIT)

    def name_errors(self):
        self.visible((By.CLASS_NAME, "oxd-input-field-error-message"))
        errors = {}
        for locator in (self.FIRST, self.LAST):
            field = self.visible(locator)
            for error in field.find_elements(By.XPATH, "../following-sibling::span"):
                errors[locator[1]] = error.text
        return errors

    def create(self, employee):
        field = self.visible(self.ID)
        field.send_keys(Keys.CONTROL, "a", Keys.NULL, employee.employee_id)
        if field.get_attribute("value") != employee.employee_id:
            raise ValueError("Employee ID was not accepted")
        self.submit_names(employee.first, employee.last)
        self.wait.until(EC.any_of(
            EC.url_contains("/viewPersonalDetails/empNumber/"),
            EC.visibility_of_element_located(self.ERROR),
        ))
        if "/viewPersonalDetails/empNumber/" not in self.driver.current_url:
            return self.visible(self.ERROR).text
        return None

    def personal_details(self):
        self.visible((By.XPATH, "//h6[normalize-space()='Personal Details']"))
        self.wait.until(EC.invisibility_of_element_located(self.LOADING))
        return Employee(*(self.visible(loc).get_attribute("value")
                          for loc in (self.ID, self.FIRST, self.LAST)))

    def open_list(self):
        self.click(self.MENU)
        self.wait.until(EC.url_contains("/pim/viewEmployeeList"))
        self.visible(self.ID)

    def search(self, employee_id):
        previous = self.wait.until(EC.any_of(
            EC.visibility_of_element_located(self.ROWS),
            EC.visibility_of_element_located(self.EMPTY),
        ))
        self.fill(self.ID, employee_id)
        self.click(self.SUBMIT)
        self.wait.until(EC.staleness_of(previous))
        self.wait.until(EC.any_of(
            EC.visibility_of_element_located(self.ROWS),
            EC.visibility_of_element_located(self.EMPTY),
        ))
        return [self._identity(row) for row in self.driver.find_elements(*self.ROWS)]

    @staticmethod
    def _identity(row):
        cells = row.find_elements(By.CSS_SELECTOR, "[role='cell']")
        return Employee(*(cell.text.strip() for cell in cells[1:4]))

    def empty_message(self):
        return self.visible(self.EMPTY).text

    def delete_created(self, employee):
        if "/pim/viewEmployeeList" not in self.driver.current_url or (
            self.visible(self.ID).get_attribute("value") != employee.employee_id
        ):
            self.open_list()
            self.search(employee.employee_id)
        rows = self.driver.find_elements(*self.ROWS)
        if len(rows) != 1 or self._identity(rows[0]) != employee:
            raise RuntimeError(f"Cleanup refused for {employee}: no unique exact match")
        rows[0].find_element(By.CSS_SELECTOR, "button:has(.bi-trash)").click()
        self.click((By.XPATH, "//button[normalize-space()='Yes, Delete']"))
        self.wait.until(EC.staleness_of(rows[0]))
        self.empty_message()
