from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HomePage:

    PRODUCT_LINK = (By.LINK_TEXT, "Samsung galaxy s6")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def open_website(self):
        self.driver.get("https://www.demoblaze.com/")

    def open_product(self):
        product = self.wait.until(
            EC.element_to_be_clickable(self.PRODUCT_LINK)
        )

        product.click()