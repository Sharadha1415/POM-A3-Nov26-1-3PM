import time
from utilities.generic_utilities import Wrapper

class HomePage:

    login_link = 'xpath', '//a[text()="Log in"]'
    logout_link = 'xpath', '//a[text()="Log out"]'
    comp = 'xpath', '(//a[contains(text(), "Computers")])[1]'
    desktop = 'xpath', '(//a[contains(text(), "Desktops")])[1]'

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def click_on_login(self):
        self.wrap.click_ele(self.login_link)
        time.sleep(2)

    def verify_successfull_login(self):
        self.wrap.visibility(self.logout_link)

    def hover_to_computers(self):
        self.wrap.mouse_hover(self.comp)
        time.sleep(1)

    def click_on_desktop(self):
        self.wrap.click_ele(self.desktop)
        time.sleep(2)







