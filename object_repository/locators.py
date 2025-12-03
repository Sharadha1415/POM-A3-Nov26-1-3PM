class CartPageLocators:

    country_id = 'xpath', '//select[@id="CountryId"]'
    terms_service = 'xpath', '//input[@id="termsofservice"]'
    checkout_btn = 'xpath', '//button[contains(text(), "Checkout")]'


class DesktopPageLocators:

    sort = 'xpath', '//select[@id="products-orderby"]'
    view = 'xpath', '//select[@id="products-viewmode"]'
    own_comp = 'xpath', '//a[text()="Build your own computer"]'
    simp_comp_add_to_cart = 'xpath', '//a[text()="Simple Computer"]/../..//input[@value="Add to cart"]'


class HomePageLocators:

    login_link = 'xpath', '//a[text()="Log in"]'
    logout_link = 'xpath', '//a[text()="Log out"]'
    comp = 'xpath', '(//a[contains(text(), "Computers")])[1]'
    desktop = 'xpath', '(//a[contains(text(), "Desktops")])[1]'


class LoginPageLocators:

    email_id = 'xpath', '//input[@id="Email"]'
    password = 'xpath', '//input[@id="Password"]'
    login_btn = 'css selector', 'input[value="Log in"]'
    error_msg = 'xpath', '//span[contains(text(), "Login was unsuccessful")]'
    logout = 'xpath', '//a[text()="Log out"]'


class SimpleComputerPageLocators:

    processor = 'xpath', '//input[@id="product_attribute_75_5_31_96"]'
    add_to_cart_btn = 'xpath', '//input[@id="add-to-cart-button-75"]'
    close_btn = 'xpath', '//span[@class="close"]'
    shopping_cart_link = 'xpath', '//span[text()="Shopping cart"]'


















