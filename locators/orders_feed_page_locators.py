from selenium.webdriver.common.by import By

orders_feed_page_title_locator = [By.XPATH, "//h1[text() = 'Лента заказов']"]
all_time_counter_locator = [By.XPATH, "//p[text() = 'Выполнено за все время:']/following-sibling::p"]
today_counter_locator = [By.XPATH, "//p[text() = 'Выполнено за сегодня:']/following-sibling::p"]
in_work_order_locator = [By.XPATH, "//ul[contains(@class, 'OrderFeed_orderListReady__1YFem')]/li"]
