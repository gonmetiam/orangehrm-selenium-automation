from urllib.parse import urlsplit

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class NavigationPage(BasePage):
    SEARCH = (By.CSS_SELECTOR, "aside input[placeholder='Search']")
    LINKS = (By.CSS_SELECTOR, "aside nav ul li a")
    HEADING = (By.CSS_SELECTOR, "header h6")

    def navigate(self, module):
        link = (By.XPATH, f"//aside//a[normalize-space(.)='{module}']")
        self.click(link)
        self.wait.until(EC.url_contains(f"/{module.lower()}/"))
        self.wait.until(EC.text_to_be_present_in_element(self.HEADING, module))
        return self.visible(self.HEADING).text

    def module_path(self):
        return urlsplit(self.driver.current_url).path

    def menu_items(self):
        return [link.text for link in self.driver.find_elements(*self.LINKS)
                if link.is_displayed()]

    def search(self, query):
        self.fill(self.SEARCH, query)
        self.wait.until(lambda _: len(self.menu_items()) == 1)
        return self.menu_items()
