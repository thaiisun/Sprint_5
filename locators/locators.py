from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGIN_ACCOUNT_BUTTON = (By.XPATH, "//button[contains(text(),'Войти в аккаунт')]")  
    BUN_TAB = (By.XPATH, "//span[text()='Булки']")  
    SAUCE_TAB = (By.XPATH, "//span[text()='Соусы']")  
    FILLING_TAB = (By.XPATH, "//span[text()='Начинки']")  


class HeaderLocators:
   
    CONSTRUCTOR_LINK = (By.XPATH, "//p[text()='Конструктор']/parent::a")  
    FEED_LINK = (By.XPATH, "//p[text()='Лента Заказов']/parent::a")  
    LOGO = (By.CSS_SELECTOR, ".AppHeader_header__logo__2D0X2 a")  
    PERSONAL_ACCOUNT_LINK = (By.CSS_SELECTOR, "a[href='/account']")  


class LoginPageLocators:
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")  
    REGISTER_LINK = (By.CSS_SELECTOR, "a[href='/register']")  
    FORGOT_PASSWORD_LINK = (By.CSS_SELECTOR, "a[href='/forgot-password']")  
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".input__error") 


class RegisterPageLocators:
    NAME_INPUT = (By.XPATH, "//label[text()='Имя']/following-sibling::input")  
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")  
    PASSWORD_INPUT = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")  
    REGISTER_BUTTON = (By.XPATH, "//button[text()='Зарегистрироваться']")  
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")  


class ForgotPasswordLocators:
   
    EMAIL_INPUT = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    LOGIN_LINK = (By.CSS_SELECTOR, "a[href='/login']")  

class AccountPageLocators:
    PROFILE_TAB = (By.CSS_SELECTOR, "a[href='/account/profile']")  
    ORDER_HISTORY_TAB = (By.CSS_SELECTOR, "a[href='/account/order-history']")  
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")  
    NAME_FIELD = (By.CSS_SELECTOR, "input[name='Name']")  