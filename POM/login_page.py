import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    email_id = 'xpath', '//input[@id="Email"]'
    password = 'xpath', '//input[@id="Password"]'
    login_btn = 'css selector', 'input[value="Log in"]'
    error_msg = 'xpath', '//span[contains(text(), "Login was unsuccessful")]'

    def __init__(self, driver):
        self.driver = driver
        self.wait_ = WebDriverWait(driver, 10)

    def login(self, email, pwd):
        self.driver.find_element(*self.email_id).send_keys(email)
        self.driver.find_element(*self.password).send_keys(pwd)
        self.driver.find_element(*self.login_btn).click()
        time.sleep(2)

    def verify_unsuccessfull_login(self):
        self.wait_.until(EC.visibility_of_element_located(self.error_msg))









































