from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class DashboardPage(BasePage):
    HEADING = (By.CSS_SELECTOR, "header h6")
    USER_MENU = (By.CLASS_NAME, "oxd-userdropdown-tab")
    LOGOUT = (By.CSS_SELECTOR, "a[href$='/auth/logout']")

    def heading(self):
        return self.visible(self.HEADING).text

    def logout(self):
        self.click(self.USER_MENU)
        self.click(self.LOGOUT)
