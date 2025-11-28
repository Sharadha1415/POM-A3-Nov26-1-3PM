from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class Wrapper:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click_ele(self, loc):
        self.driver.find_element(*loc).click()

    def enter_data(self, loc, data):
        self.driver.find_element(*loc).send_keys(data)

    def visibility(self, loc):
        self.wait.until(EC.visibility_of_element_located(loc))













































