from pages.base_page import BasePage
from locators.login_page_locators import (
    login_email_locator,
    login_password_locator,
    login_btn_locator,
    login_title_locator,
)
import allure
class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Ожидаем загрузки страницы логина') 
    def wait_page_loaded(self):
        self.wait_elem_visibility(login_title_locator)

    @allure.step('Вводим данные в поля формы логина и нажимаем кнопку логина') 
    def login(self, login_data):
        self.find_elem(login_email_locator).send_keys(login_data['email'])
        self.find_elem(login_password_locator).send_keys(login_data['password'])
        self.find_elem(login_btn_locator).click()
        
    