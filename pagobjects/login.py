from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By

class login:

    Text_click_on_login_Button = (By.XPATH,"//a[normalize-space()='Login']")
    Text_Enter_Email_XPATH = (By.XPATH,"//input[@id='email']")
    Text_Eneter_Password_XPATH = (By.XPATH,"//input[@id='password']")
    Text_click_on_Submit_XPATH = (By.XPATH,"//button[@type='submit']")
    Text_verify_status_XPATH = (By.XPATH,"//h2[normalize-space()='CredKart']")
    click_on_logout_Button_XPATH = (By.XPATH,"//a[@role='button']")
    click_on_logout_Button_XPATH_2 = (By.XPATH,"//a[normalize-space()='Logout']")



    def __init__(self,driver):
        self.driver = driver


    def click_on_login_button(self):
        self.driver.find_element(*login.Text_click_on_login_Button).click()

    def Enter_email(self,Email):
        self.driver.find_element(*login.Text_Enter_Email_XPATH).send_keys(Email)

    def Enter_password(self,password):
        self.driver.find_element(*login.Text_Eneter_Password_XPATH).send_keys(password)

    def click_on_submit(self):
        self.driver.find_element(*login.Text_click_on_Submit_XPATH).click()


    def verify_login_status(self):
        try:
            self.driver.find_element(*login.Text_verify_status_XPATH)
            return True

        except NoSuchElementException:
            return False

    def click_on_logout(self):
        self.driver.find_element(*login.click_on_logout_Button_XPATH).click()

    def click_on_logout_2(self):
        self.driver.find_element(*login.click_on_logout_Button_XPATH_2).click()



