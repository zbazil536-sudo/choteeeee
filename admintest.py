from selenium import webdriver
from admin import admin_page
import time

driver=webdriver.Chrome()
driver.get("http://127.0.0.1:8000/admin/login/")
time.sleep(4)
driver.maximize_window()

admin=admin_page(driver)

admin.usernames("bazil")
admin.passwords(1234)
admin.click_login()

time.sleep(5)

driver.quit()

