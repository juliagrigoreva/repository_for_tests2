from pages.login_page import LoginPage
import time
from pages.locators import LoginPageLocators

def test_login_url(browser):
    link = "https://www.demoblaze.com/#"
    page = LoginPage(browser, link)
    page.open()
    page.should_be_login_url()

def test_username_form(browser):
    link = "https://www.demoblaze.com/#"
    page = LoginPage(browser, link)
    page.open()
    page.should_be_username_form()

def test_password_form(browser):
    link = "https://www.demoblaze.com/#"
    page = LoginPage(browser, link)
    page.open()
    page.should_be_password_form()
