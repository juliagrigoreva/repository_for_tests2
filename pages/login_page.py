from .base_page import BasePage
from .locators import LoginPageLocators

class LoginPage(BasePage):

    def should_be_login_page(self):
        self.should_be_login_url()
        self.should_be_username_form()
        self.should_be_password_form()

    def should_be_login_url(self):
        # проверка на корректный url адрес
        assert "#" in self.browser.current_url, "URL is not correct"

    def should_be_username_form(self):
        # проверкa, что есть окно для ввода никнейма
        assert self.is_element_present(*LoginPageLocators.USERNAME_FORM), "Form for username is not presented"

    def should_be_password_form(self):
        # проверка, что есть форма регистрации на странице
        assert self.is_element_present(*LoginPageLocators.PASSWORD_FORM), "Form for password is not presented"

