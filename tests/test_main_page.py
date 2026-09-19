from pages.main_page import MainPage
import allure
class TestMainPage:
    @allure.title('Проверка открытия модального окна с деталями ингредиента при клике по ингредиенту')
    @allure.description('На странице конструктора находим первый ингредиент, кликаем и ждем, когда откроется модальное окно. Затем убеждаемся, что оно открыто')
    def test_open_ingredient_detail_opens(self, base_driver):
        main_page = MainPage(base_driver)
        main_page.open_page_and_wait()
        main_page.open_ingredient_modal()
        assert main_page.is_ingredient_modal_opened()

    @allure.title('Проверка закрытия модального окна с деталями ингредиента по клику на крестик в окне.')
    @allure.description('На странице конструктора открываем модальное окно с деталями первого ингредиента. Затем находим и нажимаем на кнопку закрытия окна. Убеждаемся, что модальное окно закрыто')
    def test_ingredient_modal_close_on_close_button(self, base_driver):
        main_page = MainPage(base_driver)
        main_page.open_page_and_wait()
        main_page.open_ingredient_modal()
        main_page.ingredient_modal_close_btn_click()
        main_page.wait_ingredient_modal_closed()
        assert main_page.is_ingredient_modal_closed()

    @allure.title('Проверка увеличения счетчика ингредиента, при добавлении его в заказ')
    @allure.description('На странице конструктора перетаскиваем первый ингредиент булку в заказ, и проверяем, что счетчик равен 2')
    def test_add_ingredient_counter_changed(self, base_driver):
        main_page = MainPage(base_driver)
        main_page.open_page_and_wait()
        main_page.add_ingredient()
        assert main_page.get_ingredient_couter_text() == '2'



