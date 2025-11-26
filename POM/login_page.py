import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait_ = WebDriverWait(driver, 10)

    def login(self):
        self.driver.find_element('xpath', '//input[@id="Email"]').send_keys('abc123@gmail.com')
        self.driver.find_element('xpath', '//input[@id="Password"]').send_keys('1234567890')
        self.driver.find_element('css selector', 'input[value="Log in"]').click()
        time.sleep(2)


    def verify_unsuccessfull_login(self):
        self.wait_.until(EC.visibility_of_element_located(('xpath', '//span[contains(text(), "Login was unsuccessful")]')))







































