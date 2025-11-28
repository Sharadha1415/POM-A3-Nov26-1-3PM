import time
from utilities.generic_utilities import Wrapper

class HomePage:

    login_link = 'xpath', '//a[text()="Log in"]'
    logout_link = 'xpath', '//a[text()="Log out"]'

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def click_on_login(self):
        self.wrap.click_ele(self.login_link)
        time.sleep(2)

    def verify_successfull_login(self):
        self.wrap.visibility(self.logout_link)












