import time
from utilities.generic_utilities import Wrapper
from object_repository.locators import LoginPageLocators

log = LoginPageLocators()

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wrap = Wrapper(driver)

    def login(self, email, pwd):
        self.wrap.enter_data(log.email_id, email)
        self.wrap.enter_data(log.password, pwd)
        self.wrap.click_ele(log.login_btn)
        time.sleep(2)

    def verify_unsuccessfull_login(self):
        self.wrap.visibility(log.error_msg)

    def verify_successfull_login(self):
        self.wrap.visibility(log.logout)



































