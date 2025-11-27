import time

class HomePage:

    login_link = 'xpath', '//a[text()="Log in"]'

    def __init__(self, driver):
        self.driver = driver

    def click_on_login(self):
        self.driver.find_element(*self.login_link).click()
        time.sleep(2)











