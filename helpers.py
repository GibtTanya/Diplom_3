
import string
import random
from selenium import webdriver 
import allure
@allure.step('Генерация рандомной строки') 
def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

@allure.step('Создание данных для регитсрации пользователя') 
def create_register_user_data():
    return {
        "email": f'{generate_random_string(10)}_tanya_ermolaeva@yandex.ru',
        "password": generate_random_string(10),
        "name": generate_random_string(10),
    }

@allure.step('Инициализация веб драйвера') 
def init_driver():
    return webdriver.Chrome()

@allure.step('Выключение веб драйвера') 
def quit_driver(driver):
    driver.quit()