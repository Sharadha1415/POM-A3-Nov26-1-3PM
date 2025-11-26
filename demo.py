import time

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
wait_ = WebDriverWait(driver, 10)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)

driver.find_element('xpath', '//a[text()="Log in"]').click()
time.sleep(2)
driver.find_element('xpath', '//input[@id="Email"]').send_keys('abc123@gmail.com')
driver.find_element('xpath', '//input[@id="Password"]').send_keys('1234567890')
driver.find_element('css selector', 'input[value="Log in"]').click()
time.sleep(2)

wait_.until(EC.visibility_of_element_located(('xpath', '//span[contains(text(), "Login was unsuccessful")]')))

##############################################################################################################

import time

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.select import Select

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
wait_ = WebDriverWait(driver, 10)
ac = ActionChains(driver)

driver.get('https://demowebshop.tricentis.com/')
time.sleep(2)

driver.find_element('xpath', '//a[text()="Log in"]').click()
time.sleep(2)
driver.find_element('xpath', '//input[@id="Email"]').send_keys('steve.jobs123@gmail.com')
driver.find_element('xpath', '//input[@id="Password"]').send_keys('stevejobs')
driver.find_element('css selector', 'input[value="Log in"]').click()
time.sleep(2)

wait_.until(EC.visibility_of_element_located(('xpath', '//a[text()="Log out"]')))

computers = driver.find_element('xpath', '(//a[contains(text(), "Computers")])[1]')
ac.move_to_element(computers).perform()
time.sleep(1)
driver.find_element('xpath', '(//a[contains(text(), "Desktops")])[1]').click()
time.sleep(2)

sort_by = driver.find_element('xpath', '//select[@id="products-orderby"]')
select_sortby = Select(sort_by)
select_sortby.select_by_visible_text('Price: Low to High')
time.sleep(2)


view_as = driver.find_element('xpath', '//select[@id="products-viewmode"]')
select_viewas = Select(view_as)
select_viewas.select_by_visible_text('List')
time.sleep(2)


_comp = driver.find_element('xpath', '//a[text()="Build your own computer"]')
ac.scroll_to_element(_comp).perform()
time.sleep(2)

driver.find_element('xpath', '//a[text()="Simple Computer"]/../..//input[@value="Add to cart"]').click()
time.sleep(2)

driver.find_element('xpath', '//input[@id="product_attribute_75_5_31_96"]').click()
time.sleep(2)

driver.find_element('xpath', '//input[@id="add-to-cart-button-75"]').click()
time.sleep(2)

driver.find_element('xpath', '//span[@class="close"]').click()
time.sleep(2)

driver.find_element('xpath', '//span[text()="Shopping cart"]').click()
time.sleep(2)


country = driver.find_element('xpath', '//select[@id="CountryId"]')
select_country = Select(country)
select_country.select_by_visible_text('India')
time.sleep(2)

driver.find_element('xpath', '//input[@id="termsofservice"]').click()
time.sleep(2)

driver.find_element('xpath', '//button[contains(text(), "Checkout")]').click()
time.sleep(2)


driver.find_element('id', 'BillingNewAddress_Company').send_keys('tesla')

country_ = driver.find_element('xpath', '//select[@id="BillingNewAddress_CountryId"]')
country_select = Select(country_)
country_select.select_by_visible_text("India")

driver.find_element('id', 'BillingNewAddress_City').send_keys('Bengaluru')
driver.find_element('id', 'BillingNewAddress_Address1').send_keys('Marathalli')
driver.find_element('id', 'BillingNewAddress_Address2').send_keys('Whitefield')
driver.find_element('id', 'BillingNewAddress_ZipPostalCode').send_keys('560003')
driver.find_element('id', 'BillingNewAddress_PhoneNumber').send_keys('9080704050')
driver.find_element('id', 'BillingNewAddress_FaxNumber').send_keys('212-693-2377')
driver.find_element('xpath', '(//input[@title="Continue"])[1]').click()











