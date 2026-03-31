from selenium.webdriver.common.by import By

class organizer_page:

    
    def __init__(self,driver):
         self.driver=driver

    name=(By.NAME,"name")
    username=(By.NAME,"email")
    password=(By.NAME,"password")
    phone=(By.NAME,"phone")
    create=(By.XPATH,"//button[text()='Create Account']")

    def usernames(self,user):
        self.driver.find_element(*self.username).send_keys(user)

    def passwords(self,pwd):
     self.driver.find_element(*self.password).send_keys(pwd)

    def names(self,name):
        self.driver.find_element(*self.name).send_keys(name)

    def phones(self,phone):
        self.driver.find_element(*self.phone).send_keys(phone)

    def click_create(self):
     self.driver.find_element(*self.create).click()