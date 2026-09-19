from locators.main_page_locators import (
    main_page_title_locator,
    ingredients_locator,
    ingredient_modal_close_btn_locator,
    ingredient_modal_opened_locator,
    ingredient_modal_closed_locator,
    cart_locator,
    ingredients_counter_locator,
    make_order_btn_locator,
    order_modal_locator,
    order_modal_close_btn_locator,
    order_modal_spinner_locator,
    order_number_locator
)
from pages.base_page import BasePage
from selenium.webdriver.common.action_chains import ActionChains
import allure

class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Ожидаем отображение заголовка главной страницы конструктора') 
    def wait_page_loaded(self):
        self.wait_elem_visibility(main_page_title_locator)

    @allure.step('Открываем главную страницу конструктора и ждем ее загрузку') 
    def open_page_and_wait(self):
        self.open_page('https://stellarburgers.education-services.ru/')
        self.wait_page_loaded()
    @allure.step('Убеждаемся, что заголовок главной страницы отображен') 
    def is_main_page_title_displayed(self):
        return self.find_elem(main_page_title_locator).is_displayed()
    @allure.step('Кликаем по ингредиенту') 
    def click_ingredient(self):
        self.find_elem(ingredients_locator).click()
    @allure.step('Ждем открытия модального окна с деталями ингредиента') 
    def wait_ingredient_modal_opened(self):
        self.wait_elem_visibility(ingredient_modal_opened_locator)
    @allure.step('Ждем закрытия модального окна с деталями ингредиента') 
    def wait_ingredient_modal_closed(self):
        self.wait_elem_invisibility(ingredient_modal_closed_locator)
    @allure.step('Убеждаемся, что модальное окно отображено') 
    def is_ingredient_modal_opened(self):
        return self.find_elem(ingredient_modal_opened_locator).is_displayed()
    @allure.step('Убеждаемся, что модальное окно не отображается') 
    def is_ingredient_modal_closed(self):
        return self.find_elem(ingredient_modal_closed_locator).is_displayed() is False
   
    @allure.step('Открываем и ждем открытия модального окна ингредиента') 
    def open_ingredient_modal(self):
        self.click_ingredient()
        self.wait_ingredient_modal_opened()
    @allure.step('Клик по кнопке закрытия модального окна ингредиента') 
    def ingredient_modal_close_btn_click(self):
        self.find_elem(ingredient_modal_close_btn_locator).click()

    @allure.step('Добавляем ингредиент в заказ через drag and drop') 
    def add_ingredient(self):
        source = self.find_elem(ingredients_locator)
        target = self.find_elem(cart_locator)
        actions = ActionChains(self.driver)
        actions.drag_and_drop(source, target)
        actions.perform()

    @allure.step('Получаем значение счетчика ингредиента') 
    def get_ingredient_couter_text(self):
        return self.find_elem(ingredients_counter_locator).text

    @allure.step('клик по кнопке оформления заказа') 
    def click_make_order_btn(self):
        self.find_elem(make_order_btn_locator).click()

    @allure.step('Ожидаение открытия модального окна заказа') 
    def wait_making_order_modal_open(self):
        self.wait_elem_visibility(order_modal_locator)

    @allure.step('Клик по кнопке закрытия модального окна заказа') 
    def click_close_order_modal_btn(self):
        self.find_elem(order_modal_close_btn_locator).click()

    @allure.step('Ожидание пока создастся заказ и пропадет спиннер') 
    def wait_until_order_is_created(self):
        self.wait_elem_invisibility(order_modal_spinner_locator)

    @allure.step('Создание заказа') 
    def make_order(self):
        self.add_ingredient()
        
        self.click_make_order_btn()
        self.wait_making_order_modal_open()
    
        self.wait_until_order_is_created()
    @allure.step('Получение номера заказа') 
    def get_order_num(self):
        return self.find_elem(order_number_locator).text