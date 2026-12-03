from .base_page import BasePage
from .locators import LoginPageLocators, BasePageLocators


class LoginPage(BasePage):
    def should_be_login_page(self):
        self.should_be_login_url()
        self.should_be_login_form()
        self.should_be_register_form()

    def should_be_login_url(self):
        # Проверяем, что в адресной строке есть подстрока "login"
        assert "login" in self.browser.current_url, "Login URL is not correct"

    def should_be_login_form(self):
        # Проверяем, что есть форма логина
        assert self.is_element_present(*LoginPageLocators.LOGIN_FORM), "Login form is not presented"

    def should_be_register_form(self):
        # Проверяем, что есть форма регистрации на странице
        assert self.is_element_present(*LoginPageLocators.REGISTER_FORM), "Register form is not presented"

    def register_new_user(self, email, password):
        new_email = self.browser.find_element(*LoginPageLocators.EMAIL_FIELD)
        new_email.send_keys(email)
        new_password1 = self.browser.find_element(*LoginPageLocators.PASSWORD1_FIELD)
        new_password1.send_keys(password)
        new_password2 = self.browser.find_element(*LoginPageLocators.PASSWORD2_FIELD)
        new_password2.send_keys(password)
        btn_for_registred = self.browser.find_element(*LoginPageLocators.BTN_FOR_REGISTER)
        btn_for_registred.click()

