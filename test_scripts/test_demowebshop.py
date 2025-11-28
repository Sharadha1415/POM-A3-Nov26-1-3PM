from POM.login_page import LoginPage
from POM.home_page import HomePage
from utilities.excel_utility import read_excel


path = r'C:\Users\Ramya\PycharmProjects\POM-A3-Nov26-1-3PM\data\testdata.xlsx'
data = read_excel(path, 'login_info')

def test_unsuccesfull_login(setup):
    home = HomePage(setup)
    login_ = LoginPage(setup)
    home.click_on_login()
    login_.login(data['invalid_email'], data['invalid_pwd'])
    login_.verify_unsuccessfull_login()


def test_simple_comp(setup):
    home = HomePage(setup)
    login_ = LoginPage(setup)
    home.click_on_login()
    login_.login('steve.jobs123@gmail.com', 'stevejobs')










