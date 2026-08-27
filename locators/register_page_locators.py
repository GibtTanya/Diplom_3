from selenium.webdriver.common.by import By
register_page_title_locator = [By.XPATH, "//h2[text() = 'Регистрация']"]
register_name_locator = [By.XPATH, "//label[text() = 'Имя']/parent::*/input"]  
register_email_locator = [By.XPATH, "//label[text() = 'Email']/parent::*/input"] 
register_password_locator = [By.XPATH, "//label[text() = 'Пароль']/parent::*/input"] 
register_btn_locator = [By.XPATH, "//button[text() = 'Зарегистрироваться']"] 