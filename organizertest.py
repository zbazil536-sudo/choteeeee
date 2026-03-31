from selenium import webdriver
from organizer import organizer_page
import time

driver=webdriver.Chrome()
driver.get("http://127.0.0.1:8000/organizer_register")
time.sleep(4)
driver.maximize_window()

organizer=organizer_page(driver)

organizer.usernames("bazil")
organizer.passwords("bazil")
organizer.names("neww")
organizer.phones("64834834")
organizer.click_create()

time.sleep(4)

driver.quit()





