import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utilities.generic_utilities import Wrapper


class LoginPage:

    email_id = 'xpath', '//input[@id="Email"]'
    password = 'xpath', '//input[@id="Password"]'
    login_btn = 'css selector', 'input[value="Log in"]'
    error_msg = 'xpath', '//span[contains(text(), "Login was unsuccessful")]'
    logout = 'xpath', '//a[text()="Log out"]'

    def __init__(self, driver):
        self.driver = driver
        self.wait_ = WebDriverWait(driver, 10)
        self.wrap = Wrapper(driver)

    def login(self, email, pwd):
        self.wrap.enter_data(self.email_id, email)
        self.wrap.enter_data(self.password, pwd)
        self.wrap.click_ele(self.login_btn)
        time.sleep(2)

    def verify_unsuccessfull_login(self):
        self.wrap.visibility(self.error_msg)

    def verify_successfull_login(self):
        self.wrap.visibility(self.logout)



































