from pages.main_page import MainPage
from pages.basket_page import BasketPage
from pages.login_page import LoginPage
import pytest

@pytest.mark.login_guest
class TestLoginFromMainPage():

    def test_guest_should_see_login_link(self, browser):
        link = "http://selenium1py.pythonanywhere.com/ru/"
        page = MainPage(browser, link)
        page.open()
        page.should_be_login_link()

    def test_guest_can_go_to_login_page(self, browser):
        link = "http://selenium1py.pythonanywhere.com/ru/"
        page = MainPage(browser, link)
        page.open()
        page.go_to_login_page()  # 1. Кликаем по ссылке перехода на страницу логина
        # 2. Инициализируем объект новой страницы с текущим URL
        login_page = LoginPage(browser, browser.current_url)
        # 3. Проверяем, что мы действительно попали на страницу логина (URL + формы)
        login_page.should_be_login_page()

@pytest.mark.new
def test_guest_cant_see_product_in_basket_opened_from_main_page(browser):
    link = "http://selenium1py.pythonanywhere.com/ru/"
    page = MainPage(browser, link)
    page.open()
    page.go_to_basket_page()  # переходим в корзину
    # Инициализируем страницу корзины, передав текущий браузер и актуальный URL
    basket_page = BasketPage(browser, browser.current_url)
    basket_page.should_be_no_product_in_basket()
    basket_page.should_be_message_basket_is_empty()






