from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def test_orangehrm_browser():
    driver = webdriver.Chrome()

    try:
        driver.maximize_window()

        driver.get(
            "https://opensource-demo.orangehrmlive.com/"
        )

        username = WebDriverWait(driver, 20).until(
            EC.visibility_of_element_located(
                (By.NAME, "username")
            )
        )

        assert username.is_displayed()

    finally:
        driver.quit()
