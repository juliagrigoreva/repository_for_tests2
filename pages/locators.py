# тут будем хранить внешние переменные

from selenium.webdriver.common.by import By


class BasePageLocators():
    LOGIN_LINK = (By.CSS_SELECTOR, "#login_link")
    LOGIN_LINK_INVALID = (By.CSS_SELECTOR, "#login_link_inc")
    BASKET_LINK = (By.CSS_SELECTOR, ".basket-mini a.btn")
    VIEW_BASKET = (By.CSS_SELECTOR, ".basket-mini a.btn")
    USER_ICON = (By.CSS_SELECTOR, ".icon-user")

class LoginPageLocators():
    LOGIN_FORM = (By.CSS_SELECTOR, "#login_form")        # Вся форма авторизации
    REGISTER_FORM = (By.CSS_SELECTOR, "#register_form")  # Вся форма регистрации
    EMAIL_FIELD = (By.CSS_SELECTOR, "input[name='registration-email']")
    PASSWORD1_FIELD = (By.CSS_SELECTOR, "input[name='registration-password1']")
    PASSWORD2_FIELD = (By.CSS_SELECTOR, "input[name='registration-password2']")
    BTN_FOR_REGISTER = (By.CSS_SELECTOR, "[name='registration_submit']")

class ProductPageLocators():
    BASKET_ADD = (By.CSS_SELECTOR, '.btn-add-to-basket')
    PRODUCT_NAME = (By.CSS_SELECTOR, ".product_main h1")
    PRODUCT_PRICE = (By.CSS_SELECTOR, ".product_main .price_color")
    MESSAGE_ADDED_NAME = (By.CSS_SELECTOR, "#messages .alert-success:nth-child(1) strong")
    MESSAGE_BASKET_TOTAL = (By.CSS_SELECTOR, "#messages .alert-info strong")
    SUCCESS_MESSAGE = (By.CSS_SELECTOR, "#messages .alert-success .alertinner")

class BasketPageLocators():
    BASKET_ITEMS = (By.CSS_SELECTOR, ".basket-items") # блок с товарами (его не должно быть)
    EMPTY_BASKET_TEXT = (By.CSS_SELECTOR, "#content_inner > p") # текст "Ваша корзина пуста"