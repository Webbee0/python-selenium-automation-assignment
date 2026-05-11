from utils.driver_factory import get_driver
from pages.home_page import HomePage
from pages.search_results_page import SearchResultsPage
from pages.cart_page import CartPage


class TestSearchAddToCart:

    def test_search_and_add_product_to_cart(self):

        driver = get_driver()

        try:
            home_page = HomePage(driver)
            search_page = SearchResultsPage(driver)
            cart_page = CartPage(driver)

            home_page.open_website()
            home_page.open_product()

            search_page.add_product_to_cart()

            assert cart_page.verify_product_added_to_cart()

        finally:
            driver.quit()