import time
from utilities.generic_utilities import Wrapper
from object_repository.locators import HomePageLocators

home = HomePageLocators()

class HomePage:

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def click_on_login(self):
        self.wrap.click_ele(home.login_link)
        time.sleep(2)

    def verify_successfull_login(self):
        self.wrap.visibility(home.logout_link)

    def hover_to_computers(self):
        self.wrap.mouse_hover(home.comp)
        time.sleep(1)

    def click_on_desktop(self):
        self.wrap.click_ele(home.desktop)
        time.sleep(2)







