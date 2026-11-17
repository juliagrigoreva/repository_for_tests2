from pages.product_page import ProductPage
import time
from pages.locators import ProductPageLocators


def test_add_basket(browser):
    link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/?promo=newYear2019"
    page = ProductPage(browser, link)
    page.open()
    page.add_to_basket()
    page.solve_quiz_and_get_code()
    page.should_be_product_name_in_message()
    page.should_be_basket_total_equal_product_price()