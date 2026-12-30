from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def visible(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator), str(locator))

    def click(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator), str(locator)).click()

    def fill(self, locator, value):
        field = self.visible(locator)
        field.clear()
        if value:
            field.send_keys(value)
