from selenium import webdriver
from login import loginpage
import time

driver=webdriver.Chrome()
driver.get("http://127.0.0.1:8000/user_login/")
time.sleep(4)
driver.maximize_window()

logins=loginpage(driver)

logins.usernames("bazil")
logins.passwords(1234)
logins.click_login()

time.sleep(3)

driver.quit()