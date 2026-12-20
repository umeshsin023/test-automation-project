from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    TITLE = (By.CSS_SELECTOR, '[data-test="title"]')
    CART_ITEMS = (By.CSS_SELECTOR, ".cart_item")
    ITEM_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")

    def is_loaded(self) -> bool:
        return self.is_visible(self.TITLE) and self.text_of(self.TITLE) == "Your Cart"

    def item_names(self) -> list:
        self.find(self.TITLE)
        return [el.text for el in self.find_all(self.ITEM_NAMES)]

    def item_count(self) -> int:
        return len(self.find_all(self.CART_ITEMS))
