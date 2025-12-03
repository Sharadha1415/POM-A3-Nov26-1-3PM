import time
from utilities.generic_utilities import Wrapper
from object_repository.locators import SimpleComputerPageLocators

simp_comp = SimpleComputerPageLocators()

class SimpleComputerPage:

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def select_processor(self):
        self.wrap.click_ele(simp_comp.processor)
        time.sleep(2)

    def click_add_to_cart(self):
        self.wrap.click_ele(simp_comp.add_to_cart_btn)
        time.sleep(2)

    def close_noti_bar(self):
        self.wrap.click_ele(simp_comp.close_btn)
        time.sleep(2)

    def click_shopping_cart(self):
        self.wrap.click_ele(simp_comp.shopping_cart_link)
        time.sleep(2)
















