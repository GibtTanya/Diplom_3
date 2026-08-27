from pages.main_page import MainPage
from pages.orders_feed_page import OrdersFeedPage
import allure

class TestBasePage:
    @allure.title('Проверка работоспособности кнопки "Конструктор" в шапке')
    @allure.description('В шапке ищем кнопку "Конструктор". Нажимаем и проверяем, что отображается соответствующий заголовок на странице')
    def test_go_to_constructor_page_changed_correct(self, base_driver):
        main_page = MainPage(base_driver)
        orders_feed_page = OrdersFeedPage(base_driver)
        orders_feed_page.open_page_and_wait()
        orders_feed_page.click_constructor_btn()
        main_page.wait_page_loaded()
        assert main_page.is_main_page_title_displayed()

    @allure.title('Проверка работоспособности кнопки "Лента Заказов" в шапке')
    @allure.description('В шапке ищем кнопку "Лента Заказов". Нажимаем и проверяем, что отображается соответствующий заголовок на странице')
    def test_go_to_orders_feed_page_changed_correct(self, base_driver):
        main_page = MainPage(base_driver)
        orders_feed_page = OrdersFeedPage(base_driver)
        main_page.open_page_and_wait()
        main_page.click_orders_feed_btn()
        orders_feed_page.wait_page_loaded()
        assert orders_feed_page.is_orders_feed_page_title_displayed()
        
