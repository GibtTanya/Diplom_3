from locators.orders_feed_page_locators import (
    orders_feed_page_title_locator,
    all_time_counter_locator,
    today_counter_locator,
    in_work_order_locator,
)
from pages.base_page import BasePage
import allure 

class OrdersFeedPage(BasePage):
    def __init__(self, driver):
        self.driver = driver
    @allure.step('Ожидаем загрузку страницы "Лента Заказов"') 
    def wait_page_loaded(self):
        self.wait_elem_visibility(orders_feed_page_title_locator)
    @allure.step('Открываем и ждем загрузки страницы "Лента заказов"') 
    def open_page_and_wait(self):
        self.open_page('https://stellarburgers.education-services.ru/feed')
        self.wait_elem_visibility(orders_feed_page_title_locator)
    @allure.step('Убеждаемся, что заголовок страницы "Лента заказаов" отображается') 
    def is_orders_feed_page_title_displayed(self):
        return self.find_elem(orders_feed_page_title_locator).is_displayed
    @allure.step('Получение значения счетчика заказов за все время') 
    def get_all_time_couter(self):
        return self.find_elem(all_time_counter_locator).text
    @allure.step('Получение значения счетчика заказов за сегодня') 
    def get_today_couter(self):
        return self.find_elem(today_counter_locator).text
    @allure.step('Получение значение заказа в блоке "В работе"') 
    def get_in_work_order(self):
        return self.find_elem(in_work_order_locator).text
    @allure.step('Ожидание пока номер заказа не появится в блоке "В работе"') 
    def wait_order_num_appers(self, order):
        self.wait_text_in_element(in_work_order_locator, order)

    