from selenium.webdriver.common.by import By

class SearchLocators:
    SEARCH_BOX = (By.NAME, 'as_word')
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit']")

    PRICE_FILTER = (By.XPATH, "//span[normalize-space()='$ 4,500 a $ 9,500']")

    SORT_BY = (By.ID, "_R_5clcj6e_-display-values")

    SORT_BY_PRICE = (By.XPATH, "//span[normalize-space()='Menor precio']")

    PRODUCTS = (By.CSS_SELECTOR, "li.ui-search-layout__item")

    NEXT_PAGE = (By.XPATH, "//a[normalize-space()='2']")