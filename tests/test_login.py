from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import MainPageLocators, HeaderLocators, LoginPageLocators, \
    RegisterPageLocators, ForgotPasswordLocators
from utils.actions import register_new_user, login_user


class TestLogin:
    
    def _assert_logged_in(self, driver, wait, base_url):
        wait.until(EC.url_to_be(f"{base_url}/"))
        assert driver.find_element(*HeaderLocators.PERSONAL_ACCOUNT_LINK)

    def test_login_via_main_page_button(self, driver, base_url):
        login, password = register_new_user(driver, base_url)
        wait = WebDriverWait(driver, 10)

        driver.get(base_url)
        wait.until(EC.element_to_be_clickable(MainPageLocators.LOGIN_ACCOUNT_BUTTON)).click()
        wait.until(EC.url_contains("/login"))

        login_user(driver, login, password)
        self._assert_logged_in(driver, wait, base_url)

    def test_login_via_personal_account_link(self, driver, base_url):
        login, password = register_new_user(driver, base_url)
        wait = WebDriverWait(driver, 10)

        driver.get(base_url)

        wait.until(EC.element_to_be_clickable(HeaderLocators.PERSONAL_ACCOUNT_LINK)).click()
        wait.until(EC.url_contains("/login"))

        login_user(driver, login, password)
        self._assert_logged_in(driver, wait, base_url)

    def test_login_via_register_form_link(self, driver, base_url):
        login, password = register_new_user(driver, base_url)
        wait = WebDriverWait(driver, 10)

        driver.get(f"{base_url}/register")
        wait.until(EC.element_to_be_clickable(RegisterPageLocators.LOGIN_LINK)).click()
        wait.until(EC.url_contains("/login"))

        login_user(driver, login, password)
        self._assert_logged_in(driver, wait, base_url)

    def test_login_via_forgot_password_form_link(self, driver, base_url):
        login, password = register_new_user(driver, base_url)
        wait = WebDriverWait(driver, 10)

        driver.get(f"{base_url}/forgot-password")
        wait.until(EC.element_to_be_clickable(ForgotPasswordLocators.LOGIN_LINK)).click()
        wait.until(EC.url_contains("/login"))

        login_user(driver, login, password)
        self._assert_logged_in(driver, wait, base_url)
