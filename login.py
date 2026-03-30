
from selenium.webdriver.common.by import By

class loginpage:

    def __init__(self,driver):
        self.driver=driver

#Locators

    username=(By.NAME,"email")
    password=(By.NAME,"password")
    login_button=(By.XPATH,"//button[text()='Login']")

    def usernames(self,user):
        self.driver.find_element(*self.username).send_keys(user)

    def passwords(self,pwd):
        self.driver.find_element(*self.password).send_keys(pwd)

    def click_login(self):
        self.driver.find_element(*self.login_button).click()

    
