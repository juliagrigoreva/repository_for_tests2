# тут будем хранить внешние переменные

from selenium.webdriver.common.by import By


class MainPageLocators(): # переменная селектора логина
    LOGIN_LINK = (By.CSS_SELECTOR, "#login2")

class LoginPageLocators():
    USERNAME_FORM = (By.CSS_SELECTOR, "#loginusername")
    PASSWORD_FORM = (By.CSS_SELECTOR, "#loginpassword")

class ProductPageLocators():
    BASKET_ADD = (By.CSS_SELECTOR, '.btn-add-to-basket')
    PRODUCT_NAME = (By.CSS_SELECTOR, ".product_main h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product_main .price_color")
    MESSAGE_ADDED_NAME = (By.CSS_SELECTOR, "#messages .alert-success:nth-child(1) strong")
    MESSAGE_BASKET_TOTAL = (By.CSS_SELECTOR, "#messages .alert-info strong")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "#messages .alert-success .alertinner")

class BasePageLocators():
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")
    LOGIN_LINK_INVALID = (By.CSS_SELECTOR, "#login_link_inc")