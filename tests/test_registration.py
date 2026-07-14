from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import RegisterPageLocators, LoginPageLocators
from utils.generators import generate_login, generate_password, generate_invalid_password, generate_name


class TestRegistration:

    def test_successful_registration(self, driver, base_url):
        login = generate_login()
        password = generate_password()
        name = generate_name()

        driver.get(f"{base_url}/register")
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys(name)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(login)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        
        wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url

    def test_registration_invalid_password(self, driver, base_url):
        login = generate_login()
        short_password = generate_invalid_password()
        name = generate_name()

        driver.get(f"{base_url}/register")
        wait = WebDriverWait(driver, 10)

        wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys(name)
        driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(login)
        driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(short_password)
        driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()

        error = wait.until(EC.visibility_of_element_located(LoginPageLocators.ERROR_MESSAGE))
        assert "Некорректный пароль" in error.text
        assert "/register" in driver.current_url
