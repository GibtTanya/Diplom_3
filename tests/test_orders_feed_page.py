from pages.orders_feed_page import OrdersFeedPage
from pages.main_page import MainPage
import allure 

class TestOrderFeedPage:
    @allure.title('Проверка увеличения счетчка выполненных заказов за все время на странице ленты заказов')
    @allure.description('Регистрируемся и аторизуемся. Запоминаем текущий счетчик выполненных заказов за все время. Делаем заказ. Проверяем, что новое значение счетчика больше старого')
    def test_new_order_increase_all_time_couter(self, base_driver, register_and_login):
        feed_page = OrdersFeedPage(base_driver)
        main_page = MainPage(base_driver)

        main_page.click_orders_feed_btn()
        feed_page.open_page_and_wait()
        all_time_counter_old = feed_page.get_all_time_couter()
        main_page.open_page_and_wait()

        main_page.make_order()
        
        main_page.click_close_order_modal_btn()
        feed_page.open_page_and_wait()
        all_time_counter_new = feed_page.get_all_time_couter()
        assert int(all_time_counter_new) > int(all_time_counter_old)

    @allure.title('Проверка увеличения счетчка выполненных заказов за сегодня на странице ленты заказов')
    @allure.description('Регистрируемся и аторизуемся. Запоминаем текущий счетчик выполненных заказов за сегодня. Делаем заказ. Проверяем, что новое значение счетчика больше старого')
    def test_new_order_increase_today_couter(self, base_driver, register_and_login):
        feed_page = OrdersFeedPage(base_driver)
        main_page = MainPage(base_driver)
        
        main_page.click_orders_feed_btn()
        feed_page.open_page_and_wait()
        today_counter_old = feed_page.get_today_couter()
        main_page.open_page_and_wait()

        main_page.make_order()
        main_page.click_close_order_modal_btn()
        feed_page.open_page_and_wait()
        today_counter_new = feed_page.get_today_couter()
        assert int(today_counter_new) > int(today_counter_old)

    @allure.title('Проверка отображение номера заказа в блоке "В работе"  на странице "Лента Заказов"')
    @allure.description('Регистрируемся и аторизуемся. Делаем заказ. Запоминаем номер заказа. Ждем на странице "Лента Заказов" пока наш номер не появится в блоке "в работе". Убеждаемся, что там отображается именно наш номер')
    def test_in_work_order(self, base_driver, register_and_login):
        feed_page = OrdersFeedPage(base_driver)
        main_page = MainPage(base_driver)
        main_page.make_order()

        order_num = main_page.get_order_num()
        
        main_page.click_close_order_modal_btn()
        feed_page.open_page_and_wait()
        feed_page.wait_order_num_appers(order_num)
        assert int(order_num) == int(feed_page.get_in_work_order())

