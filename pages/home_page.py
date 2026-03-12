from pages.base_page import BasePage
from locators.search_locators import  SearchLocators

class HomePage(BasePage):

    URL = "https://www.mercadolibre.com.mx/"

    def open(self):
        self.driver.get(self.URL)

    def search_product(self, product):
        self.type(SearchLocators.SEARCH_BOX, product)
        self.click(SearchLocators.SEARCH_BUTTON)