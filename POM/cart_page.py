import time
from utilities.generic_utilities import Wrapper
from object_repository.locators import CartPageLocators

cart = CartPageLocators()

class CartPage:

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def select_country(self):
        self.wrap.select_option(cart.country_id, 'India')
        time.sleep(2)

    def click_terms_service(self):
        self.wrap.click_ele(cart.terms_service)
        time.sleep(2)

    def checkout(self):
        self.wrap.click_ele(cart.checkout_btn)
        time.sleep(2)



















