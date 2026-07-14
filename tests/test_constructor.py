

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import MainPageLocators


class TestConstructorSections:

    def test_bun_section_navigation(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        driver.get(base_url)
        tab = wait.until(EC.element_to_be_clickable(MainPageLocators.BUN_TAB))
        tab.click()
        assert "active" in tab.get_attribute("class")  
    def test_sauce_section_navigation(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        driver.get(base_url)
        tab = wait.until(EC.element_to_be_clickable(MainPageLocators.SAUCE_TAB))
        tab.click()
        assert "active" in tab.get_attribute("class")  
    def test_filling_section_navigation(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        driver.get(base_url)
        tab = wait.until(EC.element_to_be_clickable(MainPageLocators.FILLING_TAB))
        tab.click()
        assert "active" in tab.get_attribute("class")  
