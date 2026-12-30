from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    URL = "https://opensource-demo.orangehrmlive.com/"
    USERNAME = (By.NAME, "username")
    PASSWORD = (By.NAME, "password")
    FORGOT = (By.CSS_SELECTOR, ".orangehrm-login-forgot-header")
    SUBMIT = (By.CSS_SELECTOR, "button[type='submit']")
    ALERT = (By.CSS_SELECTOR, "[role='alert'] p")
    ERRORS = (By.CSS_SELECTOR, "form .oxd-input-group")

    def open(self):
        self.driver.get(self.URL)
        self.visible(self.USERNAME)

    def submit(self, username, password):
        self.fill(self.USERNAME, username)
        self.fill(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def error_message(self):
        return self.visible(self.ALERT).text

    def password_input_type(self, sample):
        self.fill(self.PASSWORD, sample)
        field = self.visible(self.PASSWORD)
        self.wait.until(lambda _: field.get_property("value") == sample)
        return field.get_property("type")

    def open_forgot_password(self):
        self.click(self.FORGOT)

    def validation_errors(self):
        self.visible((By.CSS_SELECTOR, "form .oxd-input-field-error-message"))
        errors = {}
        for group in self.driver.find_elements(*self.ERRORS):
            for message in group.find_elements(By.CLASS_NAME, "oxd-input-field-error-message"):
                name = group.find_element(By.TAG_NAME, "input").get_attribute("name")
                errors[name] = message.text
        return errors

    def is_displayed(self):
        self.visible(self.USERNAME)
        self.visible(self.PASSWORD)
        return "/auth/login" in self.driver.current_url


class ResetPasswordPage(BasePage):
    TITLE = (By.CSS_SELECTOR, ".orangehrm-forgot-password-title")
    CANCEL = (By.CSS_SELECTOR, "button[type='button'].orangehrm-forgot-password-button--cancel")

    def heading(self):
        self.visible(self.CANCEL)
        return self.visible(self.TITLE).text

    def cancel(self):
        self.click(self.CANCEL)
