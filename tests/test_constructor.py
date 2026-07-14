from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import MainPageLocators


class TestConstructorSections:

    def test_bun_section_navigation(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        driver.get(base_url)


        sauce_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.SAUCE_TAB))
        sauce_tab.click()

        
        bun_tab = wait.until(EC.element_to_be_clickable(MainPageLocators.BUN_TAB))
        bun_tab.click()

        assert "tab_tab_type_current" in bun_tab.get_attribute("class")

    def test_sauce_section_navigation(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        driver.get(base_url)

        tab = wait.until(EC.element_to_be_clickable(MainPageLocators.SAUCE_TAB))
        tab.click()

        assert "tab_tab_type_current" in tab.get_attribute("class")

    def test_filling_section_navigation(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        driver.get(base_url)

        tab = wait.until(EC.element_to_be_clickable(MainPageLocators.FILLING_TAB))
        tab.click()

        assert "tab_tab_type_current" in tab.get_attribute("class")