import time

class HomePage:

    def __init__(self, driver):
        self.driver = driver

    def click_on_login(self):
        self.driver.find_element('xpath', '//a[text()="Log in"]').click()
        time.sleep(2)














