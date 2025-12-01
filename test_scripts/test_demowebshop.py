from POM.login_page import LoginPage
from POM.home_page import HomePage
from POM.desktop_page import DesktopPage
from POM.simple_comp_page import SimpleComputerPage
from POM.cart_page import CartPage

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
    desktop = DesktopPage(setup)
    simp_comp = SimpleComputerPage(setup)
    cart = CartPage(setup)

    home.click_on_login()
    login_.login(data['valid_email'], data['valid_pwd'])
    login_.verify_successfull_login()
    home.hover_to_computers()
    home.click_on_desktop()
    desktop.sort_by(data['sort'])
    desktop.view_as(data['view'])
    desktop.scroll_till_ele()
    desktop.simple_computer()
    simp_comp.select_processor()
    simp_comp.click_add_to_cart()
    simp_comp.close_noti_bar()
    simp_comp.click_shopping_cart()
    cart.select_country()
    cart.click_terms_service()
    cart.checkout()












