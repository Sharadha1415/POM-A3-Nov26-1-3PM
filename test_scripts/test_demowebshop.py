from POM.login_page import LoginPage
from POM.home_page import HomePage

def test_unsuccesfull_login(setup):
    home = HomePage(setup)
    login_ = LoginPage(setup)
    home.click_on_login()
    login_.login()
    login_.verify_unsuccessfull_login()

















