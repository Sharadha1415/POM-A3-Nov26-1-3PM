import time
from utilities.generic_utilities import Wrapper
from object_repository.locators import DesktopPageLocators

desktop = DesktopPageLocators()

class DesktopPage:

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def sort_by(self, text):
        self.wrap.select_option(desktop.sort, text)
        time.sleep(2)

    def view_as(self, text):
        self.wrap.select_option(desktop.view, text)
        time.sleep(2)

    def scroll_till_ele(self):
        self.wrap.scrolling(desktop.own_comp)
        time.sleep(2)

    def simple_computer(self):
        self.wrap.click_ele(desktop.simp_comp_add_to_cart)
        time.sleep(2)































