from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage



class TestCheckoutPage:

    def test_checkout(self, driver):
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        login_page.open()
        login_page.enter_username("standard_user")
        login_page.enter_password("secret_sauce")
        login_page.click_login_button()

        assert inventory_page.is_opened()

        inventory_page.add_product_to_cart("Sauce Labs Backpack")
        inventory_page.add_product_to_cart("Sauce Labs Bolt T-Shirt")
        inventory_page.add_product_to_cart("Sauce Labs Onesie")

        inventory_page.go_to_cart()

        assert cart_page.is_opened()

        cart_page.go_to_checkout()

        checkout_page.enter_first_name_input("Kristian")
        checkout_page.enter_last_name_input("Ivanov")
        checkout_page.enter_postal_code_input("20095")

        checkout_page.click_continue_button()

        total = checkout_page.get_total()

        assert total == "$58.29"
