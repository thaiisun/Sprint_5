from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import HeaderLocators, AccountPageLocators, LoginPageLocators
from utils.actions import register_new_user, login_user


class TestAccountNavigation:

    def _register_and_login(self, driver, base_url, wait):
        login, password = register_new_user(driver, base_url)
        driver.get(f"{base_url}/login")
        login_user(driver, login, password)
        wait.until(EC.url_to_be(f"{base_url}/"))

    def test_navigate_to_personal_account(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        self._register_and_login(driver, base_url, wait)

        driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_LINK).click()
        wait.until(EC.url_to_be(f"{base_url}/account"))
        assert driver.find_element(*AccountPageLocators.PROFILE_TAB)

    def test_navigate_from_account_to_constructor_via_link(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        self._register_and_login(driver, base_url, wait)

        driver.get(f"{base_url}/account")
        wait.until(EC.element_to_be_clickable(HeaderLocators.CONSTRUCTOR_LINK)).click()
        wait.until(EC.url_to_be(f"{base_url}/"))
        assert driver.current_url == f"{base_url}/"

    def test_navigate_from_account_to_constructor_via_logo(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        self._register_and_login(driver, base_url, wait)

        driver.get(f"{base_url}/account")
        wait.until(EC.element_to_be_clickable(HeaderLocators.LOGO)).click()
        wait.until(EC.url_to_be(f"{base_url}/"))
        assert driver.current_url == f"{base_url}/"

    def test_logout(self, driver, base_url):
        wait = WebDriverWait(driver, 10)
        self._register_and_login(driver, base_url, wait)

        driver.get(f"{base_url}/account")
        wait.until(EC.element_to_be_clickable(AccountPageLocators.LOGOUT_BUTTON)).click()
        wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url

        
        driver.get(f"{base_url}/account")
        wait.until(EC.url_contains("/login"))
