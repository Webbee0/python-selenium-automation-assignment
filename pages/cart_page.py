from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:

    CART_BUTTON = (By.ID, "cartur")
    PRODUCT_IN_CART = (By.XPATH, "//td[contains(text(),'Samsung galaxy s6')]")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def verify_product_added_to_cart(self):

        self.driver.find_element(*self.CART_BUTTON).click()

        product = self.wait.until(
            EC.presence_of_element_located(self.PRODUCT_IN_CART)
        )

        return product.is_displayed()