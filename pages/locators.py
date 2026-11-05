# тут будем хранить внешние переменные

from selenium.webdriver.common.by import By


class MainPageLocators(): # переменная селектора логина
    LOGIN_LINK = (By.CSS_SELECTOR, "#login2")

class LoginPageLocators():
    USERNAME_FORM = (By.CSS_SELECTOR, "#loginusername")
    PASSWORD_FORM = (By.CSS_SELECTOR, "#loginpassword")
