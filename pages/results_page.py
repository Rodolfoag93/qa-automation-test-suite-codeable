from pages.base_page import BasePage
from locators.search_locators import SearchLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class ResultsPage(BasePage):

    def get_products(self):
        return self.finds(SearchLocators.PRODUCTS)

    def apply_price_filter(self):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.element_to_be_clickable(SearchLocators.PRICE_FILTER))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});",element )
        element.click()

    def sort_by_price(self):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.element_to_be_clickable(SearchLocators.SORT_BY)).click()
        wait.until(EC.element_to_be_clickable(SearchLocators.SORT_BY_PRICE)).click()

    def go_next_page(self):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.element_to_be_clickable(SearchLocators.NEXT_PAGE))
        self.driver.execute_script("arguments[0].scrollIntoView({block:'center'});", element)
        element.click()


