from selenium.webdriver.support.wait import WebDriverWait 
from selenium.webdriver.support import expected_conditions
from locators.base_page_locators import (
    order_feed_btn_locator,
    constructor_btn_locator
)

class BasePage:
    def __init__(self, driver):
        self.driver = driver
    def open_page(self, url):
        self.driver.get(url)
    def wait_elem_visibility(self, locator):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(locator))
    def wait_elem_invisibility(self, locator):
        WebDriverWait(self.driver, 10).until(expected_conditions.invisibility_of_element_located(locator))
    def wait_text_in_element(self, locator, text):
        WebDriverWait(self.driver, 5).until(expected_conditions.text_to_be_present_in_element(locator, text))
    def find_elem(self, locator):
        return self.driver.find_element(*locator)
    def click_orders_feed_btn(self):
        self.find_elem(order_feed_btn_locator).click()
    def click_constructor_btn(self):
        self.find_elem(constructor_btn_locator).click()
