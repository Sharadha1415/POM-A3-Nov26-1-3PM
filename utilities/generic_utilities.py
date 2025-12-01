from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select

class Wrapper:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.ac = ActionChains(driver)

    def click_ele(self, loc):
        self.driver.find_element(*loc).click()

    def enter_data(self, loc, data):
        self.driver.find_element(*loc).send_keys(data)

    def visibility(self, loc):
        self.wait.until(EC.visibility_of_element_located(loc))

    def mouse_hover(self, loc):
        ele = self.driver.find_element(*loc)
        self.ac.move_to_element(ele).perform()

    def select_option(self, loc, text):
        listbox = self.driver.find_element(*loc)
        select_ = Select(listbox)
        select_.select_by_visible_text(text)

    def scrolling(self, loc):
        ele = self.driver.find_element(*loc)
        self.ac.scroll_to_element(ele).perform()













































