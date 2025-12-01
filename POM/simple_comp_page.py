import time
from utilities.generic_utilities import Wrapper

class SimpleComputerPage:

    processor = 'xpath', '//input[@id="product_attribute_75_5_31_96"]'
    add_to_cart_btn = 'xpath', '//input[@id="add-to-cart-button-75"]'
    close_btn = 'xpath', '//span[@class="close"]'
    shopping_cart_link = 'xpath', '//span[text()="Shopping cart"]'

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def select_processor(self):
        self.wrap.click_ele(self.processor)
        time.sleep(2)

    def click_add_to_cart(self):
        self.wrap.click_ele(self.add_to_cart_btn)
        time.sleep(2)

    def close_noti_bar(self):
        self.wrap.click_ele(self.close_btn)
        time.sleep(2)

    def click_shopping_cart(self):
        self.wrap.click_ele(self.shopping_cart_link)
        time.sleep(2)
















