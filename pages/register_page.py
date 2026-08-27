from pages.base_page import BasePage
from locators.register_page_locators import (
    register_page_title_locator,
    register_name_locator,
    register_email_locator,
    register_password_locator,
    register_btn_locator,
)
import allure 

class RegisterPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Открываем и ждем загрузки страницы регистрации') 
    def open_page_and_wait(self):
        self.open_page('https://stellarburgers.education-services.ru/register')
        self.wait_elem_visibility(register_page_title_locator)

    @allure.step('Заполняем форму регистрации и кликаем по кнопке регистрации') 
    def register_new_user(self, register_data):
        self.find_elem(register_name_locator).send_keys(register_data['name'])
        self.find_elem(register_email_locator).send_keys(register_data['email'])
        self.find_elem(register_password_locator).send_keys(register_data['password'])
        self.find_elem(register_btn_locator).click()
        
    