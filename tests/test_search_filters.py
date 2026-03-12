import pytest
from utils.driver_factory import get_driver
from pages.home_page import HomePage
from pages.results_page import ResultsPage

@pytest.fixture
def driver():
    driver = get_driver()
    yield driver
    driver.quit()

def test_search_filters(driver):

    home = HomePage(driver)
    results = ResultsPage(driver)

    home.open()
    home.search_product("laptop")

    assert len(results.get_products()) > 0

def test_apply_filters(driver):
    home = HomePage(driver)
    results = ResultsPage(driver)

    home.open()
    home.search_product("laptop")


    results.apply_price_filter()

    assert len(results.get_products()) > 0

def test_sort_results(driver):
    home = HomePage(driver)
    results = ResultsPage(driver)

    home.open()
    home.search_product("laptop")
    results.sort_by_price()

    assert len(results.get_products()) > 0

def test_navigate_between_pages(driver):
    home = HomePage(driver)
    results = ResultsPage(driver)

    home.open()
    home.search_product("laptop")

    results.go_next_page()

    assert len(results.get_products()) > 0