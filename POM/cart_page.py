import time
from utilities.generic_utilities import Wrapper

class CartPage:

    country_id = 'xpath', '//select[@id="CountryId"]'
    terms_service = 'xpath', '//input[@id="termsofservice"]'
    checkout_btn = 'xpath', '//button[contains(text(), "Checkout")]'

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def select_country(self):
        self.wrap.select_option(self.country_id, 'India')
        time.sleep(2)

    def click_terms_service(self):
        self.wrap.click_ele(self.terms_service)
        time.sleep(2)

    def checkout(self):
        self.wrap.click_ele(self.checkout_btn)
        time.sleep(2)



















