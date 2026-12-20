from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    ITEMS = (By.CSS_SELECTOR, ".inventory_item")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_LINK = (By.CSS_SELECTOR, ".shopping_cart_link")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    @staticmethod
    def _slug(product_name: str) -> str:
        return product_name.lower().replace(" ", "-")

    def is_logged_in(self) -> bool:
        return self.is_visible(self.TITLE) and self.text_of(self.TITLE) == "Products"

    def product_count(self) -> int:
        return len(self.find_all(self.ITEMS))

    def add_to_cart(self, product_name: str):
        self.click(self.by_data_test(f"add-to-cart-{self._slug(product_name)}"))

    def remove_from_cart(self, product_name: str):
        self.click(self.by_data_test(f"remove-{self._slug(product_name)}"))

    def cart_count(self) -> int:
        badges = self.find_all(self.CART_BADGE)
        return int(badges[0].text) if badges else 0

    def open_cart(self):
        self.click(self.CART_LINK)

    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_LINK)
