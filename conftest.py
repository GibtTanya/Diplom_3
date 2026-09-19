import pytest
from selenium import webdriver 
from pages.register_page import RegisterPage
from pages.login_page import LoginPage
from pages.main_page import MainPage
from helpers import create_register_user_data
import allure
from helpers import init_driver, quit_driver


@pytest.fixture
def base_driver():
    driver = init_driver()
    yield(driver)
    quit_driver(driver)

@pytest.fixture
# @allure.step('Запуск регистрации и логин пользователя') 
def register_and_login(base_driver):
    register_page = RegisterPage(base_driver)
    login_page = LoginPage(base_driver)
    main_page = MainPage(base_driver)

    register_page.open_page_and_wait()
    register_data = create_register_user_data()
    register_page.register_new_user(register_data)
    login_page.wait_page_loaded()
    login_page.login(register_data)
    main_page.wait_page_loaded()

    return()


