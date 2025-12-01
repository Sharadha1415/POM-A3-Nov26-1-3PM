import time
from utilities.generic_utilities import Wrapper

class DesktopPage:

    sort = 'xpath', '//select[@id="products-orderby"]'
    view = 'xpath', '//select[@id="products-viewmode"]'
    own_comp = 'xpath', '//a[text()="Build your own computer"]'
    simp_comp_add_to_cart = 'xpath', '//a[text()="Simple Computer"]/../..//input[@value="Add to cart"]'

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def sort_by(self, text):
        self.wrap.select_option(self.sort, text)
        time.sleep(2)

    def view_as(self, text):
        self.wrap.select_option(self.view, text)
        time.sleep(2)

    def scroll_till_ele(self):
        self.wrap.scrolling(self.own_comp)
        time.sleep(2)

    def simple_computer(self):
        self.wrap.click_ele(self.simp_comp_add_to_cart)
        time.sleep(2)































