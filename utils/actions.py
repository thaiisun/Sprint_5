from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.locators import LoginPageLocators, RegisterPageLocators
from utils.generators import generate_login, generate_password, generate_name


def register_new_user(driver, base_url, timeout=10):
    
    wait = WebDriverWait(driver, timeout)
    login = generate_login()
    password = generate_password()
    name = generate_name()

    driver.get(f"{base_url}/register")
    wait.until(EC.visibility_of_element_located(RegisterPageLocators.NAME_INPUT)).send_keys(name)
    driver.find_element(*RegisterPageLocators.EMAIL_INPUT).send_keys(login)
    driver.find_element(*RegisterPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*RegisterPageLocators.REGISTER_BUTTON).click()
    wait.until(EC.url_contains("/login"))

    return login, password


def login_user(driver, login, password, timeout=10):

    wait = WebDriverWait(driver, timeout)
    wait.until(EC.visibility_of_element_located(LoginPageLocators.EMAIL_INPUT)).send_keys(login)
    driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(password)
    driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()
